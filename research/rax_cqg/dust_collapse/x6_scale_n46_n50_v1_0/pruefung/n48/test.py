# SPDX-License-Identifier: Apache-2.0
"""N48: complete conditional sample space for the six N45 arms."""
from itertools import combinations, permutations
from math import comb, factorial
from fractions import Fraction as Q

V = tuple(range(6))
E = tuple(combinations(V, 2))
B = tuple(1 << i for i in range(len(E)))
N = 9
inc = [sum(bit for bit, edge in zip(B, E) if v in edge) for v in V]


def bits(s):
    while s:
        b = s & -s
        yield b
        s ^= b


def pair(b):
    return E[b.bit_length()-1]


def edges(s):
    return ','.join('%d%d' % pair(b) for b in bits(s))


def graph(es):
    return sum(B[E.index(tuple(sorted(e)))] for e in es)


def rename(s, p):
    return graph((p[u], p[v]) for u, v in map(pair, bits(s)))


def degrees(s):
    return tuple((s & m).bit_count() for m in inc)


def wedges_closed(s):
    return sum(s & tri == tri for tri in triangles)


triangles = {graph(combinations(t, 2)) for t in combinations(V, 3)}
K = graph((u, v) for u in V[:3] for v in V[3:])
P = graph([(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3),
           (0, 3), (1, 4), (2, 5)])
orbits = [{rename(s, p) for p in permutations(V)} for s in (K, P)]
all_end = {sum(es) for es in combinations(B, N) if degrees(sum(es)) == (3,)*6}
assert not orbits[0] & orbits[1] and set.union(*orbits) == all_end
assert [set(map(wedges_closed, orb)) for orb in orbits] == [{0}, {2}]
sizes = tuple(map(len, orbits))
print('end K P', *sizes, 'stabilizers', *(factorial(6)//z for z in sizes))
C = {}
for j, orb in enumerate(orbits):
    for g in orb:
        s = g
        while True:
            C.setdefault(s, [0, 0])[j] += 1
            if not s:
                break
            s = (s-1) & g

layers = [sorted(s for s in C if s.bit_count() == k) for k in range(N+1)]
gens = [(1, 0, 2, 3, 4, 5), (1, 2, 3, 4, 5, 0)]
out = {s: [b for b in B if not b & s and s | b in C] for s in C}
for s, c in C.items():
    for p in gens:
        assert c == C[rename(s, p)]
    for j in (0, 1):
        assert sum(C[s | b][j] for b in out[s]) == (N - s.bit_count())*c[j]
print('nodes', len(C), 'arcs', sum(map(len, out.values())))
print('k K-only P-only both total TV(L,U) paths')
L = {s: Q(a+b, len(all_end)) for s, (a, b) in C.items()}
U = {s: (Q(a, sizes[0])+Q(b, sizes[1]))/2 for s, (a, b) in C.items()}
paths = {0: 1}
TV = []
for k, layer in enumerate(layers):
    div = comb(N, k)
    assert sum(L[s] for s in layer) == sum(U[s] for s in layer) == div
    tv = sum(abs(L[s]-U[s]) for s in layer)/(2*div)
    TV.append(tv)
    bins = [sum((a > 0, b > 0) == form for a, b in (C[s] for s in layer))
            for form in [(True, False), (False, True), (True, True)]]
    print(k, *bins, len(layer), tv, sum(paths[s] for s in layer))
    for s in layer:
        assert paths[s] == factorial(k)
        for b in out[s]:
            paths[s | b] = paths.get(s | b, 0) + paths[s]
assert sum(paths[s] for s in all_end) == factorial(N)*len(all_end)
print('first distinction', next(k for k, v in enumerate(TV) if v))
# Dynamic induction: if every path to s has the same product, each arc
# gives just one candidate product at its destination. Verify all incoming.
for name, M in [('L', L), ('U', U)]:
    product = {0: Q(1)}
    for k, layer in enumerate(layers):
        for s in layer:
            assert product[s] == M[s]/(comb(N, k)*factorial(k))
            total = Q(0)
            for b in out[s]:
                t = s | b
                q = M[t]/(M[s]*(N-k))
                assert q > 0
                total += q
                assert product.setdefault(t, product[s]*q) == product[s]*q
            assert total == int(k < N)
    pk, pp = [sum(M[g] for g in orb) for orb in orbits]
    triple = sum(M[t] for t in triangles)/comb(N, 3)
    assert triple == sum(M[g]*wedges_closed(g) for g in all_end)/comb(N, 3)
    print(name, 'K P triangle', pk, pp, triple)
assert TV[-1] > 0


def witness():
    for layer in layers[:-1]:
        for s in layer:
            d = degrees(s)
            def sig(b):
                return sorted(d[v] for v in pair(b))
            for x in out[s]:
                for y in B:
                    if not s & y and s | y not in C and sig(y) == sig(x):
                        print('degree witness', edges(s), sig(x),
                              'yes', edges(x), C[s | x], 'no', edges(y))
                        return True
    return False


def diamond():
    for layer in layers[:-2]:
        for s in layer:
            for x, y in combinations(out[s], 2):
                if s | x | y in C and len(out[s | x]) != len(out[s | y]):
                    print('uniform viable fails', edges(s), edges(x), edges(y),
                          Q(1, len(out[s])*len(out[s | x])),
                          Q(1, len(out[s])*len(out[s | y])))
                    return True
    return False


assert witness() and diamond()
print('PASS N48 | two conditional measures | no autonomous law inferred')
