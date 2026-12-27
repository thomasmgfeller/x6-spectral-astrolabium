# SPDX-License-Identifier: Apache-2.0
"""N168. Independent subset counting by merging equal transitive pasts."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, gcd
from functools import reduce

if not __debug__:
    raise SystemExit("Ohne -O starten.")

# N154 in row order 5 to 9. The initial 23 sites are held fixed.
matrices = [
    ((0,0,1,0,1),(0,0,2,2,0),(1,2,0,2,1),(0,2,2,0,0),(1,0,1,0,0)),
    ((0,0,0,2,0),(0,2,0,0,2),(0,0,6,0,0),(2,0,0,2,0),(0,2,0,0,0)),
    ((0,0,1,0,1),(0,1,0,3,0),(1,0,4,0,1),(0,3,0,1,0),(1,0,1,0,0))
]
past = [2**(i+1)-1 for i in range(5)]
for start in (5,14):
    for i in range(1,10):
        past.append(31 | ((2**i-1)<<start))
assert len(past)==23


def census(choices):
    counts = Counter({(0,0):1})
    for prefix in choices:
        merged = counts.copy()
        for (mask,k),n in counts.items():
            merged[mask|prefix,k+1] += n
        counts=merged
    out={}
    for (mask,k),n in counts.items():
        out.setdefault(mask,Counter())[k]=n
    return out


def vector(poly):
    return tuple(poly[k] for k in range(24))


by_mask=census(past)
assert by_mask == census(reversed(past)) and len(by_mask)==105
total=sum(by_mask.values(),Counter())
assert vector(total) == tuple(comb(23,k) for k in range(24))
assert sum(total.values())==2**23
print("N168 | 23 alte Orte | 8388608 Teilmengen | 105 Vergangenheiten")


def profile(M):
    words=1
    done=0
    polys=Counter()
    missing=0
    for i,row in enumerate(M,5):
        for j,n in enumerate(row,5):
            if not n:
                continue
            words *= comb(done+n,n)
            mask = past[4+i] | past[13+j]
            poly = by_mask[mask]
            assert min(poly)==2 and poly[2]==1
            polys[vector(poly)] += n
            for _ in range(n):
                missing += 23+done-bin(mask).count("1")
                done+=1
    assert done==18 and missing==225
    print("Folgen",words,"| neue direkte Beziehungen",2*done,
          "| neue unvergleichbare Paare",missing,
          "| Faktoren (Grad, Anzahl)", sorted((max(i for i,n in enumerate(p) if n),m)
                                                 for p,m in polys.items()))
    return words,polys


data=list(map(profile,matrices))
assert data[0][1]==data[1][1]
assert data[0][0]==720*data[1][0]
assert [sum(p[21]*n for p,n in factors.items())
        for _,factors in data]==[2,2,3]


def ratio(bonus):
    weights=[]
    for words,factors in data:
        weight=words
        for poly,n in factors.items():
            weight *= (sum(poly)+bonus*poly[21])**n
        weights.append(weight)
    d=reduce(gcd,weights)
    return tuple(w//d for w in weights)


for extra,expected in [(0,(2160,3,160)), (25*2**18,(720,1,720)), (14*2**19,(720,1,800))]:
    actual=ratio(extra)
    assert actual==expected
    print("t21 =",1+extra,"| Verhältnis",*actual)

p=Q(4,29)
assert 36*(1-p)==225*p
maximum=sum(n for n,_ in data)*p**36*(1-p)**225
assert Q(36019,10**36)<maximum<Q(36020,10**36)
print("PASS N168 | Maximum der Dreiermenge bei p=4/29 in (3.6019, 3.6020) x 10^-32")
