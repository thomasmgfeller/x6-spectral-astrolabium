# SPDX-License-Identifier: Apache-2.0
"""Herleitung der lokalen Polynome vor jeder konkreten Eingabe. Nur Ganzzahlen und Brüche für Schranken."""
import sys
from pathlib import Path
from math import lcm
from functools import lru_cache
from itertools import product
from collections import defaultdict
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'ref'))
from boxen import aufbau15, Q, Z, hi,lo,sub
if not __debug__:raise RuntimeError('Ohne -O aufrufen.')
@lru_cache(None)
def baue(typ,s):
    return aufbau15(typ,s,(11,13) if s==1 else ())
R=10**60
# Index i+32*j+1024*k für die Potenzen der drei normierten Parameter.
def grad(a):return a%32+a//32%32+a//1024
def potenz(a):return (a%32,a//32%32,a//1024)
def produkt(a,b):
    d=defaultdict(int)
    for i,u in a.items():
        for j,v in b.items():d[i+j]+=u*v
    return d
class Operator:
    def __init__(self,P):
        self.den=lcm(*(v.denominator for row in P for v in row.values()))
        self.zeilen=[[(k,int(c*self.den)) for k,c in row.items()]for row in P]
        self.keys=set().union(*P)
    def bild(self,p,ordn=None):
        z=p+[{1024:R},{32:R},{1:R}]
        m={k:({0:R**2} if not k else {j:v*R for j,v in z[k[0]].items()} if len(k)==1
                  else produkt(z[k[0]],z[k[1]]))for k in self.keys}
        if ordn!=None:
            m={k:{i:v for i,v in a.items() if grad(i)<=ordn} for k,a in m.items()}
        out=[]
        for row in self.zeilen:
            d=defaultdict(int)
            for k,c in row:
                for j,v in m[k].items():d[j]+=c*v
            out.append(d)
        return out
    def runde(self,p,ordn):
        m=self.bild(p,ordn)
        D=self.den*R
        return [{j:v for j,c in a.items() if (v:=(2*c+D)//(2*D))}for a in m]
    def normen(self,p,fix=True):
        m=self.bild(p)
        D=self.den*R
        if fix:
            for row,x in zip(m,p,strict=True):
                for j,c in x.items():row[j]-=D*c
        return [Q(sum(map(abs,row.values())),D*R)for row in m]
    def loese(self,ordn,iterationen=9):
        assert 1<=ordn<=15
        p=[{}for row in self.zeilen]
        for k in range(iterationen):
            h=self.runde(p,ordn)
            if h==p:break
            p=h
        return p
