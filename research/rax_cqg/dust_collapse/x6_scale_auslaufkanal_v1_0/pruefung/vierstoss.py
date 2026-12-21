# SPDX-License-Identifier: Apache-2.0
"""Zertifizierte Entnahme am zweiten und jedem baugleichen Anschluss.

Die freie Bewegung wird analytisch propagiert. Alle Zahlen sind rationale
Grenzen. Es gibt weder Zeitschritte noch Gleitkommaoperationen.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import ceil, factorial, floor
import json


@dataclass(frozen=True)
class Intervall:
    lo: F
    hi: F

    def __post_init__(self):
        assert self.lo <= self.hi

    def __add__(self, other):
        b = box(other)
        return Intervall(self.lo + b.lo, self.hi + b.hi)

    __radd__ = __add__

    def __neg__(self):
        return Intervall(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return box(other) + (-self)

    def __mul__(self, other):
        b = box(other)
        werte = [v*w for v in (self.lo, self.hi) for w in (b.lo, b.hi)]
        return Intervall(min(werte), max(werte))

    __rmul__ = __mul__

    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        return box(1) if n == 0 else self * self**(n-1)

    def runden(self):
        n = 10**11
        return Intervall(F(floor(n*self.lo), n), F(ceil(n*self.hi), n))

    def grenzen(self, stellen=12):
        n = 10**stellen
        def formatieren(m):
            ganz, rest = divmod(abs(m), n)
            return ('-' if m < 0 else '') + f'{ganz}.{rest:0{stellen}d}'
        return [formatieren(floor(self.lo*n)), formatieren(ceil(self.hi*n))]

    def schnitt(self, other):
        # Leerer Schnitt löst über __post_init__ einen Fehler aus.
        b = box(other)
        return Intervall(max(self.lo, b.lo), min(self.hi, b.hi))


def box(x):
    return x if isinstance(x, Intervall) else Intervall(F(x), F(x))


def trig(winkel, art):
    """art=0 Cosinus, art=1 Sinus. Der Rest ab j=8 fällt alternierend."""
    assert 0 <= winkel <= 2 and art in (0, 1)
    unten = sum((-1)**j * winkel**(2*j+art) / factorial(2*j+art)
                for j in range(8))
    oben = unten + winkel**(16+art) / factorial(16+art)
    return Intervall(unten, oben).runden()


def energie(vy, d, vd, vr):
    # Die Wandfreiheit wird an beiden Enden jedes linearen Y-Abschnitts geprüft.
    return box(vy**2 + vd**2) * F(1, 32) + 2*d**2 + 2*vr**2


def run():
    if not __debug__:
        raise RuntimeError('Prüfung ohne Python-Optimierung starten.')
    zeiten = (F(1, 2), F(3, 5), F(3, 4), F(1))
    impulse = tuple(F(i, 100) for i in (18, -20, 7, -5))
    assert sum(abs(p) for p in impulse) == F(1, 2) and sum(impulse) == 0
    c = Intervall(-F(9, 40), F(0))
    # y ist Y−C, r ist R−7. Die Verschiebungen sind bei s=7 null.
    t_alt = y = vy = F(0)
    r = d = vd = arbeit = box(0)
    vr = box(1)
    daten = []
    lagen = [y]
    e = energie(vy, d, vd, vr)
    for t, p in zip(zeiten, impulse, strict=True):
        dt = t-t_alt
        assert dt > 0
        y += vy*dt
        lagen.append(y)
        assert -F(1, 2) < c.lo+y <= c.hi+y < F(1, 2)
        r += vr*dt
        if t_alt != 0:
            sin, cos = trig(8*dt, 1), trig(8*dt, 0)
            d, vd = d*cos + vd*sin*F(1, 8), vd*cos - 8*d*sin
        else:
            assert d == vd == box(0)
        e_vor = energie(vy, d, vd, vr)
        e_vor.schnitt(e)
        # Auch beim vierten Stoss liegt der Zeiger noch unter der Schwelle.
        assert 0 < r.lo <= r.hi < 1
        h = r**4*(35 + r*(-84 + r*(70 - 20*r)))
        hp = 140*r**3*(1-r)**3
        def anschluss(y_dot, d_dot, r_dot):
            return y_dot - F(1, 4)*(h*d_dot + hp*d*r_dot)
        x_vor = anschluss(vy, vd, vr)
        dy, dd, dr = 16*p, -4*h*p, -F(1, 16)*hp*d*p
        vy, vd, vr = vy+dy, vd+dd, vr+dr
        x_nach = anschluss(vy, vd, vr)
        w = (p/2)*(x_vor+x_nach)
        arbeit += w
        e = energie(vy, d, vd, vr)
        (e-e_vor).schnitt(w)
        (e-2).schnitt(arbeit)
        d, vd, r, vr = [v.runden() for v in (d, vd, r, vr)]
        daten.append(dict(
            s=str(7+t), P=str(p), Y_minus_C=str(y), Y_Punkt=str(vy),
            D=d.grenzen(), D_Punkt=vd.grenzen(), R_minus_7=r.grenzen(),
            R_Punkt=vr.grenzen(), Sprung_Y_Punkt=str(dy),
            Sprung_D_Punkt=dd.grenzen(), Sprung_R_Punkt=dr.grenzen(),
            x_Punkt_vor=x_vor.grenzen(), x_Punkt_nach=x_nach.grenzen(),
            Stossarbeit=w.grenzen(), Energie_nach=e.grenzen()))
        t_alt = t

    assert lagen == [0, 0, F(36, 125), F(6, 25), F(11, 25)] and vy == 0
    differenz = energie(vy, d, vd, vr)-2
    gemeinsam = differenz.schnitt(arbeit)
    for pruefung in (arbeit, differenz):
        assert F('-0.003514') < pruefung.lo <= pruefung.hi < -F(7, 2000)
    # Ohne die Änderung der Zeigerenergie wäre die Bilanz strikt positiv.
    rest = 2*d**2 + F(1, 32)*vd**2
    assert rest.lo > 0
    return dict(
        C=['-9/40', '0'], Y_gesamter_Bereich=['-9/40', '11/25'],
        Wandnachweis='Y ist zwischen den Stössen linear und nach dem letzten Stoss konstant.',
        Budget='1/2', Stossdaten=daten,
        Methode='Rationale Intervalle, Sinus und Cosinus mit acht und neun Taylor-Termen. '
                'Nach aussen gerundet auf elf Stellen bei Trigonometrie und Folgezuständen.',
        Energie_anfangs='2', Energie_nachher=(differenz+2).grenzen(),
        Energieaenderung=differenz.grenzen(), Arbeit_am_Anschluss=arbeit.grenzen(),
        Arbeit=gemeinsam.grenzen(), Ohne_Zeigerarbeit=rest.grenzen(),
        Entnahme_groesser_als='7/2000')


if __name__ == '__main__':
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
