# SPDX-License-Identifier: Apache-2.0
"""N794–797. Compare complete pushforwards after the N793 decision."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial as fac, prod
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import volumen as v


def key(m):
    return ''.join(map(str,min(v.orbit(m))))


def table(matchings):
    return tuple(sum(p[i]==j for p in matchings) for i,j in product(v.R,repeat=2))


def norm(c):
    return {k:F(a,sum(c.values())) for k,a in sorted(c.items())}


def tv(a,b):
    assert a.keys()==b.keys() and sum(a.values())==sum(b.values())==1
    return sum(abs(a[k]-b[k]) for k in a)/2


def compare(counts):
    free = norm({key(m):e//a for m,(e,a) in counts.items()})
    ready, fixed = Counter(), Counter()
    for m in v.matrices():
        ready[key(m)] += fac(9)//prod(map(fac,m))
        if min(m[::4])>0:
            fixed[key(m)] += fac(6)//prod(fac(x-int(i%4==0)) for i,x in enumerate(m))
    assert sum(ready.values())==(fac(9)//6**3)**2 and sum(fixed.values())==8100
    ready, fixed = norm(ready),norm(fixed)
    x = norm(Counter(key(table(t)) for t in product(v.PERM,repeat=3)))
    for first in v.PERM:
        assert x==norm(Counter(key(table((first,a,b))) for a,b in product(v.PERM,repeat=2)))
    # N797. Convolution of fresh uniform matchings, without proposal states.
    p = {(0,)*9:F(1)}
    for _ in range(3):
        out = Counter()
        for old,mass in p.items():
            for g in v.PERM:
                out[tuple(a+b for a,b in zip(old,table([g])))] += mass/6
        p = out
    ctrl = Counter()
    for m,mass in p.items():
        ctrl[key(m)] += mass
    assert ctrl==x and len(p)==55
    laws = dict(X6=x,CSG201=fixed,CSG198=ready,CSG0=free)
    def mean(law):
        return sum(prob*sum(int(d)*(int(d)-1)//2 for d in k) for k,prob in law.items())
    return dict(laws=laws,extensions={key(m):e for m,(e,a) in counts.items()},
                TV={a+'_'+b:tv(laws[a],laws[b]) for a,b in
                    [('X6','CSG201'),('X6','CSG198'),('X6','CSG0'),
                     ('CSG201','CSG198'),('CSG198','CSG0')]},
                mean_D={k:mean(a) for k,a in laws.items()},TV_control=tv(x,ctrl))


if __name__=='__main__':
    print(json.dumps(compare(v.counts()[1]),default=str,sort_keys=True,indent=2))
