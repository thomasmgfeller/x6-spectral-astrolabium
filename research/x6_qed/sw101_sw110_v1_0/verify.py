"""Verify SW101–110. Python 3.12, standard library."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

P = Path(__file__).resolve().parent
ROOT = P.parents[2]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def test(name,cached=False):
    wanted = (P/(name+'.json')).read_bytes()
    if not cached:
        actual = subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=P)
        assert actual.replace(b'\r\n',b'\n')==wanted,name
    return json.loads(wanted)


def main():
    if not __debug__:
        raise RuntimeError('Assertions required')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--quick',action='store_true',help='Use archived full series')
    quick = parser.parse_args().quick
    assert sorted((P/'SHA256SUMS').read_text().splitlines())==sorted(
        digest(f)+'  '+f.name for f in P.iterdir() if f.is_file() and f.name!='SHA256SUMS')
    for name,value in json.loads((P/'reference.json').read_bytes()).items():
        assert digest(ROOT/name)==value,name
    for i in (85,95,105):
        src = P.parent/f'sw{i-4}_sw{i+5}_v1_0'
        info = json.loads((src/'status.json').read_bytes())
        assert info['SW'+str(i)]=='STOP'
        assert all(info['SW'+str(j)]=='NOT_RUN' for j in range(i+1,i+5))
    assert info['SW110']=='HOLD' and info['synthetic_only'] and not info['qkd_release']
    a = test('zeit102')
    assert a['F']['registers']['P']['over_50ps']==142000
    assert a['I']['registers']['P']['peak_as']==49499750
    assert a['I']['marks']==92 and a['edges']['max_stamp_distance_ps']==90
    v = test('waechter103')
    assert v['windows']['120']=='J window' and v['windows']['130']=='clear'
    assert v['high_low']['40']==['J window']*2
    c = test('kritik104')
    counts = test('raster104')
    comparisons = test('vergleich104')
    assert len(comparisons['earlier'])==14 and len(comparisons['intact'])==18
    assert len(comparisons['sw95'])==93 and len(comparisons['sw85'])==20
    assert all(row[2:]==['J window','loss'] for row in comparisons['sw95'])
    assert [4735,467,'J window','loss'] in comparisons['sw95']
    assert all(row[-1]=='J window' for row in comparisons['sw85'])
    cases = test('serien104',quick)
    prev = json.loads((P.parent/'sw91_sw100_v1_0/serien94.json').read_bytes())
    assert len(cases)==4 and len(prev)==3
    assert [s['SW16'] for s in cases]==[True,False,True,True]
    for data,old in zip(cases,prev):
        assert data['stored_sha256']==old['P_sha256']
        assert data['bounds']==old['bounds'] and data['run']==old['run']
    assert all(x['ids']==36000 and x['bits_per_bank']==14400300 for x in cases)
    assert cases[0]['controls']==dict(AB_25824='J window',P25='J/P',both25='J/P',SW95='J window')
    a = cases[-1]
    assert a['all_5ns_control'] and min(a['quiet_ns'])==47 and a['bounds']==cases[0]['bounds']
    for index,bit in [('23',1),('26',0)]:
        scan = counts[index]
        assert scan['tested']==c['scan']['checked_per_sign']==101992
        assert scan['hidden']==c['scan']['hidden_per_sign']==8000
        assert scan['phases']==c['scan']['hidden_per_sign_by_phase']
        assert comparisons['short'][index]['held']==['loss']
        data = a['controls'][index]
        assert data['actual']==comparisons['short'][index]['D']==bit
        assert data['stored']==comparisons['short'][index]['P']==1-bit
        assert data['equal_records'] and data['equal_outcomes']==36000 and data['SW16']
        assert data['before_hold_sha256']!=a['stored_sha256']
    print('SW101–110 OK | SW85 STOP | SW95 STOP | SW105 STOP | SW110 HOLD |',
          'archived series' if quick else 'full')


if __name__=='__main__':
    main()
