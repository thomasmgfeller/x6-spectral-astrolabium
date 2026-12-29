# SPDX-License-Identifier: Apache-2.0
"""Separate N794 artefact check. Rebuild the closure from parents as bit masks."""
from collections import Counter
from itertools import combinations, permutations, product
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kern


def bits(word):
    while word:
        bit = word & -word
        yield bit.bit_length()-1
        word ^= bit


class Recorded(kern.Order):
    def __init__(self):
        super().__init__()
        self.parents = []

    def add(self, name, time, parents=(), **kw):
        self.parents.append(tuple(parents))
        return super().add(name, time, parents, **kw)


def closure(m):
    s = Recorded()
    s.stem(6)
    s.stem(6)
    tau = (kern.r-9*kern.q+32*kern.ell-16*kern.v)*kern.Q(1,8)
    for cell, n in enumerate(m):
        i, j = divmod(cell,3)
        for _ in range(n):
            s.add('X', tau, (s.pins[0][1+i], s.pins[1][1+j]), late=True, bridge=True)
    s.check()
    assert len(s.parents) == 207
    past, future = [], [0]*207
    for v, pp in enumerate(s.parents):
        z = 0
        for p in pp:
            z |= past[p] | (1<<p)
        assert z == sum(1<<i for i in s.past[v])
        past.append(z)
    for v in reversed(range(207)):
        for p in s.parents[v]:
            future[p] |= future[v] | (1<<v)
    assert all(not future[v] and past[v].bit_count()==64 for v in range(198,207))
    return past, future


def statistics(ideal, past, future):
    h = Counter()
    for b in bits(ideal):
        assert past[b] & ~ideal == 0
        for a in bits(past[b]):
            assert future[a] >> b & 1
            h[(future[a] & past[b]).bit_count()] += 1
    n = ideal.bit_count()
    r = sum(h.values())
    assert r == sum((future[a] & ideal).bit_count() for a in bits(ideal))
    return dict(N=n, R=r, N0=h[0], N1=h[1], N2=h[2], N3=h[3],
                BDG=n-h[0]+9*h[1]-16*h[2]+8*h[3],
                histogram=[h[i] for i in range(max(h)+1)])


def representatives():
    # Every balanced matrix is a sum of three perfect matchings.
    idx = range(3)
    perms = list(permutations(idx))
    matrices = {tuple(sum(p[i]==j for p in t) for i,j in product(idx,repeat=2))
                for t in product(perms,repeat=3)}
    assert len(matrices)==55
    orbits = set()
    for m in matrices:
        orbits.add(min(tuple(m[3*i+j if not swap else 3*j+i]
                             for i in a for j in b)
                       for a,b,swap in product(perms,perms,(False,True))))
    assert len(orbits)==5
    return sorted(orbits)


def main():
    result = dict(classes={})
    contacts = range(198,207)
    baseline = None
    for m in representatives():
        past, future = closure(m)
        for origin in [0,99]:
            stem = statistics(((1<<99)-1)<<origin,past,future)
            assert result.setdefault('stem',stem)==stem
        for v in contacts:
            p = statistics(past[v],past,future)
            assert result.setdefault('past',p)==p
        st = statistics((1<<207)-1,past,future)
        if baseline is None:
            baseline = st.copy()
        assert st==baseline
        common = Counter((past[a]&past[b]).bit_count() for a,b in combinations(contacts,2))
        d = sum(x*(x-1)//2 for x in m)
        assert sum(common.values())==36
        assert common==Counter({38:18+d,51:18-2*d,64:d})
        st.update(D=d,common={str(k):v for k,v in common.items()})
        result['classes'][''.join(map(str,m))] = st
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__=='__main__':
    main()
