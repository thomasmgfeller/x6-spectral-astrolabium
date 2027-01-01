"""Consistency and reproduction before the SW165 decision."""
import json
import subprocess
import sys
from pathlib import Path
P=Path(__file__).resolve().parent


def check(folder,name,run=True):
    raw=(folder/(name+'.json')).read_bytes()
    if run:
        out=subprocess.check_output([sys.executable,'-IBS',name+'.py'],cwd=folder)
        assert raw==out.replace(b'\r\n',b'\n'),name
    return json.loads(raw)


def replay(quick=False):
    if not __debug__:
        raise RuntimeError("Assertions required")
    limits=check(P,'grenze162')
    other=check(P,'gegenrechnung162')
    for name,row in zip(('guarantee','miss'),other['coupled']):
        assert len(row['mean_corners'])==4
        for a,b in zip(limits[name],row['mean_corners']):
            assert abs(a['mean']-b)<1e-9
        assert (row['dwell_ps']>.2)==(name=='guarantee')
    assert other['loads']['corners']==2048
    assert other['clock']['full']['points']==2880060
    assert other['clock']['SW75']['over_50']==142000
    critic=check(P,'kritik164')
    assert len(critic['grid'])==12 and float(critic['bounds']['exact_width_aggregate_upper'])<1.10
    traces=check(P,'versuch163')
    assert traces['blocked']==dict.fromkeys('ABC',146)
    assert len(traces['profiles'])==12
    paths=check(P,'pfade163')
    assert paths['near']==32 and paths['optical']['crossings']==48
    prev=P.parent/'sw151_sw160_v1_0'
    old=check(prev,'serien154',False)['groups']
    check(prev,'kritik154')
    reg=check(P.parent/'sw131_sw140_v1_0','kontrollen134',not quick)
    assert reg['frames']==2355 and reg['regression']['SW85']==20
    assert reg['regression']['SW95']==93 and reg['regression']['earlier']==14
    new=check(P,'serien164',not quick)
    assert len(new)==len(old)==4
    for a,b in zip(new,old):
        assert a['ids']==36000 and a['clear']==list('ABC')
        assert all(a[k]==b[k] for k in ('run','all5','decision','bounds'))
        x=a['bounds']
        assert a['decision']==(x['XY']>max([4000]+[v for k,v in x.items() if k!='XY']))
    cases=new[0]['cases']
    assert len(cases)==12
    assert {(c['index'],c['profile']['name']) for c in cases}=={
        (i,n) for i in (23,26) for n in ('SW155','SW155_short','smooth155','small','smooth','narrow')}
    for c in cases:
        p=c['profile']
        assert c['same_prior_record'] and c['D']!=c['stored']==int(c['index']==26)
        assert c['released_ids']==dict(A=36000,B=36000,C=36000 if p['height']==.52 else 0)
        assert p['W_max']<.2
        hit=next(x for x in traces['profiles'] if x['name']==p['name'] and x['sign']==1-2*c['stored'])
        assert (hit['sum_abs']>1.15)==p['alarms']['C']
        if p['name'].startswith('SW155'):
            prior=next(z for z in old[0]['cases'] if z['model']=='triangle' and
                       z['i']==c['index'] and abs(float(z['width'])-p['width_ps'])<1e-14)
            assert prior['D']==c['D'] and prior['released_ids']['RCW']==36000
    print('SW164 OK | A 12 B 12 C 6 |', 'archived series and old regressions' if quick else 'full replay')


if __name__=='__main__':
    replay('--quick' in sys.argv)
