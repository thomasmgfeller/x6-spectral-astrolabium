# SPDX-License-Identifier: Apache-2.0
"""Engere Einschliessung der 20 ursprünglichen F-, T-, U-, V- und C-Fälle.

Der Rechenweg folgt fixed.py, t3.py und contrast.py aus den Vorstudien.
Keine neuen Zentren. Vier gekoppelte Zustände in der Reihenfolge der
Quelldateien, fünf gemeinsame transformierte Parameter bzw. drei freie
Quellen bei festem κ und m. Die alte und die neue Box haben dasselbe Zentrum.
"""
import json
import sys
from math import lcm
from pathlib import Path

BASE=Path(__file__).resolve().parent/'vorstudie'
STUDY=BASE/'vorstudie'/'vorstudie'
sys.path.insert(0, str(BASE))
from versuch import references
sys.path[:0] = [str(STUDY/'basis'), str(STUDY/'t3pair'), str(BASE/'vorstudie'/'gegenprobe')]
import fixed, t3, tight, edge, contrast
from cells import basic, zparam, W, USE
from modell import Q, K, Z, S, Model, controls, norm, op, inv, dec

OLD = Q('1e-38')
RAD = Q('1e-62')
LOADS = (*W, 2048)
FILES = {'F': STUDY/'basis'/'fixed.json',
         'T': STUDY/'t3pair'/'t3.json',
         'U': STUDY/'t3pair'/'tight.json',
         'V': STUDY/'t3pair'/'edge.json',
         'C': BASE/'vorstudie'/'gegenprobe'/'contrast.json'}


def coupled(kind, rec, model, p, X):
    """Originalgradient und Jacobi-Matrix, einschliesslich der Messvorgaben."""
    n = model.n
    sign = rec['sign']
    m = len(model.idx)
    r = 4*m + (3 if kind == 'C' else 5)
    G, L = [], []
    for j, (x, load) in enumerate(zip(X, LOADS, strict=True)):
        # F,T,U,V in z=(κ,h,ha,hb,hc), h=κm. C nur in (a,b,c).
        if kind == 'C':
            f, A, B = model.eq(x, p, load)
        else:
            f, A, B = basic(model, x, p, load)
        G.extend(f)
        for a, b in zip(A, B, strict=True):
            row = [Q(0)]*r
            row[j*m:(j+1)*m] = a
            row[4*m:] = b[2:] if kind == 'C' else b
            L.append(row)

    def append(j, coeff, delta):
        row = [Q(0)]*r
        for i, v in coeff.items():
            row[j*m + model.idx.index(i)] = Q(v)
        G.append(delta)
        L.append(row)

    def force(index, value):
        j, i = divmod(index, 4)
        coeff = {u: K*(Q(i == k)-Q(1,5)) for k,u in enumerate(Z)}
        append(j, coeff, controls(X[j])[i] - value)

    if kind == 'C':
        # Festes Material, Zielkontrast bei 2051 und zwei Kräfte bei 2042.
        expected, _, v = contrast.centre(n)
        v[2] -= sign*Q('4.9e-15')
        assert p[:2] == expected[:2] and tuple(rec['W']) == LOADS
        assert [Q(rec[k]) for k in ('exact_A','exact_P15_minus','exact_P22_minus')] == v
        append(2, {7:1,8:-2,9:1}, contrast.contrast(X[2])-v[0])
        force(0, v[1])
        force(3, v[2])
        lip = model.L
    else:
        indices, target = {'F': (USE, fixed.target), 'T': (t3.IDX, t3.target),
                           'U': (tight.J, tight.precise), 'V': (tight.J, edge.precise)}[kind]
        v = target(n, sign)
        assert [v[i] for i in indices] == list(map(Q, rec['exact_five']))
        for i in indices:
            if i < 8:
                force(i, v[i])
            elif kind == 'F':
                assert i == 8
                append(0, {n+4:1}, X[0][n+4]-v[i])
            else:
                append(i-8, {3:1}, X[i-8][3]-v[i])
        # Pro Zeile Volumen und höchstens vier Feldstufen. Die Summen
        # der absoluten Koeffizienten der drei Feldformen sind höchstens
        # 2, 3 und 256. Mischprodukte mit κ oder h zählen je zweimal.
        assert 1/S < 255
        lip = 10**6
        assert model.L + 2*4*(2**2 + 3**2 + 256**2) < lip
    assert model.L < 640 and len(G) == len(L) == r and all(len(a) == r for a in L)
    return G, L, lip


def bounds(G, L, lip):
    """Maximumsnorm. Dezimalrechnung ausschliesslich für den Vorschlag R/V."""
    V = 10**65
    R = [[round(Q(y)*V) for y in row] for row in inv([list(map(dec,a)) for a in L])]
    H = lcm(*(a.denominator for row in L for a in row))
    cols = [[(i, a.numerator*(H//a.denominator)) for i,a in enumerate(col) if a]
            for col in zip(*L, strict=True)]
    defect = Q(max(sum(abs((V*H if i==j else 0) - sum(row[k]*e for k,e in c))
                       for j,c in enumerate(cols)) for i,row in enumerate(R)), V*H)
    Y = lcm(*(e.denominator for e in G))
    g = [e.numerator*(Y//e.denominator) for e in G]
    beta = Q(max(abs(sum(a*b for a,b in zip(row,g,strict=True))) for row in R), V*Y)
    scale = Q(op(R),V)*lip
    # Für beide Radien kontrahiert x -> x - (R/V) F(x) in die eigene Box.
    # Die Eindeutigkeit im alten Einschluss identifiziert dieselbe Lösung.
    assert defect < Q('4e-58') and beta < Q('8e-67')
    for radius in (OLD, RAD):
        alpha = defect + scale*radius
        assert alpha < Q('1e-12') and beta + alpha*radius < radius
    assert alpha < Q('2e-31')
    return defect, beta, defect + scale*RAD


def run():
    assert LOADS == (2042,2054,2051,2048)
    records = {}
    for kind, path in FILES.items():
        for label, rec in json.loads(path.read_bytes()).items():
            assert rec['sign'] in (-1,1) and rec['n'] in (25,26)
            assert label == kind + str(rec['n']) + ('+' if rec['sign']>0 else '-')
            assert Q(rec['radius']) == OLD and label not in records
            records[label] = rec
    result = {}
    for label,n,states,k,r,kr in references():
        if r != OLD:
            continue
        rec = records.pop(label)
        assert n == rec['n'] and states == [rec['X'][3]]+rec['X'][:3]
        model = Model(n)
        X = [list(map(Q,x)) for x in rec['X']]
        p = list(map(Q,rec['p']))
        assert p[0] == k and kr == (0 if label[0] == 'C' else OLD)
        k,h = zparam(p)[:2]
        assert 50 < k-OLD < k+OLD < 160 and 2*(k+OLD) < h-OLD and h+OLD < 6*(k-OLD)
        seed = model.seed()
        for x in X:
            assert len(x) == len(seed)
            assert all(x[i] == Q(a) for i,a in enumerate(seed) if i not in model.idx)
            assert all(x[j]-x[i] > 2*OLD for i,j in model.E)
            assert all(OLD < x[n+i] < 1-OLD for i in range(n) if i not in Z)
            assert norm(controls(x)) + 2*K*OLD < Q('1e-7')
        result[label] = bounds(*coupled(label[0], rec, model, p, X))
    assert not records and len(result) == 20
    return result


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions erforderlich.')
    proofs = run()
    print('PASS 20 gekoppelte Originalfälle · 80 Gleichgewichte · Radius 10^-62')
