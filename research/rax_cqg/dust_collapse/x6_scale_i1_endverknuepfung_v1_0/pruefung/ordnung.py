# SPDX-License-Identifier: Apache-2.0
"""Endereignis T ergänzen. Nur unvergleichbare Orte aus der bisherigen Ordnung werden zusätzlich unter T gesetzt."""
import sys
from pathlib import Path
from functools import lru_cache
from itertools import combinations
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'ref')]
from feld import (Q,C,S,Z,K,M,A,DW,GRENZEN,Poly,sym,sub,relation,familie,iteration,
                  schalte,decimal,lo,hi,transform,propose,metriken)
if not __debug__: raise RuntimeError('Ohne -O ausführen.')
IDEAL={0,1,2,15,16,19}
@lru_cache(None)
def alt(n):
    E,c=relation(n,M)
    T=n-1
    assert not any(i==T for i,j in E)
    assert {i for i,j in E if j==19}|{19}==IDEAL
    return E,{i:Q(h,C) for i,j,h in c if j==T}
def kopplung(n,add):
    T=n-1
    E,c=alt(n)
    P={i for i,j in E if j==T}
    assert not P.intersection(add)
    P.update(add)
    if any(i not in P and j in P for i,j in E):return None
    neu={i:(1,-9,16,-8,0)[min(4,sum((i,h) in E for h in P))] for i in P}
    return {i:neu[i]-c.get(i,0)for i in sorted(P) if neu[i]!=c.get(i,0)}
def varianten(n):
    E,c=alt(n)
    T=n-1
    A=[i for i in range(T) if (i,T) not in E]
    for k in range(len(A)+1):
        for add in combinations(A,k):
            delta=kopplung(n,add)
            if delta is not None:yield add,delta
if __name__=='__main__':
    for n in (25,26):
        for add,delta in varianten(n):
            print(n,'X' if set(delta)&IDEAL else '+',add,{i:int(v)for i,v in delta.items()})
