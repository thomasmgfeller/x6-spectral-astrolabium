# SPDX-License-Identifier: Apache-2.0
"""N849–852. Exhaustive input audit and interval replay with the original kernel."""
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


template=k.Order()
template.stem(6)
template.stem(6)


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



def limits(y,n=9):
    """Integer endpoints directed outwards, converted to decimal strings."""
    def fmt(b):
        return ('-' if b<0 else '')+str(abs(b)//10**n)+'.'+str(abs(b)%10**n).zfill(n)
    return [fmt(y.a*10**n//k.D),fmt(-((-y.b*10**n)//k.D))]


def hull(x,y):
    return k.I(min(x.a,y.a),max(x.b,y.b))


def forces(abc,h,d):
    a,b,c=abc
    z=d+Q(1,2)
    m=c+2*b*z+a*z*z-6*z*h+3*h*h
    mx=M+16*h*h
    return -16*mx*h+m*(z-h),-m*(b+a*z-3*h),mx,m


def enclose(ns):
    abc=polynomial(ns)
    zero=k.iv(0)
    ax,az,_,m0=forces(abc,zero,zero)
    h=d=v=u=zero
    H=D=zero
    step=Q(1,1000)
    trace=[]
    for i in range(10):
        # Local first-exit enclosure, retaining uncertain initial data.
        J=h+k.band(0,'0.0005')
        K=d+k.band(0,'0.004')
        x,z,mx,m=forces(abc,J,K)
        assert mx.inside(0,k.L) and m.inside(0,k.L)
        assert (K+Q(1,2)-J).a>0
        assert v.mag()*step+x.mag()*step**2/2 < k.D*Q('0.0005')
        assert u.mag()*step+z.mag()*step**2/2 < k.D*Q('0.004')
        tau=k.I(0,k.iv(step).b)
        jt=h+v*tau+x*tau*tau*Q(1,2)
        kt=d+u*tau+z*tau*tau*Q(1,2)
        H,D=hull(H,jt),hull(D,kt)
        h,d=h+v*step+x*(step**2/2),d+u*step+z*(step**2/2)
        v,u=v+x*step,u+z*step
        trace.append(dict(end_milli_lambda=i+1,h=limits(jt),delta=limits(kt),
                          acc=limits(z),delta_end=limits(d),speed_end=limits(u)))
        if i==5: read=kt
        if i>5: read=hull(read,kt)
    separation=Q(1,2000)*k.D
    assert read.b < -separation or read.a > separation
    return dict(profile=ns,initial_w=limits(m0*(1/k.L)),initial_acc=limits(az),
                initial_x_acc=limits(ax),window=limits(read),steps=trace), (H,D,read)


def replay(m,sel,tube):
    o=copy.copy(template)
    for name in ('t','past','R','names','w','warn'):
        setattr(o,name,getattr(template,name).copy())
    assert len(o.held)==118 and len(o.targets)==36
    pins=[i for side in o.pins for i in side[1:]]
    H,D,_=tube
    for j,(l,r) in enumerate(m):
        o.add('X',T+H if j in sel else T,[pins[l],pins[r]],late=True,bridge=True)
    assert sum(map(len,o.past))==4282
    parents=[198+j for j in sel]+[pins[i] for i in extra]
    assert all(i not in o.past[j] for i,j in permutations(parents,2))
    z=o.add('Z',T+Q(1,2)+D,parents,late=True,bridge=True)
    assert z==207
    o.check()
    assert all(o.R[i] is template.R[i] for i in (98,197))
    assert all(o.R[i].zero() for i in range(198,207) if i-198 not in sel)
    name,peak=o.peak()
    assert peak.mag()<25000*k.D
    return name,peak.dec(6),min(w.a for w in o.w),max(w.b for w in o.w)


def run():
    ms=set(tables())
    assert len(ms)==55
    data,tubes,rows={},{},{}
    counts=Counter()
    low,high=k.D,0
    peaks=set()
    for m in sorted(ms):
        key=''.join(str(m.count(e)) for e in pairs)
        row=[]
        for sel in combinations(range(9),3):
            edges=[m[j] for j in sel]
            mult=Counter(i for e in edges for i in e)
            if any(mult[i] for i in extra):
                row.append('-')
                continue
            ns=tuple(sorted(mult.values()))+(0,0)
            if ns not in tubes:
                data[ns],tubes[ns]=enclose(ns)
            name,peak,lo,hi=replay(m,sel,tubes[ns])
            peaks.add((name,peak))
            low,high=min(low,lo),max(high,hi)
            # Compare with the target only after the evolution and graph check.
            shared=len(set.intersection(*map(set,edges)))
            assert (tubes[ns][2].a>0)==(shared>0)
            counts[str(shared)]+=1
            row.append(str(shared))
        rows[key]=''.join(row)
    assert counts=={'0':232,'1':48,'2':16} and len(peaks)==1
    assert len(tubes)==3
    return dict(counts=dict(counts),excluded=55*84-sum(counts.values()),
                matrices=rows,profiles=[data[p] for p in sorted(data)],
                peak=next(iter(peaks)),weights=limits(k.I(low,high)),transported=transport(ms))


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    print(json.dumps(run(),indent=2,sort_keys=True))
