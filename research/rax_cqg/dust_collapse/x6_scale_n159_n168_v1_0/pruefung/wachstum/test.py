# SPDX-License-Identifier: Apache-2.0
"""N165–N166. Exakte Kontrollen, nur Python-Standardbibliothek (ab 3.8)."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from math import comb, factorial, prod

if not __debug__:
    raise SystemExit("Mit aktiven Prüfaussagen starten, ohne -O und -OO.")


# P[j] ist die strikte Vergangenheit von j als Bitmenge.
def ideals(P):
    for d in range(1 << len(P)):
        if all(not (d >> i & 1) or not (p & ~d) for i, p in enumerate(P)):
            yield d


def relabel(P, perm):
    out = [0]*len(P)
    for j, d in enumerate(P):
        out[perm[j]] = sum(1 << perm[i] for i in range(len(P)) if d >> i & 1)
    return tuple(out)


@lru_cache(None)
def key(P):
    images = Counter(relabel(P, s) for s in permutations(range(len(P))))
    return min(images), images[P]


def aut_kernel(P, classes):
    ch = {d: key(P+(d,)) for d in ideals(P)}
    mult = Counter(ch.values())
    w = {d: Q(1, k[1]*(mult[k] if classes else 1)) for d, k in ch.items()}
    return {d: x/sum(w.values()) for d, x in w.items()}


def bitcount(d):
    return bin(d).count("1")


def close(P, d):
    s = d
    for i, p in enumerate(P):
        if d >> i & 1:
            s |= p
    return s


@lru_cache(None)
def lam(t, n, m):
    return sum(comb(n-m, k-m)*t[k] for k in range(m, n+1))


def csg(P, t):
    weights = Counter()
    for s in range(1 << len(P)):
        weights[close(P, s)] += t[bitcount(s)]
    z = sum(weights.values())
    assert z == lam(t, len(P), 0)
    assert set(weights) == set(ideals(P))
    for d, w in weights.items():
        nonmax = 0
        for i, p in enumerate(P):
            if d >> i & 1:
                nonmax |= p
        assert w == lam(t, bitcount(d), bitcount(d & ~nonmax))
    return {d: Q(w, z) for d, w in weights.items()}


def grow(kernel, stop):
    layer = {(): Q(1)}
    for n in range(1, stop+1):
        layer2 = {}
        for P, mass in layer.items():
            probs = kernel(P)
            assert sum(probs.values()) == 1 and min(probs.values()) > 0
            for d, q in probs.items():
                layer2[P+(d,)] = mass*q
        assert sum(layer2.values()) == 1
        layer = layer2
        groups = defaultdict(list)
        for P, mass in layer.items():
            groups[key(P)].append(mass)
        yield layer, groups


for classes in (False, True):
    kernel = lambda P: aut_kernel(P, classes)
    for layer, groups in grow(kernel, 3):
        n = len(next(iter(layer)))
        if n < 3:
            assert all(len(set(g)) == 1 for g in groups.values())
        for P in layer:
            for perm in permutations(range(n)):
                transformed = relabel(P, perm)
                for d, q in kernel(P).items():
                    # Auch Umbenennungen, die keine natürliche Nummerierung sind.
                    renamed_d = relabel(P+(d,), perm+(n,))[-1]
                    assert kernel(transformed)[renamed_d] == q
    target = [(0, 1, 0), (0, 0, 1), (0, 0, 2)]
    vals = [layer[x] for x in target]
    assert vals == [Q(4,15)]+[Q(1,10) if classes else Q(1,8)]*2
    assert len(groups) == 5 and sum(len(set(g)) > 1 for g in groups.values()) == 1
    print("N165", "Klassen" if classes else "Ideale", "Pfadgewichte", *vals)

# Statische Massen, auf die natürlichen Beschriftungen gleichmässig verteilt.
norm = sum(Q(1, k[1]) for k in groups)
chain = sum(Q(1, key(P)[1]*len(groups[key(P)])) for P in layer if P[1])/norm
assert chain == Q(11,19) != Q(2,3)
print("N165 statischer Rückschluss auf Zweierkette", chain, "statt 2/3")

for t in ((1,)*5, tuple(2**k for k in range(5)), (1,2,3,4,5)):
    for layer, groups in grow(lambda P: csg(P,t), 5):
        assert all(len(set(g)) == 1 for g in groups.values())
    assert len(layer) == 357 and len(groups) == 63
    print("N166 t", t, "| 357 natürliche Ordnungen, 63 Klassen, Pfade gleich")

# N154, in der Reihenfolge I, II, III. Basispunkte der Arme bleiben benannt.
matrices = ("00101/00220/12021/02200/10100",
            "00020/02002/00600/20020/02000",
            "00101/01030/10401/03010/10100")
profiles, counts = [], []
for M in matrices:
    data = [int(x) for x in M.replace("/", "")]
    v = sorted(15+h//5+h%5 for h, m in enumerate(data) for _ in range(m))
    assert len(v) == 18 and sum(23-a for a in v)+comb(18,2) == 225
    profiles.append(v)
    counts.append(factorial(18)//prod(factorial(m) for m in data))
assert counts == [100037089152000,138940401600,7410154752000]
assert profiles[0] == profiles[1] != profiles[2]


def masses(t):
    z = prod(lam(t,n,0) for n in range(23,41))
    return [Q(num*prod(lam(t,a,2) for a in v), z) for num,v in zip(counts,profiles)]


def next88(t):
    return Q(lam(t,21,2), lam(t,23,0))


for x,y,f in [(0,0,1),(0,14,15),(1,0,Q(21,32)),(1,Q(11,2),1)]:
    t = tuple(1 + (k == 20)*x*2**18 + (k == 21)*y*2**19 for k in range(41))
    a,b,c = masses(t)
    assert a/b == 720 and c/b == Q(160,3)*f
    if (x,y)==(0,0):
        assert next88(t) == Q(1,16)
    if (x,y)==(1,Q(11,2)):
        assert next88(t) == Q(16,2293)
    print("N166 x,y =", x, y, "| I:II:III =", 2160, 3, 160*f, "| (8,8)", next88(t))

p = Q(4,29)
t = tuple((p/(1-p))**k for k in range(41))
best = sum(masses(t))
assert best == sum(counts)*p**36*(1-p)**225
assert Q(36019,10**36) < best < Q(36020,10**36)

# Aufsteigende Anordnung der Vergangenheitsgrössen, keine Optimierung nötig.
bound = sum(num*prod(max(Q(comb(a-2,k-2),comb(n,k)) for k in range(2,a+1))
                     for n,a in enumerate(v,23)) for num,v in zip(counts,profiles))
assert best < bound < Q(391,10**31)
print("N166 N89 Maximum bei p=4/29, 3.6019e-32 < P < 3.6020e-32")
print("N166 CSG Schranke P < 3.91e-29 | Ordnung, 18 Geburten aus festem 23er-Start")
