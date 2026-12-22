# SPDX-License-Identifier: Apache-2.0
"""Differenzschranken bei genau gleichen Eingaben."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordnung import Q, sym, sub, Poly, transform, lo, hi
from intervalle import I
from nachweis import diff, betrag
from math import ceil

def differenz(old,new):
    To,ro,_,Ho,b,free,_,t,w,zo,_=old
    T,r,_,H,bb,ff,_,_,_,z,_=new
    assert b==bb and ff==free
    n=len(b)//2; size=len(free)
    # Verschiebe die Abweichung um den gemeinsamen Ursprung der ersten Rechnung.
    move={j:sym(j)+u-v for j,(u,v) in enumerate(zip(zo,z))}
    delta=[sub(p,move)-h for p,h in zip(H,Ho)]
    # Zusätzliche Formalvariablen für die rechte Seite. Die Diagonale und
    # der daraus berechnete linke Vorfaktor bleiben unverändert.
    B=transform([h+sym(-4-i) if delta[i] else h for i,h in enumerate(H)])
    forcing=[sum((row.get((-4-i,),Q())*v for i,v in enumerate(delta) if v),Poly())for row in B]
    assert [sub(h,{-4-i:0 for i in range(size) if delta[i]})for h in B]==T
    # J = DT am Mittelwert der beiden Lösungen. Polynomgrad von T höchstens 2.
    mid={i:(p+sym(i+size))/2 for i,p in move.items()}
    M=[[sub(diff(h,i),mid) for i in range(size)] for h in T]
    R=ro+r
    guess=[Poly({k:v for k,v in f.items() if not k or k==(-1,)})for f in forcing]
    rem=[betrag(f-u+sum((v*x for v,x in zip(row,guess) if v),Poly()),R)
         for f,u,row in zip(forcing,guess,M)]
    scale=10**75
    mat=[[ceil(betrag(v,R)*scale) for v in row]for row in M]
    def dot(a,b):return sum(x*y for x,y in zip(a,b))
    h=[0]*size
    for i in range(35):
        h=[ceil(Q(101,100)*(v*scale+Q(dot(row,h),scale)))+1 for v,row in zip(rem,mat)]
    assert all(v*scale**2+dot(row,h)<u*scale for u,v,row in zip(h,rem,mat))
    iv=lambda i: I(lo(guess[i],[])-Q(h[i],scale),hi(guess[i],[])+Q(h[i],scale))
    return [iv(free.index(n+j))*10**9 for j in (16,19)]+[iv(free.index(3))*10**12]
# Jede Zeile enthält strikte rationale Hüllen für die Differenzen, in Einheiten 10^-9.
# Varianten in der Reihenfolge Basis, 11, 11+13, 13.
ZIELE={
    (0,1):('.51','.62','.021','.024'),
    (0,2):('1.57','1.67','.035','.038'),
    (0,3):('9.02','9.35','.118','.125'),
    (1,2):('1.02','1.09','.013','.015'),
    (1,3):('8.40','8.83','.094','.104'),
    (2,3):('7.36','7.77','.080','.090')}
def paare(boxen):
    from transfer import konstanten
    a,g,q=konstanten()
    for (i,j),h in ZIELE.items():
        x,y,t=differenz(boxen[i],boxen[j])
        l,u,k,v=map(Q,h)
        assert l<x.l<=x.h<u and k<y.l<=y.h<v
        r16=-a*x-q*y
        r19=-g*y
        assert r16.h<0 and r19.h<0 and t.l*t.h>0
        if j==3:
            assert x.l>2*Q('2.2')
            if i==0:assert y.l>2*Q('.053')
            if i==1:assert r16.h<-Q('8.50') and r19.h<-Q('.094')
        else:
            assert x.h<Q('2.2') and y.h<Q('.053')
        print('PASS', i,j,'dx in',h[0:2],'dy in',h[2:4],'beide Flusssummen sinken.')
