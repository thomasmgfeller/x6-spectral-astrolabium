# SPDX-License-Identifier: Apache-2.0
"""Stationäre Lösungen der ergänzten Ordnungen für ganze Eingangsintervalle."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordnung import (Q,Z,K,C,A,GRENZEN,Poly,sym,sub,lru_cache,kopplung,familie,iteration,
                     lo,hi,transform,propose,metriken)

def ergaenze(typ,s,add):
    P,r0,m0,q0,H,b,free,E=familie(typ,s)
    n=len(b)//2; T=n-1
    change=kopplung(n,add)
    assert set(change)<={4,5,6,11,12,13,14,18}
    z=list(map(Poly,b))
    for i,j in enumerate(free):z[j]+=sym(i)
    ids=[i for i in range(T) if i not in (8,9,10)]
    H=list(H)
    for i,v in change.items():
        H[len(H)-len(ids)+ids.index(i)]+=v*b[-1]*(z[T]-z[i])
    return H,b,free,E|{(i,T) for i in add}

@lru_cache(None)
def punkt0(typ,s):
    P,r0,m0,q0,H,b,free,E=familie(typ,s)
    left,right=[iteration(P,r0,q0,{-1:e,-2:0,-3:0},steps=19,digits=52)[0] for e in (-1,1)]
    return [(a+b+(b-a)*sym(-1))/2 for a,b in zip(left,right,strict=True)]
def normiere(H,origin):
    z={i:a+sym(i) for i,a in enumerate(origin)}
    return [sub(p,z) for p in H]
def aufbau15(typ,s,add):
    H,b,free,E=ergaenze(typ,s,add)
    n=len(b)//2
    origin=punkt0(typ,s)
    H0=normiere(H,origin)
    T=transform(H0)
    r=propose(T)
    m,q=metriken(T,r)
    assert m<1 and q<1
    v=iteration(T,r,q,{-1:0,-2:0,-3:0},steps=16,digits=42)[0]
    origin=[a+t for a,t in zip(origin,v)]
    H0=normiere(H,origin)
    T=transform(H0)
    r=propose(T)
    m,q=metriken(T,r)
    assert m<Q('.801') and q<Q('.057')
    z=list(map(Poly,b))
    l,h=GRENZEN[typ]
    d=(l+h+(h-l)*sym(-1))/(2*10**6)
    a=A*sym(-2)
    p={15:Poly(),17:(a-d/C)/2,20:(a+d/C)/2,22:-a}
    for j in Z:z[j]+=p[j]/K
    for i,j in enumerate(free):z[j]+=origin[i]+sym(i)
    t,w=z[:n],z[n:]
    slack,idx=min((min(lo(w[i],r),1-hi(w[i],r)),i) for i in range(n) if i not in Z)
    def den(i):return w[i] if i in (8,9,10) else Poly(1)
    gap,i,j=min((lo(t[j]*den(i)-t[i]*den(j),r)/(hi(den(i),r)*hi(den(j),r)),i,j) for i,j in E) if slack>0 else (Q(0),0,0)
    bad1=min((hi(w[k],r),k) for k in (8,9,10))
    bad2=min((hi(t[j]*den(i)-t[i]*den(j),r),i,j) for i,j in E if i in (8,9) and j in (9,10))
    status='OK' if gap>0 and slack>0 else 'w'+str(bad1[1]) if bad1[0]<0 else 't'+str(bad2[1:]) if bad2[0]<0 else '?'
    from sekanten import stern
    assert stern(n,t,r)
    assert w[-1]==Poly(Q(1,2**20)) and all(w[i]==Poly() for i in Z)
    if status=='OK':assert gap>Q('.032') and slack>Q('9e-8')
    return (T,r,q,H0,b,free,E,t,w,origin,status)
