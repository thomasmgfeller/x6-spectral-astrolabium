# SPDX-License-Identifier: Apache-2.0
"""Independent N128 check: exact closed-loop matrix, commands perfectly shared."""
from fractions import Fraction as Q
if not __debug__:
    raise RuntimeError("Use python3 -IBS test.py")


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def dot(v, w):
    return sum(x*y for x, y in zip(v, w) if x and y)


def product(A, B):
    cols = list(zip(*B))
    return [[dot(row, col) for col in cols] for row in A]


def matrix(a):
    # w(j) = x(j+4). S_j contains w[j-1:j-15:-1] and u[j-1:j-7:-1].
    d = a[::-1] + a[1:]
    F = [[Q(-v,d[0]) for v in d[1:]]] + eye(8)[:-1]
    g = Q(128, d[0])
    rows = [eye(8)[0]]
    for _ in range(7):
        rows.extend(product([rows[-1]], F))
    # Solve scalar predicted-position constraint for u_j.
    K = [0]*6 + [-v/g for v in rows[7]] + [-row[0] for row in rows[1:7]]
    J = eye(20)
    first = [v + g*k for v, k in zip(F[0] + [0]*12, K)]
    A = [first] + J[:13] + [K] + J[14:19]
    return A, [g] + [0]*19


def check(sign, a, floors):
    A, B = matrix(a)
    assert len(A) == 20 and all(len(row) == 20 for row in A)
    power = eye(20)
    x, u = [], []
    for n in range(21):
        x.append(dot(power[0], B))
        u.append(dot(power[14], B))
        if n == 19:
            assert any(any(row) for row in power)
        if n == 20:
            assert not any(any(row) for row in power)
        power = product(A, power)
    assert [i for i,v in enumerate(x) if v] == list(range(7))
    assert [i for i,v in enumerate(u) if v] == list(range(7,15))
    cost = dot(u, u)
    peak = max(map(abs, u))
    assert [int(peak),int(cost)] == floors
    print("sector",sign,"| nilpotency index 20 | w 0..6, x 4..10 | u 7..14")
    print("floor(10^6 * peak |u|)",int(10**6*peak))
    print("floor(10^6 * sum u^2)",int(10**6*cost))
    return x, u


xp, up = check(1, [310600,-8261,80682,-154481,-73240], [1371,3843211])
xm, um = check(-1, [318216,-14105,82980,-136431,219720], [1,11])
# Physical-arm coordinates, unit impulse on arm A alone.
ua = [(p+m)/Q(2) for p,m in zip(up,um)]
ub = [(p-m)/Q(2) for p,m in zip(up,um)]
combined = dot(ua,ua)+dot(ub,ub)
assert 2*combined == dot(up,up)+dot(um,um)
print("unit A, zero B | floor(10^6 * combined cost)", int(10**6*combined))
print("PASS N128 | linear active loop | shared commands, exact arithmetic")
