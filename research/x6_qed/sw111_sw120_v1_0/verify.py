"""Verify SW111–120. Python 3.12, standard library."""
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
    for i in (85,95,105,115):
        src = P.parent/f'sw{i-4}_sw{i+5}_v1_0'
        info = json.loads((src/'status.json').read_bytes())
        assert info['SW'+str(i)]=='STOP'
        assert all(info['SW'+str(j)]=='NOT_RUN' for j in range(i+1,i+5))
    assert info['SW120']=='HOLD' and info['synthetic_only'] and not info['qkd_release']
    t=test('zeit112')
    assert t['dual']['registers']['P']==dict(over_50ps=0,peak_as=49749750)
    assert t['F']['registers']['P']['over_50ps']==142000
    assert t['recovery']['reset_margin_as']==46499000
    assert t['dual']['marks']==92
    c=test('zelle113')
    assert len(c['matrix'])==16 and c['errors']['local_late']=='E alarm'
    assert c['errors']['skip']=='E transition' and c['errors']['held']=='E not empty'
    p=test('protokoll114')
    assert p['missing_duplicate_stale']==2100 and p['corners']==128
    r=test('kritik114')
    assert r['scan']['hidden_per_sign']==r['scan']['closed_count']==8000
    a=test('vergleich114')
    assert len(a['sw95'])==93 and len(a['sw85'])==20 and len(a['intact'])==18
    assert len(a['earlier'])==14
    assert [4735,467,27,4,'E transition','J window'] in a['sw95']
    assert all(v[-2:]==['E transition','J window'] for v in a['sw85']+a['sw95'])
    groups=test('serien114',quick)
    earlier=json.loads((P.parent/'sw101_sw110_v1_0/serien104.json').read_bytes())
    assert len(groups)==len(earlier)==4
    assert [s['SW16'] for s in groups]==[True,False,True,True]
    for new,old in zip(groups,earlier):
        assert new['run']==old['run'] and new['bounds']==old['bounds']
        assert new['ids']==36000 and new['bits']==14400300
        assert new['E_counts']==[2880060]*5
        assert new['P_sha256']==old['stored_sha256']
    assert groups[0]['controls']==dict(AB_25824='J window',P25='E/P',both25='E/P',SW95='J window')
    full=groups[-1]
    assert full['all5'] and min(full['quiet_ns'])==47
    for i,x in [('23',1),('26',0)]:
        case=full['controls'][i]
        witness=r['examples'][i]
        assert case['input_sha256']==earlier[-1]['controls'][i]['before_hold_sha256']
        assert case['actual']==witness['C_D']==x
        assert case['stored']==witness['A_D']==1-x
        assert case['code']==witness['C_E']['ack'][-1]==2-x
        assert case['B']==dict(held='E not empty',skip='E transition')
        assert case['ids']==36000 and case['equal_E'] and case['equal_SW16'] and case['equal_all']
        assert witness['A_E']==witness['C_E'] and witness['J_equal']
        template=c['templates'][1-x]
        assert [t+(int(i)-20)*1000+750 for t in template[0]]==witness['C_E']['times_from_ID_ps']
        assert template[2]==[2-x,0] and template[4]==[2-x]
        assert a['short'][i]['0.000001']==a['short'][i]['20']==['loss']
        assert a['short'][i]['40']=='J window'
    print('SW111–120 OK | SW85, SW95, SW105, SW115 STOP | SW120 HOLD |',
          'archived series' if quick else 'full')


if __name__=='__main__':
    main()
