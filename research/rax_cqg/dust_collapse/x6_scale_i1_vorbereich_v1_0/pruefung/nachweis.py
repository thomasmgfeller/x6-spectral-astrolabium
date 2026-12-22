# SPDX-License-Identifier: Apache-2.0
"""Rationale Einschliessung aller reellen D, a, W in sechs Quadern."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from feld import *
from itertools import product
from math import ceil

def diff(p,i):
    ans=Poly()
    for k,c in p.items():
        if i in k:
            a=list(k)
            a.remove(i)
            ans[tuple(a)]=k.count(i)*c
    return ans

def betrag(p,r):
    return max(hi(p,r),-lo(p,r))

def tangente(T,r,key,scale,dx):
    b=[diff(p,key)/scale for p in T]
    u=[p.get((),Q()) for p in b]
    defekt=[betrag(t-x+sum(p*y for p,y in zip(row,u,strict=True)),r)
            for row,t,x in zip(dx,b,u,strict=True)]
    # Ganzzahlige Iteration mit Aufrundung dient ausschliesslich als Vorschlag.
    N=10**74
    B=[[ceil(betrag(p,r)*N) for p in row] for row in dx]
    e=[0]*len(u)
    for _ in range(36):
        e=[(101*(ceil(v*N)+(sum(a*y for a,y in zip(row,e,strict=True))+N-1)//N))//100+1
           for v,row in zip(defekt,B,strict=True)]
    R=[Q(x,N) for x in e]
    for i,row in enumerate(B):
        assert defekt[i]+sum(a*x for a,x in zip(row,e,strict=True))/Q(N*N)<R[i]
    return [(x-y,x+y) for x,y in zip(u,R,strict=True)]

def spalte(T,r,w,idx,key,scale,dx):
    u=tangente(T,r,key,scale,dx)
    x,y=idx
    def proj(alpha):
        f=T[y]-alpha*T[x]
        p=diff(f,key)/scale+(w[19]-alpha*w[16]).get((key,),Q(0))/scale
        e=Q()
        for i,(l,h) in enumerate(u):
            j=diff(f,i)
            p+=j*((h+l)/2)
            e+=betrag(j,r)*(h-l)/2
        return lo(p,r)-e,hi(p,r)+e
    return (tuple(z+w[16].get((key,),Q())/scale for z in u[x]),proj(0),proj(Q('.0248')))

def det(U,V,j):
    vals=[a*d-b*c for a,b,c,d in product(U[0],V[0],U[j],V[j])]
    return min(vals),max(vals)

def beweis(mode,s):
    P,r0,m0,q0,H,b,free,E=familie(mode,s)
    n=len(b)//2
    assert n in (25,26) and len(free)==len(H)==2*n-17
    for i in (17,20,22):
        assert all((i,j) not in E and (j,i) not in E for j in (2,3,15,16,19))
    l,h=GRENZEN[mode]
    assert Q('1900')<=l<h<=Q('2100')
    assert (A+h/(10**6*C))/2<A<Q('1e-7')
    # Zwei selbst erzeugte Rechenpunkte geben einen affinen Ursprung.
    left,right=[iteration(P,r0,q0,{-1:e,-2:0,-3:0},steps=16,digits=52)[0] for e in (-1,1)]
    origin=[(a+b1+(b1-a)*sym(-1))/2 for a,b1 in zip(left,right,strict=True)]
    y={i:z+sym(i) for i,z in enumerate(origin)}
    T=transform([sub(row,y) for row in H])
    r=propose(T)
    m,q=metriken(T,r)
    assert m<Q('.801') and q<Q('.055')
    # Inklusion der neuen Box in die von v=0 erreichbare grobe Box.
    assert all(betrag(z,[])+v<limit for z,v,limit in zip(origin,r,r0,strict=True))
    z=list(map(Poly,b))
    for i,j in enumerate(free): z[j]+=y[i]
    d=(h+l+(h-l)*sym(-1))/(2*10**6)
    a=A*sym(-2)
    p={15:Poly(),17:(a-d/C)/2,20:(a+d/C)/2,22:-a}
    for j in Z: z[j]+=p[j]/K
    t,w=z[:n],z[n:]
    assert all(w[i]==Poly() for i in Z)
    slack=min(min(lo(w[i],r),1-hi(w[i],r)) for i in range(n) if i not in Z)
    def den(i):return w[i] if i in (8,9,10) else Poly(1)
    gap=min(lo(t[j]*den(i)-t[i]*den(j),r)/(hi(den(i),r)*hi(den(j),r)) for i,j in E)
    assert slack>Q('9.35e-8') and gap>Q('.032')
    assert lo(w[16]-w[19],r)>0 and hi(w[16],r)<Q(1,8)
    assert lo(s*(w[19]-Q('.0252')*w[16]-Q('.005476')),r)>Q('2.5e-5')
    x,y=idx=[free.index(n+j) for j in (16,19)]
    dx=[[diff(v,i) for i in range(len(T))] for v in T]
    W,U,D=[spalte(T,r,w,idx,key,scale,dx) for key,scale in
        ((-3,DW),(-2,A),(-1,(h-l)/(2*10**6)))]
    wa=det(W,U,1)
    dw=det(D,W,2)
    print(mode,n,'Bild0 q0 Bild q Rand Zeit',*(format(float(f),'.9g')for f in (m0,q0,m,q,slack,gap)))
    for name,col in [('W',W),('a',U),('d',D),('det',(wa,dw))]:
        print(name,*(format(float(x),'.12g') for row in col for x in row))
    assert wa[1]<-Q('2.9e-7')
    assert dw[1]<-Q('2.8e-7')
    limites=(('2.9e-6','3.06e-6'),('7.18e-8','7.6e-8'))
    a_lim=((('12.969','12.972'),('.2196','.2197')) if n==25 else
           (('13.203','13.205'),('.2236','.2237')))
    for col,lim in ((W,limites),(U,a_lim)):
        for (l,h),(v,b1) in zip(lim,col[:2],strict=True):
            assert Q(l)<v<=b1<Q(h)
    from stufentest import stufe
    stufe(mode,s,T,r,idx,dx,W,U)
    return W,U

def kanal():
    ex,ey=Q('2.2e-9'),Q('5.3e-11')
    wx0,wx1=Q('2.9e-6'),Q('3.06e-6')
    wy0,wy1=Q('7.18e-8'),Q('7.6e-8')
    assert Q('.0037226143125')*wx0>Q('1.079e-8')
    assert Q('.0037226143125')*wy0>Q('2.67e-10')
    for n,m,x0,x1,y1 in [(25,9,'12.969','12.972','.2197'),(26,10,'13.203','13.205','.2237')]:
        assert A*Q(x0)>(m-1)*ex
        assert A*Q(x1)<m*ex and A*Q(y1)<m*ey
        print('PASS N%d, W fest, genau %d Meldungen, 4 Bit fester Länge.'%(n,m))
    assert Q('2.9e-7')*A>Q('1.32')*(wy1*ex+wx1*ey)
    k=3650000
    assert k*A+Q('.0037827875')<DW
    mx=max(abs(v-k*w) for v,w in product(map(Q,['12.969','13.205']),(wx0,wx1)))
    my=max(abs(v-k*w) for v,w in product(map(Q,['.2196','.2237']),(wy0,wy1)))
    assert mx*A/2<=Q('1.965e-9')<ex and my*A/2<=Q('4.335e-11')<ey
    print('PASS Regelung mit genauem a vorab. 2 Meldungen genügen und sind notwendig.')
    print('Obere Fehlergrenzen mit Vorzeichenbit',mx*A/2,my*A/2)

if __name__=='__main__':
    for m in 'LBU':
        for s in (-1,1):
            beweis(m,s)
    kanal()
    print("PASS Existenz, Konvergenz, zwei Injektivitätstests und Meldungszahlen.")
