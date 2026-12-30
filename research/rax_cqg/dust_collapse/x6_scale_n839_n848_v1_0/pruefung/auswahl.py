# SPDX-License-Identifier: Apache-2.0
"""N842. Fixed input slots and covariant transport. No clock data."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from math import comb
import json


def tables():
    """Place three A, B and C right tips in the nine fixed left slots."""
    slots = tuple(range(9))
    out = set()
    for a in combinations(slots, 3):
        for b in combinations([i for i in slots if i not in a], 3):
            out.add(tuple(sorted((i//3, 0 if i in a else 1 if i in b else 2)
                                 for i in slots)))
    return out


def test(edges, extra):
    if any(i == extra[0] or j == extra[1] for i,j in edges):
        return -1
    return sum(len(set(side)) == 1 for side in zip(*edges))


def run():
    matrices = tables()
    cc = (2, 2)
    picks = list(combinations(range(9), 3))
    assert len(matrices) == 55 and len(picks) == 84
    counts = Counter()
    slot_classes = defaultdict(set)
    cc_counts = Counter(m.count(cc) for m in matrices)
    assert cc_counts == {0:20, 1:19, 2:12, 3:4}
    assert sum(comb(3+k, 3)*v for k,v in cc_counts.items()) == 296
    tests = {}
    for m in matrices:
        tests[m] = {}
        for slots in picks:
            selected = [m[i] for i in slots]
            value = test(selected, cc)
            counts[value] += 1
            tests[m][slots] = value
            slot_classes[slots].add(value)
    assert counts == {-1:4324, 0:232, 1:48, 2:16}
    actions = 0
    perms = list(permutations(range(3)))
    for p,q,swap in product(perms,perms,(False,True)):
        def move(edge):
            i,j = edge
            return (q[j],p[i]) if swap else (p[i],q[j])
        mapped = set()
        for m in matrices:
            image = tuple(map(move,m))
            canonical = tuple(sorted(image))
            mapped.add(canonical)
            # Stable sort preserves all copies, even if the same cell occurs three times.
            ranking = sorted(range(9), key=image.__getitem__)
            index = [ranking.index(i) for i in range(9)]
            assert all(canonical[index[i]] == image[i] for i in range(9))
            extra = move(cc)
            classes = {}
            for triple,result in tests[m].items():
                translated = tuple(sorted(index[i] for i in triple))
                assert test([canonical[j] for j in translated], extra) == result
                classes[translated] = result
            assert len(classes)==84
        assert mapped == matrices
        actions += 1
    assert actions==72
    # The same chosen input positions with both truth values, outside the pilot orbit.
    left = ((0,0),(0,0),(0,2),(1,1),(1,1),(1,2),(2,0),(2,1),(2,2))
    right = tuple(sorted((0 if i==0 else 3-i,j) for i,j in left))
    witness = (0,1,3)
    assert [tests[m][witness] for m in (left,right)] == [0,1]
    for m in (left,right):
        assert m.count(cc)==1
        assert sum(comb(n,2) for n in Counter(m).values())==2
        assert sorted(Counter(m[i] for i in witness).values())==[1,2]
    group = Counter((0 in g, 1 in g) for g in slot_classes.values())
    return dict(tables=len(matrices), counts={str(k):n for k,n in counts.items()},
                actions=actions, transported=actions*sum(counts.values()),
                slot_support_0_1={str(int(x))+str(int(y)):group[x,y]
                                 for x,y in product([False,True],repeat=2)},
                slots=list(witness), inputs=[list(map(list,m)) for m in (left,right)])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    print(json.dumps(run(), sort_keys=True))
