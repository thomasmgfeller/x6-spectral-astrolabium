# SPDX-License-Identifier: Apache-2.0
"""N866–867. Release of U, support impulses and energy on the fixed order."""
import sys
import json
import copy
from itertools import combinations
from collections import Counter
from pathlib import Path
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parent))
import kanal as t
import kern as k

profiles=((1,1,2,2,0,0),(1,2,3,0,0),(3,3,0,0))
N=100
dt=Q(1,100*N)
zero=t.zero
mult=(3,1,3,1)


def weighted(values):
    return sum(n*x for n,x in zip(mult,values,strict=True))


def field(polys,pos,drive,free):
    h,d,j,y=pos
    z,u,w=t.Z+d,t.U+j,t.W+y
    ax,az,mx,mz=t.forces(polys[0],h,d)
    a,b,c=polys[1]
    mu=c+2*b*u+(a-3)*u*u+(u-z)**2-27*(u-h)**2
    fu=b+(a-3)*u+u-z-27*(u-h)
    g=w-u
    f=3*g-8*(w-z)
    mw=k.A+3*g*g-8*(w-z)**2
    rx=ax-27*mu*(u-h)
    rz=az+3*mu*(u-z)-8*mw*(w-z)
    ru=-mu*fu+mw*g
    rw=-mw*f
    gs=weighted((rx,rz,ru,rw))
    gu=zero if free else -ru
    gz=zero if drive is None else 2*drive-rz
    assert all(x.mag()<25000*k.D for x in (rx,rz,ru,rw,gu,gz))
    assert all(x.inside(0,k.L) for x in (mx,mz,mu,mw))
    assert (z-h).a>0 and (u-z).a>0
    return [rx,rz if drive is None else k.iv(2*drive),ru if free else zero,rw], (gs,3*gu,gz), (mx,mz,mu,mw), ru


def gap(p):
    return t.W+p[3]-t.U-p[2]


def square(x):
    q=x*x
    return k.I(0,q.b) if x.zero() else q


def trace(ns,drive,free):
    polys=t.polynomial(ns),t.polynomial([n+1 for n in ns])
    pos=vel=[zero]*4
    imp=[zero]*3
    work=zero
    a,_,m0,ru=field(polys,pos,drive,free)
    f=3*(t.W-t.U)-8*(t.W-t.Z)
    fourth=(5*m0[3]-2*f*f)*a[3]+(3*m0[3]+6*(t.W-t.U)*f)*ru
    radii=list(map(Q,('.002','.001','.004','.0002')))
    halfbox=pos
    data={}
    for i in range(N):
        box=[x+k.band(0,r) for x,r in zip(pos,radii)]
        if not free: box[2]=zero
        if drive==0: box[1]=zero
        acc,_,_,_=field(polys,box,drive,free)
        for v,a,r in zip(vel,acc,radii):
            assert v.mag()*dt+a.mag()*dt**2/2<k.D*r
        def shift(s):
            return [x+v*s+a*s*s*Q(1,2) for x,v,a in zip(pos,vel,acc)]
        times=k.I(0,k.iv(dt).b)
        for _ in range(2):
            tube=shift(times)
            acc,loads,_,_=field(polys,tube,drive,free)
        if i<N//2:
            halfbox=list(map(t.hull,halfbox,tube))
            assert gap(halfbox).a>0
        if not free: assert gap(tube).a>0
        work+=dt*loads[2]*(vel[1]+times*acc[1])
        imp=[x+dt*g for x,g in zip(imp,loads)]
        pos=shift(dt)
        vel=[v+dt*a for v,a in zip(vel,acc)]
        m=field(polys,pos,drive,free)[2]
        K=weighted(map(square,vel))*Q(1,2)
        V=weighted([x*x-y*y for x,y in zip(m,m0)])*Q(1,4)
        assert (K+V-work).zero() and (weighted(vel)-sum(imp)).zero()
        if i+1 in (N//2,N):
            vals=[K,V,work,weighted(vel),*imp]
            frame=dict(zip(('K','delta_V','work_Z','P','imp_stems','imp_U','imp_Z'),map(t.limits,vals)))
            frame.update(W_change=t.limits(pos[3],13),W_minus_U=t.limits(gap(pos)))
            if i+1==N//2:
                data['start_window']=frame
                half=pos[3]
            else:
                data['formal_end' if free else 'end']=frame
    if free:
        assert gap(pos).b<0
        if drive==0:
            data.update(RU_initial=t.limits(ru),W_fourth=t.limits(fourth))
    else:
        assert gap(pos).a>0
    setup=(3*m0[2]**2+m0[3]**2)*Q(1,4)-4*k.L*k.L/256
    return data,half,halfbox,fourth,setup


def audit_prefix(boxes):
    counts=Counter()
    for mat in t.tables():
        for sel in combinations(range(9),3):
            m=Counter(i for j in sel for i in mat[j])
            if any(m[i] for i in t.extra): continue
            ns=tuple(sorted(m.values()))+(0,0)
            h,d,j,y=boxes[ns]
            o=copy.copy(t.template)
            for name in ('t','past','R','names','w','warn'):
                setattr(o,name,getattr(t.template,name).copy())
            pins=[i for side in o.pins for i in side[1:]]
            for index,(l,r) in enumerate(mat):
                o.add('X',t.T+(h if index in sel else zero),[pins[l],pins[r]],late=True,bridge=True)
            parents=[198+i for i in sel]+[pins[i] for i in t.extra]
            z=o.add('Z',t.T+t.Z+d,parents,late=True,bridge=True)
            us=[o.add('U',t.T+t.U+j,[z],late=True,bridge=True) for _ in range(3)]
            o.add('W',t.T+t.W+y,us,late=True,bridge=True)
            o.check()
            assert o.peak()[1].mag()<25000*k.D
            assert all(o.R[i] is t.template.R[i] for i in (98,197))
            counts[str(profiles.index(ns))]+=1
    assert counts=={'0':232,'1':48,'2':16}
    return dict(counts)


def run():
    data={}
    boxes={}
    for index,ns in enumerate(profiles):
        out={}
        for free in (False,True):
            for b in ((0,None) if free else t.cases):
                result,y,box,fourth,setup=trace(ns,b,free)
                out[('released_' if free else 'held_')+('C' if b is None else str(b))]=result
                if not free and b==0:
                    reference=y
                if free:
                    assert (y-reference).a>4*k.D//10**7
                    boxes[ns]=box if b==0 else list(map(t.hull,boxes[ns],box))
                    if b==0:
                        if index:
                            assert last_y.b<y.a and last_fourth.b<fourth.a
                        last_y,last_fourth=y,fourth
        out['setup_208_to_212']=t.limits(setup)
        data[str(index)]=out
    return dict(profiles=data,steps=N,released_prefix=audit_prefix(boxes))


if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
