# SPDX-License-Identifier: Apache-2.0
"""Zwei Fortsetzungsproben und Eindeutigkeit im zulässigen Gewichtsbereich."""
from pathlib import Path
import sys
if not __debug__: raise SystemExit('Ohne -O ausführen.')
sys.path.insert(0,str(Path(__file__).resolve().parent))
from lokal import (Q,Poly,sym,sub,system,interpolation,schalte,beweis,
                   lo,hi,transform,normiere,Z)

def pruefe(s,D):
    M=schalte('L',D,s,0)
    assert M[-1]==2049
    e,c,f,t,w,h,x,sign=system(s,M[:3],D,Q(),Q(2049),interpolation(s,D))
    L,r,m,q=beweis(h,x,len(h))
    y=[L[i].get((),Q()) for i in range(len(h))]
    assert all(v==Q('1e-30')for v in r)
    j=len(f)+7
    k=next(iter(t[7]))[0]
    assert t[7]==sym(k)
    P=normiere(h,y)
    P[j]+=sym(-1)
    cols=[v.get((-1,),Q()) for v in transform(P)]
    a7=abs(cols[k])+q*max(map(abs,cols))/(1-q)
    t0,w0=t,w
    t,w=({i:sub(p,L) for i,p in z.items()}for z in (t,w))
    assert all(lo(sign[i]*sum(v*(t[i]-t[j]) for (j,k),v in c.items() if k==i),r)>0
               for i in f)
    assert all(-1<lo(w[i],r)<=hi(w[i],r)<1 for i in (8,9,10))
    assert sum(abs(v)for (i,l),v in c.items() if i==7)==26
    assert all(l in (8,9,10)for (i,l),v in c.items()if i==7)
    assert a7<Q('5e-7') and 52*a7<1
    u,v=(Q('-.000121'),Q('-.000120')) if s==1 else (Q('-.001354'),Q('-.001353'))
    assert u<lo(w[10],r)<=hi(w[10],r)<v
    print('PASS | D',D,'N',e+1,'Z',interpolation(s,D),'| w10 x 10^12 von',lo(w[10],r)*10**12//1,
          'bis',-(-hi(w[10],r)*10**12//1),'| inverser Eintrag < 5e-7')
    # Alle Variablen ausser den F-Uhren sind noch frei. Nach Festhalten dieser
    # Uhren hat exakt die J7-Zeile quadratische Terme. Prüfe die Koeffizienten.
    frozen={next(iter(z))[0] for i,z in t0.items() if i in f}
    assert len(frozen)==len(f)
    h2=[Poly({key:v for key,v in p.items() if len(key)==2 and not frozen.intersection(key)}) for p in h]
    assert h2[j]==-sym(k)*sum(c[7,i]*w0[i] for i in (8,9,10))
    assert all(not v for i,v in enumerate(h2) if i!=j)
    assert all(not any(k==i and v and j not in (0,1,2,3,*Z,*f[:l]) for (j,k),v in c.items())
               for l,i in enumerate(f))

if __name__=='__main__':
    for D,s in [(Q('1939.25'),1),(Q('1944.5'),-1)]:pruefe(s,D)
