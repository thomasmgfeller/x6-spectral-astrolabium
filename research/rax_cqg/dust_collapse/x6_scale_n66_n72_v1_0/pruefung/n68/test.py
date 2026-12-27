# SPDX-License-Identifier: Apache-2.0
"""N68. Rationale Rechnungen in Einheiten des Schrittwerts."""
from fractions import Fraction as Q
from math import sqrt

H = Q(19, 3528)
PMAX2 = Q(2445447753, 524288)
C = (1, -9, 16, -8)


class Order:
    def __init__(self, z):
        self.z = z
        self.t, self.p, self.past, self.w = [], [], [], []

    def add(self, x, parents, fixed=False):
        # Fixierung der Gewichte nur am linken Rand wie in N61.
        x = Q(x)
        past = set(parents)
        for i in parents:
            past.update(self.past[i])
        coeff = {}
        for i in past:
            assert self.t[i] < x
            n = sum(i in self.past[j] for j in past)
            if n < len(C):
                coeff[i] = C[n]
        D = sum(c*(x-self.t[i])**2 for i,c in coeff.items())
        w = Q(1,8) if fixed else (531+self.z*D)/4096
        assert 0 < w < 1
        before = sum(t*p for t,p in zip(self.t,self.p))
        p = Q(0)
        for i,c in coeff.items():
            delta = c*w*(x-self.t[i])
            self.p[i] += delta
            p -= delta
        self.t.append(x)
        self.p.append(p)
        self.past.append(past)
        self.w.append(w)
        assert sum(self.p) == 0
        assert sum(t*p for t,p in zip(self.t,self.p))-before == -w*D
        return len(self.t)-1


def fork(k, free):
    z = Q(1062,137) if free else Q(531,57)
    W = (531-19*z)/4096
    order = Order(z)
    end = None
    for t in ([-Q(5,4),0,1,2] if free else [0,1,2,3]):
        end = order.add(t, [] if end is None else [end], fixed=True)
    if free:
        end = order.add(3, [end])
        assert 3*order.w[end] == order.p[end] == k*W
    arms = [[] for _ in range(k)]
    for t in range(4,18):
        for arm in arms:
            arm.append(order.add(t, [arm[-1] if arm else end]))
            assert order.w[-1] == W
        if t >= 7:
            if free:
                assert order.p[end] == 0
            for arm in arms:
                assert all(order.p[i] == 0 for i in arm[:-4])
                assert [order.p[i] for i in arm[-4:]] == [W*v for v in (32,-16,2,1)]
            assert sum(order.p[:4]) == -k*19*W
    p2 = z/H*(19*k*W)**2
    if free:
        assert PMAX2 < p2 < k*k*PMAX2
    else:
        assert p2 == k*k*PMAX2
    print("Arme",k,"freie Gabeluhr",free,"z",z,"W",W)
    print("P²",p2,"P gerundet",f"{sqrt(p2):.9f}")
    print("p/a nach Schicht 17 in Einfügereihenfolge",*order.p)


# Frühe Gewichte mit dem Armprofil 112222, jüngste Orte zuerst.
d = Q(144,35)
kappa = H*d*d
q = 8/d


def prefix(r,s):
    x,y = 1+r,1+r+s
    D1 = 5+2*(-9*(1+q)**2+16*(1+2*q)**2-8*(1+4*q)**2)
    D1 += 4*(16*(1+q)**2-8*(1+2*q)**2)
    D2 = r*r-45*x*x+2*(16*(x+q)**2-8*(x+2*q)**2)-32*(x+q)**2
    D3 = s*s-9*(r+s)**2+80*y*y-16*(y+q)**2
    return tuple(531+kappa*D for D in (D1,D2,D3))


def check_prefix():
    assert 5+2*(-9*(1+q)+16*(1+2*q)-8*(1+4*q))+4*(16*(1+q)-8*(1+2*q)) == 0
    w1,w2,w3 = prefix(0,0)
    assert 0 < w1 < 4096 and w2 < 493 < 525 < w3
    assert 128-32*q > 0
    for r in range(3):
        for s in range(3):
            a,b,c = prefix(r,s)
            assert a == w1
            assert b == w2+kappa*((-122-64*q)*r-60*r*r)
            assert c == w3+kappa*((128-32*q)*(r+s)+55*(r+s)**2+s*s)
    print("4096 w_i bei r=s=0",w1,w2,w3)
    print("PASS | 9 rationale Stützstellen für beide quadratischen Identitäten.")


def early_fork(layer):
    # Fünf Kinder an den benachbarten Armpaaren eines Pfades.
    order = Order(kappa)
    root = order.add(-64/d, [])
    ends = []
    for _ in range(6):
        end = root
        for t in (17,32,48,56):
            end = order.add((t-64)/d, [end])
        ends.append(end)
    children = [order.add(0, [i,j]) for i,j in zip(ends, ends[1:])]
    assert all(order.p[i] == 0 and order.w[i] == Q(493,4096) for i in children)
    before = order.p[:]
    one = order.add(1, children)
    assert order.p[one] == 0
    end = order.add(2, [one])
    if layer == 4:
        end = order.add(3, [end])
    tips = [order.add(t, [end]) for t in (layer,Q(2*layer+1,2))]
    assert [w*4096 for w in order.w[one:one+3]] == list(prefix(1,1))
    frozen = children + ([one] if layer == 4 else [])
    old = [order.p[i] for i in frozen]
    order.add(layer+1, tips)
    assert [order.p[i] for i in frozen] == old
    if layer == 3:
        assert min(old) > Q(3963*2,4096)
    else:
        # R1 + 2*(y-1)/y * R_kind > 0 gilt auch ohne Kinderabschluss.
        assert order.p[one] + Q(4,3)*order.p[children[0]] > Q(3201*2,4096)
    change = [v-(before[i] if i < len(before) else 0) for i,v in enumerate(order.p)]
    assert sum(change) == 0
    print("Gabel an Schicht", layer, "Änderungen p/d", *change)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Ohne -O ausführen")
    check_prefix()
    early_fork(3)
    early_fork(4)
    for k in (1,2,3,5):
        fork(k, False)
    fork(2, True)
    print("PASS | Summen, Momente und Reaktionen in sieben Ordnungen.")
