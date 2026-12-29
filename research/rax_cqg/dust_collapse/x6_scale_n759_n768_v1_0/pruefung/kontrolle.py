# SPDX-License-Identifier: Apache-2.0
"""N767. Counter records supplied by an external analyst, not X6 evolution."""
from collections import Counter
from itertools import combinations, permutations, product
import json
from pathlib import Path

P = tuple(permutations(range(3)))
SIGNS = (1, -1)


def streams(s):
    # The three disjoint matchings have the same slope in Z/3.
    for shifts in P:
        for orders in product(P, repeat=3):
            yield tuple((i, (s*i+h) % 3) for h, rows in zip(shifts, orders)
                        for i in rows)


def records(word):
    c = [0]*6
    yield tuple(c)
    for i, j in word:
        assert c[i] == min(c[:3]) and c[j+3] == min(c[3:])
        c[i] += 1
        c[j+3] += 1
        yield tuple(c)
    assert c == [3]*6 and len(set(word)) == 9


def counts(plus, minus):
    return [len(plus), len(minus), len(plus & minus)]


def sign(mapping):
    return (-1)**sum(mapping[a] > mapping[b]
                     for a,b in combinations(range(3),2))


def read_pair(u, v):
    # Reconstruct the full matching from two snapshots inside one triple.
    pairs = []
    for k in (0,3):
        a = u[k:k+3]
        b = v[k:k+3]
        first = a.index(max(a))
        last = b.index(min(b))
        middle, = set(range(3)) - {first,last}
        assert b[middle] - a[middle] == 1
        pairs.append([first,middle,last])
    return dict(zip(*pairs))


def rename(c, left, right, swap):
    new = [0]*6
    for i in range(3):
        new[left[i]] = c[i]
        new[right[i]+3] = c[i+3]
    return tuple(new[3:]+new[:3] if swap else new)


def main():
    if not __debug__:
        raise SystemExit('Assertions required')
    hist = [set(tuple(records(w)) for w in streams(s)) for s in SIGNS]
    assert counts(*hist) == [1296,1296,0]
    single = [counts(*({w[k] for w in paths} for paths in hist)) for k in range(10)]
    assert all(a == b == c for a,b,c in single)
    pairs = []
    kinds = Counter()
    checks = 0
    for k,l in combinations(range(10),2):
        views = [{(w[k],w[l]) for w in paths} for paths in hist]
        a,b,c = counts(*views)
        assert a == b
        kind = 'separate' if not c else 'identical' if c == a else 'partial'
        pairs.append(dict(k=k,l=l,plus=a,minus=b,common=c,kind=kind))
        kinds[kind] += 1
        if c:
            continue
        for s, view in zip(SIGNS, views):
            for u,v in view:
                for left,right,swap in product(P,P,(False,True)):
                    initial = dict(zip(right,left) if swap else zip(left,right))
                    m = read_pair(*(rename(t,left,right,swap) for t in (u,v)))
                    assert sign(initial)*sign(m) == s
                    checks += 1
    assert kinds == dict(separate=3,identical=30,partial=12)
    assert [(r['k'],r['l']) for r in pairs if not r['common']] == [(1,2),(4,5),(7,8)]
    assert checks == 3*36*72

    # Columns are fixed named channels, identical through all snapshots.
    columns = [[tuple(zip(*w)) for w in paths] for paths in hist]
    masks = []
    for bits in product((0,1),repeat=6):
        ch = [i for i,x in enumerate(bits) if x]
        d = min(sum(bits[:3]),sum(bits[3:])) >= 2
        full = counts(*({tuple(w[i] for i in ch) for w in side} for side in columns))
        short = counts(*({tuple(w[i][1:3] for i in ch) for w in side} for side in columns))
        for a,b,c in (full,short):
            assert a == b and c == (0 if d else a)
        masks.append(dict(channels=ch,all_times=full,times_1_2=short))
    assert sum(not m['all_times'][2] for m in masks) == 16
    result = dict(scope='External N616 single-contact records conditional on I | J',
                  triple_order=['plus','minus','intersection'],single=single,
                  pairs=pairs,kinds=kinds,channel_masks=masks,transport_checks=checks)
    Path(__file__).with_suffix('.json').write_text(
        json.dumps(result,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print('PASS N767 | 45 pairs | 64 masks | 7776 transport checks')


if __name__ == '__main__':
    main()
