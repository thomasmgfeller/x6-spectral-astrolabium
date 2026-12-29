# SPDX-License-Identifier: Apache-2.0
"""N784–785. Unmarked endpoints including I, counted from two finite experiments."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
import json

if not __debug__:
    raise SystemExit('Run without -O')

BRANCHES = range(3)
PERMS = tuple(permutations(BRANCHES))


def images():
    for rows, cols in product(PERMS, repeat=2):
        yield tuple(3*i+j for i in rows for j in cols)
        yield tuple(3*j+i for i in rows for j in cols)


ACTIONS = tuple(images())
assert len(set(ACTIONS)) == len(ACTIONS) == 72


def endpoint(extra):
    m = [int(i % 4 == 0) for i in range(9)]  # I remains in the data, unmarked
    for a, b in extra:
        m[3*a+b] += 1
    for i in BRANCHES:
        assert sum(m[3*i:3*i+3]) == sum(m[i::3]) == 3
    word = ''.join(map(str, m))
    return min(''.join(word[i] for i in indices) for indices in ACTIONS)


def collisions(word):
    return sum(int(c)*(int(c)-1)//2 for c in word)


def main():
    x = Counter(endpoint((*enumerate(a), *enumerate(b))) for a, b in product(PERMS, repeat=2))
    c = Counter(endpoint((i//2, j//2) for i, j in enumerate(perm))
                for perm in permutations(range(6)))
    assert sum(x.values()) == 36 and sum(c.values()) == 720
    assert x.keys() == c.keys()
    assert (x['1'*9], c['1'*9]) == (2, 64)
    assert Fraction(sum(n*collisions(k) for k, n in x.items()), 36) == 3
    assert Fraction(sum(n*collisions(k) for k, n in c.items()), 720) == Fraction(13, 5)
    data = [[k, x[k], c[k]] for k in sorted(x)]
    assert sum(abs(Fraction(u, 36)-Fraction(v, 720)) for _, u, v in data)/2 == Fraction(1, 10)
    print(json.dumps(data, indent=2))


if __name__ == '__main__':
    main()
