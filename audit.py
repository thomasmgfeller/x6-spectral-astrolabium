# SPDX-License-Identifier: Apache-2.0
"""Second implementation of the two local existence certificates.

All decisions use integers or Fraction. The only floats are diagnostic output.
See PROOF.md for variables, residuals, derivative bounds and proof.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
import csv
import json
import math

if not __debug__:
    raise SystemExit("Assertions are required. Do not use -O or -OO.")

ROOT = Path(__file__).resolve().parent
MODEL, TARGET = json.loads((ROOT / 'p3/Modell.json').read_bytes())
ANCHORS = json.loads((ROOT / 'p3/Anker.json').read_bytes())
S = 2**21
P = {15: Q(0), 17: Q(-1, 10**14), 20: Q(1, 10**14), 22: Q(0)}
R = Q(1, 10**28)
UNIT = Q(1, 10**72)
DELTA = {k: -Q(1, 10**11) for k in ((15, 16), (16, 18), (17, 18), (18, 7))}
DELTA.update({(22, 7): Q(-89, 8), (22, 21): Q(19969, 256)})
REACTIONS = {25: ['-.15303505', '3.40154929', '.44458061'],
             26: ['-.15129794', '3.39691264', '.46230185']}
KERNEL = (1, -9, 16, -8, 0)


def graph(n):
    def read(name):
        with (ROOT / f'x6/N{n}_{name}.csv').open(newline='', encoding='ascii') as f:
            return list(csv.reader(f))
    header, *index = read('Index')
    assert header == ['topological_index', 'archive_id']
    assert all(len(row) == 2 and row[0] == str(i) for i, row in enumerate(index))
    ids = [int(row[1]) for row in index]
    assert sorted(ids) == list(range(n))

    def edges(name):
        a = read(name)
        assert len(a) == n and all(len(row) == n and set(row) <= {'0', '1'} for row in a)
        assert all(a[i][j] == '0' for j in range(n) for i in range(j, n))
        return {(ids[i], ids[j]) for i, row in enumerate(a) for j, v in enumerate(row) if v == '1'}

    order, links = edges('C'), edges('L')
    closure = set(links)
    for k in ids:
        closure.update({(i, j) for i in ids for j in ids if (i, k) in closure and (k, j) in closure})
    assert order == closure == set(map(tuple, MODEL[str(n)]['E']))
    assert len(order) == len(MODEL[str(n)]['E'])
    sizes = {(i, j): sum((i, k) in order and (k, j) in order for k in ids) for i, j in order}
    assert links == {pair for pair, size in sizes.items() if size == 0}
    bins = Counter(sizes.values())
    b4 = n - bins[0] + 9*bins[1] - 16*bins[2] + 8*bins[3]
    b3 = n - bins[0] + Q(27, 8)*bins[1] - Q(9, 4)*bins[2]
    assert (len(order), len(links), b3, b4) == {
        25: (190, 40, Q(177, 8), 46), 26: (205, 45, Q(1, 8), -48)}[n]
    assert DELTA.keys() <= order
    coeff = {pair: Q(KERNEL[min(size, 4)]) + DELTA.get(pair, 0) for pair, size in sizes.items()}
    return coeff, [bins[i] for i in range(n-1)]


def task(n):
    # All held coordinates, including archived W=2048 and K=S conventions.
    T = n - 1
    held = {0: Q(0), 1: Q(1), 2: 2 + Q(32, S), n + T: Q(1, 2**20),
            n + 7: Q(786361718748578919257229775609, 2*10**32)}
    held.update({n + i: Q(1, 8) for i in range(4)})
    for i, t in zip(P, TARGET['H']['32'], strict=True):
        held[i] = Q(t) + (P[i] + sum(P.values())) / S
        held[n+i] = Q(0)
    for i in (0, 1, 2, 3, 7, *P):
        assert held[n+i] == Q(MODEL[str(n)]['fixed'][str(n+i)])
    variables = sorted(set(range(2*n)) - held.keys())
    F = [4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, *range(23, T)]
    J = [i for i in range(n) if i not in (8, 9, 10, T)]
    assert len(F) + len(J) == len(variables) == 2*n - 17
    return held, variables, F, J


def specification(n):
    held, free, F, J = task(n)
    return dict(schema='x6.poset.v1', N=n, relation_csv=f'../x6/N{n}_C.csv',
                index_csv=f'../x6/N{n}_Index.csv', links_csv=f'../x6/N{n}_L.csv',
                coordinates='t_i at i, w_i at N+i, all using archive_id',
                held={str(i): str(held[i]) for i in sorted(held)}, variables=free,
                kernel=list(KERNEL), corrections=[[u, v, str(c)] for (u, v), c in DELTA.items()],
                F_zero=F, J_rows=J, J_012=list(map(str, map(Q, REACTIONS[n]))),
                J_p={str(i): str(v) for i, v in P.items()},
                J_springs=[[3, S, '19/6'], [7, S, '7']], J_default='0',
                open_outputs=[8, 9, 10, n-1], F_constant=19)


def irrationality(coeff, held):
    row = {i: v for (i, j), v in coeff.items() if j == 16 and v}
    assert row == {0: -8, 1: 16, 2: -9, 15: 1-Q(1, 10**11)}
    A = sum(row.values())
    B = sum(v*held[i] for i, v in row.items())
    C = 19 + sum(v*held[i]**2 for i, v in row.items())
    disc = B**2 - A*C
    assert A < 0 < B and C > 0
    assert disc == Q(53673984801073872897, 53687091200000000000)
    # A rational square with denominator coprime to 7 reduces to a square.
    def mod7(v):
        return v.numerator * pow(v.denominator, -1, 7) % 7
    assert tuple(map(mod7, (A, B, C, disc))) == (4, 4, 5, 3)
    assert mod7(disc) not in {k*k % 7 for k in range(7)}


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True) if x and y)


def inverse(a):
    """Fraction-free elimination with pivoting. Check B*A=I over Q afterwards."""
    n = len(a)
    d = math.lcm(*(v.denominator for row in a for v in row))
    m = [[int(v*d) for v in row] + [int(i == j) for j in range(n)] for i, row in enumerate(a)]
    last = 1
    for j in range(n):
        pivot = next(i for i in range(j, n) if m[i][j])
        m[j], m[pivot] = m[pivot], m[j]
        row = m[j]
        for i, r in enumerate(m):
            if i == j:
                continue
            numer = [x*row[j] - y*r[j] for x, y in zip(r, row, strict=True)]
            assert all(x % last == 0 for x in numer)
            m[i] = [x // last for x in numer]
        last = row[j]
    assert last and all(m[i][j] == (last if i == j else 0) for i in range(n) for j in range(n))
    result = [[Q(x*d, last) for x in row[n:]] for row in m]
    for i, row in enumerate(result):
        for j, col in enumerate(zip(*a, strict=True)):
            assert dot(row, col) == int(i == j)
    return result


def equations(n, x, coeff, free, F, J):
    """Analytic Jacobian and entrywise absolute Hessian-sum bounds on free variables."""
    residual, jac, H = [], [], []
    targets = dict(enumerate(map(Q, REACTIONS[n]))) | P
    for square, t in [(True, i) for i in F] + [(False, i) for i in J]:
        value = Q(19) if square else -targets.get(t, Q(0))
        deriv = dict.fromkeys(x, Q(0))
        hbound = Q(0)
        if not square and t in (3, 7):
            value -= S * (x[t] - (Q(19, 6) if t == 3 else 7))
            deriv[t] -= S
        for (u, v), c in coeff.items():
            if (square and t != v) or (not square and t not in (u, v)):
                continue
            a = c if square or t == u else -c
            dt = x[v] - x[u]
            w = dt if square else x[n+v]  # destination weight
            value += a*dt*w
            deriv[v] += a*w
            deriv[u] -= a*w
            if square:
                deriv[v] += a*dt
                deriv[u] -= a*dt
            else:
                deriv[n+v] += a*dt
            dv = int(u in free) + int(v in free)
            dw = dv if square else int(n+v in free)
            hbound += 2*abs(a)*dv*dw
        jac.append([deriv[j] for j in free])
        residual.append(value)
        H.append(hbound)
    return residual, jac, H


def symmetry(n, coeff, held, F, J, x):
    # Each automorphism preserves the number of strict predecessors and successors.
    # Event 3 is fixed and distinguishes the only false candidate pair (6,16).
    classes = defaultdict(list)
    for k in range(n):
        classes[sum(j == k for i, j in coeff), sum(i == k for i, j in coeff)].append(k)
    candidates = sorted(tuple(v) for v in classes.values() if len(v) > 1)
    assert candidates == [(4, 5), (6, 16), (17, 20)] + ([(23, 24)] if n == 26 else [])
    assert (3, 6) in coeff and (3, 16) not in coeff
    # The remaining disjoint swaps generate the full group of the bare order.
    pairs = [(4, 5), (17, 20)] + ([(23, 24)] if n == 26 else [])
    for i, j in pairs:
        swap = {i: j, j: i, n+i: n+j, n+j: n+i}
        def s(k):
            return swap.get(k, k)
        moved = {(s(u), s(v)): c for (u, v), c in coeff.items()}
        assert moved.keys() == coeff.keys()
        if i == 17:
            assert moved != coeff and P[i] != P[j] and held[i] != held[j]
            continue
        assert moved == coeff and {s(k): v for k, v in held.items()} == held
        assert {s(k) for k in F} == set(F) and {s(k) for k in J} == set(J)
        assert not set(swap).intersection({0, 1, 2, 3, 7, *P})
        assert {s(k): v for k, v in x.items()} == x


def verify(anchor):
    n = anchor['N']
    coeff, bins = graph(n)
    held, free, F, J = task(n)
    assert specification(n) == json.loads((ROOT / f'inputs/N{n}.json').read_bytes())
    irrationality(coeff, held)
    assert free == anchor['variables'] and len(free) == len(anchor['center72'])
    assert list(map(Q, anchor['J'])) == list(map(Q, REACTIONS[n]))
    assert all(type(v) is int for v in anchor['center72'])
    x = held | {i: v*UNIT for i, v in zip(free, anchor['center72'], strict=True)}
    symmetry(n, coeff, held, F, J, x)
    f, D, H = equations(n, x, coeff, free, F, J)
    assert any(f)  # The rational centre itself is not a root.
    inv = inverse(D)
    eta = max(abs(dot(row, f)) for row in inv)
    q = R * max(dot(list(map(abs, row)), H) for row in inv)
    gap = min(x[j]-x[i]-2*R for i, j in coeff)
    slack = min(min(x[n+i], 1-x[n+i])-R for i in range(n) if i not in P)
    assert q < Q(7, 10**6) and eta < Q(1, 10**71) and eta + q*R < R
    assert gap > Q(9, 100) and slack > Q(9, 10**8)
    # A posteriori bound for every coordinate. Strictly inside the rounding cell.
    error = eta / (1-q)
    bound = Q(474 if n == 25 else 490, 10**75)
    assert error < bound < UNIT/2
    print(f'N{n} PASS  dim={len(free)}  eta~{float(eta):.10g}  q~{float(q):.10g}'
          f'  error<{474 if n == 25 else 490}e-75  rounded places=72')
    return x, dict(N=n, histogram=bins, order_automorphisms=4 if n == 25 else 8,
                   marked_automorphisms=2 if n == 25 else 4, variables=free, center72=list(map(str, anchor['center72'])),
                   radius=str(R), error_upper_strict=str(bound), nonzero_residual_inf=str(max(map(abs, f))),
                   eta=str(eta), q=str(q), error_estimate=str(error), gap_lower=str(gap), slack_lower=str(slack))


def audit():
    assert [v['N'] for v in ANCHORS] == [25, 26]
    (a, first), (b, second) = map(verify, ANCHORS)
    assert b[21] - a[21] - 2*R > Q(127, 10**6)
    assert max(abs(Q(x)-Q(y)) for x, y in zip(*REACTIONS.values(), strict=True)) == Q('0.01772124')
    print('PASS  irrational t16, symmetry controls, two distinct boundary triples.')
    return [first, second]


if __name__ == '__main__':
    audit()
