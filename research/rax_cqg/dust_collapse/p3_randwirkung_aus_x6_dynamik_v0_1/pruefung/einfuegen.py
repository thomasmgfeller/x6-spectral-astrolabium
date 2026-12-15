# SPDX-License-Identifier: Apache-2.0
"""Ein Ereignis z bei unveränderten Altdaten. Nur die drei Zeilen 8, 9, 10.

Sei P die ursprüngliche Vergangenheit von 8. Bleibt z ausserhalb dieser
Vergangenheit, ändert sich F8 nicht. Sonst gilt z < 8 < 9 < 10. Das Modell
hat P9=P∪{8}, P10=P9∪{9}. Wenn m alte Ereignisse zwischen z und 8 liegen,
haben die drei neuen Paare die Schichten m,m+1,m+2. Die Schicht eines
alten Paares i < j mit j in {8,9,10} wächst genau dann um eins, wenn i < z.
Dieser Effekt verschwindet schon ab der alten Schicht 4. Es genügen somit
die A = {i < z} ∩ R für R = {i in P mit Schicht i→8 höchstens 3}.
Die drei Zielspalten enthalten keine speziellen Kopplungen.

Zuerst lassen wir alle Teilmengen A von R, alle fünf Schichtklassen
unabhängig davon und beliebige reelle Zeiten zu. Anschliessend verlangen
wir nur zwei notwendige Kausalbedingungen. A ist ein Ideal in R und
t_z liegt nach seinen Vorgängerzeiten, vor t8. Das überdeckt jede
ordnungserhaltende Einfügung. Eine echte Einfügung belegt ergänzend
eine obere Schranke für den bestmöglichen maximalen Betrag der drei F.

Die Zeitintervalle sind einschliessend in Einheiten von 1/D dargestellt.
Die Werte von F sind entsprechend mit D² multipliziert. Das Gewicht des
neuen Ereignisses geht in keine der drei Zeilen ein. Der Test verlangt
keine neue stationäre Lösung der anderen Zeilen und optimiert keine Quelle.
"""
from fractions import Fraction as Q
from math import isqrt, lcm
import json
if __name__ == "__main__":
    from pathlib import Path
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from input_x6 import row, rad, layer

TARGETS = (8, 9, 10)
ALL = [(None, None)]
# Aus einer explorativen Suche. Die beiden unteren Grenzwerte gelten für
# beliebige Masken. Die letzte Schranke nutzt auch Ordnung und Zeit.
PILOT = {
    25: ('0.049', '6.18', '38.29', '54.540719', '6.66030813425'),
    26: ('0.143', '10.13', '38.26', '53.652295', '6.66849807192'),
}


def square(u, v):
    """Bild eines nichtnegativen Abstandsintervalls unter dem Quadrat."""
    assert 0 <= u <= v
    return (u*u, v*v)


def scaled(w, uv):
    a, b = uv
    return (w*a, w*b) if w >= 0 else (w*b, w*a)


def overlap(lines, ends):
    ans = []
    for a, b in lines:
        for u, v in ends:
            lo = u if a is None else a if u is None else max(a, u)
            hi = v if b is None else b if v is None else min(b, v)
            if lo is None or hi is None or lo <= hi:
                ans.append((lo, hi))
    return ans


def feasible(y, r, a, b, h, err):
    """Äussere Hülle für |f+h*(Y-z)²| ≤ err, f∈[a,b], Y∈[y-r,y+r].

    Der Wert z in Einheiten von 1/D bleibt beliebig reell. Die Intervallenden
    der Wurzeln werden per ganzzahliger Prüfung nach aussen gerundet.
    """
    assert a <= b and err >= 0
    if h == 0:
        return ALL if a <= err and b >= -err else []
    # lo <= |h|*(Y-z)^2 <= hi
    lo, hi = (-err-b, err-a) if h > 0 else (a-err, b+err)
    if hi < 0:
        return []
    lo = max(0, lo)
    den = abs(h)
    low = isqrt(lo // den)
    high = isqrt(hi // den)
    if high*high*den < hi:
        high += 1
    assert low*low*den <= lo <= hi <= high*high*den
    return [(y-r-high, y+r-low), (y-r+low, y+r+high)]


def genuine(n, t, D, r, mid, R, z, upper):
    """Direkte Neuzählung in einer wirklich zulässigen erweiterten Ordnung."""
    selected = {11, 12, 13, 16, 17, 19, 20, 22}
    edges = set(mid)
    below = selected | {i for i, k in edges if k in selected}
    assert below & R == selected
    above = {8} | {k for i, k in edges if i == 8}
    assert above == set(TARGETS)
    ext = edges | {(i, n) for i in below} | {(n, j) for j in above}
    assert {(i, j) for i, j in ext if i < n and j < n} == edges
    assert all(i != j for i, j in ext)
    assert all((i, k) in ext for i, j in ext for l, k in ext if j == l)
    T = list(t)+[z]
    radii = [r]*n + [0]
    assert all(T[i]+radii[i] < T[j]-radii[j] for i, j in ext)
    residuals = []
    for j in TARGETS:
        a = b = 19*D*D
        for i, k in sorted(ext):
            if j != k:
                continue
            count = sum((i, v) in ext and (v, j) in ext for v in range(n+1))
            if i == n:
                assert count == j-8
            d, u = T[j]-T[i], radii[j]+radii[i]
            lo, hi = scaled(layer(count), square(d-u, d+u))
            a, b = a+lo, b+hi
        assert -upper*D*D < a <= b < upper*D*D
        residuals.append([a*10**9//(D*D), -((-b*10**9)//(D*D))])
    return dict(time=str(Q(z, D)), past=sorted(below), future=sorted(above),
                F_enclosures_1e9=residuals)


def run(n):
    if not __debug__:
        raise RuntimeError('Bitte ohne -O ausführen')
    x, c, mid, _ = row(n)
    assert all(isinstance(a, Q) for a in x[:n])
    q2, q3, s2, s3, tau = map(Q, PILOT[n])
    upper = s3 + Q(1, 10**6)
    D = lcm(10**12, rad.denominator, *(a.denominator for a in x[:n]))
    t = [int(D*a) for a in x[:n]]
    r = int(rad*D)
    assert D*tau == int(D*tau) and rad*D == r
    assert all(a == D*u for a, u in zip(t, x[:n], strict=True))

    P = {i for i, k in mid if k == 8}
    R = {i for i in P if len(mid[i, 8]) <= 3}
    front = sorted(R)
    assert len(P) == 19 and len(R) == 11 and c.keys() == mid.keys()
    assert [layer(h) for h in range(n+1)] == [1, -9, 16, -8]+[0]*(n-3)
    for j in TARGETS:
        assert {i for i, k in mid if k == j} == P | set(range(8, j))
        assert all(mid[i, j] == mid[i, 8] | set(range(8, j)) for i in P)
        assert all(c[i, k] == layer(len(mid[i, k])) for i, k in c if k == j)

    # Beiträge bei einem zusätzlichen Zwischenereignis vorsorglich
    # vollständig neu bilden, einschliesslich aller alten Nicht-P-Paare.
    choices = {}
    for i, j in mid:
        if j not in TARGETS:
            continue
        d = t[j]-t[i]
        sq = square(d-2*r, d+2*r)
        ell = len(mid[i, j])
        choices[i, j] = (scaled(layer(ell), sq), scaled(layer(ell+1), sq))
        if i in P-R:
            assert choices[i, j] == ((0, 0), (0, 0))

    def old_part(A, j):
        a = b = 19*D*D
        for i in sorted(P | set(range(8, j))):
            da, db = choices[i, j][int(i in A)]
            a, b = a+da, b+db
        return a, b

    assert old_part(set(), 8)[1] < -400*D*D

    def scaled_tol(q):
        assert q*D*D == int(q*D*D)
        return int(q*D*D)

    def reject(bounds, m, dom, tol, length, counts):
        # Erster Index der leeren Schnittmenge wird protokolliert.
        lines = dom
        for j, (a, b) in zip(TARGETS[:length], bounds[:length], strict=True):
            lines = overlap(lines, feasible(t[j], r, a, b, layer(m+j-8), tol))
            if not lines:
                counts[m][j-8] += 1
                return
        raise AssertionError(('Offenes Zeitintervall', n, m, lines))

    tests = [('all_8_9', q2, 2, False), ('all_8_9_10', q3, 3, False),
             ('order_8_9', s2, 2, True), ('order_8_9_10', s3, 3, True)]
    stats = {key: [[0]*length for _ in range(5)] for key, _, length, _ in tests}
    ideals = 0
    for mask in range(1 << len(front)):
        A = {i for k, i in enumerate(front) if mask & (1 << k)}
        bounds = [old_part(A, j) for j in TARGETS]
        ideal = all((i, k) not in mid or i in A for i in R for k in A)
        ideals += int(ideal)
        # Keine strikten Enden nötig, die Intervalle dürfen zu gross sein.
        causal = [(max((t[i]-r for i in A), default=None), t[8]+r)]
        for key, q, length, ordered in tests:
            if ordered and not ideal:
                continue
            tol = scaled_tol(q)
            for m in range(5):
                reject(bounds, m, causal if ordered else ALL, tol, length, stats[key])
    assert ideals == 134
    for key, _, _, ordered in tests:
        assert all(sum(hist) == (ideals if ordered else 2**11) for hist in stats[key])
    witness = genuine(n, t, D, r, mid, R, int(tau*D), upper)
    return dict(N=n, active=front, time_scale=str(D), radius=str(rad), layers=['0','1','2','3','>=4'],
                masks=2**11, ideals=ideals, unrestricted_cases=5*2**11,
                order_relaxation_cases=5*ideals, no_insertion_below_8_F8_upper=-400,
                strict_bounds={k: str(q) for k, q, _, _ in tests},
                first_rejected_by_target_per_layer=stats, strict_upper=str(upper),
                witness=witness, simultaneous_zero=False)


if __name__ == '__main__':
    print(json.dumps([run(25), run(26)], indent=2, sort_keys=True))
