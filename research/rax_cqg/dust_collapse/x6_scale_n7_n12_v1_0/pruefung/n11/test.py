# SPDX-License-Identifier: Apache-2.0
"""N11. Independent reconstruction using only Python 3.12 standard library."""
from fractions import Fraction as R
from itertools import combinations
from pathlib import Path
from hashlib import sha256

if not __debug__:
    raise SystemExit("Run without -O")
assert sha256(Path(__file__).with_name("Plan.md").read_bytes()).hexdigest() == (
    "4b7940edf439670a148e68e5f2328b92c8a6de0ddad63285c986c96dee48e6a4")
v = range(7)
b = [1, -9, 16, -8, 0, 0]
charges = (R(1, 100), R(1, 10))
lambdas = (1, 4)
siblings = {1, 2, 3}


def show(lo, hi):
    assert lo <= hi and hi - lo < R(1, 10**24)
    d = 10**9
    return f"[{lo*d//1},{-(-hi*d//1)}]e-9"


def run(parents):
    k = len(parents)
    links = {(0, j) for j in siblings} | {(i, 4) for i in parents}
    links |= {(i, 6) for i in siblings - parents} | {(4, 5), (5, 6)}
    past = []
    for j in v:
        direct = {i for i, h in links if h == j}
        past.append(direct.union(*(past[i] for i in direct)))
    coef = {(i, j): b[sum(i in past[l] for l in past[j])] for j in v for i in past[j]}
    assert links == {p for p, c in coef.items() if c == 1}
    D = 7 - sum(coef.values())
    assert D == 8 - 7*k - b[k] - b[k+1]
    ideals = [{j for j in v if mask >> j & 1} for mask in range(128)]
    ideals = [s for s in ideals if all(past[j] <= s for j in s)]
    flow = {(i, j): R(k if i in (4, 5) else 1, 3) for i, j in links}
    for s in ideals:
        cut = sum(f for (i, j), f in flow.items() if i in s and j not in s)
        assert cut + (6 in s) == (0 in s)
    for j in v:
        incoming = sum(f for (i, h), f in flow.items() if h == j)
        outgoing = sum(f for (i, h), f in flow.items() if i == j)
        assert incoming + (j == 0) == outgoing + (j == 6)
    print("parents", sorted(parents), "ideals", len(ideals), "D", D)

    def fields(t):
        return [19 + sum(coef[i, j]*(t[j]-t[i])**2 for i in past[j]) for j in v]

    def times(x):
        return [0, 1, 1, 1, 1+x, 2, 3]

    def action(t, w):
        return D - sum(j*f for j, f in zip(w, fields(t)))/2

    # Check the polynomials at three distinct inputs.
    for x in [R(0), R(1, 2), R(1)]:
        f = fields(times(x))
        assert f[:4] == [19, 20, 20, 20]
        assert f[4] == 19 + k*x*x + b[k]*(1+x)**2
        assert f[5] == 19 + (1-x)**2 - 9*k + 4*b[k+1]
        assert f[6] == 32 - 9*(2-x)**2 + 60*k
    if k == 2:
        assert b[k] > 0
        return None
    l, h = R(0), R(1)
    assert b[k] < 0 and b[k]+k < 0
    for _ in range(100):
        x = (l+h)/2
        if fields(times(x))[4] > 0:
            l = x
        else:
            h = x
    assert fields(times(l))[4] >= 0 >= fields(times(h))[4]
    assert 0 < l < h < 1
    L = lambda x: -b[k] - (b[k]+k)*x
    deficit = lambda x: 9*(2-x) - (1-x+L(x))
    ratio = lambda x: 9*(2-x)/(1-x+L(x))
    assert deficit(h) > 0
    assert ratio(h) > 1
    print("gap", show(deficit(h), deficit(l)), "minimum spread", show(ratio(h), ratio(l)))
    out = {}
    for lam in lambdas:
        a = R(k, 3)
        corners = []
        for x in (l, h):
            t = times(x)
            z = (9*(2-x)-lam*a*(1-x))/L(x)
            assert z > 0
            u = [1, R(1, 3), R(1, 3), R(1, 3), z, lam*a, 1]
            J = [sum(((p == i)-(p == j))*c*(t[j]-t[i])*u[j]
                     for (i, j), c in coef.items()) for p in v]
            assert J[4] == 0 and sum(J) == 0
            assert J[0] == 1+b[k]*(1+x)*z+2*b[k+1]*lam*a
            assert J[6] == -(30*k-11+9*x)
            for q in charges:
                w = [q*r for r in u]
                assert 0 < w[4] < 1
                S = action(t, w)
                w[0] += 1
                assert action(t, w) - S == R(-19, 2)
                w[0] -= 1
                for p in v:
                    dt = R(1, 32)
                    plus, minus = t[:], t[:]
                    plus[p] += dt
                    minus[p] -= dt
                    assert (action(plus, w)-action(minus, w))/(2*dt) == q*J[p]
                f = fields(t)
                assert S == D-q*(39+z*f[4]+lam*a*f[5]+f[6])/2
            corners.append(z/a)
        # z is fractional linear. J0 is bounded by interval products.
        zl, zh = min(corners)*a, max(corners)*a
        fixed = 1 + 2*b[k+1]*lam*a
        j0 = fixed+b[k]*(1+h)*zh, fixed+b[k]*(1+l)*zl
        j6 = -(30*k-11+9*h), -(30*k-11+9*l)
        print("lambda", lam, "w4/q4", show(zl/a, zh/a),
              "J0/Q", show(*j0), "J6/Q", show(*j6))
        fl, fh = fields(times(l)), fields(times(h))
        out[lam] = (lam*a*fh[5]+fl[6], lam*a*fl[5]+fh[6])
    return out


data = {}
for k in (1, 2, 3):
    results = [run(set(p)) for p in combinations(sorted(siblings), k)]
    assert all(s == results[0] for s in results)
    data[k] = results[0]
assert data[2] is None
for lam in lambdas:
    A, B = data[3][lam], data[1][lam]
    dl, dh = A[0]-B[1], A[1]-B[0]
    print("lambda", lam, "delta coefficient", show(dl, dh))
    if dl > 0:
        print("switch Q", show(2/dh, 2/dl))
    elif dh < 0:
        print("no positive switch")
    else:
        print("undecided")
    for q in charges:
        lo, hi = 1-q*dh/2, 1-q*dl/2
        print("Q", q, "delta I", show(lo, hi), "k",
              1 if lo > 0 else 3 if hi < 0 else "?")
print("PASS N11 | exact checks | boundary comparison only")
