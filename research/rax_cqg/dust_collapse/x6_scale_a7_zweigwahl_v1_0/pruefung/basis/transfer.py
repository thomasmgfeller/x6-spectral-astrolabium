# SPDX-License-Identifier: Apache-2.0
"""Lokaler Transfer von der Gewichtsvariation an 16 zur Leserzeit an 18.

Offline mit python3 -IBS transfer.py. run() liefert ein JSON-Objekt.
Die Quellboxen stammen aus S1 (10^-64) und S4 (10^-45). Das Modul prüft
die Übertragung auf diesen Boxen. Die dortigen Existenzbeweise werden hier
vorausgesetzt. Alle Schranken werden mit rationaler Arithmetik berechnet.
"""
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError("Für die Prüfung müssen assert-Anweisungen aktiv sein.")

SRC = Path(__file__).resolve().parent / "quellen"
HASH = {
    "Modell": "785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3",
    "Zeugen": "2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0",
    "Zentren": "11ac86db55cadded06340333004c2584166612f3d41a501fcbcc6bdc1a66d368",
}
PAST = (0, 1, 2, 15, 16, 17, 20)


def read(name):
    data = (SRC / (name + ".json")).read_bytes()
    assert sha256(data).hexdigest() == HASH[name]
    return json.loads(data)


class Box:
    """Abgeschlossene rationale Intervalle mit vier Grundoperationen."""
    def __init__(self, lo, hi=None):
        self.lo, self.hi = Q(lo), Q(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, rhs):
        b = box(rhs)
        return Box(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, rhs):
        return self + (-rhs)

    def __rsub__(self, lhs):
        return lhs + (-self)

    def __mul__(self, rhs):
        b = box(rhs)
        p = [u * v for u in (self.lo, self.hi) for v in (b.lo, b.hi)]
        return Box(min(p), max(p))

    __rmul__ = __mul__

    def __truediv__(self, rhs):
        b = box(rhs)
        assert b.lo * b.hi > 0
        return self * Box(1 / b.hi, 1 / b.lo)

    def __pow__(self, k):
        assert k == 2
        u, v = self.lo**2, self.hi**2
        return Box(0 if self.lo <= 0 <= self.hi else min(u, v), max(u, v))

    def bound(self):
        return max(abs(self.lo), abs(self.hi))


def box(v):
    return v if isinstance(v, Box) else Box(v)


def decimal(q, upward, digits=12):
    """Gerichtete Rundung eines Bruchs auf digits signifikante Stellen."""
    if not q:
        return "0"
    a = abs(q)
    k = len(str(a.numerator)) - len(str(a.denominator))
    if a < Q(10)**k:
        k -= 1
    v = q * Q(10)**(digits - 1 - k)
    n = -((-v)//1) if upward else v//1
    s = str(abs(n))
    return ("-" if n < 0 else "") + s[0] + "." + s[1:] + "e" + str(k + len(s) - digits)


def report(v):
    return [decimal(v.lo, False), decimal(v.hi, True)]


def check_order(model):
    for n in (25, 26):
        rel = {tuple(edge) for edge in model[str(n)]["E"]}
        def row(j):
            return {i: sum((i, k) in rel and (k, j) in rel for k in range(n))
                    for i in range(n) if (i, j) in rel}
        assert row(16) == {0: 3, 1: 2, 2: 1, 15: 0}
        assert row(18) == {0: 6, 1: 3, 2: 2, 15: 1, 16: 0, 17: 0, 20: 0}
        assert set(row(18)) == set(PAST)


def calibrate(t):
    u = t[16] - t[15]
    return (19 - 8*(t[16]-t[0])**2 + 16*(t[16]-t[1])**2
            - 9*(t[16]-t[2])**2 + u**2) / u**2


def predict(past, radius):
    """Eingabe ausschliesslich sieben frühere Uhren und ihr Fehlerradius.

    Hypothese: Dieselbe Abschwächung wie an 15→16 gilt an 16→18 und
    am früheren der beiden Paareingänge. Gewählt wird die erste Nullstelle
    nach der späteren Paaruhr. Alle Uhren haben S1-Modelleinheiten.
    """
    assert set(past) == set(PAST)
    a, b = sorted((17, 20), key=past.get)
    t = {k: Box(v-radius, v+radius) for k, v in past.items()}
    assert t[b].lo > t[a].hi and t[a].lo > t[16].hi and t[16].lo > t[15].hi
    e = calibrate(t)
    assert 0 < e.lo <= e.hi < 1

    def terms(data, strength):
        return [(data[1], -8), (data[2], 16), (data[15], -9),
                (data[16], 1-strength), (data[a], 1-strength), (data[b], 1)]

    def poly(data, strength):
        # F(y) = A y² + B y + C.
        z = terms(data, strength)
        return (sum(c for _, c in z), -2*sum(c*s for s, c in z),
                19 + sum(c*s*s for s, c in z))

    def potential(y):
        return 19 + sum(c*(y-s)**2 for s, c in terms(t, e))

    A, B, _ = poly(t, e)
    lo, hi = t[b], t[b] + Q(1, 4)
    df = 2*A*Box(lo.lo, hi.hi) + B
    assert A.lo > 0 and df.hi < -1
    assert potential(lo).lo > 0 and potential(hi).hi < 0
    # Voraussage am Mittelpunkt über die kleine Wurzel, ganzzahlige Wurzel-
    # abschätzung. Die anschliessende Vorzeichenprüfung schliesst die Wurzel
    # für das gesamte Eingabeintervall ein, unabhängig vom Wurzelalgorithmus.
    strength = calibrate(past)
    A0, B0, C0 = poly(past, strength)
    disc = B0*B0 - 4*A0*C0
    assert disc > 0 and A0 > 0
    scale = 10**90
    root_disc = Q(isqrt((disc.numerator * scale**2)//disc.denominator), scale)
    proposal = (-B0-root_disc)/(2*A0)
    r = 2048*radius
    pred = Box(proposal-r, proposal+r)
    assert lo.hi < pred.lo and pred.hi < hi.lo
    assert potential(pred.lo).lo > 0 and potential(pred.hi).hi < 0
    return t, a, b, strength, e, pred, df, potential


def evaluate(values, n, radius, label):
    # Das Lesergebnis, die Gewichte und das Etikett sind beim Aufruf von
    # predict() verborgen. Es handelt sich um einen internen Archivtest.
    past = {i: values[i] for i in PAST}
    t, a, b, strength, e, pred, df, F = predict(past, radius)
    y = Box(values[18]-radius, values[18]+radius)
    assert t[b].hi < y.lo and y.hi < t[b].lo + Q(1, 4)
    x = t[b]-t[a]
    D = y-(t[a]+t[b])/2
    assert x.lo > 0 and D.lo > 0
    residual = F(y)
    lag = pred-y
    # Unter der zusätzlichen Aufteilung (1±λ)/2 gilt
    # F_λ(y) = F_1(y) + (1-λ) e D |x|.
    inferred = 1 + residual/(e*D*x)
    assert inferred.lo <= label <= inferred.hi
    if label == 1:
        assert lag.lo <= 0 <= lag.hi and residual.lo <= 0 <= residual.hi
    else:
        assert lag.hi < 0 and residual.hi < 0
    # Zusätzlich reine Mittelpunktsrechnung zum Vergleich mit älteren Tests.
    Y = values[18]
    dx = past[b]-past[a]
    mean = (past[b]+past[a])/2
    R = (19 - 8*(Y-past[1])**2 + 16*(Y-past[2])**2 - 9*(Y-past[15])**2
         + (1-strength)*((Y-past[16])**2 + (Y-past[a])**2) + (Y-past[b])**2)
    assert residual.lo <= R <= residual.hi
    center_error = abs(1 + R/(strength*(Y-mean)*dx) - label)
    # Rückwirkung am jeweils tatsächlichen λ der Vergleichsreihe. Hier erst
    # wird der im Archiv vorgegebene Koppelwert ausdrücklich eingesetzt.
    e0 = Q(1, 10**11)
    assert e.lo <= e0 <= e.hi
    u = t[16]-t[15]
    w16, w18 = (Box(values[n+i]-radius, values[n+i]+radius) for i in (16, 18))
    H = (y-t[16])**2 + D**2 + x**2/4 + label*D*x
    dF16 = 2*(-8*(t[16]-t[0]) + 16*(t[16]-t[1]) - 9*(t[16]-t[2]) + (1-e0)*u)
    shift = w18*H/u**2
    recoil = shift*dF16/2
    new_weight = w16 + shift
    dI_de = (w16*u**2+w18*H)/2
    dI_dlam = e0*w18*D*x/2
    assert Q("-0.01543") < recoil.lo <= recoil.hi < Q("-0.01387")
    assert Q("0.04987") < new_weight.lo <= new_weight.hi < Q("0.08011")
    assert dI_de.lo > 0 and dI_dlam.lo > 0
    # Identität auch abseits F16=0, mit einer endlichen Verschiebung.
    # Der Wechsel von e0 auf e(t) betrifft nur die zwei Korrekturen am
    # Leser. Am früheren Glied 15→16 bleibt e0 vorgegeben.
    for delta in (Q(0), Q(1, 10**5)):
        v = past | {16: past[16]+delta}
        d = v[16]-v[15]
        h = (Y-v[16])**2 + (Y-mean)**2 + dx**2/4 + label*(Y-mean)*dx
        f = 19-8*(v[16]-v[0])**2+16*(v[16]-v[1])**2-9*(v[16]-v[2])**2+(1-e0)*d**2
        if delta:
            assert f != 0
        z = values[n+18]
        w = values[n+16]
        assert calibrate(v)-e0 == f/d**2
        assert -(w+z*h/d**2)*f/2 + z*h*calibrate(v)/2 == -w*f/2 + z*h*e0/2
    return dict(e=e, F18=residual, dt18_Prognose_minus_Archiv=lag,
                F18_Ableitung=df, lambda_invers=inferred, Delta_J16=recoil,
                w16_neu=new_weight, dI_de=dI_de, dI_dlambda=dI_dlam,
                F18_Zentrum_abs=Box(abs(R)), lambda_Zentrum_Fehler_abs=Box(center_error))


def run():
    model, _ = read("Modell")
    check_order(model)
    rows = read("Zeugen")
    alt = read("Zentren")
    originals = {(r["n"], Q(r["d"])): [Q(x, 10**72) for x in r["center"]] for r in rows}
    assert len(originals) == len(rows) == 22 and len(alt) == 44
    groups = {Q(1): originals, Q("0.993"): {}, Q("0.99999"): {}}
    for r in alt:
        key = (r["N"], Q(r["d"]))
        label = Q(r["lambda_fixed"])
        assert label in groups and label != 1 and key not in groups[label]
        v = list(map(Q, r["t_w"]))
        # Die Kontrollzentren enthalten an 17/20 die identischen Sollzeiten.
        # Die tatsächlich eingesetzten Uhren sind wegen identischer Impulse
        # dieselben wie im zugehörigen S1-Fall, dort bereits exakt gespeichert.
        ref = originals[key]
        assert v[17] == v[20] == (ref[17]+ref[20])/2
        for i in (17, 20):
            v[i] = ref[i]
        groups[label][key] = v

    out = {}
    classes = {Q(1): "A7", Q("0.993"): "p993", Q("0.99999"): "p99999"}
    for label, data in groups.items():
        assert data.keys() == originals.keys()
        radius = Q(1, 10**(64 if label == 1 else 45))
        results = []
        for (n, _), values in data.items():
            assert len(values) == 2*n
            results.append(evaluate(values, n, radius, label))
        hull = {k: Box(min(v[k].lo for v in results), max(v[k].hi for v in results))
                for k in results[0]}
        assert hull["lambda_Zentrum_Fehler_abs"].hi < Q("1e-33")
        assert (hull["lambda_invers"]-label).bound() < Q("1e-9")
        if label == 1:
            assert hull["F18_Zentrum_abs"].hi < Q("7e-73")
            assert hull["F18"].bound() < Q("1e-60")
        elif label == Q("0.993"):
            assert Q("-5.10e-35") < hull["F18"].lo <= hull["F18"].hi < Q("-4.61e-35")
        else:
            assert Q("-7.28e-38") < hull["F18"].lo <= hull["F18"].hi < Q("-6.59e-38")
        out[classes[label]] = {
            "Anzahl": len(results), "lambda": str(label),
            "Quellradius": decimal(radius, True),
            "Anzahl_verschiedener_Eingabezentren": len({tuple(v[i] for i in PAST) for v in data.values()}),
            "Grenzen": {k: report(x) for k, x in hull.items()},
        }
    return {"Eingang": list(PAST), "Anzahl": 66, "Serien": out,
            "Entscheidung": "22 A7-Boxen vereinbar, 44 Kontrollboxen getrennt",
            "Voraussetzungen": "S1/S4-Boxen, gleiche Gerätestärke, frühere Uhr, kleinere Wurzel",
            "Rueckwirkung": "Bei festem w16 zusätzliche Reaktion. Bei freiem w16 exakte Umparametrisierung.",
            "Status": "Interner Archivtest, keine unabhängige Eichung"}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True, ensure_ascii=False))
