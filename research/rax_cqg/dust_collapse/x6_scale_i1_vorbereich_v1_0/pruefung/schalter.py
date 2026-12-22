# SPDX-License-Identifier: Apache-2.0
"""Lokale Wahl bei 2. Nur exakte rationale Operationen, keine Lösungsdaten.

D = 10**6 d. In U kennt der Schalter d nicht. s ist das eine lokale
Zufallsergebnis, das beide Ausgänge teilen. Die Auslese der normierten
Reservebilanz und die alternative Auslese sind neue Kopplungspostulate.
"""
from fractions import Fraction as Q


GRENZEN = {
    'L': (Q('1938.81'), Q('1948.07')),
    'B': (Q(1901), Q(2050)),
    'U': (Q('1940.9995'), Q('1941.002')),
}
E = Q(1, 1000)
W2 = Q(1, 8)  # w_2


def _vorbereitung(modus, D):
    if modus not in GRENZEN:
        raise ValueError("Modus L, B oder U erwartet.")
    if D is not None or modus != 'U':
        if type(D) not in (int, Q):
            raise TypeError("D als Fraction oder ganze Zahl übergeben.")
        D = Q(D)
        a, b = GRENZEN[modus]
        if not a <= D <= b:
            raise ValueError("D ausserhalb des untersuchten Intervalls.")
    if modus == 'B':
        h = (D - 1901) / 149
        return (-Q('.56644') - Q('.94265') * h, Q('4.03906') + Q('1.35873') * h,
                Q('.13682104') - Q('.40090710') * h, Q('.02987304') + Q('.00038926') * h)
    u = D - 1941 if modus == 'L' else Q(0)
    return (Q('-.187'), Q('3.465'), Q('.3585245') + Q('.00635995') * u,
            Q('.0298695') + Q('.00004045') * u)


def schalte(modus, D, s, variante):
    """Liefert (J0, J1, J2, P15, R, W). In U ist D=None zulässig."""
    if s not in (-1, 1) or type(s) not in (int, Q):
        raise ValueError("Ein gemeinsames Vorzeichen +1 oder -1 ist erforderlich.")
    if variante not in (0, 1) or type(variante) not in (int, Q):
        raise ValueError("Wähle 0 für die Bilanz oder 1 für die Gegenprobe.")
    J0, J1, mu, delta = _vorbereitung(modus, D)
    J2, P15 = mu + s * delta, mu - s * delta
    R = E - delta**2
    r = (J2 - P15) / 2
    W = 2048 + (R + r**2) / E + variante * W2 * r
    return J0, J1, J2, P15, R, W


def pruefe():
    """Kontrolle des Graphen und der Identitäten in allen sechs Familien."""
    if not __debug__:
        raise RuntimeError("Ohne Optimierungsoption starten.")
    import json
    from hashlib import sha256
    from pathlib import Path
    import sys
    quelle = Path(__file__).resolve().parent / 'old' / 'i13'
    raw = (quelle / 'Modell.json').read_bytes()
    assert sha256(raw).hexdigest() == '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
    modell, _ = json.loads(raw)
    for n in (25, 26):
        m = modell[str(n)]
        rel = {tuple(paar) for paar in m['E']}
        assert len(rel) == len(m['E']) == {25: 190, 26: 205}[n]
        assert all(0 <= i < n and 0 <= j < n and i != j for i, j in rel)
        indirekt = {(i, k) for i, j in rel for h, k in rel if j == h}
        assert indirekt <= rel
        links = rel - indirekt
        past = {j: {i for i, h in rel if h == j} for j in range(n)}
        assert past[0] == set() and past[1] == {0} and past[2] == {0, 1}
        assert past[3] == past[15] == {0, 1, 2}
        assert past[16] == {0, 1, 2, 15} and past[19] == past[16] | {16}
        assert past[3] & past[16] & past[19] == {0, 1, 2}
        assert past[17] == past[20] == {0}
        assert past[2] & past[17] & past[20] == {0}
        assert {(i, j) for i, j in links if j in (1, 2, 3, 15, 16, 19)} == {
            (0, 1), (1, 2), (2, 3), (2, 15), (15, 16), (16, 19)}
        assert Q(m['fixed'][str(n+2)]) == W2
        print('PASS N%d: gemeinsame strikte Vergangenheit von 3,16,19 = {0,1,2}' % n)

    # Quervergleich ausschliesslich in der Prüfung. Alle Ausdrücke in D
    # sind je Modus und Zweig Polynome vom Grad <= 2. Drei verschiedene
    # Stützstellen genügen deshalb zum Nachweis einer Identität.
    sys.path[:0] = [str(quelle.parent), str(quelle)]
    from lokal import zustand, kern
    from entwurf import eingabe, P
    enden = []
    for modus, (a, b) in GRENZEN.items():
        assert a < b and (a, b) == tuple(P[modus])
        lo, hi = (_vorbereitung(modus, D)[3] for D in (a, b))
        assert 0 < lo <= hi and hi**2 < E
        enden += [lo, hi]
        for D in (a, (a+b)/2, b):
            d_alt = None if modus == 'U' else D / 10**6
            mu, delta = zustand(modus, d_alt)
            for s in (-1, 1):
                j0, j1, j2, p15, R, W = schalte(modus, D, s, 0)
                alt = kern(modus, d_alt)[(1+s)//2]
                assert (j2, p15, R) == (alt.nach3, alt.nach15, alt.rest)
                assert (j0, j1, j2) == eingabe(modus, s, D)
                assert j2+p15 == 2*mu and (j2-p15)/2 == s*delta
                assert (j2**2 + p15**2)/2 + R == mu**2 + E
                assert W == 2049
                assert schalte(modus, D, s, 1) == (j0, j1, j2, p15, R, W+s*delta/8)
                if modus == 'U':
                    for v in (0, 1):
                        assert schalte(modus, D, s, v) == schalte(modus, None, s, v)
        print('PASS', modus, 'beide Zweige, zwei Auslesen, Bilanz und Anfangsreaktionen')

    # delta ist affin und positiv. Daher genügen hier sämtliche Enden.
    l, h = min(enden), max(enden)
    assert (l, h) == (Q('.0297809145'), Q('.0302623'))
    assert (E-h**2, E-l**2) == (Q('.00008419319871'), Q('.00011309713154368975'))
    assert (W2*l, W2*h) == (Q('.0037226143125'), Q('.0037827875'))
    assert 0 < W2*l <= W2*h < Q('.01')
    print("PASS W = 2049, 0.0037226143125 <= |W' - W| <= 0.0037827875")


if __name__ == '__main__':
    pruefe()
