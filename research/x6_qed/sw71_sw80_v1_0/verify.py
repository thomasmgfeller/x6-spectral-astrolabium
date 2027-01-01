"""Replay SW71–80 under Python 3.11+ from the checkout or extracted archive."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

P = Path(__file__).resolve().parent
ROOT = P.parents[2]
E = P.parent / 'sw61_sw70_v1_0'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay(name, folder=P, cached=False):
    fixture = (folder / (name+'.json')).read_bytes()
    if not cached:
        out = subprocess.check_output([sys.executable, '-IBS', name+'.py'], cwd=folder)
        assert out.replace(b'\r\n', b'\n') == fixture, name
    return json.loads(fixture)


def main():
    if not __debug__:
        raise RuntimeError('No -O')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick', action='store_true', help='Use archived full runs')
    quick = parser.parse_args().quick
    for file, digest in json.loads((P/'reference.json').read_bytes()).items():
        assert sha(ROOT/file) == digest, file
    if not (P/'SHA256SUMS').is_file():
        raise ValueError('Missing manifest')
    else:
        files = sorted(sha(f)+'  '+f.name for f in P.iterdir()
                       if f.is_file() and f.name != 'SHA256SUMS')
        assert files == sorted((P/'SHA256SUMS').read_text().splitlines())
    z = replay('zeit')
    assert z['result']['peak_as'] == 50999750 and z['result']['over_50ps'] == 142000
    assert len(z['witness_readings_ps']) == 74 and max(z['witness_readings_ps']) == 16
    k = replay('kritik')
    assert any(x['nominal_equal'] and x['address']==24 and x['jitter_ps']==4
               for x in k['altered_cases'])
    assert k['AB'] == 'C length' and k['outside_F']['ABC_equal']
    t = replay('transport', cached=quick)
    assert len(t['veto']) == 49 and t['high_water_at_200ns'] == [51,51]
    s = replay('serien64', E, quick)
    assert s['boundary']['id'] == 25824
    for name in ('shift_START','shift_data'):
        assert s['boundary']['cases'][name]['silent_AB'] == 'C length'
    ref = replay('blind69', E, quick)['series']
    test = replay('system74', cached=quick)
    assert len(ref) == len(test) == 3 and [r['SW16'] for r in test] == [True, False, True]
    for r, v in zip(ref, test):
        assert v['bounds'] == r['bounds'] and v['ids'] == r['ids_checked'] == 36000
        assert v['accepted'] and v['same_as_nominal'] and v['markers'] == 74
        assert v['C_bits'] == 14400300 and v['SW16'] == r['verdict']
    assert test[0]['controls']['held_before_index']['equal_decoded_ids'] == 36000
    if not (P/'status.json').is_file():
        raise ValueError('Missing status')
    else:
        status = json.loads((P/'status.json').read_bytes())
        assert status['SW75'] == 'STOP' and status['SW80'] == 'HOLD'
        assert all(status['SW'+str(i)] == 'NOT_RUN' for i in range(76,80))
    print('SW74 REPLAY OK', 'archived long runs' if quick else 'full')


if __name__ == '__main__':
    main()
