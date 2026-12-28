#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""NS11, NS14, NS15. Replay secondary analyses from the pinned X6 checkout."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import math
import struct
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BEARINGS = ROOT / "experiments/industrial-pilot/data"
H1 = ROOT / "app/causal-stability/hanford-data"
BLOCK, BASE = 16384, 4096
FS, WIDTH, FREQ = 4096, 256, 235
SHIFTS = [-2, -1.5, -1, -0.5, 0.5, 1]
PLAN = '096021882e153eaa7fd446b079dedb07d8cfa184eeaa38aaaff743e89ed65ccd'
PINS = {
    HERE / 'ar.js': '4c05aebf3b4ffa3cb57bb49a6980424bc01958d1c6547a354fb7319c96dd8e32',
    BEARINGS / "manifest.json": "3896fbbf3620720b4f2c1a398a67f2006f31fcc84552f5941a21d0781c3fc29b",
    H1 / "index.json": "793223c3bacf1384d0088f8333a9fdd6dffc8e4513eae3265bdd016e8d557d6d",
    HERE.parent / 'guard.js': "9b8f22b4d534e5dfd56d94c03da6998587b4594722f345a5f22f4ec5ac7bb05e",
    HERE.parent / 'signal.js': "6e9f959750e8d33ecbf5c9b9a876ab9c57c74bb1fdc9d913cd6e8727b4bccd9c",
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def digest(raw):
    return sha256(raw).hexdigest()


def checked(path, expected):
    raw = path.read_bytes()
    require(digest(raw) == expected, "SHA-256 mismatch " + path.name)
    return raw


def bearing(row):
    name = row['bearing_id']
    path = BEARINGS / (name + '.npz')
    require(row['path'] == path.name and row['record_id'].startswith('N15_M07_F10_' + name + '_')
            and row['samples'] == 256000 and row['dtype'] == '<f8', name)
    require(len(checked(path, row['sha256'])) == row['bytes'], path.name)
    with ZipFile(path) as z:
        require(z.namelist() == ['vibration.npy'], name + ' channel')
        raw = z.read('vibration.npy')
    require(raw[:8] == b'\x93NUMPY\x01\x00', name + ' NPY version')
    start = 10 + struct.unpack_from('<H', raw, 8)[0]
    header = literal_eval(raw[10:start].decode('ascii').strip())
    require(header == {'descr': '<f8', 'fortran_order': False, 'shape': (256000,)}, name + ' header')
    values = raw[start:]
    require(len(values) == 8*256000 and digest(values) == row['signal_sha256'], name + ' signal')
    require(all(math.isfinite(x) for x, in struct.iter_unpack('<d', values)), name + ' finite')
    return {
        "id": name, "record": row['record_id'], "split": row['split'],
        "file": row['path'], "sha256": row['sha256'], "signal_sha256": row['signal_sha256'],
    }, values[:8*BLOCK]


def spectrum(values, target):
    # Fixed projection. Independent implementation, not an import of prior peak estimates.
    taper = [(1 - math.cos(2*math.pi*i/(WIDTH-1))) / 2 for i in range(WIDTH)]
    phase = [2*math.pi*FREQ*i/FS for i in range(WIDTH)]
    a = [tap*math.cos(p) for tap, p in zip(taper, phase)]
    b = [tap*math.sin(p) for tap, p in zip(taper, phase)]

    def peak(shift):
        origin = (target + Fraction(shift))*FS - Fraction(WIDTH-1, 2)
        lo = math.ceil(origin - Fraction(FS, 8))
        hi = math.ceil(origin + Fraction(FS, 8))
        require(0 <= lo and hi+WIDTH-1 <= len(values) and hi-lo == 1024, 'window limits')
        best = -1
        for j in range(lo, hi):
            sample = values[j:j+WIDTH]
            real = math.fsum(map(float.__mul__, sample, a))
            imag = math.fsum(map(float.__mul__, sample, b))
            amp = 2*math.hypot(real, imag)/math.fsum(taper)
            if amp > best:
                best, index = amp, j
        offset = (Fraction(index) + Fraction(WIDTH-1, 2)) / FS - target
        return {"shift_s": shift, "index": index, "offset_s": float(offset), "amplitude": best}

    main = peak(0)
    control = [peak(s) for s in SHIFTS]
    largest = max(x['amplitude'] for x in control)
    require(largest > 0, 'no control maximum')
    return {"target": main, "controls": control, "ratio": main["amplitude"]/largest}


def hanford(entry):
    r = json.loads(checked(H1 / entry['file'], entry['sha256']))
    gps = entry['gps']
    require(r['schema'] == 'x6-hanford-s6-v1' and r['detector'] == 'H1' and r['run'] == 'S6'
            and r['catalog']['gps'] == gps and r['catalog']['waveform'] == 'sinegaussian-235.0-9.0-0.0-0.0'
            and r['sample_rate_hz'] == FS and r['sample_count'] == len(r['strain']) == BLOCK
            and all(map(math.isfinite, r['strain'])), gps)
    start = int(Fraction(gps)) - 2
    target = Fraction(gps) - start
    q = r['quality']
    require(r['window_gps_start'] == q['gps_start'] == start and q['step_s'] == 1
            and len(q['dq_mask']) == len(q['injection_mask']) == 4, 'H1 time axis')
    good = sum(1 << q['dq_names'].index(k) for k in ('DATA', 'BURST_CAT1'))
    burst = 1 << q['injection_names'].index('HW_BURST')
    require(all((v & good) == good for v in q['dq_mask']) and
            q['injection_mask'][int(target)] & burst, 'H1 quality masks')
    block = struct.pack('<%dd' % BLOCK, *r['strain'])
    require(digest(block) == r['strain_sha256_float64_le'], 'H1 float64')
    return {
        'id': gps, 'file': entry['file'], 'sha256': entry['sha256'], 'signal_sha256': digest(block),
        'sample_rate_hz': FS, 'target_s': float(target),
        'hw_burst_seconds': [i for i, mask in enumerate(q['injection_mask']) if mask & burst],
        'spectrum': spectrum(r['strain'], target),
    }, block


def summary(records):
    def summarize(k):
        valid = [r[k] for r in records if r[k]['ok']]
        return {'admitted': len(valid), 'abstained': len(records)-len(valid),
                'stopped': sum(x.get('stopAt') is not None for x in valid),
                'with_events': sum(bool(x['counts']['total']) for x in valid)}
    return {'records': len(records), 'v1': summarize('v1'), 'ar': summarize('ar'),
            'v1_unchecked_stress_with_events': sum(bool(r['unchecked']['total']) for r in records)}


def run():
    plan = (HERE/'ARCHIVE.md').read_bytes().partition(b'\n## Durchf')[0]
    require(digest(plan) == PLAN, 'Archive protocol changed')
    for path, pin in PINS.items():
        checked(path, pin)
    pilots = json.loads((BEARINGS/'manifest.json').read_bytes())['records']
    events = json.loads((H1/'index.json').read_bytes())['records']
    require(len(pilots) == len(set(r['bearing_id'] for r in pilots)) == 20, '20 bearings')
    require(Counter(r['split'] for r in pilots) == {'development': 7, 'validation': 7, 'evaluation': 6},
            'bearing splits')
    require(len(events) == len(set(e['gps'] for e in events)) == 2, '2 H1 windows')
    data = [bearing(r) for r in pilots] + [hanford(e) for e in events]
    feed = b''.join(raw for _, raw in data)
    results = json.loads(subprocess.check_output(
        ['node', 'archive_runner.js', str(BLOCK), str(BASE)], cwd=HERE, input=feed))
    for (rec, raw), res in zip(data, results, strict=True):
        require(res['block_sha256'] == digest(raw), 'detector input')
        rec.update(res)
    groups = {'bearings': [r for r, _ in data[:20]], 'hanford': [r for r, _ in data[20:]]}
    sources = {str(p.relative_to(ROOT)): pin for p, pin in PINS.items()}
    for p in (HERE/'archive.py', HERE/'archive_runner.js'):
        sources[str(p.relative_to(ROOT))] = digest(p.read_bytes())
    return {'schema':'x6.ns15.archive/1', 'protocol_sha256':PLAN, 'source_sha256':sources,
            'baseline':BASE, 'block':BLOCK, 'summary':{k:summary(v) for k,v in groups.items()}, **groups}


def rounded(obj):
    if isinstance(obj, dict):
        return {k: rounded(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [rounded(x) for x in obj]
    if isinstance(obj, float):
        return float(format(obj, '.11g'))
    return obj


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    report = rounded(run())
    out = HERE/'archive.json'
    content = json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False) + '\n'
    if args.write:
        out.write_bytes(content.encode('utf-8'))
    else:
        require(content.encode('utf-8') == out.read_bytes(), 'archive.json mismatch')
    print('Archive', 'generated' if args.write else 'verified', report['summary'])
    for item in report['hanford']:
        print(item['id'], item['spectrum']['target'], 'ratio', item['spectrum']['ratio'])
