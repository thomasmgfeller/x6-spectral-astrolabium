# SPDX-License-Identifier: Apache-2.0
"""N872. Adapted from N862. Exhaustive input audit and interval replay with the original kernel."""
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


Z,U,W=Q('.50'),Q('.53'),Q('.55')
cases=(0,-50,50,100,None)
dt=Q(1,4000)
zero=k.iv(0)


def field(ns,coords,drive):
    h,d,y,r,e,j,l,p,q=coords
    v,u,u0=U+j,U+l,U+p
    z,w,w0=Z+d,W+y,W+r
    ax,az,mx,mz=forces(polynomial(ns),h,d)
    a,b,c=polynomial([i+1 for i in ns])
    def column(a0):
        return c+2*b*a0+(a-3)*a0*a0+(a0-z)**2-27*(a0-h)**2
    mv=column(v)
    fv=b+(a-3)*v+v-z-27*(v-h)
    gap,g0=w-z,w0-Z
    s,s0=w-u,w0-u0
    f,f0=3*s-8*gap,3*s0-8*g0
    mw=k.A+3*s**2-8*gap**2
    m0=k.A+3*s0**2-8*g0**2
    assert all(m.inside(0,k.L) for m in (mx,mz,mv,column(u),mw,m0))
    assert all(a.a>0 for a in (z-h,v-z,u-z,w-v,s,s0,u0-Z))
    ax=ax-27*mv*(v-h)
    rz=az+3*mv*(v-z)-8*mw*gap
    rv=-mv*fv
    ru=mw*s
    # Bound the replacement even when decomposed as a difference of potentials.
    old=-column(u)*(b+(a-3)*u+u-z-27*(u-h))
    assert old.mag()+rv.mag()+ru.mag()<25000*k.D
    az=rz if drive is None else k.iv(2*drive)
    control=zero if drive is None else az-rz
    # e = w-w0, q = u-u0. Factor both squared differences before evaluation.
    dm=3*(s+s0)*(e-q)-8*(gap+g0)*(e-d)
    de=mw*(5*e+3*q-8*d)-dm*f0
    dq=mw*(e-q)+dm*s0
    if drive==0:
        de=dq=zero
    return [ax,az,-mw*f,-m0*f0,de,rv*Q(1,1000),ru,m0*s0,dq],[rv,ru,control,rz,old]


def enclose(ns,drive):
    pos=[zero]*9
    vel=[zero]*9
    total=[zero]*9
    radii=list(map(Q,('.002','.001','.0002','.0002','.00001','.00002','.00002','.00002','.00001')))
    support=None
    frames=[]
    for i in range(40):
        box=[a+k.band(0,b) for a,b in zip(pos,radii)]
        if drive==0: box[1]=box[4]=box[8]=zero
        acc,loads=field(ns,box,drive)
        assert all(x.mag()<25000*k.D for x in acc+loads)
        for v,a,r in zip(vel,acc,radii):
            assert v.mag()*dt+a.mag()*dt**2/2<k.D*r
        def step(tau):
            return [x+v*tau+a*tau*tau*Q(1,2) for x,v,a in zip(pos,vel,acc)]
        all_t=step(k.I(0,k.iv(dt).b))
        # Re-evaluate on the proven, narrower tube to retain the fourth-order signal.
        for _ in range(2):
            acc,loads=field(ns,all_t,drive)
            all_t=step(k.I(0,k.iv(dt).b))
        total=list(map(hull,total,all_t))
        support=loads if support is None else list(map(hull,support,loads))
        if i==20: window=all_t
        if i>20: window=list(map(hull,window,all_t))
        pos=step(dt)
        vel=[v+a*dt for v,a in zip(vel,acc)]
        assert (pos[2]-pos[3]-pos[4]).zero()
        assert (pos[6]-pos[7]-pos[8]).zero()
        if (i+1)%10==0:
            frames.append([limits(x,13) for x in pos])
    h,d,y,r,e=window[:5]
    if drive==0:
        assert e.mag()==d.mag()==0
    else:
        assert (d.b<-k.D//2000 and e.a>4*k.D//10**7) or (d.a>k.D//2000 and e.b<-4*k.D//10**7)
        if drive is not None: assert (d.a>0)==(drive>0)
    output=dict(window=[limits(x,13) for x in window],frames=frames,
                loads=[limits(x) for x in support])
    return output,total,(d,e)


def group(ns):
    data={}
    for drive in cases:
        result,box,signal=enclose(ns,drive)
        data['C' if drive is None else str(drive)]=result
        full=box if drive==0 else list(map(hull,full,box))
    return data,(full,signal)

def replay(m,sel,tube):
    o=copy.copy(template)
    for name in ('t','past','R','names','w','warn'):
        setattr(o,name,getattr(template,name).copy())
    assert len(o.held)==118 and len(o.targets)==36
    pins=[i for side in o.pins for i in side[1:]]
    H,D,Y,_,_,J,B,_,_=tube[0]
    for j,(l,r) in enumerate(m):
        o.add('X',T+H if j in sel else T,[pins[l],pins[r]],late=True,bridge=True)
    assert sum(map(len,o.past))==4282
    parents=[198+j for j in sel]+[pins[i] for i in extra]
    assert all(i not in o.past[j] for i,j in permutations(parents,2))
    z=o.add('Z',T+Q(1,2)+D,parents,late=True,bridge=True)
    assert z==207
    shadow=copy.copy(o)
    for name in ('t','past','R','names','w','warn'):
        setattr(shadow,name,getattr(o,name).copy())
    for _ in range(3):
        shadow.add("U",T+U+B,[z],late=True,bridge=True)
    shadow.check()
    us=[o.add("U",T+U+J,[z],late=True,bridge=True) for _ in range(3)]
    assert max((o.R[i]-shadow.R[i]).mag() for i in range(208)) < 25000*k.D
    sliders=[o.R[i] for i in us]
    assert (T+U+B-o.t[z]).a>0
    for i in us:
        assert o.R[i].mag()<25000*k.D
        o.t[i]=T+U+B  # Only W reads the outgoing clock. Earlier reactions retain v.
        o.R[i]=zero   # Collect output force separately.
    w=o.add("W",T+W+Y,us,late=True,bridge=True)
    assert w==211 and len(o.past[w])==len(o.past[z])+4
    assert o.R[z].mag()+200*k.D<25000*k.D
    o.R.extend(sliders)
    o.names.extend(["v"]*3)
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
                data[ns],tubes[ns]=group(ns)
            name,peak,lo,hi=replay(m,sel,tubes[ns])
            peaks.add((name,peak))
            low,high=min(low,lo),max(high,hi)
            # Compare with the target only after the evolution and graph check.
            shared=len(set.intersection(*map(set,edges)))
            assert (tubes[ns][1][0].a>0)==(tubes[ns][1][1].b<0)==(shared>0)
            counts[str(shared)]+=1
            row.append(str(shared))
        rows[key]=''.join(row)
    assert counts=={'0':232,'1':48,'2':16} and len(peaks)==1
    assert len(tubes)==3
    for s in ("0","-50","50","100"):
        assert len({str(v[s]["window"][2:5]+v[s]["window"][6:]) for v in data.values()})==1
    return dict(counts=dict(counts),excluded=55*84-sum(counts.values()),
                matrices=rows,profiles=[data[p] for p in sorted(data)],
                peak=next(iter(peaks)),weights=limits(k.I(low,high)),transported=transport(ms))


if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    print(json.dumps(run(),indent=2,sort_keys=True))
