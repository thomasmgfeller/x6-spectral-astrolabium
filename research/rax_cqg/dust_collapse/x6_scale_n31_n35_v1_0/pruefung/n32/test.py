# SPDX-License-Identifier: Apache-2.0
"""N32. Rational checks with t=h*u and r=J/h."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256

if not __debug__:
    raise SystemExit("Bitte ohne -O starten")
assert sha256(Path(__file__).with_name("Plan.md").read_bytes()).hexdigest() == (
    "50dfd46ca7bfa561b7cb8768041e4399f7fe5124a433c7ea3b46587a345f5a91")
H = Q(19, 3528)  # h squared
B = (1, -9, 16, -8)
P = (None, 0, 1, 2, 3, 0, 5, 6, 7, 8)
U = (0, 17, 32, 48, 56, 8, 17, 32, 48, 56)
W = (Q(1, 8),) * len(P)
ARM = (-94, 128, -36, 2)
LOAD = (0,) + ARM + (0,) + ARM


def field(par, u, w):
    past = []
    for j, i in enumerate(par):
        if i is not None:
            assert i < j and u[i] < u[j]
        past.append(set() if i is None else past[i] | {i})
    d, f, r = len(par), [19]*len(par), [Q(0)]*len(par)
    for j, lower in enumerate(past):
        for i in lower:
            n = sum(i in past[z] for z in lower)
            c = B[n] if n < len(B) else 0
            diff = u[j]-u[i]
            d -= c
            f[j] += H*c*diff**2
            r[i] += w[j]*c*diff
            r[j] -= w[j]*c*diff
    val = -sum(a*b for a, b in zip(w, f))/2
    assert sum(r) == 0
    assert H*sum(x*y for x, y in zip(r, u)) == 19*sum(w)+2*val
    return d, val, f, r, past


def transport(par):
    kids = [[j for j, k in enumerate(par) if k == i] for i in range(len(par))]
    q = [Q(1)]
    for i in par[1:]:
        q.append(q[i]/len(kids[i]))
    assert sum(q[len(P):]) == 1
    assert q[4] == q[9] == Q(1, 2)
    # Every ideal either excludes the next node, or admits it after its parent.
    cuts = [frozenset()]
    for j, i in enumerate(par):
        cuts += [s | {j} for s in cuts if i is None or i in s]
    for s in cuts:
        kept = sum(q[i] for i in s if not kids[i])
        out = sum(q[j] for j, i in enumerate(par) if i in s and j not in s)
        assert out + kept == int(0 in s)
    # Erase the final transmission on the last link at the prefix cut.
    assert sum(q[len(P):-1]) < 1
    return len(cuts)


def change(xs, i, amount):
    return xs[:i]+(xs[i]+amount,)+xs[i+1:]


d0, val0, f0, r0, _ = field(P, U, W)
print("Präfix D =", d0, "Staubterm =", val0, "Lastmoment =", H*sum(x*y for x, y in zip(U, LOAD)))
assert H*sum(x*y for x, y in zip(U, LOAD)) == Q(19, 2)
count = cases = 0
for m in range(2, 9):
    signatures = set()
    cuts = 0
    for a in range(1, m):
        b = m-a
        par = P+(4,)*a+(9,)*b
        u = U+(64,)*m
        w = W+(Q(1, 4*a),)*a+(Q(1, 4*b),)*b
        d, val, f, r, past = field(par, u, w)
        n = len(P)
        assert d == d0+m and val == val0
        assert f[:n] == f0 and not any(f[n:]) and not any(r[n:])
        expected = [x+y for x, y in zip(r0, LOAD)]
        assert r[:n] == expected and r[:n] != r0
        signatures.add(tuple(sorted(len(s) for s in past[n:])))
        size = transport(par)
        assert size == 1+(4+2**a)*(5+2**b)
        cuts += size
        for uu, ww in [(change(u, n, 1), w), (u, change(w, n, Q(1, 32)))]:
            _, same, ff, rr, _ = field(par, uu, ww)
            assert same == val and not any(ff[n:]) and not any(rr[n:])
            assert rr[:n] != expected
        _, _, ff, rr, _ = field(par, change(u, 4, 1), w)
        assert ff[n] != 0 and rr[n] != 0
        cases += 1
    count += cuts
    assert len(signatures) == m-1
    print(f"m={m} Ordnungen={len(signatures)} D={d0+m} Ideale={cuts}")
print(f"Fälle={cases} Ideale={count} Lastfehler={2*cases} Feldfehler={cases} Stromfehler={cases} erkannt")
print("PASS N32 | gleicher alter Rand und Wirkungswert bei festem m | reduzierter Staubsektor | P3 HOLD")
