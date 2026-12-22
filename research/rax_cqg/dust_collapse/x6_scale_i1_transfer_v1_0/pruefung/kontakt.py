# SPDX-License-Identifier: Apache-2.0
"""Spätere Kontakte. Die Zahl 11 im Muster bedeutet «kein Kontakt»."""
import sys,itertools
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prognose import Q,REF,FENSTER,A,TOL,ausgabe,hashwert
sys.path.insert(0,str(REF/'ref'))
from boxen import ergaenze, normiere
from ordnung import C,S,K,Z,Poly,sub,sym,relation,M,lo,hi,iteration,transform,propose,metriken,schalte
from abschluss import sende,angebote

def muster(n):return itertools.combinations_with_replacement(range(7,12),n-23)
def size(g):return len(g)+23
def sign(g):return 2*size(g)-51
def zugang(g):return tuple(zip((21,*range(23,size(g)-1)),g,strict=True))
def endform(n):return set((11,13)) if n==26 else set()
def alt(n):
    E=relation(n,M)[0]|{(i,n-1)for i in endform(n)}
    return E
def spalten(n,E):
    S={j:{i for i,h in E if h==j} for j in range(n)}
    assert all(i not in S[i] and S[i]<=S[j] for i,j in E)
    return {(i,j):(1,-9,16,-8,0)[min(4,sum(i in S[k] for k in S[j]))] for i,j in E}
@lru_cache(None)
def delta(g):
    n=size(g);T=n-1
    E=alt(n)
    G=E|{(i,j) for i,h in zugang(g) for j in range(h,11)}
    assert len(G)==len(E)+sum(11-h for h in g)
    a,b=spalten(n,E),spalten(n,G)
    d={(i,j):u-a.get((i,j),0) for (i,j),u in sorted(b.items()) if u!=a.get((i,j),0)}
    assert all(j in range(7,11) and i not in (8,9,10,T) for i,j in d)
    return d,G
@lru_cache(None)
def system(m,g):
    n=size(g);T=n-1
    H,b,free,E=ergaenze(m,sign(g),tuple(sorted(endform(n))))
    assert E==alt(n)
    d,G=delta(g)
    z=list(map(Poly,b))
    l,h=FENSTER[m]
    D=(l+h+(h-l)*sym(-1))/2
    a=A*sym(-2)
    p={15:Poly(),17:(a-D/(10**6*C))/2,20:(a+D/(10**6*C))/2,22:-a}
    for j in Z:z[j]+=p[j]/K
    for i,j in enumerate(free):z[j]+=sym(i)
    t,w=z[:n],z[n:]
    ids=[i for i in range(T) if i not in (8,9,10)]
    H=list(H)
    for (i,j),v in d.items():
        f=v*(w[j]*t[j]-w[j]*t[i]) if j==7 else v*(t[j]-w[j]*t[i])
        H[len(H)-len(ids)+ids.index(i)]+=f
        if j==7:H[len(H)-len(ids)+ids.index(j)]-=f
    return H,b,free,G,z
