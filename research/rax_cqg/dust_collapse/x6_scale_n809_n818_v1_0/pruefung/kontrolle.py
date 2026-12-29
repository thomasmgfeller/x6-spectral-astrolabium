# SPDX-License-Identifier: Apache-2.0
"""N810–812. Independent reconstruction with exact rational midpoint data."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
import json

R = F('1.8')
Q = F('1.7')
V = F('1.13025358156932349256429537023698')
E = F('1.65467793842674027029298210556638')
L = F(280576, 531)
delta = F(1, 10000)
pins = range(6)
cells = list(product(range(3), range(3, 6)))
perms = list(permutations(range(3)))


def contact(a, b, moving):
    # Reconstruct the quadratic in t from its values at 0, +1 and -1.
    def quadratic(t, x, y):
        times = [R+x, R+y, Q, Q, E, E, E, E, V, V, V, V]
        cs = [1]*2 + [-9]*2 + [16]*4 + [-8]*4
        return F(137, 2) + sum(c*(t-s)**2 for c, s in zip(cs, times, strict=True))
    x, y = (a, b) if moving else (0, 0)
    p, u, v = (quadratic(t, x, y) for t in (0, 1, -1))
    assert u+v-2*p == 32
    t = (v-u)/(2*(u+v-2*p))
    mass = quadratic(t, a, b)
    def action(w):
        return 1024*(w-F(1, 8))**2 - w*(19+F(1062, 137)*(mass-F(137, 2)))/2
    constant, plus, minus = (action(F(w)) for w in (0, 1, -1))
    w = (minus-plus)/(2*(plus+minus-2*constant))
    assert 0 < w < 1 and L*w == mass
    return t, w, L**2*action(w)/4096, mass*(t-R-a)


def decimal(z):
    n = round(z*10**15)
    return ('-' if n < 0 else '') + str(abs(n)//10**15) + '.' + str(abs(n)%10**15).zfill(15)


def numeric(moving):
    # Exact derivative extraction by interpolation on 0, ..., 4.
    table = {(i, j): contact(i*delta, j*delta, moving)
             for i, j in product(range(5), repeat=2)}
    weights = [F(n, 12)/delta for n in (-25, 48, -36, 16, -3)]
    assert all(sum(w*(i*delta)**p for i, w in enumerate(weights)) == (p == 1)
               for p in range(5))
    gamma = sum(weights[i]*weights[j]*r[2] for (i, j), r in table.items())
    assert gamma == sum(w*table[0, j][3] for j, w in enumerate(weights))
    t, w = table[0, 0][:2]
    assert gamma == moving*L*w/16-2*(t-R)**2
    assert F('1.18297402') < gamma < F('1.18297403') if moving else gamma < 0
    derivatives = [sum(a*table[i, 0][coord] for i, a in enumerate(weights)) for coord in (0, 1)]
    assert derivatives == [F(moving, 16), -2*(t-R)/L]
    assert all(table[i, j][:3] == table[j, i][:3] for i, j in table)
    shift = [(table[0, 0], 0), (table[1, 0], 1), (table[1, 1], 2)]
    values = [(u-t, v-w) for (u, v, _, _), k in shift]
    assert len(set(values)) == 3
    for k, (dt, dw) in enumerate(values):
        assert dt == moving*k*delta/16
        assert L*dw == -2*(t-R)*k*delta+k*delta**2-moving*(k*delta)**2/16
    return (dict(gamma=decimal(gamma), base=[decimal(t), decimal(w)],
                 partial=[decimal(x) for x in derivatives],
                 shift=[[decimal(y) for y in x] for x in values]), gamma)


def matrices():
    out = set()
    for rounds in product(perms, repeat=3):
        out.add(tuple(sum(p[i]+3 == j for p in rounds) for i, j in cells))
    # An independent exhaustive set of integer row triples checks completeness.
    rows = [r for r in product(range(4), repeat=3) if sum(r) == 3]
    assert out == {a+b+c for a, b, c in product(rows, repeat=3)
                   if all(i+j+k == 3 for i, j, k in zip(a, b, c))}
    return sorted(out)


def stem(offset):
    # Use the parent diagram alone. All indices are local until the final shift.
    parents = []
    def add(*ps):
        parents.append(ps)
        return len(parents)-1
    end = add()
    for _ in range(4):
        end = add(end)
    arms = []
    for _ in range(2):
        arm = [end]
        for _ in range(9):
            arm.append(add(arm[-1]))
        arms.append(arm)
    def triple(i, j):
        e = add(arms[0][10-i], arms[1][10-j])
        return e, add(add(e))
    for i, j in [(5,2),(4,4),(4,1),(2,5),(2,2),(1,4)]*2:
        triple(i, j)
    roots, gs = zip(*(triple(3, 3) for _ in range(6)))
    tips = []
    for i in (0, 2, 4):
        h = add(gs[i], gs[i+1])
        tips.append(add(add(add(add(h)), add(add(h)))))
    add(*roots)
    assert len(parents) == 99
    return [tuple(p+offset for p in ps) for ps in parents], [r+offset for r in tips]


def geometry(edges):
    ls, left = stem(0)
    rs, right = stem(99)
    ends = left+right
    parents = ls+rs+[(ends[i], ends[j]) for i, j in edges]
    cones = []
    for v, ps in enumerate(parents):
        cones.append({v}.union(*(cones[p] for p in ps)))
    x = set(range(198, 207))
    assert Counter(len(c & x) for c in cones) == {0:198, 1:9}
    assert all(len(c) == 65 for c in cones[198:])
    assert all(cones[u].isdisjoint(x) for u in ends)
    overlap = Counter(len(a & b) for a, b in combinations(cones[198:], 2))
    future = [set() for _ in cones]
    for j, c in enumerate(cones):
        for i in c:
            future[i].add(j)
    hist = Counter(len(future[i] & c)-2 for j, c in enumerate(cones) for i in c if i != j)
    assert sum(hist.values()) == 4282
    assert [hist[i] for i in range(4)] == [272, 312, 364, 338]
    assert 207-hist[0]+9*hist[1]-16*hist[2]+8*hist[3] == -377
    return overlap, hist


def main():
    if not __debug__:
        raise SystemExit("Run without -O")
    response, gammas = {}, []
    for moving, mode in enumerate(('fixed', 'stationary')):
        response[mode], g = numeric(moving)
        gammas.append(g)
    tests = [frozenset(), frozenset(pins)] + [frozenset([i]) for i in pins] + [frozenset(e) for e in cells]
    mats = matrices()
    assert len(mats) == 55
    cases, transported, qsum = 0, 0, 0
    counts, double = Counter(), Counter()
    histograms = set()
    for m in mats:
        edges = [e for e, n in zip(cells, m) for _ in range(n)]
        overlap, hist = geometry(edges)
        histograms.add(tuple(sorted(hist.items())))
        d = sum(1 for a, b in combinations(edges, 2) if a == b)
        assert overlap == Counter({38:18+d, 51:18-2*d, 64:d})
        counts[d] += 1
        # Mixed Hessian consists of contact terms. Assemble from each term.
        for g in gammas:
            G = {e: F() for e in cells}
            for e in edges:
                G[e] += g
            assert list(G.values()) == [g*n for n in m]
            assert sum(z*z for z in G.values()) == (9+2*d)*g*g
        qsum += sum(n*n for n in m)
        # Hit count indexes an injective (dt, dw) lookup for both constraints.
        def hits(pair, p):
            return sum(v in p for v in pair)
        responses = [tuple(hits(e, p) for e in edges) for p in tests]
        assert responses[:2] == [(0,)*9, (2,)*9]
        for p, out in zip(tests, responses):
            if len(p) == 1:
                assert Counter(out) == {0:6, 1:3}
            if len(p) == 2:
                both = out.count(2)
                assert both == m[cells.index(tuple(sorted(p)))]
                assert out.count(0) == 3+both and out.count(1) == 6-2*both
                double[both] += 1
            cases += 1
        for a, b, swap in product(perms, perms, (False, True)):
            perm = tuple(i+3*swap for i in a)+tuple(j+3*(not swap) for j in b)
            moved = [tuple(sorted((perm[i], perm[j]))) for i, j in edges]
            assert tuple(moved.count(e) for e in cells) in mats
            for p, out in zip(tests, responses):
                transfer = {perm[v] for v in p}
                assert tuple(hits(e, transfer) for e in moved) == out
                transported += 1
    assert len(histograms) == 1
    assert sum(k*k*n for k, n in double.items()) == qsum
    print(json.dumps(dict(response=response, matrices=len(mats), by_D=dict(counts),
                          bilateral_double=dict(double), sum_squares=qsum, probes=cases,
                          transported=transported, shared_receivers=0),
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
