# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from fractions import Fraction as F
import runpy, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    ref=runpy.run_path(str(Path(__file__).resolve().parents[1]/'ref/n6/test.py'))

def recover(seed,tick,edges):
    route=[seed]
    for k in range(1,9):
        cand=[v for u,v in edges if u==route[-1] and tick[v]==k]
        assert len(cand)==1
        route+=cand
    return route

def match(m,r):
    lo,hi=ref['quotient'](m,r)
    return F(98,100)<=lo<=hi<=F(102,100)

for n in [16,32]:
    records={}
    for case,(amp,shape) in ref['profiles'].items():
        if not amp: continue
        h=ref['history'](n,amp,shape)
        t={e['id']:e['tick'] for e in h['events']}
        d=F(h['radius_tick'])
        R={e['id']:e['radius_tick']*d for e in h['events']}
        edge=h['causal_edges']
        track=h['outer_material_boundary']
        assert recover(track[0],t,edge)==track
        # Reverse IDs and input edge order, use no array position.
        f={key:i for i,key in enumerate(reversed(sorted(t)))}
        assert recover(f[track[0]],{f[u]:v for u,v in t.items()},
                       [(f[u],f[v]) for u,v in edge[::-1]])==list(map(f.get,track))
        dust={u for c in h['material_cells'] for u in c['events']}
        assert all(min(c['charge_ticks'])>0 for c in h['material_cells'])
        assert all(t[v]-t[u]==1 for u,v in edge if t[v]<=2)
        options=[u for u in t if t[u]==0 and u not in dust]
        routes=[recover(u,t,edge)[:3] for u in options]
        assert len(routes)==13 and len(set(sum(routes,[])))==39
        assert not dust.intersection(sum(routes,[]))
        vals=[R[u] for u in track[:3]]
        assert all((y+d)**2<x**2 for x,y in zip(vals,vals[1:]))
        q=ref['charge'](h)
        m=tuple(a*b for a,b in zip(q,ref['gain']))
        r=ref['exterior'](h)
        assert match(m,r)
        scaled=ref['exterior'](dict(h,proper_tick='1/4'))
        assert scaled==tuple(x/4 for x in r) and not match(m,scaled)
        records[case]=(m,r)
        print(n,case,'A/(4pi) lower in ticks^2',*[int((x/d)**2) for x in vals],
              'M_out',ref['pair'](r))
    assert len(records)==5
    swaps=[(i,j) for i,(m,_) in records.items() for j,(_,r) in records.items()
           if i!=j and match(m,r)]
    print(n,'cross-profile matches / 20',len(swaps),swaps)
print('PASS N9 | conditional instrument check')
