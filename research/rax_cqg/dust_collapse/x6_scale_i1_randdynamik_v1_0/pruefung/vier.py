# SPDX-License-Identifier: Apache-2.0
"""I1.11. Minimalität, Auswahl und Lücken im gemeinsamen Vier-Uhren-Test."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations,product,combinations_with_replacement
from hashlib import sha256
import sys,json
if not __debug__: raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from antwortkanal import graph,sk,maxel
K=(6,11,13,18)
V=(1,6,4,4)
def daten(n):
    P,sp,Z=graph(n)
    c=lambda p:tuple(sp[p][i] for i in K)
    return Counter(c(p)for p in sp),c(Z)
def test(hist,x,v):
    r=sk(x,v)
    h=Counter()
    for p,k in hist.items():h[sk(p,v)**2]+=k
    t=2*r*r
    s=sum(h[i]*h[t-i]for i in h)
    if t==0 or s!=1:return Q(0)
    return Q(min(abs(i+j-t) for i,j in combinations_with_replacement(h,2) if i+j!=t),t)
def main():
    gs=[graph(n)for n in (25,26)]
    count=0
    for k in range(4):
        for U in combinations(range(24),k):
            assert any(any(p!=Z and all(c[i]==sp[Z][i] for i in U)
                           for p,c in sp.items())for P,sp,Z in gs)
            count+=1
    assert count==2325
    print('PASS | 2325 gemeinsame Träger mit höchstens drei Uhren. Alle haben Doppelgänger.')
    d=[daten(n)for n in (25,26)]
    def wert(v):return min(test(h,x,v)for h,x in d)
    w={v:wert(v)for v in product(range(1,7),repeat=4)}
    a=max(w.values())
    assert a==Q(5,162) and [v for v,r in w.items() if r==a]==[V]
    print('PASS | Unter 1296 Anregungen auf',K,'ist',V,'einziges Optimum. Mindestabstand',a)
    for (P,sp,Z),(h,x),r,g,total in zip(gs,d,(-9,2),(5,1),(102378,119316),strict=True):
        n=len(P)
        f=lambda p:sk(tuple(sp[p][i]for i in K),V)
        s=Counter(abs(f(p)**2+f(q)**2-2*r*r)for p,q in combinations_with_replacement(sp,2))
        assert f(Z)==r and s[0]==1 and sorted(s)[1]==g and sum(s.values())==total
        assert test(h,x,V)==Q(g,2*r*r)
        def b(e):
            p=frozenset(e).union(*(P[j] for j in e))
            assert maxel(p,P)==e
            return f(p)
        if n==26:
            assert [b(e)for e in [(12,23,24),(12,13,23,24),(14,23,24),(23,24)]]==[-62,-50,60,16]
        else:assert b((18,23))==-5
        print(f'N{n} | Antwort {r}, 1 von {total}, nächster Abstand {g}/{2*r*r}.')
if __name__=='__main__':main()
