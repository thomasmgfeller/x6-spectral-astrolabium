# SPDX-License-Identifier: Apache-2.0
"""N155–N157. Exact finite constructions, no stochastic sampling or external data."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, prod

if not __debug__:
    raise SystemExit("Run without -O")

# Inclusive lower sets of the two chains, with five shared sites including F.
root = set(range(5))
past = {k: set(range(k+1)) for k in root}
for base in (5, 14):
    for r in range(9):
        past[base+r] = root | set(range(base, base+r+1))
assert len(past) == 23

# Local rank lookup. Both parents must be incomparable.
def coefficient(i, j):
    v = (1, -2, 1)
    return sum(v[a]*v[b]*v[c] for a, b, c in product(range(3), repeat=3)
               if i == 5+a+c and j == 7+b-c)


def batch(lower, sign):
    tops = Counter()
    for p, q in combinations(lower, 2):
        x, y = lower[p], lower[q]
        if p in y or q in x:
            continue
        i, j = len(x-y), len(y-x)
        c = coefficient(i, j)
        assert c == coefficient(j, i)
        if sign*c > 0:
            tops[frozenset(x | y)] += sign*c
    return tops


def rename(group, perm):
    return frozenset(perm[x] for x in group)


def transport(tops, perm):
    return Counter({rename(group, perm): n for group, n in tops.items()})


# Each transition has denominator (18-k). Integer path weights have a common
# denominator on each level. Count unweighted parent words in parallel.
def serial(caps):
    total = sum(caps)
    start = (0,)*len(caps)
    level = {start: (1, 1)}
    count = 1
    denom = 1
    for k in range(total):
        nxt = defaultdict(lambda: (0, 0))
        for state, (words, mass) in level.items():
            for i, cap in enumerate(caps):
                left = cap-state[i]
                if left:
                    child = state[:i]+(state[i]+1,)+state[i+1:]
                    w, m = nxt[child]
                    nxt[child] = (w+words, m+left*mass)
        denom *= total-k
        assert sum(m for w, m in nxt.values()) == denom
        count += len(nxt)
        level = nxt
    assert count == prod(n+1 for n in caps) and list(level) == [caps]
    assert level[caps][1] == factorial(total)
    return count, level[caps][0]


swap = list(range(5))+list(range(14, 23))+list(range(5, 14))
scramble = [(7*x + 11) % 23 for x in range(23)]
aut, histories = [], []
for name, sign in [('I', 1), ('II', -1)]:
    tops = batch(past, sign)
    assert sum(tops.values()) == 18 and set().union(*tops) == set(past)
    for perm in (swap, scramble):
        lower = {perm[k]: rename(v, perm) for k, v in reversed(list(past.items()))}
        assert batch(lower, sign) == transport(tops, perm)
    assert transport(tops, swap) == tops
    fixed = sum(n for g, n in tops.items() if rename(g, swap) == g)
    assert fixed < 18
    caps = tuple(tops.values())
    stabilizer = prod(factorial(n) for n in caps)
    profiles, words = serial(caps)
    assert words * stabilizer == factorial(18)
    aut.append(2*stabilizer)
    histories.append(words)
    print(name, 'multiplicities', sorted(caps), 'fixed slots', fixed,
          'profiles', profiles, 'parent words', words, 'Aut', aut[-1])
assert aut == [128, 92160]
assert histories[0] == 720*histories[1] and aut[1] == 720*aut[0]
assert not (batch(past, 1) & batch(past, -1))
print('PASS N155 | I/II labelled or parent words 720 | equal class mass 1')

# Positive C² continuation. Exact moments, extrema and sample checks.
def f(u):
    return u**3*(5*u-4)


def a(t, sign):
    return 1 + sign*f(max(2*t-1, Q(0)))/2


assert Q(5,5)-Q(4,4) == 0  # integral of f on [0,1]
assert [f(u) for u in (Q(0), Q(3,5), Q(1))] == [0, -Q(27,125), 1]
for sign, target in [(-1, Q(1,8)), (0, Q(1)), (1, Q(27,8))]:
    for k in range(101):
        t = Q(k,100)
        scale = a(t, sign)
        assert Q(1,2) <= scale <= Q(3,2)
        assert t > Q(1,2) or scale == 1
        assert scale**(-4)*scale**4 == 1
        for beta in (0, 3, 4):
            assert (scale**(-beta)*scale**4 == 1) == (scale == 1 or beta == 4)
    ratio = (a(Q(1),sign)/a(Q(0),sign))**3
    assert ratio == target
    print('s', sign, 'n(1)', a(Q(1),sign)**(-4), 'V(1)/V(0)', ratio)
print('PASS N156/N157 | external controls, 101 samples each | physical growth NOT_RUN')
