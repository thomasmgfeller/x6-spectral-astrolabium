# SPDX-License-Identifier: Apache-2.0
"""N171–N173. Analytische Kontaktkarten und rationale Einschliessungen."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter

x, d, D, L = Q(1,64), Q(1,512), Q(1,1024), Q(1,64)
z = Q(1062,137)
vel = (Q(99,100), Q(1), Q(101,100))
assert max(vel)*d/3 < D  # auch bei maximaler Kompression, pi > 3
assert max(vel)*22/7/d < 1626  # Kraft an der Wand, pi < 22/7


def run(h, v, reflected):
    # Flächenabstände zu Beginn: x, h. Äussere Anschläge mit Abstand L.
    start = [Q(0), D+x, 2*D+x+h]
    walls = {-1: -L, 1: start[2]+L}
    q = start[:]
    p = [v, Q(0), Q(0)]
    t = recoil = Q(0)
    hits = []
    i = 0
    for step in range(6 if reflected else 2):
        u = p[i]
        sign = 1 if u > 0 else -1
        j = i + sign
        wall = j not in range(3)
        gap = sign*(walls[sign]-q[i]) if wall else sign*(q[j]-q[i])-D
        assert gap > 0
        t += gap/v
        q[i] += sign*gap
        hits.append(t)
        assert p.count(Q(0)) == 2 and abs(u) == v
        if wall:
            # Nach einer halben Schwingung wieder am Kontaktpunkt.
            p[i] = -u
            recoil += 2*u
        else:
            # Kontakt über die Dauer d. Beide Massen rücken gleich weit vor.
            q[i] += u*d/2
            q[j] += u*d/2
            p[i], p[j] = p[j], p[i]
            i = j
        t += d
        assert q[0] >= walls[-1] and q[2] <= walls[1]
        assert min(q[k+1]-q[k] for k in range(2)) >= D
        assert sum(p)+recoil == v and sum(w*w/2 for w in p) == v*v/2
    if reflected:
        assert i == 0 and p == [v,0,0] and recoil == 0
        assert q[0] == -L
        t += L/v
        q[0] += L
        assert q == start
        assert t == 2*hits[2]+2*d+2*L/v
    else:
        assert p == [0,0,v] and recoil == 0
    return hits, t


def weights(a,b,r,s):
    U = Q(69,2)-2*(a+b)
    V = Q(73,2)-a*a-b*b-2*(a+b)*r-r*r
    W = Q(73,2)+(s-r)**2-9*s*s+8*((a+s-1)**2+(b+s-1)**2)
    return U,V,W


def residue(a,b,r,s):
    U,V,W = weights(a,b,r,s)
    assert 0 < min(U,V,W) and max(U,V,W)*z < 4096
    return 2*U+r*V-9*s*W


def cost(w):
    return 16-1024*(z*w/4096)**2


signs = Counter()
costs = Counter()
pairs = 0
distances, periods, errors, first = [], [], [], []
for a,b in product(range(1,6), repeat=2):
    if a*a+b*b >= Q(73,2):
        continue
    pairs += 1
    lo,hi = x,Q(1,4)
    for _ in range(56):
        m = (lo+hi)/2
        if residue(a,b,x,m)>0:
            lo = m
        else:
            hi = m
    assert residue(a,b,x,lo)>0 >= residue(a,b,x,hi)
    assert hi-lo < Q(1,2**58)
    # h unbekannt bis auf ein enges Intervall. Laufzeiten sind affin in h.
    for v in vel:
        ends = []
        for s in (lo,hi):
            h = s-x-d/2
            assert h > v*d/2 and L>v*d/2
            distances.append(h)
            hits, t = run(h,v,True)
            assert hits[:2] == run(h,v,False)[0]
            assert hits[:2] == [x/v, (s-d/2)/v + d/2]
            r, g = hits[:2]
            assert 0 < r < g < Q(1,4)
            assert 16*g-2*r+16*(a+b-2) > 0
            ends.append(residue(a,b,r,g))
            if v == 1:
                periods.append(t)
        assert ends[0]>ends[1]
        if v == 1:
            assert ends[0]>0>=ends[1]
        else:
            assert (ends[1]>0 if v>1 else ends[0]<0)
            signs[v] += 1
            errors.extend(map(abs,ends))
    _,V,Wlo = weights(a,b,x,lo)
    _,_,Whi = weights(a,b,x,hi)
    first.append(cost(V))
    for k,extra in [('g',0),('f+g',cost(V))]:
        limits = (cost(Whi)+extra,cost(Wlo)+extra)
        assert limits[0]*limits[1]>0
        costs[k,limits[0]>0]+=1

assert pairs == 22 and min(first)>11
assert sum(signs.values()) == 44
def bounds(values):
    n=10**6
    return f'[{min(values)*n//1}, {-((-max(values)*n)//1)}] / {n}'
print('N171 | Paare',pairs,'| Spalt h in',bounds(distances))
print('N172 | v=1 | Zielzeiten eingeschlossen | Periode in',bounds(periods))
print('N172 | v=99/100 B<0',signs[vel[0]],'| v=101/100 B>0',signs[vel[-1]],'| Betrag B in',bounds(errors))
print('N173 | Auslauf und Rücklauf je',pairs*len(vel)*2,'Randläufe | Impuls- und Energiefehler 0')
print('N173 | Lf* in',bounds(first),'| Lg* positiv/negativ',costs['g',True],costs['g',False],
      '| Summe positiv/negativ',costs['f+g',True],costs['f+g',False])
print('PASS N171–N173 | Kontakte im Zusatzgerät | Kopplung an die X6-Wirkung NOT_RUN')
