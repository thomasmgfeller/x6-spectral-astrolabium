# SPDX-License-Identifier: Apache-2.0
"""N840–842. Exhaustive input audit and interval replay with the original kernel."""
import sys
import copy
import json
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations, permutations
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import kern as k

T=(k.r-9*k.q+32*k.ell-16*k.v)*Q(1,8)
M=k.A+2*k.B(T)
extra=(2,5)
pairs=list(product(range(3),range(3,6)))


def tables():
    rows=[a for a in product(range(4),repeat=3) if sum(a)==3]
    for l,r in product(rows,repeat=2):
        last=tuple(3-a-b for a,b in zip(l,r))
        if min(last)<0:
            continue
        yield tuple(edge for edge,n in zip(pairs,l+r+last) for _ in range(n))


def polynomial(ns):
    # Coefficients of the column around T before contact shifts.
    a,b,c=3,k.iv(0),k.iv(k.A)
    for n in ns:
        for coef,(mult,t) in zip(k.C[n:],[(1,k.r),(1,k.q),(2,k.ell),(2,k.v)]):
            a+=coef*mult
            b+=coef*mult*(T-t)
            c+=coef*mult*(T-t)**2
    return a,b,c


def solve(ns):
    a,b,c=polynomial(ns)
    assert M.inside(0,k.L) and a>=3 and b.b<0
    def y(h): return (3*h-b)*Q(1,a)
    def g(h): return y(h)-h
    def mass(h): return c+3*h*h-(b-3*h)**2*Q(1,a)
    def F(h): return 16*(M+16*h*h)*h-mass(h)*g(h)
    lo,hi=k.iv(0),k.iv(Q(1,20))
    z0=mass(lo)
    data=dict(a=a,b=b.dec(10),c=c.dec(10),m0=z0.dec(10),admissible=False)
    if z0.b<0:
        return data,None
    assert z0.b<k.L*k.D and mass(hi).a>0 and g(hi).a>0
    assert (M+16*hi*hi).inside(0,k.L) and F(lo).b<0<F(hi).a
    h=k.root(F,0,Q(1,20),18)
    assert g(h).a>0 and mass(h).inside(0,k.L) and F(h).zero()
    tz,wz=T+y(h),mass(h)*(1/k.L)
    data.update(admissible=True,h=h.dec(12),g=g(h).dec(12),tZ=tz.dec(8),wZ=wz.dec(8),
                enclosure_1e52={n:[x.a,x.b] for n,x in [('h',h),('tZ',tz),('wZ',wz)]})
    return data,(h,tz,wz)


template=k.Order()
template.stem(6)
template.stem(6)


def replay(m,selected,state):
    o=copy.copy(template)
    for name in ("t","past","R","names","w","warn"):
        setattr(o,name,getattr(template,name).copy())
    assert len(o.held)==118 and len(o.targets)==36
    pins=[i for side in o.pins for i in side[1:]]
    keep=[o.R[i] for i in (98,197)]
    h,t,w=state
    for j,(l,r) in enumerate(m):
        o.add('X',T+h if j in selected else T,[pins[l],pins[r]],late=True,bridge=True)
    assert sum(map(len,o.past))==4282
    parents=[198+j for j in selected]+[pins[i] for i in extra]
    assert all(i not in o.past[j] for i,j in permutations(parents,2))
    z=o.add('Z',t,parents,late=True,bridge=True)
    assert z==207 and (o.w[z]-w).zero()
    o.check()
    assert all(o.R[j] is old for j,old in zip((98,197),keep))
    assert all(x.zero() and x.mag()*10**12<k.D for x in o.R[198:])
    name,peak=o.peak()
    assert peak.mag()<25000*k.D
    return name,peak.dec(6)


def transport(ms):
    # Branch blocks as in N832. Copies are transported by rank within each cell.
    o=k.Order()
    o.stem(6)
    o.stem(6)
    pins=[i for side in o.pins for i in side[1:]]
    P=list(permutations(range(3)))
    images=Counter()
    for p,q,swap in product(P,P,(0,1)):
        lift=list(range(198))
        for side,perm in enumerate((p,q)):
            for start,width in ((59,6),(77,7)):
                for i,j in enumerate(perm):
                    for h in range(width):
                        lift[99*side+start+i*width+h]=99*side+start+j*width+h
        if swap:
            lift=[(i+99)%198 for i in lift]
        assert sorted(lift)==list(range(198))
        for i,j in enumerate(lift):
            assert {lift[t] for t in o.past[i]}==o.past[j]
            assert (o.t[i]-o.t[j]).zero() and (o.w[i]-o.w[j]).zero()
        g=[pins.index(lift[i]) for i in pins]
        mask=tuple(sorted(g[i] for i in extra))
        images[mask]+=1
        moves={e:tuple(sorted(g[i] for i in e)) for e in pairs}
        moved=set()
        for m in ms:
            a=[moves[e] for e in m]
            moved.add(tuple(sorted(a)))
            for inds in combinations(range(9),3):
                before=Counter(i for j in inds for i in m[j])
                after=Counter(i for j in inds for i in a[j])
                assert {g[i]:n for i,n in before.items()}==after
                assert before[2]+before[5]==sum(after[i] for i in mask)
        assert moved==ms
    assert len(images)==9 and set(images.values())=={8}
    return 72*len(ms)*84


def run():
    ms=set(tables())
    assert len(ms)==55
    counts=Counter()
    states,profiles,audit={},{},{}
    for m in sorted(ms):
        key=''.join(str(m.count(e)) for e in pairs)
        row=[]
        for sel in combinations(range(9),3):
            edges=[m[i] for i in sel]
            mult=Counter(i for pair in edges for i in pair)
            if any(mult[i] for i in extra):
                row.append('-')
                continue
            ns=tuple(sorted(mult.values()))+(0,0)
            shared=len(set.intersection(*map(set,edges)))
            q=str(shared)
            assert {0:(1,1,2,2),1:(1,2,3),2:(3,3)}[shared]==ns[:-2]
            if q not in profiles:
                profiles[q],states[q]=solve(ns)
            counts[q]+=1
            row.append(q)
            if states[q]:
                name,v=replay(m,sel,states[q])
                assert profiles[q].setdefault('peak',v)==v
                assert profiles[q].setdefault('peak_site',name)==name
        assert len(row)==84 and '-' in row
        audit[key]=''.join(row)
    assert set(counts)==set('012')
    assert {q for q in counts if states[q]}=={'0','1'}
    assert states['0'][1].b<states['1'][1].a and states['1'][2].b<states['0'][2].a
    assert all(t in audit['210120003'] for t in '01')
    assert any(k!='210120003' and all(t in row for t in '01') for k,row in audit.items())
    return dict(cases=dict(counts),profiles=profiles,matrices=audit,not_applicable=55*84-sum(counts.values()),
                transported=transport(ms),both=sum(all(t in row for t in '01') for row in audit.values()))


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
