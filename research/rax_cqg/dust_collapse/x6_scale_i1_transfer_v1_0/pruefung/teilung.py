# SPDX-License-Identifier: Apache-2.0
"""Zusatzprobe D. Zwei Ausgänge mit gleicher Uhr. Globale Gleichungen nach der Vorhersage."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kontakt import *
from boxen import punkt0
from polynom import Operator,R as SKAL,potenz
from wachstum import RATEN
from prognose import raster
def eltern(n):
    kinder=set(range(23,n-1))
    return [kinder|endform(n),kinder,kinder|{11},kinder|{13},{23},{21},{16}]
@lru_cache(None)
def teilen(n,j):
    T=n-1;E=alt(n)
    el=eltern(n)[j-1]
    u=el|{i for i,k in E if k in el}
    assert not u.intersection({7,8,9,10,T})
    G=E|{(i,n)for i in u}
    c=spalten(n+1,G)
    a={i:c.get((i,n),0)-c.get((i,T),0) for i in range(T)}
    return {i:v for i,v in a.items()if v},G
def dsystem(m,s,j,part=Q(1,2)):
    n=25+(s+1)//2
    T=n-1;H,b,free,G,z=system(m,(11,)*(n-23))
    delta,G2=teilen(n,j)
    H=list(H)
    ids=[i for i in range(T)if i not in (8,9,10)]
    for i,v in delta.items():
        H[len(H)-len(ids)+ids.index(i)]+=v*b[-1]*part*(z[T]-z[i])
    return H,b,free,G|{(i,T)for i,k in G2 if k==n},z
def fix(H,origin):
    eq=normiere(H,origin)
    T=transform(eq)
    r=propose(T)
    m,q=metriken(T,r)
    assert m<1 and q<1
    return T,r,q,eq
def dbox(m,s,j,part=Q(1,2)):
    H,b,free,G,z=dsystem(m,s,j,part)
    origin=punkt0(m,s)
    for _ in range(3):
        B=transform(normiere(H,origin))
        u=[Q(round(h.get((),Q())*10**54),10**54) for h in B]
        origin=[a+k for a,k in zip(origin,u,strict=True)]
        if max(map(abs,u))<Q('1e-16'):break
    T,r,q,eq=fix(H,origin)
    move={i:sym(i)+k for i,k in enumerate(origin)}
    states=[sub(row,move)for row in z]
    n=len(z)//2
    t,w=states[:n],states[n:]
    den=lambda i:w[i]if i in(8,9,10)else Poly(1)
    krit={'w'+str(i):w[i] for i in range(n) if i not in Z}
    krit.update({'W'+str(i):1-w[i] for i in range(n) if i not in Z})
    krit.update({'t%d_%d'%(i,k):t[k]*den(i)-t[i]*den(k)for i,k in sorted(G)})
    def status(k):
        if min(lo(v,r)for v in k.values())>0:return 'OK'
        return next((i for i,v in k.items() if hi(v,r)<0),'?')
    return T,r,q,eq,b,free,G,t,w,origin,status(krit),krit
def analyse(m,s,j,daten):
    T,r,q,H,b,free,E,t,w,origin,status,krit=daten
    op=Operator(T)
    p=op.loese(4)
    assert all(sum(map(abs,v.values()))<l*SKAL for v,l in zip(p,r,strict=True))
    rem=max(a/l for a,l in zip(op.normen(p),r,strict=True))/(1-q)
    def diff(key):
        i=free.index(len(w)+key)
        a={l:Q(v,SKAL)for l,v in p[i].items()}
        a[0]=a.get(0,Q())+b[free[i]]+origin[i].get((),0)
        a[1]=a.get(1,Q())+origin[i].get((-1,),0)
        for l,d,h,u in RATEN[m,s]['w'+str(key)]:
            k=l+d*32+h*1024
            a[k]=a.get(k,0)-u
        return a,r[i]*rem
    return status,[diff(i)for i in(16,19)],q
def band(pair):
    a,e=pair
    c=a.get(0,0);w=sum(abs(v)for k,v in a.items() if k)+e
    return c-w,c+w
