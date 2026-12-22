# SPDX-License-Identifier: Apache-2.0
"""Schranken für die tatsächlich vorhandenen I1.6-Polynome."""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as Q
import sys
if not __debug__:raise SystemExit("Ohne -O starten.")
sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'))
sys.path.insert(0,str(Path(__file__).resolve().parent))
from starre import feld,spalten,alt
from unveraendert import plus
from wachstum import S,FENSTER
from zertifikat import baue,Operator,tabelle,R,norm,spalte
from kegel import W,Z,REST,altbox

def pruefe(m,s):
    n=25+(s+1)//2
    T,r,q,H,b,free,G,t,w,origin,status=baue(m,s)
    assert status=='OK' and q<Q('.057')
    op=Operator(T);p=op.loese(4)
    assert all(Q(norm(v),R)<rad for v,rad in zip(p,r,strict=True))
    e=max(x/l for x,l in zip(op.normen(p),r,strict=True))/(1-q)
    assert e*r[free.index(3)]<Q('1.71e-24')
    assert e*r[free.index(n+19)]<Q('4.6e-25')
    v=feld(m,s)
    for k,x in tabelle(p,b,free,origin).items():assert spalte(x)==v[k]
    assert max(Operator(H).normen(p,False))<REST
    assert all(altbox(n)[1][i].l>Q('1e-9') for i in range(23,n-1))
    E=spalten(n,alt(n))
    a=defaultdict(Q);dt=defaultdict(Q);z=defaultdict(Q)
    plus(dt,v['t18']);plus(dt,v['t17'],-1)
    for i,u in dt.items():
        for j,h in v['w18'].items():z[i+j]+=u*h
    for (i,j),c in E.items():
        if i==20 and j not in Z:plus(a,{0:W} if j==n-1 else v['w'+str(j)],c)
    a[0]+=2*S
    l,h=FENSTER[m]
    for i,u in enumerate((l+h,h-l)):
        for j,k in a.items():z[i+j]-=k*u/(4*S*10**6)
    assert sum(map(abs,z.values()))<Q('5e-31')
    print(m,n,'| t3 < 1.71e-24, w19 < 4.6e-25, skalierter Differenzrest < 5e-31.')

if __name__=='__main__':
    for m in 'LBU':
        for s in (-1,1):pruefe(m,s)
    print('PASS unveränderte Vorwärtslösung I1.6 in allen sechs Quadern.')
