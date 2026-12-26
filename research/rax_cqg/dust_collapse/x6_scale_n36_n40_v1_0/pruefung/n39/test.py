# SPDX-License-Identifier: Apache-2.0
"""N39. All reactions in units of h, F in units of h²."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from subprocess import check_output
from sys import executable

if not __debug__:
    raise SystemExit("assertions required")
root = Path(__file__).resolve().parent
control = check_output([executable, "-IBS", "test.py"], cwd=root/"n26")
assert control.splitlines() == (root/"n26/Lauf.txt").read_bytes().splitlines()
print(control.decode().strip())

C = (1, -9, 16, -8)
ARMS = ((0, 17, 32, 48, 56), (0, 8, 17, 32, 48, 56))
OLD = (Q(1, 8),)*10
CLOCK = ARMS[0]+ARMS[1][1:]
PARENT = (None, 0, 1, 2, 3, 0, 5, 6, 7, 8)
HALF = Q(1, 2)


def direction(arm):
    # Unit change of new aggregate, back-substitute the old reactions.
    t = arm + (64,)
    def edge(i, j):
        return C[j-i-1]*(t[j]-t[i]) if j-i <= 4 else 0
    d = {len(arm): Q(1)}
    diag = []
    for i in range(len(arm)-1, 0, -1):
        s = sum(edge(k, i) for k in range(i))
        assert s != 0
        diag.append(s)
        d[i] = sum(edge(i, j)*x for j, x in d.items())/s
    print("diag", diag[::-1])
    return tuple(d[i] for i in range(1, len(arm)))


def fields(w, a=0, b=0, A=0, B=0):
    # Count intermediates from tree paths. No back-substitution here.
    parent = PARENT + (4,)*a + (9,)*b
    if a+b:
        w = w + (A/a,)*a + (B/b,)*b
    t = CLOCK + (64,)*(a+b)
    J = [Q(0) for _ in w]
    F = [3528 for _ in w]
    D = len(w)
    profile = []
    for j, v in enumerate(w):
        i, depth = parent[j], 0
        while i is not None:
            c = C[depth] if depth < 4 else 0
            D -= c
            z = t[j]-t[i]
            F[j] += c*z*z
            J[i] += c*v*z
            J[j] -= c*v*z
            depth += 1
            i = parent[i]
        if j >= 10:
            profile.append(depth)
    assert all(0 < v < 1 for v in w)
    assert not any(J[10:]+F[10:]) and sum(J) == 0
    assert profile == [5]*a+[6]*b
    return J[:10], D, -sum(x*y for x, y in zip(w, F))*Q(19, 7056)


da, db = map(direction, ARMS)
r, s = sum(db), -sum(da)
assert r and s
vec = (Q(0),) + tuple(v*r for v in da) + tuple(v*s for v in db)
unit = max(map(abs, vec+(r, s)))
assert not sum(vec) and sum(vec[1:5])
load = [0, -94, 128, -36, 2, 0, -94, 128, -36, 2]
target = [x+y for x, y in zip(fields(OLD)[0], load)]
sums = []
for k in (-1, 0, 1):
    w = tuple(old+k*d/(16*unit) for old, d in zip(OLD, vec))
    assert sum(w) == sum(OLD) and w[0] == OLD[0]
    ref, D, I = fields(w)
    A, B = ((target[i]-ref[i])/8 for i in (4, 9))
    assert A == Q(1, 4)+k*r/(16*unit) and B == Q(1, 4)+k*s/(16*unit)
    assert (fields(w, 1, 2, Q(1, 4), Q(1, 4))[0] == target) == (k == 0)
    # A and B recovered from the old data, no fit per partition.
    for m in range(2, 9):
        signatures = set()
        for a in range(1, m):
            b = m-a
            assert fields(w, a, b, A, B) == (target, D+m, I)
            parents = [4]*a+[9]*b
            for h in range(m+10):
                perm = {i:(h-i)%(m+10) for i in range(m+10)}
                inv = {v:i for i, v in perm.items()}
                rel = {perm[i]:perm[j] for i, j in enumerate(PARENT + tuple(parents)) if j is not None}
                tips = set(rel)-set(rel.values())
                assert sorted(inv[rel[v]] for v in tips) == parents
                t = {perm[i]:v for i,v in enumerate(CLOCK+(64,)*m)}
                weights = {perm[i]:v for i,v in enumerate(w+(A/a,)*a+(B/b,)*b)}
                reactions = dict.fromkeys(t, Q(0))
                for j in rel:
                    i, F = j, 3528
                    for c in C:
                        if i not in rel:
                            break
                        i = rel[i]
                        F += c*(t[j]-t[i])**2
                        f = weights[j]*c*(t[j]-t[i])
                        reactions[i] += f
                        reactions[j] -= f
                    assert j not in tips or F == 0
                assert [reactions[perm[i]] for i in range(10+m)] == target+[0]*m
            signatures.add(tuple(parents))
        assert len(signatures) == m-1
    p = sum(w[1:5])/sum(w[1:])
    sums.append(p)
    print("k", k, "A", A, "B", B, "pA", p, "partitions", 28)
assert len(set(sums)) == 3
print("TV weight rule", abs(sums[2]-sums[0]), "TV fair", 0)

# First layer only. Additional model charge, not a term in the action.
checks = 0
for a, b in ((1, 2), (2, 1)):
    parent = PARENT + (4,)*a+(9,)*b
    cuts = [set()]
    for j, i in enumerate(parent):
        cuts += [p | {j} for p in cuts if i is None or i in p]
    for x, q in product((Q(1, 4), HALF, Q(3, 4)), (Q(1), Q(1, 7))):
        u, v = x*q, (1-x)*q
        flow = [q]+[u]*4+[v]*5+[u/a]*a+[v/b]*b
        if q == 1:
            assert (fields(OLD, a, b, u/2, v/2)[0] == target) == (x == HALF)
        for cut in cuts:
            out = sum(flow[j] for j, i in enumerate(parent) if i in cut and j not in cut)
            assert out + sum(flow[j] for j in cut if j >= 10) == q*(0 in cut)
            checks += 1
    # N35 discriminant criterion at 64h.
    for mask in product((0, 1), repeat=3):
        if not any(mask):
            continue
        rows = [(64, 1)]*sum(mask)
        for arm, n in zip(ARMS, (sum(mask[:a]), sum(mask[a:]))):
            if n:
                rows.extend(zip(reversed(arm), C[n:]))
        alpha = sum(c for t, c in rows)
        beta = sum(c*t for t, c in rows)
        gamma = 3528+sum(c*t*t for t, c in rows)
        if alpha:
            assert alpha*gamma != beta**2 or beta/Q(alpha) <= 64
        else:
            assert beta or gamma
print("cuts", checks, "free second births 0/14")
for law, tv, gap in ((lambda x: HALF, 0, None), (lambda x: x, HALF, 0),
                     (lambda x: 3*x*x-2*x**3, Q(11, 16), Q(2, 9))):
    assert abs(law(Q(3, 4))-law(Q(1, 4))) == tv
    if gap is not None:
        assert law(Q(2, 3))-2*law(Q(1, 3)) == gap
    print("TV", tv, "gap", gap)
print("PASS N39 | reduced boundary test | P3 HOLD")
