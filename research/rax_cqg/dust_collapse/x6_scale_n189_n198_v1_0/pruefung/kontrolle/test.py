# SPDX-License-Identifier: Apache-2.0
"""N198. Independent polynomial evaluations on the order; standard library only."""
from fractions import Fraction as Q
from itertools import product


class B:
    def __init__(self, a, b=None):
        self.a, self.b = (a.a, a.b) if isinstance(a, B) else (Q(a), Q(a if b is None else b))
        assert self.a <= self.b

    def __add__(self, other):
        other = B(other)
        return B(self.a+other.a, self.b+other.b)

    __radd__ = __add__

    def __neg__(self):
        return B(-self.b, -self.a)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        other = B(other)
        p = [a*b for a, b in product((self.a, self.b), (other.a, other.b))]
        return B(min(p), max(p))

    __rmul__ = __mul__

    def mid(self):
        return (self.a+self.b)/2

    def norm(self):
        return max(abs(self.a), abs(self.b))

    def __str__(self):
        a, b = self.a*10**12//1, -(-self.b*10**12//1)
        assert b-a <= 2
        return f'[{a},{b}]'


z = Q(1062, 137)
T, pred, links, counts = {}, {}, {}, {}


def add(j, time, *parents):
    assert j not in T
    T[j] = time
    assert all(p not in pred[q] for p in parents for q in parents)
    pred[j] = set(parents).union(*(pred[p] for p in parents))
    links[j] = {}
    for i in sorted(pred[j]):
        n = sum(i in pred[m] for m in pred[j])
        if n < 4:
            links[j][i] = (1, -9, 16, -8)[n]


def measure(j):
    value = 531/z
    for i, c in links[j].items():
        d = T[j]-T[i]
        value += c*d*d
    return value


def stencil(f, direction, second=False):
    """Exact on polynomials through degree four. Probe spacing 1."""
    saved = {j: T[j] for j in direction}
    total = 0
    for i, weight in enumerate((-1,16,-30,16,-1) if second else (1,-8,0,8,-1)):
        if weight:
            for j, a in direction.items():
                T[j] = saved[j] + (i-2)*a
            total += weight*f()
    T.update(saved)
    return total*Q(1,12)


def reaction(direction, second=False):
    if isinstance(direction, str):
        direction = {direction: 1}
    affected = [j for j in links if j not in fixed and
                (j in direction or direction.keys() & links[j].keys())]

    def energy():
        mm = {j: measure(j) for j in affected}
        return -sum(counts.get(j,1)*m*m for j,m in mm.items())*Q(1,4)

    return stencil(energy, direction, second)


def admissible():
    for j in T:
        assert all(B(T[i]).b < B(T[j]).a for i in pred[j])
        if j not in fixed:
            m = B(measure(j))
            assert 0 < m.a <= m.b < 4096/z


print("N198 | Intervalle in 10^-12 | Zeiten ab 13")
for j, t in enumerate((Q(-5,4), 0, 1, 2, 3)):
    add("T"+str(j), t, *(("T"+str(j-1),) if j else ()))
fixed = {"T0", "T1", "T2", "T3"}
for arm in "AB":
    for i in range(1,10):
        add(arm+str(i), 3+i, arm+str(i-1) if i > 1 else "T4")
x, t = Q(1,64), Q(1,4)
for i, row in enumerate(("00020","02002","00600","20020","02000"), 5):
    for j, count in enumerate(row, 5):
        for l in range(int(count)):
            e, f, g = [p+str(i)+str(j)+str(l) for p in "efg"]
            add(e, 13, "A"+str(i), "B"+str(j))
            add(f, 13+x, e)
            add(g, 13+t, f)
            if not l:
                a, b = x, t
                for _ in range(168):
                    u = (a+b)/2
                    T[g] = 13+u
                    if reaction(e) > 0:
                        a = u
                    else:
                        b = u
                for u, sign in ((a, 1), (b, -1)):
                    T[g] = 13+u
                    assert sign*reaction(e) > 0
                y = B(a,b)
                print("y", i, j, y)
            T[g] = 13+y
assert len(T) == 77
admissible()
for e in T:
    if e.startswith("e"):
        r = reaction(e)
        assert r.a <= 0 <= r.b and r.norm() < Q(1,10**40)

branches = (("e770","f770","g770"),("e771","f771","g771"))
for stage in (77,78):
    if stage == 78:
        add("h", 13+t, "g770", "g771")
        assert len(pred["h"]) == 25
        print("H", measure("h"))
    for arm in branches:
        E, F, G = [reaction(i) for i in arm]
        D = 3*E+2*F+G
        print(stage, arm[0], E, F, G, D)
        assert D.b < (-3127 if stage == 77 else -2571)
admissible()
# Every descendant of h with d elements strictly in between sees the
# same target layers as the tip of this comparison chain at depth d+1.
tip = "h"
for d in range(4):
    q = "q"+str(d)
    add(q, 14+d, tip)
    for arm in branches:
        c = [links[q].get(i,0)*w for i,w in zip(arm, (3,2,1))]
        slope = sum(c)
        at_t = B(sum(a*(T["h"]-T[i]) for a,i in zip(c,arm)))
        assert (slope <= 0 and at_t.b < 0) if d < 3 else not any(c)
        print("N187", d, arm[0], "Steigung", slope, "Wert bei t", at_t)
    tip = q
for d in reversed(range(4)):
    q = "q"+str(d)
    for data in (links, pred, T):
        del data[q]
old = tuple(T)
base = {j: B(reaction(j)) for j in old if j not in fixed}
add("k", 15, "h")
add("p", 15, "e770", "e771")
add("l", 16, "k")
assert len(T) == 81
for j in ("k","p","l"):
    print("c", j, *sorted(links[j].items()))

# Fix the symmetric pair. No load formulas used to solve the three equations.
groups = (("k",), ("p",), ("l",))
I = range(3)


def system(offsets):
    T.update({j: 13+offsets[i] for i, group in enumerate(groups) for j in group})
    F = [reaction(j) for j in branches[0]]
    J = [[stencil(lambda: reaction(j), dict.fromkeys(group, 1)) for group in groups] for j in branches[0]]
    return F, J


def inv(M):
    A = [[x.mid() for x in row] + [Q(i==j) for j in I] for i, row in enumerate(M)]
    for i in I:
        pivot = A[i][i]
        assert pivot
        A[i] = [x/pivot for x in A[i]]
        for j in I:
            if j != i:
                A[j] = [x-y*A[j][i] for x,y in zip(A[j], A[i])]
    return [row[3:] for row in A]


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def certify(seed):
    coords = [group[0] for group in groups]
    center = list(map(Q,seed))
    for _ in range(5):
        F, J = system(center)
        C = inv(J)
        center = [round(center[i]-dot(C[i],F).mid(), 44) for i in I]
    F, J = system(center)
    C = inv(J)
    r = Q(1,10**32)
    box = [B(a-r, a+r) for a in center]
    _, Jbox = system(box)
    for i in I:
        eta = dot(C[i],F).norm()
        q = sum((int(i==j)-dot(C[i],col)).norm() for j,col in enumerate(zip(*Jbox)))
        assert eta < r/100 and q < Q(1,100)
        print("Mitte", coords[i], int(center[i]*10**44), "/10^44")
        print(coords[i], box[i], "M", measure(coords[i]), "eta/r,q < 1/100")
    admissible()
    return box


box = certify(("2.38","2.50","2.53"))
assert t < box[0].a < box[0].b < box[1].a < box[1].b < box[2].a
for arm in branches:
    for j in arm:
        R = reaction(j)
        assert R.a <= 0 <= R.b and R.norm() < Q(1,10**23)
        print("81", j, R, "Hdiag", reaction({j: 1}, True))
for sign in (1, -1):
    f2 = reaction({"f770":1, "f771":sign}, True)
    print("Hff", sign, f2)
    assert f2.b < -13000 if sign == 1 else f2.a > 780
changed = set()
delta = []
for j in T:
    if j in fixed:
        continue
    R = B(reaction(j))
    d = R-base.get(j,0)
    delta.append(d)
    if d.a*d.b > 0:
        changed.add(j)
        print("Aenderung", j, d, "Endwert", R)
    else:
        assert d.norm() < Q(1,10**20)
assert changed == set("hkpl") | set(sum(branches,())) | {"A6","A7","B6","B7"}
assert sum(delta).norm() < Q(1,10**20)
print("Summe der Aenderungen", sum(delta))

# The next two independent examples each start at the same stage 78.
for j in "lpk":
    for data in (links, pred, T):
        del data[j]
add("gg", 13+Q(5,4), "g770", "g771")
admissible()
for arm in branches:
    E, F, G = [reaction(i) for i in arm]
    D = 3*E+2*F+G
    print("79 gg", arm[0], E,F,G,D)
    assert D.a > 1090 and G.b < 0
for data in (links, pred, T):
    del data["gg"]

# Equal incomparable leaves contribute identical summands to the action.
for j, n, parents in (("ee",122,("e770","e771")),
                      ("f0",12,("f770",)), ("0f",12,("f771",)),
                      ("fg",1,("f770","g771")), ("gf",1,("g770","f771"))):
    add(j, 14, *parents)
    counts[j] = n
    print("c", j, n, *sorted(links[j].items()))
groups = (("ee",), ("f0","0f"), ("fg","gf"))
box = certify(("3.40","4.29","44.42"))
assert t < box[0].a < box[0].b < box[1].a < box[1].b < box[2].a
assert len(old)+sum(counts.values()) == 226
for arm in branches:
    for j in arm:
        R = reaction(j)
        assert R.a <= 0 <= R.b and R.norm() < Q(1,10**23)
        print("226", j, R)
for j in ("A6","A7","B6","B7","h"):
    print("226 Aenderung", j, reaction(j)-base[j])
for j, n in counts.items():
    print("226 je Ort", j, reaction(j)*Q(1,n))

# A different class: arbitrary old parents, one birth in each alternative.
for j in tuple(counts):
    for data in (links, pred, T, counts):
        del data[j]
assert tuple(T) == old
fill = ("e580","e581","e850","e851","e880","e881")
columns = []
for j, offset, parents in (
    ("Zg", 500, ("g770","g771","f772","f773")),
    ("Zf", 2000, fill+("e772","e773","f770","f771","g774")),
    ("Ze", 2000, fill+("e770","e771","f772","f773","g774")),
    ("Z0", 1, ("g772","g773"))):
    add(j, 13+offset, *parents)
    admissible()
    assert all(q[0] in "efg" for q in links[j])
    print("Schichten", j, *sorted(links[j].items()))
    responses = [[B(reaction(i))-base[i] for i in arm] for arm in branches]
    for r1, r2 in zip(*responses):
        assert r1.a == r2.a and r1.b == r2.b
    print("N198", j, "M", B(measure(j)), "Delta", *responses[0])
    columns.append(responses[0])
    for data in (links, pred, T):
        del data[j]


def ratio(a,b):
    assert b.a > 0
    return a*B(1/b.b, 1/b.a)


# Zf does not follow either g. Ze follows neither f nor g. Z0
# has no target ancestors. The 3×3 system is triangular.
cg,cf,ce,c0 = columns
E,F,G = [base[j] for j in branches[0]]
a = ratio(-G,cg[2])
b = ratio(-F-a*cg[1],cf[1])
c = ratio(-E-a*cg[0]-b*cf[0],ce[0])
weights = (a,b,c,1-a-b-c)
assert all(0 < w.a <= w.b < 1 for w in weights)
for i, r in enumerate((E,F,G)):
    m = r+sum(w*col[i] for w,col in zip(weights, columns))
    assert m.a <= 0 <= m.b and m.norm() < Q(1,10**20)
print("N198 Mischung Zg Zf Ze Z0", *weights)
