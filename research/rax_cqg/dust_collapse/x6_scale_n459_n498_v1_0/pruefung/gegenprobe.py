#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Independent rational checks for the two new columns. No import of kern.py."""
import json
from fractions import Fraction as F
from pathlib import Path
from collections import Counter

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")

A, r, q = F(137,2), F(9,5), F(17,10)
ell = F("1.65467793842674027029298210556638")
v = F("1.13025358156932349256429537023698")
z = (r-9*q+32*ell-16*v)/8
de, dv = 4*F("1e-23"), F("1e-23")
dz = 4*de + 2*dv
assert F("2.67") < z-dz < z+dz < F("2.68")
assert 0 < z+dz-r < 1 and ell+de < q < r

def columns(x,y,n,e):
    # Each (coefficient, time) pair is one distinct ancestor of X or Y.
    X,Y = [], [(1,x)]
    for i in range(n):
        a = r + (e if i==0 else 0)
        X.extend([(1,a),(-9,q),(16,ell),(16,ell),(-8,v),(-8,v)])
        Y.extend([(-9,a),(16,q),(-8,ell),(-8,ell)])
    def evaluate(t,terms):
        m = A + sum(c*(t-s)**2 for c,s in terms)
        return m,-m*sum(c*(t-s) for c,s in terms)
    a,rx = evaluate(x,X)
    b,ry = evaluate(y,Y)
    return a,b,rx+b*(y-x),ry

def check():
    data = json.loads(Path(__file__).with_name("kontakt.json").read_text("utf8"))
    masks = [16*b+a for b in range(2,16,2) for a in range(2,16,2) if a+b<28]
    assert masks == data["masks"]
    assert Counter(i.bit_count() for i in masks)=={2:9,3:18,4:15,5:6}
    rows = data["rows"]
    for n in range(1,6):
        for mode in ("short","late","freeX"):
            for t in ((0,) if n==1 else (0,-1,1)):
                e = F(t,1000)
                y = F("4.81") if mode=="late" else z+F(1,100)
                x = z
                if mode=="freeX":
                    lo,hi = z-F(1,200),z+F(1,200)
                    assert columns(lo,y,n,e)[2]>0>columns(hi,y,n,e)[2]
                    for _ in range(50):
                        x = (lo+hi)/2
                        if columns(x,y,n,e)[2]>0:
                            lo = x
                        else:
                            hi = x
                a,b,rx,ry = columns(x,y,n,e)
                row = rows[f"{mode}/{n}/{t}"]
                values = [x,a,b] if mode=="late" else [x,a,b,rx,ry]
                assert all(abs(value-F(row[i]))<F("1e-8") for i,value in enumerate(values))
                if mode=="late":
                    assert b<0
                else:
                    assert b>0 and ry>b*(9*n-1)*(y-x)
                    assert -8*a*(x-v)<0
                if mode=="short":
                    assert columns(z,z,n,0)[2]==0  # forbidden equality
                    assert b-columns(x,y,n,0)[1]==9*e*(2*(y-r)-e)
    for mask,sender,mark,on,chosen,n in data["index"]:
        assert chosen==(mask if on else mask & (14 if sender else 224))
        assert chosen.bit_count()==n
        for mode in ("short","freeX"):
            for t in (-1,1):
                s=F(rows[f"{mode}/{n}/{t*on}"][-1])
                assert (s*t>0 if on else s==0)
    # Rigorous upper bounds using positive distances and outward endpoints.
    lo, hi = z-dz,z+dz
    Bmax=(hi-r)**2-9*(lo-q)**2+32*(hi-ell+de)**2-16*(lo-v-dv)**2
    Cmax=-9*(lo-r)**2+16*(hi-q)**2-16*(lo-ell-de)**2
    cases = []
    for n in range(2,6):
        beta = n*(9*(lo-r)+16*(q-ell-de))
        assert beta>17
        for j in range(7-n):
            alpha=1-9*n+8*j
            if alpha<=0:
                continue
            cases.append((n,j))
            f=A+n*Cmax+j*Bmax
            assert alpha>1 and f+1-F(256,alpha)<0
            assert f-beta**2/alpha<(-27 if j==3 else -18)
            assert f<(15 if j==3 else 2)
    assert cases==[(2,3),(2,4)]

if __name__=="__main__":
    check()
    print("PASS 48 masks, 39 column pairs, extended reader bounds")
