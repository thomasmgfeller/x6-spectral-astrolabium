# SPDX-License-Identifier: Apache-2.0
"""S2. Alle direkten Staubkopplungen als Unbekannte, S1-Felder als Beobachtungen.
python3 -IBS inverse.py Modell.json Zeugen.json
Die expliziten Eingaben tragen die S1-Prüfsummen. S1 zertifiziert die Feldboxen.
Nur der Vorschlag einer Teilmatrix und einer Prüfinversen benutzt Decimal.
Die Abnahme einschliesslich der Fehlerschranken benutzt exakte Brüche.
"""
from fractions import Fraction as Q
from decimal import Decimal as D, localcontext
from hashlib import sha256
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError('Ohne Optimierung ausführen.')
R = Q(1, 10**64)
S = 2**21
Z = {15, 17, 20, 22}


def read(path, digest):
    b = Path(path).read_bytes()
    assert sha256(b).hexdigest() == digest
    return json.loads(b)


def equations(n, E, links, b, record, sources):
    """(Zeilenname, Koeffizienten der Linkzusätze, rechte Seite) am Zentrum."""
    u = [Q(v, 10**72) for v in record['center']]
    t, w = u[:n], u[n:]
    assert len(t) == len(w) == n
    assert max(t)-min(t) < 64 and max(map(abs, w)) < 1
    assert all(w[z] == 0 for z in Z)
    assert all(t[j]-t[i] > 2*R for i, j in E)
    V = set(range(n)) - {0, 1, 2, 8, 9, 10, n-1}
    U = set(range(n)) - {0, 1, 2, 3, 7, 8, 9, 10, n-1} - Z
    rhs = {v: Q(0) for v in V}
    rhs[3] = S*(t[3]-Q(19, 6))-(record['W']-2048)
    rhs[7] = S*(t[7]-7)
    if sources:
        # Gleiche Sollzeit und entgegengesetzte Impulse der beiden Quellen.
        assert record['K'] == 2**22
        rhs[17] = record['K']*(t[17]-t[20])/2
        rhs[20] = -rhs[17]
    else:
        V -= Z
    for kind, rows in [('F', U), ('J', V)]:
        for k in sorted(rows):
            a = {}
            y = -Q(19) if kind == 'F' else rhs[k]
            for i, j in E:
                if kind == 'F':
                    if j != k:
                        continue
                    x = (t[j]-t[i])**2
                else:
                    if k != i and k != j:
                        continue
                    x = w[j]*(t[j]-t[i])*(1 if k == i else -1)
                y -= x*b[i, j]
                a[i, j] = x
            yield (kind+str(k), [a.get(e, Q(0)) for e in links], y)


def propose(matrix):
    """Gauss-Elimination mit Zeilenpivotierung. Ergebnis anschliessend verifiziert."""
    with localcontext() as ctx:
        ctx.prec = 110
        a = [[D(q.numerator)/D(q.denominator) for q in row] for row in matrix]
        r = len(a[0])
        ids = list(range(len(a)))
        left = [[D(0)]*r for _ in a]
        for c in range(r):
            h = max(range(c, len(a)), key=lambda i: abs(a[i][c]))
            a[h], a[c] = a[c], a[h]
            ids[h], ids[c] = ids[c], ids[h]
            left[h], left[c] = left[c], left[h]
            left[c][c] = D(1)
            pivot = a[c][c]
            assert pivot
            a[c] = [v/pivot for v in a[c]]
            left[c] = [v/pivot for v in left[c]]
            for j in range(len(a)):
                if j != c and a[j][c]:
                    f = a[j][c]
                    a[j] = [x-f*y for x, y in zip(a[j], a[c])]
                    left[j] = [x-f*y for x, y in zip(left[j], left[c])]
        return ids[:r], [[Q(round(x*10**84), 10**84) for x in row] for row in left[:r]]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True) if x and y)


def bound(q):
    """Nach oben gerundete rationale Schranke mit vier signifikanten Stellen."""
    assert q >= 0
    if q == 0:
        return '0'
    e = len(str(q.numerator))-len(str(q.denominator))
    if 10**max(e, 0) > q*10**max(-e, 0):
        e -= 1
    y = -((-q*Q(10)**(3-e))//1)
    assert y*Q(10)**(e-3) >= q
    return f'{y//1000}.{y%1000:03d}e{e}'


def inverse(n, model, records, sources):
    E = sorted(map(tuple, model['E']))
    r = {(i,j): sum((i,k) in E and (k,j) in E for k in range(n)) for i,j in E}
    b = {e: (1,-9,16,-8,0)[min(k,4)] for e,k in r.items()}
    links = [e for e in E if r[e] == 0]
    assert len(links) == {25:40, 26:45}[n]
    # Zeilen 0 bis 2 des jeweiligen Archivs bilden den einzigen Kalibrierblock.
    train, control = [], []
    for index, record in enumerate(records):
        block = train if index < 3 else control
        for name, a, y in equations(n, E, links, b, record, sources):
            block.append((str(index+1)+'/'+name, a, y))
    # Offene oder festgehaltene Richtungen und gewichtlose Ziele.
    zero = [e for k,e in enumerate(links) if not any(a[k] for _,a,y in train)]
    assert zero == [(0,1),(0,17),(0,20),(1,2),(1,22),(2,15),
                    (8,9),(9,10),(17,22),(20,22)]
    omit = [(4,24),(5,24)] if n == 26 else []
    ambiguous = [(i,j) for i in (4,5,6) for j in (23,24)] if n == 26 else []
    for _,a,_ in train+control:
        row = dict(zip(links,a))
        assert not any(row[e] for e in zero)
        for i,j in omit:
            assert row[i,j]-row[i,23]-row[6,j]+row[6,23] == 0
    cols = [e for e in links if e not in zero+omit]
    ids = [links.index(e) for e in cols]
    M = [[a[i] for i in ids] for _,a,_ in train]
    which, B = propose(M)
    A = [M[i] for i in which]
    y = [train[i][2] for i in which]
    size = len(cols)
    beta = max(sum(map(abs,row)) for row in B)
    eta = max(sum(abs(int(i == j)-dot(row,col)) for j,col in enumerate(zip(*A)))
              for i,row in enumerate(B))
    # |delta t|,|delta w|<=R. Fehler je F-Koeffizient <=257R,
    # je J-Koeffizient <=67R. Höchstens 25 Beiträge mit |b|<=16
    # und höchstens 2**22 R für Steller oder Quelle auf der rechten Seite.
    dA, dy = 10**4*R, 10**7*R
    q = eta + beta*dA
    assert q < 1
    # Rationaler Vorschlag. Die Einschliessung gilt auch bei reellen Zusätzen.
    x = [dot(row,y).limit_denominator(10**12) for row in B]
    res = max(abs(dot(row,x)-u) for row,u in zip(A,y))
    err = beta*(res + dy + dA*max(map(abs,x)))/(1-q)
    assert err < Q(1, 2*10**24)
    def check(rows):
        residual = max(abs(dot([a[i] for i in ids],x)-y) for _,a,y in rows)
        assert residual < Q(1,10**60)
        return bound(residual)
    calibr = check(train)
    test = check(control)
    d = {e: v for e,v in zip(cols,x)}
    name = lambda e: '%d->%d'%e
    return {
        'links':len(links), 'rank':size, 'null_columns':list(map(name,zero)),
        'gauge_zero':list(map(name,omit)),
        'unidentified_cycle_entries':list(map(name,ambiguous)),
        'individually_identified':len(links)-len(zero)-len(ambiguous),
        'quotient_center':{name(e):str(d[e]) for e in cols},
        'identified_nonzero_centers':{name(e):str(d[e]) for e in cols
                                       if e not in ambiguous and d[e]},
        'center_radius_upper':bound(err), 'inverse_norm_proposal_upper':bound(beta),
        'defect_upper':bound(eta), 'q_upper':bound(q),
        'calibration_rows':len(train),'test_rows':len(control),
        'chosen_rows':[train[i][0] for i in which],
        'center_residual_calibration_upper':calibr, 'center_residual_test_upper':test,
    }


def audit_symmetry(n, model, records):
    """Separater Rang- und Stabilitätsnachweis an den echten S1-Lösungen.

    Dieser Schritt folgt erst nach der Inversion. Er setzt die Eingangsboxen
    und ihre Zugehörigkeit zur stationären S1-Familie voraus.
    """
    E = set(map(tuple,model['E']))
    # Die zu prüfenden F-Zeilen stimmen laut S1 mit dem Basiskern überein.
    # Gleiche Schichtzahlen und Vorgängermengen prüfen wir hier nochmals.
    def incoming(j):
        return {i:(1,-9,16,-8,0)[min(4,sum((i,k) in E and (k,j) in E
                     for k in range(n)))] for i,v in E if v == j}
    groups = [(4,5,6)] + ([(23,24)] if n == 26 else [])
    for group in groups:
        assert all(incoming(j)==incoming(group[0]) for j in group)
    if n == 26:
        for i in (23,24):
            assert {j for u,j in E if u == i} == {25}
    for o in records:
        t = [Q(v,10**72) for v in o['center']]
        for group in groups:
            j = group[0]
            assert all(t[i] == t[j] for i in group)
            a = incoming(j)
            g = sum(v*(t[j]-t[i]) for i,v in a.items())
            assert abs(g) > 2*R*sum(map(abs,a.values()))
        # Ohne die Quellzeilen hängt die Differenz der beiden Spalten
        # nur von F18 und J18 ab. Die Schätzung umfasst die volle Feldbox.
        h = (abs(t[20]-t[17])+2*R)*max(2*t[18]-t[17]-t[20]+4*R,t[n+18]+R)
        assert h < Q(1456,10**24)
        # Mit den Quellzeilen beträgt der Beitrag an 17 oder 20 mindestens:
        assert (t[n+18]-R)*(t[18]-max(t[17],t[20])-2*R) > Q(18,10000)
    return {'unit_exchange_without_source_rows_strict_upper':'1.456e-21',
            'unit_exchange_with_source_rows_strict_lower':'1.8e-3'}


def main(model_path, witness_path):
    models, table = read(model_path, '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3')
    data = read(witness_path, '2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0')
    assert table['H']['32'][1] == table['H']['32'][2]
    out = {}
    for n in (25,26):
        records = [o for o in data if o['n']==n]
        assert len(records) == 11
        a = inverse(n,models[str(n)],records,False)
        b = inverse(n,models[str(n)],records,True)
        assert a['quotient_center'] == b['quotient_center']
        out[str(n)] = {'without_source_reactions':a,'with_source_reactions':b,
                       'exchange':audit_symmetry(n,models[str(n)],records)}
    assert out['25']['without_source_reactions']['identified_nonzero_centers'] == \
           out['26']['without_source_reactions']['identified_nonzero_centers']
    return out


if __name__ == '__main__':
    print(json.dumps(main(*sys.argv[1:]), indent=2, sort_keys=True))
