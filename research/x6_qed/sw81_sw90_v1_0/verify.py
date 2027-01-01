"""Replay the SW81–90 publication from checkout or unzipped offline package."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

P = Path(__file__).resolve().parent
ROOT = P.parents[2]
F = P.parent / 'sw71_sw80_v1_0'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay(name, folder=P, cached=False):
    expected = (folder/(name+'.json')).read_bytes()
    if not cached:
        actual = subprocess.check_output([sys.executable,'-IBS',name+'.py'], cwd=folder)
        assert actual.replace(b'\r\n',b'\n') == expected, name
    return json.loads(expected)


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Use archived long series')
    quick = parser.parse_args().quick
    assert sorted((P/'SHA256SUMS').read_text().splitlines()) == sorted(
        sha(a)+'  '+a.name for a in P.iterdir() if a.is_file() and a.name!='SHA256SUMS')
    for name,digest in json.loads((P/'reference.json').read_bytes()).items():
        assert sha(ROOT/name) == digest, name
    z = replay('zeit82')
    old = replay('zeit', F)['result']
    assert z['grid'][0]['peak_as'] == old['peak_as'] == 50999750
    assert old['over_50ps'] == z['grid'][0]['over_50ps'] == 142000
    assert [a['peak_as'] for a in z['grid'][2:]] == [46999750,48999750]
    assert z['grid'][3]['over_50ps'] == 0 and len(z['blocked']) == 15
    assert any(a['address']==24 and a['nominal_equal'] and a['jitter_ps']==4
               for a in replay('kritik',F)['altered_cases'])
    k = replay('kritik84')
    r = replay('register83')
    assert r['address25']['P']=='P/Q' and r['shared_AB']=='C length'
    assert len(k['certified_intervals']) == len(r['edges']) == 2
    for interval, test in zip(k['certified_intervals'],r['edges']):
        a,b = interval['start_ps']
        assert a <= test['start_ps'] <= b and interval['address']==test['address']
        assert interval['P'] == test['P_in'] != test['P_out']
        assert interval['Q'] == test['Q_in'] == test['P_out'] == test['Q_out']
        assert test['equal_all_visible_inputs'] and test['readings']['hold_P_with_skew']==['loss']
    scan = replay('scan84')
    assert len(scan)==20 and all(v==['loss'] for *_,v in scan)
    assert [a[:3] for a in scan]==[a[:3] for a in k['single_P_local_matches_start_ps_address_shift_ps_P_Q']]
    runs = replay('system84',cached=quick)
    ref = json.loads((F/'system74.json').read_bytes())
    assert len(runs)==len(ref)==3 and [s['SW16'] for s in runs]==[True,False,True]
    for s,prior in zip(runs,ref):
        assert s['run']==prior['run'] and s['markers']==92 and s['ids']==36000
        assert s['bounds']==prior['bounds'] and s['sha256']==prior['C_sha256']
        assert s['C_bits']==14400300
    c = runs[0]['controls']
    assert c['P25']=='P/Q' and c['no_end']=='reference'
    extra = c['modified_first_START_4560ps_P24']
    assert extra['bounds']==runs[0]['bounds'] and extra['SW16'] and extra['ids']==36000
    status = json.loads((P/'status.json').read_bytes())
    assert status['SW85']=='STOP' and status['SW90']=='HOLD'
    assert all(status['SW'+str(i)]=='NOT_RUN' for i in range(86,90))
    assert status['synthetic_only'] and not status['qkd_release']
    print('SW81–90 OK | SW85 STOP | SW90 HOLD |', 'archived long runs' if quick else 'full')


if __name__=='__main__':
    main()
