# SPDX-License-Identifier: Apache-2.0
"""I1.14. Struktur der Endspalten und Informationsgrenze bei gelockerter Endwahl."""
from pathlib import Path
import sys
import json

if not __debug__:
    raise SystemExit('Ohne -O starten.')
ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT), str(ROOT / 'ref/grenzen')]
from grenzen import (N, INFO, HALB, RHO, I, Q, Poly, daten, referenz,
                     vorgaben, direkt, ordnung, felder)

VOR21 = {0, 1, 2, 15, 16, 17, 19, 20, 22}
F = {4, 5, 6, 16, 18, 19, 21, 23, 24}
J = VOR21 | {18, 21, 23, 24}


def spalten(n):
    """Wie in I1.5 darf nur T neue Vorgänger erhalten. Keine Existenzprüfung."""
    modell = ROOT.joinpath(*(['ref'] * 11), 'old/i13/Modell.json')
    E = set(map(tuple, json.loads(modell.read_bytes())[0][str(n)]['E']))
    T = n - 1
    basis = {i for i, j in E if j == T}
    frei = sorted(set(range(T)) - basis)
    assert len(frei) == 9 and all(i != T for i, j in E)
    # Die Stammspalten (sämtliche F) bleiben identisch. Keine Sonderkante endet bei T.
    def c(p, i):
        return (1, -9, 16, -8, 0)[min(4, sum((i, j) in E for j in p))] if i in p else 0

    strukturen = set()
    treu = set()
    gleich = set()
    for code in range(512):
        zusatz = frozenset(i for k, i in enumerate(frei) if code & (1 << k))
        p = basis | zusatz
        if any(i not in p and j in p for i, j in E):
            continue
        strukturen.add(zusatz)
        delta = {i: c(p, i) - c(basis, i) for i in range(T) if c(p, i) != c(basis, i)}
        if set(delta) & {0, 1, 2, 15, 16, 19}:
            continue
        treu.add(zusatz)
        rest = {i: d for i, d in delta.items() if i in J}
        if 18 in zusatz:
            assert n == 26 and rest == {18: 1}
        else:
            assert not rest
            gleich.add(zusatz)
    assert len(strukturen) == 18 and len(treu) == 7 * (n - 24)
    assert gleich == set(map(frozenset, [(), (11,), (13,), (11, 12), (11, 13),
                                        (11, 12, 13), (11, 12, 13, 14)]))
    print('N', n, '| Kandidaten 512, transitiv', len(strukturen), 'I1.5', len(treu),
          'davon identische Leserzeilen', len(gleich))
    return {p | basis for p in gleich}


def mitte(x):
    return (x.l + x.h) / 2


def test():
    spalten(25)
    erlaubt = spalten(26)
    ref = referenz()
    H, z, G, _, b, frei = ref
    assert N == 26 and INFO == ('L', 1941, 0, 1, 2049)
    vorgaben(z, b, frei, G)
    _, vor, _, _ = daten(N)
    assert vor[21] == VOR21 and 21 in frei
    assert {i + d for i in VOR21 for d in (0, N)} & frei == {16, 19, N + 16, N + 19}
    paar = (11, 13, 23, 24)
    ende = [(paar, paar), ((12, 23, 24), (14, 23, 24)), ((12, 13, 23, 24), (14, 23, 24))]
    graph = [ordnung(G, vor, p) for p in ende]
    assert graph[2] == graph[1] | {(13, 25)}
    h, c0 = direkt(graph[0], z[:N] + [z[25]], z[N:-1] + [Poly(HALB)] * 2)
    assert h == H == direkt(G, z[:N], z[N:])[0]
    t0 = [I(u - RHO, u + RHO) for u in b[:N]]
    w0 = [I(u - RHO, u + RHO) for u in b[N:]]
    werte = [(t0, w0)]
    for E in graph[1:]:
        assert all({i for i, j in E if j == k} in erlaubt for k in (25, 26))
        # I1.13 bindet w16 exakt an die Referenz und zeigt t16 und t19 identisch.
        c, t, w = felder(ref, E, c0)
        assert all(c.get((i, j), 0) == c0.get((i, j), 0)
                   for i in range(27) for j in range(27) if i in J or j in F)
        # F21(t)-F21(t0) ist (t21-t21_0) mal diesen strikt positiven Faktor.
        assert {i for i, j in E if j == 21} == VOR21
        faktor = sum(c[i, 21] * (t[21] + t0[21] - 2*t[i]) for i in VOR21)
        assert Q('.0078') < faktor.l <= faktor.h < Q('.0079')
        werte.append((t, w))
    namen = ['Referenz', 'V0', 'V1']
    for i, j, unten in ((0, 1, 11789669447676), (0, 2, 22997015390681), (1, 2, 11207345943005)):
        wi, wj = werte[i][1], werte[j][1]
        assert (wi[19] - wj[19]).l > 0
        abstand = (wi[21] - wj[21]) * 10**25
        assert unten < abstand.l <= abstand.h < unten + 1
        print(namen[i], 'minus', namen[j], '| w21 × 10^25 in', abstand.ints(1),
              '| halber Abstand >', unten, '/ (2 × 10^25)')
    # Weitere numerische Kontrolle. Identische Eingaben bis auf w19.
    # Die Distanzbeweise oben verwenden die vollen Intervalle, nicht deren Mitten.
    from ort21 import lese
    zeit = {i: b[i] for i in VOR21}
    for name, (t, w) in zip(namen, werte, strict=True):
        a = lese(zeit.copy(), b[N + 16], mitte(w[19]), Q('-.187'), Q('3.465'), 1)
        fehler = max(abs(a[k] - mitte(r)) for k, r in
                     [('t21', t[21]), ('w21', w[21]), ('z', t[3]), ('v18', w[18]),
                      ('t18', t[18]), ('u', t[23]), ('r', w[23])])
        assert fehler < Q('1e-26')
        print(name, '| 7 Vergleiche mit Intervallmitten, Abstände < 1e-26')
    print('PASS | Endspalten und drei stationäre Fälle. Bei gelockerter Endwahl reichen die übrigen Lesereingänge ohne w19 nicht aus.')


if __name__ == '__main__':
    test()
