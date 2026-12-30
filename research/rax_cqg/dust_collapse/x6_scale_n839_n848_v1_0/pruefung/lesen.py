# SPDX-License-Identifier: Apache-2.0
"""N844–845. The decoder has no access to the input graph."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import dreier as d
import kern as k


def decode(t,w):
    if t<Q(33,10) and w>Q(55,1000):
        return 0
    if t>Q(33,10) and w<Q(55,1000):
        return 1
    return None


def bounds(i):
    return [Q(x,k.D) for x in (i.a,i.b)]


def check_box(t,w,bit):
    for x,y in product(bounds(t),bounds(w)):
        for dt,dw in product((-1,1),repeat=2):
            assert decode(x+dt*Q(3,10),y+dw*Q(8,1000))==bit


def perturb():
    # Two common-mode uncertainties. The graph replay encloses even
    # independent fluctuations, but the polynomial proof requires common q,r.
    e=Q(1,100000)
    q,r=k.band(k.q,e),k.band(k.r,e)
    T=(r-9*q+32*k.ell-16*k.v)*Q(1,8)
    M=k.A+2*k.B(T,q,r)
    assert M.inside(43,44)
    results={}
    for bit,ns,l,u in [(0,[1,1,2,2],12,15),(1,[1,2,3],31,34),(2,[3,3],0,0)]:
        a,b,c=3,k.iv(0),k.iv(k.A)
        for n in ns+[0,0]:
            for coef,(mult,t) in zip(k.C[n:],[(1,r),(1,q),(2,k.ell),(2,k.v)]):
                a+=coef*mult
                b+=coef*mult*(T-t)
                c+=coef*mult*(T-t)**2
        assert a>=3 and b.b<0
        def mass(h): return c+3*h*h-(b-3*h)**2*Q(1,a)
        def x(h): return (3*h-b)*Q(1,a)
        def f(h): return 16*(M+16*h*h)*h-mass(h)*(x(h)-h)
        if bit==2:
            assert a==3 and mass(k.iv(0)).b<0
            continue
        lo,hi=k.iv(Q(l,1000)),k.iv(Q(u,1000))
        assert f(lo).b<0<f(hi).a
        h=k.I(lo.a,hi.b)
        assert (x(h)-h).a>0 and mass(h).inside(0,k.L)
        tz,wz=T+x(h),mass(h)*(1/k.L)
        check_box(tz,wz,bit)
        results[bit]=(T,h,tz,wz)
    o=k.Order()
    for _ in range(2):
        o.stem(6,jitter=e)
    o.check()
    import copy
    checked=0
    for m in d.tables():
        for sel in combinations(range(9),3):
            edges=[m[j] for j in sel]
            if set(d.extra) & set.union(*map(set,edges)):
                continue
            bit=len(set.intersection(*map(set,edges)))
            if bit==2:
                continue
            T,h,tz,wz=results[bit]
            graph=copy.copy(o)
            for name in ('t','w','past','R','warn','names'):
                setattr(graph,name,getattr(o,name).copy())
            pins=[i for side in graph.pins for i in side[1:]]
            for j,(l,r) in enumerate(m):
                graph.add('X',T+h if j in sel else T,[pins[l],pins[r]],late=True,bridge=True)
            graph.add('Z',tz,[198+j for j in sel]+[pins[i] for i in d.extra],late=True,bridge=True)
            graph.check()
            assert all(graph.R[i] is o.R[i] for i in (98,197))
            assert all(y.zero() for y in graph.R[198:])
            assert graph.peak()[1].mag()<25000*k.D
            checked+=1
    assert checked==280
    return {str(bit):{n:[i.a,i.b] for n,i in zip(('T','h','tZ','wZ'),v)}
            for bit,v in results.items()}


def run(data=None):
    data=data or d.run()
    assert all(decode(Q(x),Q(y)) is None for x,y in
               [('3.3','.06'),('3','.055'),('3','.04'),('4','.07')])
    counts=[0,0]
    patterns=[set(),set()]
    for key,row in data['matrices'].items():
        m=[e for e,n in zip(d.pairs,key) for _ in range(int(n))]
        for mark,edges in zip(row,combinations(m,3),strict=True):
            if mark not in '01':
                continue
            box=data['profiles'][mark]['enclosure_1e52']
            bit=int(bool(set.intersection(*map(set,edges))))
            check_box(*(k.I(*box[n]) for n in ('tZ','wZ')),bit)
            counts[bit]+=1
            patterns[bit].add(tuple(sorted(len(set(u)&set(v)) for u,v in combinations(edges,2))))
    assert counts==[232,48] and len(patterns[0])>1
    return dict(answers=counts,pair_patterns=[sorted(v) for v in patterns],
                q_r_common_radius='1/100000',enclosures_1e52=perturb())


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    print(json.dumps(run(),sort_keys=True,indent=2))
