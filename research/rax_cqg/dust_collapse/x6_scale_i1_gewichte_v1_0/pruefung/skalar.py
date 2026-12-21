# SPDX-License-Identifier: Apache-2.0
"""Eindeutigkeit und d-Abhängigkeit für X6-SCALE I1.3, offene Variante A.

python3 -IBS skalar.py PFAD_ZUM_I1_3_ORDNER
Benötigt basis.py, arithmetik.py und Modell.json. Keine Lösungstabelle.
Einzige verwendete universelle Vorabschätzungen aus der Untersuchung
der Anfangsreaktionen sind |J3|<32 sowie die Wurzelwahl bei 18 und 21.
Die Existenz zulässiger Lösungen für alle d wird in I1.3, Nr. 599,
mit getrennter Intervallrechnung nachgewiesen. Hier wird die Eindeutigkeit
in diesem Modell geprüft. Das Verfahren benutzt den gesamten Gleichungssatz.
Die Ausgaben mit float sind illustrativ. Alle Beweisentscheidungen sind exakt.
"""
from fractions import Fraction as Q
from math import isqrt, lcm
from pathlib import Path
from hashlib import sha256
import sys, json
if not __debug__:
    raise RuntimeError('Ohne Optimierung ausführen.')
src = Path(sys.argv[1]).resolve() if __name__ == '__main__' and len(sys.argv) > 1 else Path(__file__).resolve().parent
sys.path.insert(0, str(src))
from basis import relation, vorschlag, B, C, S, Z, MODELL
from arithmetik import Poly, sym
raw = (src / 'Modell.json').read_bytes()
assert sha256(raw).hexdigest() == MODELL
M, tau = json.loads(raw)
PARTS = {'L': list(map(Q, ['1938.81', '1948.07'])), 'U': list(map(Q, ['1940.9995', '1941.002'])), 'B': list(map(Q, [1901, 2050]))}

def ja(typ, n, d):
    """Exakte affine Vorgaben aus I1.3. s=-1 bei einem Kind, +1 bei zwei Kindern."""
    s = 2 * n - 51
    u = d * 10 ** 6 - 1941
    if typ == 'B':
        h = (d * 10 ** 6 - 1901) / 149
        return (Q('-.56644') - Q('.94265') * h, Q('4.03906') + Q('1.35873') * h, Q('.13682104') - Q('.40090710') * h + s * (Q('.02987304') + Q('.00038926') * h))
    if typ == 'U':
        u = Q(0)
    assert typ in ('L', 'U')
    return (Q('-.187'), Q('3.465'), Q('.3585245') + Q('.00635995') * u + s * (Q('.0298695') + Q('.00004045') * u))

def linear(n, p):
    """Alle J-Zeilen ausser J7 in den freien Gewichten, z8,z9,z10,tT,t7. z ist das Produkt der Zeit mit dem Gewicht. t[-1] ist d. Zeile 20 ist die Differenz zu 17 dividiert durch epsilon."""
    e, edges = relation(n, M)
    T = n - 1
    free = sorted(set(range(n)) - {0, 1, 2, 3, 7, *Z, T})
    out = [8, 9, 10]
    tj = {j: v for j, v in p.items() if j >= 0}
    d = p[-1]
    w = {i: Q(M[str(n)]['fixed'][str(n + i)]) for i in [*range(4), 7, *Z]}
    w[T] = Q(1, 2 ** 20)
    for i, j in enumerate(free):
        w[j] = sym(i)
    for i, j in enumerate([*out, T, 7]):
        tj[j] = sym(i + len(free))
    J = {i: Poly() for i in range(T) if i not in out}
    assert len(J) == len(free) + 6
    G20 = Poly()
    for i, j, r in edges:
        if i in out:
            continue
        c = Q(r, C)
        if i == 20:
            G20 += c * w[j]
        a = c * (tj[j] - w[j] * tj[i]) if j in out else c * w[j] * (tj[j] - tj[i])
        if i in J:
            J[i] += a
        if j in J:
            J[j] -= a
    J[20] = w[18] * (tj[18] - tj[17]) - d * G20 / (2 * S) - d
    J[17] += d / (2 * C)
    J[3] -= S * (tj[3] - Q(19, 6)) - 1
    J[7] -= S * (tj[7] - 7)
    left = J.pop(7)
    assert len(J) == n - 5
    assert all((len(k) <= 1 for row in J.values() for k in row))
    assert list(J)[:3] == [0, 1, 2]
    return ([[row.get((k,), Q()) for k in range(len(J))] for row in J.values()], [j.get((), Q()) for j in J.values()], left, free)
D = 10 ** 64

class Iv:
    """Rationale Intervallarithmetik. red und sqrt runden nach aussen."""

    def __init__(self, a, b=None):
        self.l = a if isinstance(a, Q) else Q(a)
        self.h = self.l if b is None else Q(b)
        assert self.l <= self.h

    def __add__(self, v):
        v = to(v)
        return Iv(self.l + v.l, self.h + v.h)
    __radd__ = __add__

    def __neg__(self):
        return Iv(-self.h, -self.l)

    def __sub__(self, v):
        return self + -to(v)

    def __rsub__(self, v):
        return to(v) + -self

    def __mul__(self, v):
        v = to(v)
        x = [i * j for i in (self.l, self.h) for j in (v.l, v.h)]
        return Iv(min(x), max(x))
    __rmul__ = __mul__

    def __truediv__(self, v):
        v = to(v)
        assert v.l * v.h > 0
        return self * Iv(1 / v.h, 1 / v.l)

    def __rtruediv__(self, v):
        return to(v) / self

    def __abs__(self):
        return max(abs(self.l), abs(self.h))

    def red(self):
        return Iv(Q(D * self.l // 1, D), Q(-(-D * self.h // 1), D))

    def sqrt(self):
        assert self.l > 0
        return Iv(Q(isqrt(self.l * D ** 2 // 1), D), Q(isqrt(self.h * D ** 2 // 1) + 1, D))

    def mid(self):
        return (self.h + self.l) / 2

    def rad(self):
        return (self.h - self.l) / 2

def to(v):
    return v if isinstance(v, Iv) else Iv(v)

def clock(n, z, d):
    """Die Zeiten folgen aus den F-Zeilen bei gegebenem t3=z. Für 18 und 21 verwenden wir die erzwungenen Äste aus dem Nachweis der Anfangsreaktionen, §§ 2.2 und 2.3."""
    E, edges = relation(n, M)
    t = {0: Iv(0), 1: Iv(1), 2: Iv(2 + Q(32, S)), 3: z}
    for i, h in zip(Z, tau['H']['32'], strict=True):
        t[i] = Q(h) + d * {17: -1, 20: 1}.get(i, 0) / (4 * S * C)
    for j in [4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, *range(23, n - 1)]:
        c = {i: Q(h, C) for i, m, h in edges if j == m}
        a = sum(c.values())
        b = sum((v * t[i] for i, v in c.items()))
        l = 19 + sum((v * t[i] * t[i] for i, v in c.items()))
        sign = 1 if j == 11 or j >= 23 or (j == 21 and n == 26) else -1
        G = sign * (b * b - a * l).sqrt()
        t[j] = ((b + G) / a if a else l / (2 * b)).red()
        assert (sign * (a * t[j] - b)).l > 0
        if a and j not in (18, 21):
            other = (b - G) / a
            assert any((other.h < t[i].l for i in c))
    t[-1] = d
    return t

def inv(a):
    den = lcm(*(x.denominator for row in a for x in row))
    return [[Q(v, B) for v in row] for row in vorschlag([[int(x * den) for x in row] for row in a], den)]

def dot(row, u):
    return sum((x * y for x, y in zip(row, u, strict=True) if x and y))

def mv(A, v):
    return [dot(r, v) for r in A]

def mm(A, B):
    return [[dot(r, c) for c in zip(*B, strict=True)] for r in A]

def sub(a, b):
    return [x - y for x, y in zip(a, b, strict=True)]

def absm(A):
    return [[abs(x) for x in r] for r in A]

def pair(n, typ, t):
    a, b, l, f = linear(n, t)
    for i, j in enumerate(ja(typ, n, t[-1])):
        b[i] -= j
    return (a, b)

def bounds_r(K, a):
    """Eine verifizierte Majorante r mit a+Kr<=r genügt. Im Misserfolgsfall wird abgebrochen."""
    r = a[:]
    for _ in range(40):
        v = [x + y for x, y in zip(a, mv(K, r))]
        if all((x <= y for x, y in zip(v, r))):
            return r
        r = [Q(101, 100) * (x + Q(1, 10 ** 40)) for x in v]
    raise ValueError('radius')

def derivative(n, t, src):
    """Implizite Ableitungen der F-Zeilen nach t3 oder d. Die Nenner G wurden auf dem ganzen Quader von null getrennt."""
    E, edges = relation(n, M)
    dt = {i: Iv(0) for i in (0, 1, 2, 3, *Z, -1)}
    if src == 3:
        dt[3] = Iv(1)
    else:
        dt[-1] = Iv(1)
        dt[20] = Iv(Q(1, 4 * S * C))
        dt[17] = -dt[20]
    for j in [4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, *range(23, n - 1)]:
        c = {i: Q(h, C) for i, m, h in edges if m == j}
        G = sum((v * (t[j] - t[i]) for i, v in c.items()))
        dt[j] = (sum((v * (t[j] - t[i]) * dt[i] for i, v in c.items())) / G).red()
    return dt

def get(n, typ, I, Dd):
    """Verfeinere die Zeitintervalle per Mittelwertsatz. Für die exakte affine Matrix A(t) und b(t) gilt A V+b=0. Y ist nur ein rationaler Vorschlag. K majorisiert I−YA eintragsweise."""
    t = clock(n, I, Dd)
    zero = clock(n, Iv(I.mid()), Iv(Dd.mid()))
    dz, dd = (derivative(n, t, 3), derivative(n, t, -1))
    for j, v in zero.items():
        radius = abs(dz[j]) * I.rad() + abs(dd[j]) * Dd.rad()
        t[j] = Iv(max(t[j].l, v.l - radius), min(t[j].h, v.h + radius)).red()
    ctr = {j: u.mid() for j, u in t.items()}
    a, b = pair(n, typ, ctr)
    p = len(b)
    Y = inv(a)
    I0 = [[Q(int(i == j)) - v for j, v in enumerate(row)] for i, row in enumerate(mm(Y, a))]
    V0 = mv(Y, [-y for y in b])
    V0 = [Q(round(v * D), D) for v in V0]
    K = absm(I0)
    res0 = [abs(v) for v in mv(Y, [x + y for x, y in zip(mv(a, V0), b)])]
    cols = {}
    rhs = {}
    for j in t:
        if j not in [3, -1] and (not t[j].rad()):
            continue
        h, k = pair(n, typ, ctr | {j: ctr[j] + 1})
        mat = [sub(r, w) for r, w in zip(a, h)]
        v = sub(b, k)
        cols[j] = mm(Y, mat)
        rhs[j] = mv(Y, [x + y for x, y in zip(v, mv(mat, V0))])
        for i, row in enumerate(cols[j]):
            for l, z in enumerate(row):
                K[i][l] += abs(z) * t[j].rad()
            res0[i] += abs(rhs[j][i]) * t[j].rad()
    K = [[Iv(x).red().h for x in row] for row in K]
    gamma = max(map(sum, K))
    assert gamma < 1
    r = bounds_r(K, res0)
    V = [Iv(x - y, x + y).red() for x, y in zip(V0, r)]

    def df(src):
        """A dV = −(dA V+db). R schliesst die rechte Seite nach Linksmultiplikation mit Y ein. Die Unsicherheit im linearen Anteil wird mit derselben Majorante K behandelt."""
        dt = derivative(n, t, src)
        R = [Iv(0)] * p
        for j, c in cols.items():
            if not abs(dt[j]):
                continue
            for i, er in enumerate(mv(absm(c), r)):
                R[i] += dt[j] * Iv(rhs[j][i] - er, rhs[j][i] + er)
        Dr = bounds_r(K, [v.rad() + q for v, q in zip(R, mv(K, [abs(w.mid()) for w in R]))])
        Vr = [Iv(v.mid() - z, v.mid() + z).red() for v, z in zip(R, Dr)]
        return (dt, Vr)
    E, edges = relation(n, M)
    w7 = Q(M[str(n)]['fixed'][str(n + 7)])
    free = linear(n, ctr)[-1]
    out = [(1, 8), (-9, 9), (16, 10)]
    inc = [(Q(h, C), i) for i, j, h in edges if j == 7]
    assert sorted(((j, Q(h, C)) for i, j, h in edges if i == 7)) == [(j, c) for c, j in out]
    m = len(free)

    def hprime(dt, dV):
        return sum((c * (dV[m + j - 8] - V[-1] * dV[free.index(j)] - dV[-1] * V[free.index(j)]) for c, j in out)) - w7 * sum((c * (dV[-1] - dt[j]) for c, j in inc)) - S * dV[-1]
    h = sum((c * (V[m + j - 8] - V[-1] * V[free.index(j)]) for c, j in out)) - w7 * sum((c * (V[-1] - t[j]) for c, j in inc)) - S * (V[-1] - 7)
    outz = df(3)
    outd = df(-1)
    return (gamma, h, hprime(*outz), hprime(*outd), V, outz[1], outd[1], free)

def pp(x):
    return (float(x.l), float(x.h))

def finite(n, typ):
    """Prüfe Einbettung, Nullstelle und Ableitungen bezüglich d, nicht D."""
    I = Iv('3.1666652', '3.1666654')
    d = Iv(*PARTS[typ]) / 10 ** 6
    z0 = I.mid()
    h = Q(7, 10 ** 6)
    windows = [z0 + h * Q(2 * i - 5, 2) for i in range(6)]
    assert windows[0] < Q(19, 6) - Q(31, S) < I.l < I.h < Q(19, 6) + Q(33, S) < windows[-1]
    upper = Q(0)
    lower = Q(10 ** 20)
    for a, b in zip(windows, windows[1:]):
        g, _, hz, *_ = get(n, typ, Iv(a, b), d)
        upper = max(upper, g)
        lower = min(lower, hz.l)
    assert upper < Q('.435') and lower > 2 * 10 ** 10
    l = get(n, typ, Iv(I.l), d)[1]
    r = get(n, typ, Iv(I.h), d)[1]
    assert l.h < -1722 and r.l > 2931
    g, _, hz, hd, v, vz, vd, f = get(n, typ, I, d)
    assert g < Q('.01242') and hz.l > 41 * 10 ** 9
    dx, dy = [vd[f.index(i)] - vz[f.index(i)] * hd / hz for i in (16, 19)]
    a, b, c, e = map(Q, {'L': ('-903', '-888', '-22.21', '-21.95'), 'B': ('155.95', '156.79', '3.975', '3.990'), 'U': ('-975', '-813', '-23.43', '-20.69')}[typ])
    assert a < dx.l <= dx.h < b and c < dy.l <= dy.h < e
    print('PASS', typ, n, 'Schranken für Inversion und Steigung', float(upper), float(lower), 'Enden', float(l.h), float(r.l), 'dx/dd', pp(dx), 'dy/dd', pp(dy), flush=True)
if __name__ == '__main__':
    for n in (25, 26):
        for typ in 'LBU':
            finite(n, typ)
