"""Check independent results, timings and complete observations before SW145."""
import json
import subprocess
import sys
from pathlib import Path

P=Path(__file__).resolve().parent
old=P.parent/'sw131_sw140_v1_0'


def check(folder,name,run=True):
    raw=(folder/(name+'.json')).read_bytes()
    if run:
        out=subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=folder)
        assert raw==out.replace(b'\r\n',b'\n'),name
    return json.loads(raw)


def replay(quick=False):
    if not __debug__:
        raise RuntimeError("Assertions required")
    a=check(P,'gegenrechnung142')
    f=check(P,'flaeche143')
    k=check(P,'kritik144')
    assert a['corners']['corners']==128 and len(a['compact'])==8
    assert len(a['crossing']['rows'])==12
    assert len(k['stress'])==5 and sum(x['comparisons'] for x in k['apertures'])==2600
    assert sum(x['tests'] for x in f['triangle'])==648
    assert len(f['single_pole'])==5
    for x,y in zip(a['isolated_rc'],f['single_pole']):
        assert float(x['logic_ps'])==y['D_width_ps']
        assert abs(float(x['area_ps'])-y['full_ps'])<1e-9
    t=check(old,'zeit132',not quick)
    assert t['grid']['full']==dict(first_index=47999,marks=92,over_50ps=0,
                                   peak_as=49949750,samples=2880060)
    assert t['grid']['old_SW75']['over_50ps']==142000
    controls=check(old,'kontrollen134',not quick)
    assert controls['frames']==2355 and controls['regression']['intact']==18
    baseline=check(old,'serien134',False)
    groups=check(P,'serien144',not quick)
    assert len(groups)==4 and groups[1:]==baseline[1:]
    for g in groups:
        assert g['ids']==36000 and set(g['read'].values())=={'allow'}
        x=g['bounds']
        assert g['decision']==(x['XY']>max([4000]+[v for key,v in x.items() if key!='XY']))
    cases=groups[0].pop('cases')
    previous=baseline[0].pop('cases')
    assert groups[0]==baseline[0]
    assert len(cases)==16 and {(c['i'],c['width'],c['offset'],c['model']) for c in cases}=={
        (i,w,d,m) for i in (23,26) for w,d,m in
        ([(w,'0','RC') for w in ('20','2','1','0.5','0.000001')]+[('0.5','-0.5','RC')]+
         [(w,'0','triangle') for w in ('0.125','0.000001')])}
    assert [{k:v for k,v in c.items() if k not in ('model','M_equal','joint_release')}
            for c in cases if c['model']=='RC' and c['width']!='1']==previous
    for c in cases:
        assert c['old_equal'] and c['P']==int(c['i']==26)
        assert (c['P']!=c['D'])==(c['offset']=='0')
        assert c['joint_release']==c['M_equal']==(c['width'] not in ('20','2'))
        for name in ('V','L','F','VLF'):
            ok=c['joint_release'] or (c['width']=='2' and name=='F')
            assert (c['actions'][name]=='allow')==c['visible_equal'][name]==ok
        assert c['identical_outcomes_if_allowed']==(None if c['width']=='20' else 36000)
    assert sum(c['joint_release'] and c['D']!=c['P'] for c in cases)==10
    print('SW144 OK | 16 cases, 10 wrong joint releases |',
          'archived grid, regression and series' if quick else 'full replay')


if __name__=='__main__':
    replay('--quick' in sys.argv)
