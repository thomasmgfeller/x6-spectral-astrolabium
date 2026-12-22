# SPDX-License-Identifier: Apache-2.0
"""Direkte Prüfung der in I1.6 gesetzten Felder in A und D. Kein stationärer Löser."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from teilung import *
from wachstum import GEW7, TAU
from collections import defaultdict
from math import floor
@lru_cache(None)
def feld(m,s):
    l,h=FENSTER[m]
    d={k:{i+32*j+1024*p:v for i,j,p,v in c}for k,c in RATEN[m,s].items()}
    d['w7']={0:GEW7}
    d["t1"]={0:Q(1)};d["t2"]={0:2+Q(32,S)}
    d['t15']={0:TAU[15]}
    d['t22']={0:TAU[22],32:-A/K}
    for j,b in ((17,-1),(20,1)):
        d['t'+str(j)]={0:TAU[j]+b*(l+h)/(4*K*10**17),1:b*(h-l)/(4*K*10**17),32:A/(2*K)}
    return d
def plus(p,b,c=1):
    for k,v in b.items():p[k]+=c*v
    return p
@lru_cache(None)
def fluss(m,s,i,j):
    d=feld(m,s)
    p=defaultdict(Q)
    if j in (8,9,10):plus(p,d['X'+str(j)])
    elif j==7:plus(p,d['t7'],GEW7)
    else:
        assert j==(25 if s==1 else 24)
        wt=Q(1,2**20)
        plus(p,d['t'+str(j)],wt)
        return plus(p,d['t'+str(i)],-wt)
    for k,v in d['w'+str(j)].items():
        for l,u in d['t'+str(i)].items():p[k+l]-=v*u
    return p
def abstand(m,s,aenderung):
    h=defaultdict(lambda:defaultdict(Q))
    for (i,j),v in aenderung.items():
        f=fluss(m,s,i,j)
        plus(h[i],f,v)
        if j==7:plus(h[7],f,-v)
    # Untergrenze für mindestens eine vorgeschriebene Zeile des übertragenen Zustands.
    return max((abs(v[0])-sum(abs(x)for k,x in v.items() if k)-TOL[2],i)for i,v in h.items())
def kontrolle(g):
    n=size(g);s=sign(g);T=n-1
    d,G=delta(g)
    past={i:frozenset(k for k,h in G if h==i)for i in range(T)}
    post=[z for i in past if (z:=sende(i,past,{2:s}))]
    for i in past:
        a=angebote([v for v in post if v[1]in past[i]])
        assert a <= angebote(post)
    assert angebote(post)=={frozenset(endform(n)|set(range(23,T)))}
    assert all({k for k,j in G if j==i}=={k for k,j in alt(n) if j==i} for i in (16,19))
    return d
def test():
    for n in (25,26):
        s=2*n-51
        g=list(muster(n))
        assert len(g)==(15 if n==25 else 35)
        u=[(abstand(m,s,d),k,m) for k in g if (d:=kontrolle(k)) for m in 'LBU']
        assert len(u)==3*(len(g)-1)
        (h,i),k,m=min(u)
        assert h>Q('.1258') and len(u)=={25:42,26:102}[n]
        print('A',n,len(u),'Untergrenze',float(h),'Zeile',i,k,m)
        for j in range(1,8):
            d={(i,n-1):Q(c,2)for i,c in teilen(n,j)[0].items()}
            if not d:
                print('D',n,j,'identisch')
                continue
            h,i=min(abstand(m,s,d)for m in 'LBU')
            assert h>Q('1.728e-5')
            print('D',n,j,'mindestens',float(h),'Zeile',i)
    print('PASS A und D. Jede echte Änderung verletzt mindestens eine Reaktionsgleichung auf dem ganzen Quader.')
if __name__=='__main__':test()
