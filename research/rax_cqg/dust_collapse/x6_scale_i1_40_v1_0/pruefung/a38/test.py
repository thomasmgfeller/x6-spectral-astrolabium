# SPDX-License-Identifier: Apache-2.0
"""Exakte Variation vor Bahneinsatz. Namen sind nur transportierte Rollen."""
from fractions import Fraction as Q
from itertools import permutations
from pathlib import Path
import sys
if not __debug__: raise SystemExit('Assertions erforderlich')
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ref/ref/ref/ref/ref/bestand22'))
from bestand import var as V, P, zweig, system, sym
for s in (-1,1):
    zweig(s)
    _,c,*_=system(s,[0]*3,1941,0,2049,sym(-3))
    assert c[2,15]==1 and c[15,16]==1-Q(1,10**11) and c[2,16]==-9
    for i,j in [(2,15),(15,16)]:
        assert not any((i,k) in c and (k,j) in c for k in range(28))
m,k,v,r=map(V,range(30,34))
for i,j,h in permutations([2,15,16]):
    t0,t1,t2=V(i),V(j),V(h)
    q0,q1,q2=V(i+100),V(j+100),V(h+100)
    X,Y,T=t1-t0,t2-t1,t2-t0
    A,B,C=q1-q0,q2-q1,q2-q0
    # Common positive denominator 2 X Y T^2
    den=2*X*Y*T*T
    free=m*T*T*(Y*A*A+X*B*B)
    boundary=-m*X*Y*T*C*C
    read=-k*X*Y*(T*r-C)*(T*r-C)
    total=free+boundary+read
    assert free+boundary==m*T*(Y*A-X*B)*(Y*A-X*B)
    sol={100+j:q0+X*v,100+h:q0+T*v,33:v}
    assert not total.setze(sol)
    for z in (i,j,h,i+100,j+100,h+100,30,31,33):
        assert not total.d(z).setze(sol)
    energy=Q(1,2)*m*v*v
    assert free.setze(sol)==energy*T*den
    for z,expected in [(i,energy),(j,P()),(h,-energy),(100+i,-m*v),(100+j,P()),(100+h,m*v)]:
        assert (free.d(z)-energy*T*den.d(z)).setze(sol)==expected*den
    assert not read.setze(sol)
    assert read.d(33).d(33)==-k*den
    assert (free.d(100+j).d(100+j))==2*m*T*T*T
    # Fixed reference speed offset cancels one energy only
    for speed in (Q(0),Q(1,3),Q(1)):
        assert (energy.setze({32:speed,30:Q(2)}))==P(speed**2)
print('PASS I1.38 | 2 Staemme | 6 Umbenennungen | freier Transport und Randvariation')
print('PASS | Wert und alle ersten Differenzen null mit Randterm, freie Geschwindigkeit | P3 HOLD')
