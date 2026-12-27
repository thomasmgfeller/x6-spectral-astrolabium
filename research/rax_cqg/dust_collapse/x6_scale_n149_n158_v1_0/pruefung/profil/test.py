# SPDX-License-Identifier: Apache-2.0
"""Independent N158 check by congruences, multisets and residual bounds."""
from itertools import combinations_with_replacement
from math import factorial, prod

if not __debug__:
    raise SystemExit('Run without -O')

ranks = range(5, 10)
target = dict(zip(ranks, (82, 172, 270, 188, 98)))
size, moment, rows = {}, {}, {}
for i, r in target.items():
    lo, hi = 4*i+9, 4*i+25
    n, = [k for k in range((r+hi-1)//hi, r//lo+1) if (r-k) % 4 == 0]
    size[i] = n
    moment[i] = (r - n*(4*i+17))//4
    rows[i] = [tuple(word.count(j) for j in ranks)
               for word in combinations_with_replacement(ranks, n)
               if sum(word) == moment[i]+7*n]
print('size', list(size.values()), 'centred', list(moment.values()))
assert sum(size.values()) == 18

# Choose rows from 9 down to 5. For each column, entries left after row i
# have ranks between 5 and i-1. No row-column exchange symmetry is imposed.
levels = [1]
states = [((), tuple(size.values()), tuple(moment.values()))]
for i in reversed(ranks):
    children = []
    for M, counts, moments in states:
        for row in rows[i]:
            c = tuple(x-y for x, y in zip(counts, row))
            m = tuple(x-(i-7)*y for x, y in zip(moments, row))
            if all(n >= 0 and -2*n <= t <= (i-8)*n for n, t in zip(c, m)):
                children.append(((row,)+M, c, m))
    states = children
    levels.append(len(states))
print('prefixes rows 9..5', levels)
assert len(states) == 3
for M, c, m in sorted(states, key=lambda t: t[0][3][3]):
    assert not any(c+m)
    assert M == tuple(zip(*M))
    assert all(sum((4*(i+j)-11)*M[i-5][j-5] for j in ranks) == target[i]
               for i in ranks)
    aut = 2*prod(factorial(x) for row in M for x in row)
    print('M88', M[3][3], 'Aut', aut, '/'.join(''.join(map(str, row)) for row in M))
assert {M[3][3] for M, _, _ in states} == {0, 1, 2}
print('PASS N158 | 18 tips forced | 3 profiles')
