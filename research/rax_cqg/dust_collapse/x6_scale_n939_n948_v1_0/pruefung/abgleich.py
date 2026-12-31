# SPDX-License-Identifier: Apache-2.0
"""N922. Routing, directions, simultaneous bounds and overlap."""
from fractions import Fraction as Q
import json
from pathlib import Path
def load(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_bytes())
def check():
    primary,second=load('messung'),load('vorstufe')
    a,b=load('kontakt'),load('vergleich')['receiver']
    routes=load('graph')['cases']
    assert b['cases']['routes']==routes and len(routes)==55
    assert {k:v.translate(str.maketrans('-012','.-++')) for k,v in routes.items()}==a['cases']
    assert all(len(v)==84 for v in routes.values())
    assert primary['graph']['counts']==second['graph']['counts']==a['counts']==b['cases']['counts']
    n=0
    for i,(p,r) in enumerate(zip(primary['profiles'],second['profiles'],strict=True)):
        assert p['ns']==r['ns']
        for mode,box in p['modes'].items():
            s=a['per_profile'][i][mode][0]
            for j,(u,v) in enumerate(zip(box['read'],r['modes'][mode]['read'],strict=True)):
                assert max(Q(u[0]),Q(v[0]))<=min(Q(u[1]),Q(v[1]))
                if j==1:
                    for x,y in [u,v]:
                        if s:
                            assert all(Q('.0093')<s*Q(z)<Q('.025') for z in [x,y])
                        else:
                            assert max(abs(Q(x)),abs(Q(y)))<Q('.00096')
                n+=1
    assert n==45
    for states,indices in [(p['tube'],(15,18,21)) for p in second['profiles']]+[(second['reference'],(11,14,17))]:
        assert all(abs(Q(x))<3 for i in indices for x in states[i])
    assert Q(a['q_max'])<Q('3.40925e-6')
    l,h=map(Q,a['active'])
    assert Q('.009301')<l<h<Q('.024999') and Q(a['null_max'])<Q('.000959')
    assert a['checks']==4440
    return dict(overlaps=n,matrix_entries=55*84,checks=a['checks'],counts=a['counts'])
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    print(json.dumps(check(),indent=2,sort_keys=True))
