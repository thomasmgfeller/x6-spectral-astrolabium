# SPDX-License-Identifier: Apache-2.0
"""N854–855. Clock-only decision and separate sensitivity calculation."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import zeit
from gegen import graph, I, A, L, T, out_bounds

E=Q(1,2000)


def read(delta):
    if delta==0:
        return None
    return int(delta>0)


def validate(d,truth):
    # Monotone decision off zero. Check worst errors of either sign.
    for edge in (d.l-E,d.u+E):
        assert read(edge)==truth


def perturbed(edges):
    parents,_,base,cols=graph(edges)
    base[-1]=T+Q(1,2)
    radii=[Q(0)]*198+[Q(1,500)]*9+[Q(3,200)]
    shift=[I(-r,r) for r in radii]
    t=[x+dx for x,dx in zip(base,shift)]
    reactions=[I(0) for _ in t]
    for j,col in enumerate(cols):
        assert all(t[i].u<t[j].l for i in parents[j])
        if j>=198:
            assert all(i>=198 or 77<=i%99<98 for i,c in col)
        # Expand around base before interval evaluation to retain cancellations.
        a=sum(c for i,c in col)
        f=sum((c*(base[j]-base[i]) for i,c in col),I(0))
        m=A+sum(c*(base[j]-base[i])**2 for i,c in col)
        m=m+2*f*shift[j]+a*shift[j]**2
        f=f+a*shift[j]
        for i,c in col:
            if i>=198:
                m=m+c*(shift[i]**2-2*(t[j]-base[i])*shift[i])
                f=f-c*shift[i]
        if j>=198:
            m=m+L*I(-Q('0.0001'),Q('0.0001'))
        elif j%99<4:
            m=I(L/8)
        assert 0<m.l and m.u<L
        reactions[j]=-m*f
        for i,c in col:
            reactions[i]+=m*c*(t[j]-t[i])
    start_error=Q('0.0001')
    velocity=Q('0.001')
    left,right=Q('0.0045'),Q('0.0105')
    peak=max(max(-r.l,r.u) for r in reactions)
    assert peak<25000
    for j,r in enumerate(reactions):
        if j<198:
            if 59<=j%99<77:
                r.near0()
            continue
        assert start_error+velocity*right+max(-r.l,r.u)*right**2/2 < radii[j]
    d=I(-velocity,velocity)*I(left,right)+reactions[-1]*I(left**2/2,right**2/2)
    return d,peak


def run(data=None):
    data=data or zeit.run()
    assert read(0) is None
    cache,extrema={},{}
    peak=0
    counts=Counter()
    for key,row in data['matrices'].items():
        edges=[e for e,n in zip(zeit.pairs,key) for _ in range(int(n))]
        for ix,mark in zip(combinations(range(9),3),row,strict=True):
            if mark=='-': continue
            bit=int(mark!='0')
            selected=[edges[i] for i in ix]
            degree=Counter(v for e in selected for v in e)
            code=tuple(degree[i] for i in range(6))
            if code not in cache:
                cache[code]=perturbed(selected+[e for i,e in enumerate(edges) if i not in ix])
            d,load=cache[code]
            peak=max(peak,load)
            validate(d,bit)
            ns=tuple(sorted(n for n in code if n))+(0,0)
            p=next(p for p in data['profiles'] if tuple(p['profile'])==ns)
            validate(I(*p['window']),bit)
            x=extrema.get(mark,d)
            extrema[mark]=I(min(x.l,d.l),max(x.u,d.u))
            counts[mark]+=1
    assert counts==data['counts'] and len(cache)==16
    return dict(counts=dict(counts),bound_unit='1e-10',peak_upper=out_bounds(I(peak))[1],
                perturbed_window={n:out_bounds(x) for n,x in extrema.items()})


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
