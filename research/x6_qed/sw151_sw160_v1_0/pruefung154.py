"""Check independent results, timings and complete observations before SW155."""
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
    g=check(P,'grenze152')
    a=check(P,'gegenrechnung152')
    k=check(P,'kritik154')
    f=check(P,'kontrolle153')
    names={'Rs','Cs','W','RCW'}
    assert set(a['loads'])==names==set(k['mounted'])
    assert sum(c['corners'] for c in a['loads'].values())==1792
    assert a['timing']['samples']==2880060 and a['timing']['marks']==92
    assert max(float(c['P_conditional_ps'][1]) for c in a['loads'].values())<50
    assert g['series_only']['max_rs_ohm']<.247<10<g['series_only']['necessary_ohm']
    assert abs(g['critical_per_ps']-5*(5**.5-1)/4)<1e-10
    assert float(a['W'][1]['minimum_grid'])>.25
    assert float(k['driver']['integral_upper_ps'])<.066
    assert f['frames']=={'intact':18,'vetoes':2890}
    assert [c['W_veto'] for c in f['grid']]==[288]*6+[240,0,0]
    assert f['dwell']['one_ps']<.20<f['dwell']['two_ps']
    controls=check(old,'kontrollen134',not quick)
    reg=controls['regression']
    assert controls['frames']==2355 and reg['intact']==18
    assert (reg['SW85'],reg['SW95'],reg['earlier'])==(20,93,14)
    baseline=check(P.parent/'sw141_sw150_v1_0','serien144',False)
    full=check(P,'serien154',not quick)
    assert set(full['mounts'])==names
    groups=full['groups']
    assert len(groups)==len(baseline)==4
    for group,ref in zip(groups,baseline):
        assert group['ids']==36000 and group['protection']==dict.fromkeys(names,'allow')
        assert all(group[key]==ref[key] for key in ref if key!='cases')
        x=group['bounds']
        assert group['decision']==(x['XY']>max([4000]+[v for key,v in x.items() if key!='XY']))
    cases=groups[0]['cases']
    prev=baseline[0]['cases']
    assert len(cases)==18 and len(prev)==16
    assert [{k:c[k] for k in prev[0]} for c in cases if c['width']!='0.0625']==prev
    assert [c['i'] for c in cases if c['width']=='0.0625']==[23,26]
    wrong=dict.fromkeys(names,0)
    for c in cases:
        assert c['old_equal'] and c['P']==int(c['i']==26)
        error=c['P']!=c['D']
        assert error==(c['offset']=='0')
        assert c['W_records_equal']==(c['model']=='triangle' and c['width']!='0.125')
        assert c['joint_release']==(c['width'] not in ('20','2'))
        for name in names:
            release=c['joint_release'] and (name in ('Rs','Cs') or c['W_records_equal'])
            assert c['protection'][name]==('allow' if release else 'veto')
            assert c['released_ids'][name]==(36000 if release else 0)
            wrong[name]+=int(release and error)
    assert wrong==dict(Rs=12,Cs=12,W=4,RCW=4)
    print('SW154 OK | wrong releases',sorted(wrong.items()),
          '| archived old regressions and full series' if quick else '| full replay')


if __name__=='__main__':
    replay('--quick' in sys.argv)
