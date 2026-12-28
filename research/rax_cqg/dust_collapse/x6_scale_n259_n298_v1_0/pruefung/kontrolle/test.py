# SPDX-License-Identifier: Apache-2.0
"""N289–293. Neue Netzwerke, Gitter und Polynomverfahren nach N255.
Vorlage: X6 Spectral Astrolabium, Thomas Gfeller, N239–258, d72eebe.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache

if not __debug__:
    raise SystemExit("Ohne -O ausführen.")

E = 10**40
X = E//64
H = E//4
V = 11302535815693234925642953702369783303949
W = 16546779384267402702929821055663844881126
U = 46956479011719660864534192950407365185382
F = 4096*137*E**2
NORM = 48*1062**2*E**4


def fmt(value, digits=9):
    i = round(value*10**digits)
    j, k = divmod(abs(i), 10**digits)
    return ('-' if i < 0 else '') + f'{j}.{k:0{digits}d}'


def lower(fun, lo, hi):
    assert fun(lo) < 0 < fun(hi)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if fun(mid) < 0:
            lo = mid
        else:
            hi = mid
    assert fun(lo) < 0 <= fun(hi)
    return lo


@lru_cache(None)
def delay(a, b):
    i, j = (10-a)*E, (10-b)*E
    u = 69*E**2//2-2*E*(i+j)
    v = 73*E**2//2-i*i-j*j-2*X*(i+j)-X*X

    def equation(y):
        w = 73*E**2//2+(y-X)**2-9*y*y+8*((i+y-E)**2+(j+y-E)**2)
        return 9*y*w-2*E*u-X*v
    return lower(equation, X, H)


def side(m):
    target = U*(137*E**2+12*U*U)
    return U if m == 6 else lower(
        lambda s: s*(137*E**2+2*m*s*s)-target, E, 11*E//2)


def experiment(k, edges, m=6, reverse=False, collect=False):
    # Umbenennung vor der Auswertung. Das Lesen erfolgt danach in Zeitordnung.
    order = {}
    fixed, targets, held, bridges = set(), set(), set(), set()

    def add(name, time, *parents):
        j = len(order)
        key = (-j if reverse else j)
        assert len(set(parents)) == len(parents)
        assert all(time-order[p][0] > E//1000 for p in parents)
        order[key] = time, name, parents
        return key

    ports = []
    for _ in range(k):
        stem = []
        for i, z in enumerate((-57*E//4, -13*E, -12*E, -11*E, -10*E)):
            c = add('C'+str(i), z, *stem[-1:])
            stem.append(c)
            held.add(c)
            if i < 4:
                fixed.add(c)
        arms = []
        for name in ('A','B'):
            arm = [stem[-1]]
            for i in range(1, 10):
                elem = add(name+str(i), (i-10)*E, arm[-1])
                arm.append(elem)
                held.add(elem)
            arms.append(arm)
        leaves = []
        for a, b in [(7,7)]*m + [(5,8),(6,6),(6,9),(8,5),(8,8),(9,6)]*2:
            e = add('e', 0, arms[0][a], arms[1][b])
            f = add('f', X, e)
            g = add('g', delay(a,b), f)
            if (a,b) == (7,7):
                leaves.append((e,g))
                targets.update((e,f,g))
            else:
                held.update((e,f,g))
        p = add('p', side(m), *(i for i,_ in leaves))
        port = [p]
        for (_,a),(_,b) in zip(leaves[::2], leaves[1::2]):
            h = add('h', H, a, b)
            layers = [add('l', W, add('k', V, h)) for _ in range(2)]
            q = add('q', 17*E//10, *layers)
            port.append(add('r', 18*E//10, q))
        ports.append(port)
    old = targets | held
    assert len(held) == 59*k and len(fixed) == 4*k and len(targets) == 3*m*k
    assert len(order) == (60+13*m//2)*k
    if collect:
        assert k >= 2 and k & (k-1) == 0 and m == 6 and not edges
        t = 471*E//100
        groups = [[add('t',t,*port) for _ in range(4)] for port in ports]
        base = set(order)
        while len(groups) > 1:
            t += E//10
            count = 1 if len(groups)==2 else 4
            groups = [[add('z',t,*a,*b) for _ in range(count)]
                      for a,b in zip(groups[::2],groups[1::2])]
        terminal = groups[0][0]
        bridges = {i for i in order if order[i][1] in ('t','z')}
        assert len(order) == 107*k-7
    elif k == 1:
        add('s', 11*E//2, *ports[0])
    else:
        assert len(set(edges)) == len(edges)
        for a,b in edges:
            assert 0 <= a < b < k
            bridges.add(add('b', 48*E//10, *ports[a], *ports[b]))
    time = {i:z for i,(z,_,_) in order.items()}
    assert len(order) <= 13700 and max(time.values())-min(time.values()) < 20*E
    past, future = {}, {}
    seq = sorted(sorted(order), key=time.get)
    for i in seq:
        parents = order[i][2]
        past[i] = set(parents).union(*(past[p] for p in parents))
        future[i] = set()
        for p in parents:
            future[p].add(i)
    for i in reversed(seq):
        future[i] = future[i].union(*(future[s] for s in future[i]))
    coefficients = {}
    affected = {i:[i] for i in order}
    for j in seq:
        coeff = []
        for i in past[j]:
            n = len(future[i] & past[j])
            if n < 4:
                coeff.append((i, (1,-9,16,-8)[n]))
                affected[i].append(j)
        coefficients[j] = coeff
        assert len(coeff) <= 64
    if collect:
        assert len(past[terminal]) == len(order)-1-40*k
        assert targets <= past[terminal] and len(held & past[terminal]) == 19*k
        assert all(len(coefficients[j]) == 8 and all(c == 1 for _,c in coefficients[j])
                   for j in order.keys()-base)
    assert max(len(coefficients[i])+len(affected[i])-1 for i in order) <= 128
    assert all(set(affected[i]) <= old for i in held)
    assert all(not (set(affected[i]) & bridges) for i in targets)

    def column(j):
        z = time[j]
        d = sum(c*(z-time[i])**2 for i,c in coefficients[j])
        weight = F//8 if j in fixed else 1062*(137*E*E//2+d)
        cost = (weight-F//8)**2-2*weight*(19*137*E*E+1062*d)
        return weight, cost

    values = [column(j) for j in order]
    assert all(min(a,F-a)*10**9 > F for a,_ in values)
    action = Q(1024*sum(b for _,b in values), F**2)

    def diff(i, columns):
        # Exakte erste Ableitung der vollständigen Wirkung aus vier Stützstellen.
        oldtime = time[i]
        numerator = 0
        for t, c in ((-2,1), (-1,-8), (1,8), (2,-1)):
            time[i] = oldtime+t*E
            numerator += c*sum(column(j)[1] for j in columns)
        time[i] = oldtime
        return numerator

    reactions = {i:diff(i, affected[i]) for i in order}
    assert sum(reactions.values()) == 0
    assert max(abs(reactions[i]) for i in targets)*10**26 < NORM
    assert all(reactions[i] == diff(i, [j for j in affected[i] if j in old]) for i in held)
    peak = max(order, key=lambda i:abs(reactions[i]))
    spectra = Counter((order[i][1],reactions[i]) for i in order)
    return action, spectra, Q(abs(reactions[peak]),NORM), order[peak][1], len(order)


def by_role(spectrum, role):
    return sorted(Q(r,NORM) for t,r in spectrum.elements() if t == role)


def path(k):
    return [(i,i+1) for i in range(k-1)]


def summary(mode, k, data):
    s, _, peak, role, n = data
    print(mode,k,n,18*k,59*k,fmt(s,8),fmt(peak),role)


print("N289 Gitter 10^-40 | ungekürzte Wirkung | Ableitungen aller Orte")
print("N290 m N S R_A4 R_A6 R_A7 Maximum Rolle")
for m in (4,6,8,10,12):
    s, spec, peak, role, n = experiment(1,[],m)
    arm = []
    for j in (4,6,7):
        a = by_role(spec,'A'+str(j))
        assert a == by_role(spec,'B'+str(j)) and len(a)==1
        arm.append(a[0])
    assert (max(map(abs,arm)) < 25000) == (m == 6)
    assert (peak < 25000) == (m == 6)
    if m == 12:
        assert 45793 < arm[-1] < 45794
    print('Basis',m,n,fmt(s,8),*(fmt(z) for z in arm),fmt(peak),role)

print("N291 Typ K N Ziele Alt S Maximum Rolle")
routes = {}
for k in (2,3,4,8,16,32,64,128):
    a = routes[k] = experiment(k, path(k))
    assert a[4] == 100*k-1 and 22324 < a[2] < 22325 and a[3] == 'A6'
    if k >= 3:
        assert a[0] == routes[2][0]+(k-2)*(routes[3][0]-routes[2][0])
        # Signierte Differenz der Häufigkeiten, auch bei fehlenden Rollen.
        hist = [routes[i][1] for i in (2,3,k)]
        for key in set().union(*hist):
            a2,a3,ak = (table[key] for table in hist)
            assert ak-a2 == (k-2)*(a3-a2)
    summary("Pfad",k,a)

print("N292 Typ K N Ziele Alt S Maximum Rolle")
ring = experiment(4, path(4)+[(0,3)])
star = experiment(4, [(0,1),(0,2),(0,3)])
assert ring[2] == routes[4][2] and star[0] == routes[4][0]
assert 30449 < star[2] < 30450 and star[3] == 'l'
l1,l2,l3 = [by_role(a[1],'l')[-1] for a in (routes[2],ring,star)]
assert l2-l1 == l3-l2 > 0 and l1<l2<25000<l3
summary("Ring",4,ring)
summary("Stern",4,star)
print("R_l bei 1 2 3 Kontakten und Zuwachs",*(fmt(z) for z in (l1,l2,l3,l2-l1)))

print("N293 Typ K N Ziele Alt S Maximum Rolle")
p6 = experiment(6,path(6))
split = experiment(6,[(0,1),(1,2),(0,2),(3,4),(4,5)])
assert p6 == split and p6 == experiment(6, list(reversed(path(6))),reverse=True)
summary("Pfad",6,p6)
summary("Dreieck+Pfad",6,split)
print("N267 Zusatzkontrolle Typ K N Ziele Alt S Maximum Rolle")
for k in (2,4,8,16,32,64,128):
    tree = experiment(k, [], collect=True)
    assert 24199 < tree[2] < 24200 and tree[3] == 'l'
    expected = Counter({-8*Q('6.858'):1})
    if k > 2:
        expected[-7*Q('6.858')] = 8
        if k > 4:
            expected[-4*Q('6.858')] = 4*(k-4)
    assert Counter(by_role(tree[1],'z')) == expected
    summary('Sammlung',k,tree)
print("PASS N289–293 | interne Kontrolle | P3 HOLD")
