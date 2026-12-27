# SPDX-License-Identifier: Apache-2.0
"""N158. Exakte Feldproben des Wirkungspolynoms, ohne Ableitungsformeln."""
from fractions import Fraction as Q
from math import gcd

if not __debug__:
    raise SystemExit('Ohne -O starten.')

# Elternzahlen aus N146, rand/Lauf.txt. Zeilen und Spalten beginnen bei 5.
tabellen = [('00101','00220','12021','02200','10100'),
            ('00020','02002','00600','20020','02000')]
T = [-20, 0, 16, 32, 48] + list(range(64, 193, 16))*2 + [208]*18
L = 256*4096*137
K = 2*137*256*L*L
U = [4, 5, 14]
N = range(41)


def proben(tab, zusatz=False):
    paare = [(a,b) for a,row in enumerate(tab,5) for b,n in enumerate(row,5)
             for _ in range(int(n))]
    assert len(paare) == 18 and sorted(paare) == sorted((j,i) for i,j in paare)
    # Von jedem Vorgängerstrang tragen höchstens vier direkte Ränge bei.
    wurzel = list(range(5))
    arme = [list(range(i,i+9)) for i in (5,14)]
    zeilen = [[wurzel[:j]] for j in wurzel]
    for arm in arme:
        zeilen.extend([[wurzel+arm[:j]] for j in range(9)])
    zeilen.extend([[arme[0][:a],arme[1][:b]] for a,b in paare])
    lagen = [[(i,c) for strang in zeile
              for i,c in zip(reversed(strang),(1,-9,16,-8))] for zeile in zeilen]

    def quelle(t):
        return [19*137*256 + 1062*sum(c*(t[j]-t[i])**2 for i,c in lagen[j]) for j in N]

    def gewichte(b):
        return [L//8 + (b[j] if j>=4 else 0) for j in N]

    W = gewichte(quelle(T))
    assert all(0 < w < L for w in W)
    assert all(not any(i in U for i,c in row) for row in lagen[23:])

    def feld(orte, schritt, nach):
        t, w = T.copy(), W.copy()
        for u in orte:
            if u < 41:
                t[u] += schritt
            else:
                assert not nach
                w[u-41] += schritt*(L//16)
        b = quelle(t)
        if nach:
            w = gewichte(b)
        return sum(1024*2*137*256*(v-L//8)**2-v*L*f for v,f in zip(w,b))

    basis = feld([],0,False)

    def richtung(ind, nach):
        def sym(s):
            return feld(ind,s,nach) + feld(ind,-s,nach) - 2*basis
        return 16*sym(1)-sym(2) if nach else sym(1)

    def hesse(n, nach):
        diag = [richtung([i],nach) for i in range(n)]
        M = [[0]*n for _ in range(n)]
        for i in range(n):
            M[i][i] = 2*diag[i]
            for j in range(i):
                M[i][j] = M[j][i] = richtung([i,j],nach)-diag[i]-diag[j]
        nenner = 2*(K//256)*(12 if nach else 1)
        g = gcd(nenner,*(x for row in M for x in row))
        return [[x//g for x in row] for row in M], nenner//g

    for u in U+list(range(45,82)):
        assert feld([u],1,False)==feld([u],-1,False)
    if zusatz:
        # Nachträglich vorgeschlagener Test an A8 und B8, keine volle Zusatzmatrix.
        def gemischt(i,j):
            return Q(richtung([i,j], True)-richtung([i], True)-richtung([j], True),
                     24*(K//256))
        assert all(gemischt(i,j)==0 for i in U for j in (12,21))
        return 2048*gemischt(12,21)/Q(1062,137)**2
    gruppe = [23+i for i,paar in enumerate(paare) if sum(paar)==14]
    return hesse(82,False),hesse(41,True),gruppe,Q(W[gruppe[0]],L)


def teil(pair, indices):
    m, d = pair
    return [[m[i][j] for j in indices] for i in indices], d


def moment(pair):
    m, d = pair
    n = len(m)
    m2 = [[sum(x*y for x,y in zip(u,v)) for v in m] for u in m]
    return [Q(sum(m[i][i] for i in range(n)),d),
            Q(sum(m2[i][i] for i in range(n)),d*d),
            Q(sum(x*y for a,b in zip(m,m2) for x,y in zip(a,b)),d**3),
            Q(sum(x*x for r in m2 for x in r),d**4)]


def bilanz(pair):
    m, d = pair
    n, pos, neg, alt = len(m),0,0,1
    while m:
        p = next((i for i,r in enumerate(m) if r[i]),None)
        if p is None:
            nz = next(((i,j) for i,row in enumerate(m) for j,v in enumerate(row) if v), None)
            if nz is None:
                return (pos,neg,len(m)),Q(0)
            p, j = nz
            m = [row.copy() for row in m]
            m[p] = [a+b for a,b in zip(m[p],m[j])]
            for row in m:
                row[p] += row[j]
        ix = [p]+[i for i in range(len(m)) if i!=p]
        a = m[p][p]
        pos += (a*alt > 0)
        neg += (a*alt < 0)
        def zelle(i, j):
            wert, rest = divmod(a*m[i][j]-m[i][p]*m[p][j], alt)
            assert not rest
            return wert
        m = [[zelle(i,j) for j in ix[1:]] for i in ix[1:]]
        alt = a
    return (pos,neg,0),Q(alt,d**n)


tests = [proben(t) for t in tabellen]
V = list(range(45,82))
for indices,feld in ((U,0), (U+V,0), (U,1)):
    (a,b),(c,d) = [teil(t[feld],indices) for t in tests]
    assert [[x*d for x in row] for row in a] == [[x*b for x in row] for row in c]
for m,r,gruppe,w in tests:
    z = Q(1062,137)
    assert bilanz(teil(m,U+V))[1] == 2048**37*bilanz(teil(r,U))[1]
    print('s14',*(Q(sum(h[i][j] for i in (13,22) for j in gruppe),d)/(z*w)
                  for h,d in (m,r)))
    for name, pair in [('fix',teil(m,U)),('frei',teil(m,U+V)),
                       ('nach',teil(r,U)),('41',teil(m,N)),('78',teil(m,list(N)+V)),('82',m),('41nach',r)]:
        print(name,*bilanz(pair))
for name, f in [('fix',lambda m,r:teil(m,N)), ('voll',lambda m,r:m),('nach',lambda m,r:r)]:
    a,b = (moment(f(m,r)) for m,r,_,_ in tests)
    print(name,'deltaSpur',*(x-y for x,y in zip(a,b)))
# Die neue Variante und die Wahl des Kanals kamen nach Abschluss der Hauptrechnung hinzu.
dritte = ('00101','01030','10401','03010','10100')
zusatzwerte = [proben(t, True) for t in tabellen+[dritte]]
assert zusatzwerte == [0,-8,-4]
print('Zusatz A8 B8',*zusatzwerte)
print('PASS N158 | Richtungsproben und Kongruenz | interne Kontrolle')
