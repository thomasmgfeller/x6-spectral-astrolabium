# SPDX-License-Identifier: Apache-2.0
"""N89–90. All numerical checks use integers and rational arithmetic."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial as fac

assert __debug__


def law(order, p):
    """Map a complete past to its probability by summing raw Bernoulli choices."""
    n = len(order)
    out = defaultdict(Q)
    for mask in range(1 << n):
        selected = frozenset(i for i in order if (mask >> i) & 1)
        past = selected.union(*(order[i] for i in selected))
        out[past] += p**len(selected) * (1-p)**(n-len(selected))
    assert sum(out.values()) == 1
    for past, value in out.items():
        parents = past.difference(*(order[i] for i in past))
        assert value == p**len(parents) * (1-p)**(n-len(past))
    return out


def rename(order, perm):
    return {perm[i]: frozenset(perm[j] for j in past)
            for i, past in order.items()}


for p in (Q(1, 2), Q(1, 3)):
    layer = [({}, Q(1))]
    for n in range(5):
        update = []
        for order, prob in layer:
            options = law(order, p)
            for perm in permutations(range(n)):
                target = {frozenset(perm[i] for i in past): value
                          for past, value in options.items()}
                assert law(rename(order, perm), p) == target
            for past, value in options.items():
                update.append(({**order, n: past}, prob * value))
        assert sum(prob for order, prob in update) == 1
        layer = update
    assert len(layer) == 357
    orbits = {}
    for order, prob in layer:
        # A canonical description over arbitrary permutations, not just natural ones.
        key = min(tuple(tuple(sorted(t[i])) for i in range(5))
                  for t in (rename(order, perm) for perm in permutations(range(5))))
        assert orbits.setdefault(key, prob) == prob
    assert len(orbits) == 63
    print('p', p, '| 357 natural orders, 63 shapes | normalized, covariant')


def generate(idx, sizes, nonrelations=0, multiplicity=1):
    """Every word of 4 copies per arm. Multiplicity is the product of free choices."""
    if sum(sizes) == 4*len(sizes):
        yield idx, nonrelations, multiplicity
        return
    for i, count in enumerate(sizes):
        if count < 4:
            new = sizes.copy()
            new[i] += 1
            yield from generate(idx + (i,), new, nonrelations + len(idx) - count,
                                multiplicity * (4-count))


weights = []
for m in (1, 2, 3):
    words = set()
    total = 0
    for letters, unc, mult in generate((), [0]*m):
        canon = {name:i for i, name in enumerate(dict.fromkeys(letters))}
        words.add(tuple(canon[i] for i in letters))
        assert unc == 16*comb(m, 2)
        assert mult == fac(4)**m
        total += 1
    assert total * mult == fac(4*m)
    assert total == len(words) * fac(m)
    assert len(words) == (1, 35, 5775)[m-1]
    weight = Q(len(words), 2**(4*m+16*comb(m, 2)))
    weights.append(weight)
    print(m, 'arms |', total, 'named interleavings |', len(words), 'orders | W', weight)
pm = [w/sum(weights) for w in weights]
assert sum(pm) == 1
mean = sum(m*prob for m, prob in enumerate(pm, 1))
assert 1 < mean < Q(100004, 100000)
r2 = 35 * Q(1, 5)**4 * Q(4, 5)**16
r3 = 5775 * Q(1, 7)**8 * Q(6, 7)**48
assert r3 < Q(1, 10**6) and r2+2*r3 < Q(16, 10000)
print('p 1/2 | P(fork)', sum(weights)/3, '| E[M|fork]', mean)


def reaction(m, u):
    # Reconstruct the N86 reaction from one trunk and m independent arms.
    root = 3 + u
    c = [1, -9, 16, -8]
    def data(t, past):
        ds = [t - a for a in past[-4:][::-1]]
        w = Q(137, 2) + sum(k*d*d for k, d in zip(c, ds))
        return w, sum(k*d for k, d in zip(c, ds))
    past = [Q(-5, 4), 0, 1, 2]
    w, gradient = data(root, past)
    value = -w*gradient
    past.append(root)
    for j in range(4):
        wj, _ = data(4+j, past)
        value += m*c[j]*(4+j-root)*wj
        past.append(4+j)
    return value


for m in (1, 2, 3):
    for z in (-1, 0, Q(1, 3), 1):
        assert reaction(m, z) == 99-18*z-m*(Q(99, 2)+7306*z-3561*z*z+402*z**3)
    a, b = Q(-1, 100), Q(1, 100)
    for _ in range(50):
        mid = (a+b)/2
        if reaction(m, mid) > 0:
            a = mid
        else:
            b = mid
    assert reaction(m, a) > 0 >= reaction(m, b)
    if m == 1:
        u1low = a
    if m == 2:
        assert b == 0
    if m == 3:
        u3high = b
    print('m', m, '| u times 10^9 in', a*10**9//1, 'to', b*10**9//1 + 1)
assert (u1low-u3high)/2 > Q(45, 10000)
print('PASS N89-90 | worst absolute error > 0.0045 for a common prefix value')
