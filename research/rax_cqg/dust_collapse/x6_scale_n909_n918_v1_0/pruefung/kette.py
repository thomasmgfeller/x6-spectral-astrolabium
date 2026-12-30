# SPDX-License-Identifier: Apache-2.0
"""N906. Extend all three arms and test the unchanged momentum rule."""
import sys
import json
from pathlib import Path
from collections import Counter
from itertools import combinations
from fractions import Fraction as Q
from math import isqrt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dritte import starts, solve, zero, I, limits, k, compare, hull, replay, tables, extra

eta,H = Q('1e-5'),Q('.010')
idx = (15,18,21)
B = Q('1.001')*H*H/3
g2 = [1-H+B, 1-H+(1+1600**2)*B, 1+1600**2*B]

def thresholds(v):
    n = isqrt((v*10**30)//1)
    assert Q(n*n,10**30)<=v<Q((n+1)**2,10**30)
    return k.I(I(Q(n,10**15)).a,I(Q(n+1,10**15)).b)*14*eta*k.band(1,'.005')

def initial(s):
    state = starts+[zero]*11+[zero,I(10),zero]*2
    state[15],state[22] = I(s*eta),I(-s*eta)
    return state

def bounds(contrast,ref):
    data = []
    for d,j,v in zip(contrast,(38,39,40),g2,strict=True):
        f = Q(ref[j].mag(),k.D)
        err = 2*eta+Q('3e-8')+Q('3e-7')*f
        m = d+k.band(0,err)
        threshold = thresholds(v)
        y = 0 if m.mag()<threshold.a else 1 if m.a>threshold.b else -1 if m.b< -threshold.b else None
        data.append(dict(raw=limits(d,13),read=limits(m,13),threshold=limits(threshold,13),
                         accel=limits(I(f),9),sign=y))
    return data

def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    # With z fixed the downstream equations have no dependence on ns, x or v.
    base = (1,1,2,2,0,0)
    _,s,es = solve(base,0,initial(1))
    _,r,er = solve(base,0,initial(-1))
    ref,nom,_ = solve(base,0,initial(0))
    raw = [es[i]-er[i] for i in idx]
    counter = bounds(raw,r)
    assert raw[2].a>thresholds(g2[2]).b
    assert [x['sign'] for x in counter]==[0,0,1]
    # Explicitly include both comparison tubes in a compatible graph replay.
    box = list(map(hull,s,r))
    box = list(map(hull,box,nom))
    for tube in (r,nom):
        assert (8*(I(k.A)+3*(tube[4]-tube[3])**2-8*(tube[4]-tube[1])**2)
                *(tube[4]-tube[1])).mag()<25000*k.D
    ms = sorted(set(tables()))
    assert len(ms)==55
    counts = Counter()
    cache,classes = {},{}
    low,high = k.D,0
    for m in ms:
        for sel in combinations(range(9),3):
            edges = [m[j] for j in sel]
            needs = Counter(u for e in edges for u in e)
            if any(needs[i] for i in extra):
                continue
            ns = tuple(sorted(needs.values()))+(0,0)
            if ns not in cache:
                rows,tube,_ = solve(ns,None)
                result = bounds(compare(rows,ref)[4:7],nom)
                if ns==base:
                    tube = list(map(hull,tube,box))
                cache[ns] = tube,result
            tube,result = cache[ns]
            _,_,lo,hi = replay(m,sel,(tube,None))
            low,high = min(low,lo),max(high,hi)
            shared = len(set.intersection(*map(set,edges)))
            polarity = 1 if shared else -1
            assert [x['sign'] for x in result]==[-polarity,polarity,-polarity]
            assert classes.setdefault(str(shared),result)==result
            counts[str(shared)] += 1
    assert counts=={'0':232,'1':48,'2':16} and base in cache and len(cache)==3
    assert 0<low<=high<k.D
    return dict(order=['W','Y','L'],zero_end=counter,nominal=classes,counts=dict(counts),
                weights=limits(k.I(low,high),13))

if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
