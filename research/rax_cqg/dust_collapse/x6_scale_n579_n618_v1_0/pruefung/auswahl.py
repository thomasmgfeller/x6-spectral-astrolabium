# SPDX-License-Identifier: Apache-2.0
"""N609–618. Reader-free X contacts, r = 9/5. No sampling."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kern import Order, D, L, B, A, q, r, ell, v

if not __debug__:
    raise SystemExit("Remove -O and -OO")

I = range(3)
edges = tuple(product(I, repeat=2))
layers = [frozenset(g) for k in range(10) for g in combinations(edges, k)]
perfect = [frozenset(zip(I, perm)) for perm in permutations(I)]


def counts(g, s):
    return tuple(sum(e[s] == i for e in g) for i in I)


def category(g):
    return tuple(sorted(max(counts(g, s)) for s in (0, 1)))


def local(g, available, s):
    return bool(g) and all(d <= (i in available) for i, d in enumerate(counts(g, s)))


def probability(t):
    # Independently count triples by maximal row and column occupancies.
    ref = {g: F(2 ** (9-len(g)), 3**9) for g in layers}
    size = Counter(category(g) for g in layers if len(g) == 3)
    pk = sum(w for g, w in ref.items() if len(g) == 3)
    assert pk == F(1792, 6561)
    assert size == {(1, 1): 6, (1, 2): 36, (2, 2): 36, (1, 3): 6}
    for s in (0, 1):
        assert sum(counts(g, s) == (1, 1, 1) for g in layers) == 27
    mass = {(1, 1): t, (1, 2): F(4, 7)-2*t,
            (2, 2): F(5, 14)+t, (1, 3): F(1, 14)}
    w = {g: (pk*mass[category(g)]/size[category(g)] if len(g) == 3 else p)
         for g, p in ref.items()}
    assert len(w) == 512 and min(w.values()) >= 0 and sum(w.values()) == 1
    assert (w == ref) == (t == F(1, 14))
    for s in (0, 1):
        delta = Counter()
        for g, p in w.items():
            delta[counts(g, s)] += p-ref[g]
        assert not any(delta.values())
        assert sum(p for g, p in w.items() if counts(g, s) == (1, 1, 1)) == pk*F(9, 28)
    for k in (1, 2):
        for subset in combinations(edges, k):
            assert sum(p for g, p in w.items() if g.issuperset(subset)) == F(1, 3**k)
    signal = sum(p*sum(m <= g for m in perfect) for g, p in w.items() if len(g) == 3)
    assert signal == pk*t
    # Best deterministic prediction from the left degree vector alone at K=3.
    loss = 0
    for d in product(range(4), repeat=3):
        if sum(d) != 3:
            continue
        y = [sum(p for g, p in w.items() if counts(g, 0) == d and
                 (g in perfect) == b) for b in [False, True]]
        loss += min(y)
    assert loss/pk == min(t, F(9, 28)-t)
    expected = [0]
    rows = []
    for n in (1, 2, 3):
        pk3 = [0, F(768, 6561), F(768, 6561), signal]
        probs = [pk3[k]*F(comb(n, k), comb(3, k))**2 for k in range(1, n+1)]
        for a, b in product(combinations(I, n), repeat=2):
            good = Counter()
            for g, p in w.items():
                decision = local(g, a, 0) and local(g, b, 1)
                expected_decision = bool(g) and all(i in a and j in b for i, j in g)
                expected_decision &= all(len(set(e[s] for e in g)) == len(g) for s in [0, 1])
                assert decision == expected_decision
                if decision:
                    good[len(g)] += p
            assert [good[k] for k in range(1, n+1)] == probs
        E = (1+sum(p*expected[n-k] for k, p in enumerate(probs, 1)))/sum(probs)
        expected.append(E)
        rows.append(dict(unused_per_side=n, accepted_by_size=probs, expected_remaining=E))
    assert expected[1] == expected[2] == F(19683, 256)
    assert expected[3] == F(19, 1)/(F(1536, 6561)+signal)
    return dict(t=t, conditional_111=F(9, 28), unconditioned_perfect_triple=signal,
                conditional_one_side_error=loss/pk, states=rows, expected_to_fill=37*E)


def capacity():
    assert r == F(9, 5)
    x = (r-9*q+32*ell-16*v)*F(1, 8)
    m = A+2*B(x)
    assert m.inside(43, 44) and 44 < L/8
    g = Order()
    g.stem(6)
    g.stem(6)
    g.check()
    old = g.R.copy()
    arms = [a for pin in g.pins for a in pin[1:]]
    assert all(g.t[a].inside('1.799', '1.801') for a in arms)
    report = {}
    for n in range(1, 113):
        i = (n-1) % 3
        u = g.add('X', x, [arms[i], arms[3+i]], bridge=True)
        g.check()
        assert max(g.past[u]) < 198 and (g.w[u]*L-m).zero()
        assert all(z.zero() and z.mag() < D//10**12 for z in g.R[198:])
        assert all(g.R[a] is old[a] for a in g.held + g.targets + [98, 197])
        peak = g.peak()[1]
        if n < 112:
            assert peak.mag() < 25000*D
        else:
            assert g.R[arms[0]-4].a > 25000*D
        if n == 1:
            changed = [j for j in range(198) if old[j] is not g.R[j]]
            assert changed == [a-d for a in (arms[0], arms[3]) for d in reversed(range(6))]
            inc = [m*(x-r), -9*m*(x-q), 16*m*(x-ell), -8*m*(x-v),
                   16*m*(x-ell), -8*m*(x-v)]
            report['branch'] = []
            for d, step in enumerate(inc):
                a = arms[0]-d
                assert (old[a]+step*37).mag() < 25000*D
                report['branch'].append([g.names[a], old[a].dec(), step.dec()])
        for j, a in enumerate(arms):
            times = (n + 2 - j % 3)//3
            for d, step in enumerate(inc):
                assert (g.R[a-d]-old[a-d]-step*times).zero()
        if n in [111, 112]:
            report['peak_'+str(n)] = peak.dec()
    return dict(report, x=x.dec(), m=m.dec(), limit=37, total=111)


if __name__ == '__main__':
    print(json.dumps(dict(capacity=capacity(), laws=[probability(t) for t in
                     (F(0), F(1, 14), F(2, 7))]), indent=2, default=str, sort_keys=True))
