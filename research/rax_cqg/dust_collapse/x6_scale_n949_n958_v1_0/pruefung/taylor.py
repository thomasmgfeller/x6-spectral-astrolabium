# SPDX-License-Identifier: Apache-2.0
"""N909 / N912. Coupled interval Taylor propagation with two local rotor events.
Uses the N906 signal dynamics and extends N892's reflected pair to three stages.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dritte import (k,I,starts,rad,dt,N,ev,solve,zero,col,add,limits,
                    hull,cases,replay,tables,extra)
from kette import initial
from itertools import combinations
from collections import Counter

eps,eta=Q('1e-6'),Q('1e-5')
profiles=[(1,1,2,2,0,0),(1,2,3,0,0),(3,3,0,0)]
heat=k.I(0,I(eps).b)
def fmt(v):return [limits(x,15) for x in v]
def join(x,y):return list(map(hull,x,y)) if x else y

def prep(d):
    a=[x+k.band(0,eps) for x in starts]+[k.band(0,eta)]*11
    a+=[k.band(0,eta),k.band(10,eta),heat]*2
    if d is not None:
        a[1],a[12]=starts[1],zero
    return a

# d, p and two copies of u,w,s,r,y,g,f,l, velocities and two sets c,Omega,Q.
def jets(state,degree):
    X=[[x] for x in state]
    cache=[[[] for _ in range(24)] for _ in range(2)]
    for n in range(degree):
        def mul(a,b):return col(a,b,n)
        unit=int(n==0)
        acc=zero
        for idx,(off,sign) in enumerate([(2,1),(24,-1)]):
            rows=X[off:off+22]
            (u,w,s,r,y,g,f,l,pu,pw,ps,pr,py,pg,pf,pl,c,o,H,c2,o2,H2)=rows
            wu,wz,sw,su,yr,yw,gy,gr,lf,ly,mw,ms,my,mg,ml,fw,fs,fy,fg,fl,a,b,h,j=cache[idx]
            for v,left,t in [(wu,w,u),(sw,s,w),(su,s,u),(yr,y,r),(yw,y,w),
                             (gy,g,y),(gr,g,r),(lf,l,f),(ly,l,y),
                             (a,pw,c),(b,py,c),(h,py,c2),(j,pl,c2)]:
                v.append(left[n]-t[n])
            wz.append(w[n]-I('.5')*unit-sign*X[0][n])
            for m,v,x,z,i,q in [(mw,fw,wu,wz,3,8),(ms,fs,sw,su,1,27),
                                (my,fy,yr,yw,3,8),(mg,fg,gy,gr,1,27),(ml,fl,lf,ly,3,8)]:
                m.append(I(k.A)*unit+i*mul(x,x)-q*mul(z,z))
                v.append(i*x[n]-q*z[n])
            G=-160*mul(a,o)
            G2=-160*mul(h,o2)
            R=-8*mul(mw,wz)
            acc+=sign*R
            F=[mul(mw,wu)-27*mul(ms,su),-mul(mw,fw)+3*mul(ms,sw)-8*mul(my,yw)-a[n],
               -mul(ms,fs),mul(my,yr)-27*mul(mg,gr),-mul(my,fy)+G+3*mul(mg,gy)-8*mul(ml,ly)-h[n],
               -mul(mg,fg),mul(ml,lf),-mul(ml,fl)+G2,
               a[n]-G,160*mul(a,b),mul(a,a),h[n]-G2,160*mul(h,j),mul(h,h)]
            if n==0:
                if idx==0:loads=[]
                loads.extend([R,-a[n],G,-h[n],G2]+F+[mw[0],ms[0],my[0],mg[0],ml[0],
                   wu[0],sw[0],yr[0],gy[0],lf[0],wz[0]-wu[0],yw[0]-yr[0],ly[0]-lf[0]])
            for i in (2,5,8,11): F[i]*=Q(1,1000)
            for row,v in zip(rows,[r[n] for r in rows[8:16]]+F,strict=True):
                row.append(v*Q(1,n+1))
        X[0].append(X[1][n]*Q(1,n+1))
        X[1].append(acc*Q(1,1000*(n+1)))
    return X,loads

def pair():
    state=[k.band(0,eps),k.band(0,eta)]+(prep(0)[3:11]+prep(0)[14:])*2
    radius=[Q('.0001'),Q('.001')]+(rad[3:11]+rad[14:])*2
    history=[]
    tot=None
    for step in range(N):
        box=[x+k.band(0,t) for x,t in zip(state,radius,strict=True)]
        broad,_=jets(box,8)
        assert all(a[1].mag()*dt<t*k.D for a,t in zip(broad,radius,strict=True))
        fine,_=jets(state,7)
        rows=[p+[q[8]] for p,q in zip(fine,broad,strict=True)]
        tube=[ev(a) for a in rows]
        _,loads=jets(tube,1)
        assert len(loads)==64 and (loads[0]-loads[32]).mag()<25000*k.D
        for i,j in [(0,2),(32,24)]:
            assert max(x.mag() for x in loads[i:i+19])<25000*k.D
            assert all(x.inside(68,69) for x in loads[i+19:i+24])
            assert all(x.a>0 for x in loads[i+24:i+32])
            assert (tube[j+4]-tube[j+2]).a>0 and (tube[j+7]-tube[j+5]).a>0
            for r in (j+17,j+20):
                assert tube[r].inside(0,12) and tube[r+1].mag()<k.D
        tot=join(tot,tube+loads)
        state=[ev(a,I(dt)) for a in rows]
        history.append(rows)
    return history,tot

def restrict(a,b):
    for i in range(N):
        l=max(a-i*dt,0)
        r=min(b-i*dt,dt)
        if l<=r:yield i,k.I(I(l).a,I(r).b)

def evalrow(A,t,index):
    i=min(N-1,t//dt)
    return ev(A[i][index],I(t-i*dt))

def events(A,r):
    # Integrate enclosed angular speed including its eighth-order remainder.
    sums=[zero]
    rows=[]
    for row in A:
        s=[sums[-1]]+[x*Q(1,j+1) for j,x in enumerate(row[r])]
        rows.append(s)
        sums.append(ev(s,I(dt)))
    def phase(t):
        i=min(N-1,t//dt)
        return ev(rows[i],I(t-i*dt))
    def crossing(early):
        a,b=Q(0),dt*N
        def before(t):
            x=phase(t)
            return x.b<I('.074998').a if early else x.a<=I('.075002').b
        assert before(a) and not before(b)
        for _ in range(32):
            c=(a+b)/2
            if before(c):a=c
            else:b=c
        return a if early else b
    a,b=crossing(True),crossing(False)
    v=min(ev(A[i][r],t).a for i,t in restrict(a,b))
    assert v>0
    shift=2*eps*k.D/v+Q('5e-8')
    assert shift<Q('3e-7')
    b+=Q('5e-8')
    assert Q('.006818')<a<b<Q('.008334')
    return (a,b),dict(window=limits(k.I(I(a).a,I(b).b),15),
                      speed_min=limits(k.I(v,v),15)[0],offset_max=limits(I(shift),15)[1])

def deltas(A,B,wins):
    raw=[]
    for j,h,(a,b) in zip((15,18,21),(11,14,17),wins,strict=True):
        vals=[ev(add(A[i][j],B[i][h],-1),t) for i,t in restrict(a,b)]
        raw.append(k.I(min(x.a for x in vals),max(x.b for x in vals)))
    return raw

def collision():
    p=profiles[0]
    _,st,se=solve(p,0,initial(-1))
    _,rt,re=solve(p,0,initial(1))
    nom,nt,_=solve(p,0,initial(0))
    A,ut,_=solve(profiles[1],None)
    # Both reference arms have equal initial state in each trial. Verify load at d=0.
    for a in (rt,nt):
        assert (8*(I(k.A)+3*(a[4]-a[3])**2-8*(a[4]-a[1])**2)*(a[4]-a[1])).mag()<25000*k.D
    counts=[0,0]
    for m in sorted(set(tables())):
        for sel in combinations(range(9),3):
            mult=Counter(j for i in sel for j in m[i])
            if any(mult[h] for h in extra):continue
            ns=tuple(sorted(mult.values()))+(0,0)
            if ns not in profiles[:2]:continue
            idx=profiles.index(ns)
            assert len(set.intersection(*(set(m[i]) for i in sel)))==idx
            replay(m,sel,([st,ut][idx],None))
            counts[idx]+=1
    assert counts==[232,48]
    z=se[21]-re[21]
    points=[evalrow(A,t,21)-evalrow(nom,t,21) for t in map(Q,['.00548','.00549'])]
    assert points[0].a>z.b and points[1].b<z.a
    return dict(zero=limits(z,15),C1=fmt(points),replays=counts)

def run():
    B,ref=pair()
    # Plus loads are appended after the 46 state entries. The net receiver
    # forces at W, Y, L occur in positions 1, 4, 7 in the 14-entry F list.
    accels=[Q(ref[46+5+i].mag(),k.D) for i in (1,4,7)]
    errors=[Q('2.003e-5')+Q('3e-7')*f for f in accels]
    results=[]
    for ns in profiles:
        tubes=None
        modes={}
        for d in cases:
            A,tube,_=solve(ns,d,prep(d))
            tubes=join(tubes,tube)
            w1,r1=events(A,23)
            w2,r2=events(A,26)
            raw=deltas(A,B,[w1,w1,w2])
            read=[x+k.band(0,e) for x,e in zip(raw,errors)]
            if d!=0:
                sign=(1 if ns!=profiles[0] else -1) if d is None else (1 if d>0 else -1)
                assert min(((ev(A[i][1],t)-I('.5'))*sign).a for i,t in restrict(Q('.005'),Q('.01')))>I('.0005').b
            modes['C' if d is None else str(d)]=dict(
                tube=fmt(tube),rotors=[r1,r2],raw=fmt(raw),read=fmt(read))
            if d==50:small=A
            if d==100:
                gap=[]
                for j,h,sg,e in zip((15,18,21),(11,14,17),(-1,1,-1),errors):
                    vals=[ev(add(add(A[i][j],small[i][j],-1),add(B[i][h],B[i][h],-1),-1),t)*sg
                          for i,t in restrict(Q('.006818'),Q('.008334'))]
                    gap.append(limits(k.I(min(x.a for x in vals),max(x.b for x in vals))-I(2*e),15)[0])
        results.append(dict(ns=ns,tube=fmt(tubes),modes=modes,gap_lower=gap))
    return dict(profiles=results,reference=fmt(ref),error_upper=[limits(I(e),15)[1] for e in errors],
                N909=collision())

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O')
    print(json.dumps(run(),indent=2,sort_keys=True))
