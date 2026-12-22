# SPDX-License-Identifier: Apache-2.0
"""Lokale Umrechnung der zwei Eingangsgrössen. Keine Lösung der Endgleichungen."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ordnung import Q, C, S, M, relation, lru_cache
from intervalle import I,roots
@lru_cache(None)
def konstanten():
    t={0:I(0),1:I(1),2:I(2+Q(32,S)),15:I(Q(196609,65536))}
    c16={0:-8,1:16,2:-9,15:1-Q(1,C)}
    c19={1:-8,2:16,15:-9,16:1}
    for n in (25,26):
        E,kanten=relation(n,M)
        for j,c in [(16,c16),(19,c19)]:
            assert {i:Q(v,C) for i,k,v in kanten if k==j}==c
    for j,c in [(16,c16),(19,c19)]:
        rr=roots(c,t)
        assert all(v.h<t[j-1 if j==16 else 16].l for v in rr[:-1])
        assert rr[-1].l>max(h.h for h in t.values())
        t[j]=rr[-1]
    A=-sum(k*(t[16]-t[i]) for i,k in c16.items())
    B=-sum(k*(t[19]-t[i]) for i,k in c19.items())
    ell=t[19]-t[16]
    assert A.l>Q('.99987') and B.l>Q('1.00036') and ell.l>Q('.99902')
    assert (A*B).l>1
    theta=ell/(B+ell)
    assert Q('.49966425543')<theta.l<=theta.h<Q('.49966425544')
    return A,B,ell
if __name__=='__main__':print(konstanten())
