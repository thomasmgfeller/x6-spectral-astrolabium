# SPDX-License-Identifier: Apache-2.0
"""Informationsbedarf der Paarregel. Getrennter Versuch zur steuerbaren Endwahl."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Ohne -O oder -OO starten.')
sys.path.insert(0, str(Path(__file__).resolve().parent/'ref'))
from boxen import aufbau15
from ordnung import Q, A, DW, GRENZEN, schalte
from nachweis import diff, spalte
from vergleich import differenz, ZIELE
from intervalle import I

EPS = (Q('2.2e-9'), Q('5.3e-11'))
U = GRENZEN['U']
L = (U[1]-U[0])/10**6  # Länge in d, nicht D
assert L == Q('2.5e-9') and A == Q('1.5e-9') and DW == Q('.01')


def schalter():
    for s in (-1, 1):
        for k in (0, 1):
            basis = schalte('U', None, s, k)
            assert all(schalte('U', D, s, k) == basis for D in (*U, Q(1941)))
            # Die Kanalmitte ist affin in D. Die Steigungen sind unabhängig von s.
            for m, slope in [('L', Q('.00635995')), ('B', -Q('.40090710')/149)]:
                def mittel(z):
                    j = schalte(m, z, s, k)
                    assert s*(j[2]-j[3]) > 0
                    return (j[2]+j[3])/2
                a, b = GRENZEN[m]
                assert (mittel(b)-mittel(a))/(b-a) == slope != 0
                assert schalte(m, a, s, k)[3] != schalte(m, b, s, k)[3]  # P15 affin
    print('PASS L,B: D aus der Kanalmitte. U: gleiche Schalterdaten für beide D-Ränder je s und Auslese.')


def spalten(box, mode, keys):
    T, r, _, _, b, free, _, _, w, _, _ = box
    idx = [free.index(len(b)//2+j) for j in (16, 19)]
    jac = [[diff(p, i) for i in range(len(T))] for p in T]
    a, h = GRENZEN[mode]
    units = {'d': (-1, (h-a)/(2*10**6)), 'a': (-2, A), 'W': (-3, DW)}
    result = {}
    for key in keys:
        j, scale = units[key]
        u = spalte(T, r, w, idx, j, scale, jac)
        result[key] = tuple(I(*q) for q in u[:2])
    return result


def minimum(slopes, length, count):
    # Eine Koordinate erzwingt count Nachrichten. Gleich lange Eingangsintervalle
    # mit Mittelpunktantwort genügen für beide Koordinaten zugleich.
    assert all(q.l > 0 for q in slopes)
    assert any(length*q.l > 2*(count-1)*e for q, e in zip(slopes, EPS, strict=True))
    assert all(length*q.h < 2*count*e for q, e in zip(slopes, EPS, strict=True))


def randabstand(n, slopes, length, target):
    # Vorgeprüfte Intervalle aus I1.5 für die zusätzlichen Enden, jeweils
    # gegenüber der Alternative Nr. 2, also der hier festgelegten Paarregel.
    for k, (q, e, g) in enumerate(zip(slopes, EPS, target, strict=True)):
        offsets = [Q(0)]
        if n == 26:
            for i, j in ((0, 2), (1, 2), (2, 3)):
                sign = 1 if i == 2 else -1
                offsets.extend(sign*Q(v)/10**9 for v in ZIELE[i, j][2*k:2*k+2])
        width = max(offsets)-min(offsets)
        assert width <= (Q('9.44e-9'), Q('1.28e-10'))[k]
        assert length*q.l-width > Q(g) > 2*e


def haupt():
    for mode in 'LBU':
        for n, end in ((25, ()), (26, (11, 13))):
            z = aufbau15(mode, 2*n-51, end)
            assert z[-1] == 'OK'
            v = spalten(z, mode, 'aW' if mode != 'U' else 'aWd')
            na = 9 if n == 25 else 10
            nw = 14 if mode == 'B' else 15
            minimum(v['a'], 2*A, na)
            minimum(v['W'], 2*DW, nw)
            randabstand(n, v['a'], 2*A, ('3.0e-8', '5.4e-10'))
            randabstand(n, v['W'], 2*DW, ('4.85e-8', '1.30e-9'))
            if mode == 'U':
                rates = tuple(-w for w in v['d'])
                nd = 519 if n == 25 else 523
                minimum(rates, L, nd)
                randabstand(n, rates, L, ('2.22e-6', '5.49e-8'))
                if n == 26:
                    pair = z
            else:
                nd = 1  # Gemeinsame Kenntnis beider Kanäle.
            print(f'PASS Paarregel {mode} N{n} | Nachrichten separat D={nd}, a={na}, W={nw}. '
                  'Randabstände auch bei Endwechsel geprüft.', flush=True)
    return pair


def zusatz(pair):
    # Getrennter Versuch. Ein informierter Sender darf Ende UND Nachricht wählen.
    # Für eine notwendige Schranke sind sogar bedingt zulässige Äste überall erlaubt.
    base = aufbau15('U', 1, ())
    one = aufbau15('U', 1, (11,))
    last = aufbau15('U', 1, (13,))
    assert (base[-1], one[-1], pair[-1], last[-1]) == ('OK', '?', 'OK', 'OK')
    for box in (base, one, last):
        dx, dy = spalten(box, 'U', 'd')['d']
        assert dx.h < 0 and dy.h < 0
        if box is base:
            mx, my = -dx, -dy
    assert 899 < mx.l <= mx.h < Q('899.014') and Q('22.1477') < my.l <= my.h < Q('22.1481')
    shifts = [differenz(base, box)[:2] for box in (one, pair, last)]
    # Alle folgenden Ausgabewerte in Milliardsteln.
    targets = [(('.5974', '.6095'), ('.02307', '.02338')),
               (('1.63054', '1.66164'), ('.036668', '.037438')),
               (('9.06024', '9.06037'), ('.118963', '.118967'))]
    for row, lim in zip(shifts, targets, strict=True):
        for v, (l, h) in zip(row, lim, strict=True):
            assert Q(l) < v.l <= v.h < Q(h)
    ex, ey = [e*10**9 for e in EPS]
    length = L*10**9
    # Länge der Hüllen der d-Werte je Nachricht in Einheiten 10^-9.
    gx = Q('9.06024')-Q('1.66164')-2*ex
    assert gx > 0
    joined = (2*ey+Q('.118967'))/my.l - gx/mx.h
    small = (2*ey+Q('.037438'))/my.l
    single = (2*ey+Q('.118967')-Q('.118963'))/my.l
    assert 366*max(joined, small, single) < length
    # 389 gleich breite Zellen. Erste Hälfte Grundform, zweite Hälfte Paar.
    # Empfänger gibt den Grundwert an der Zellmitte plus halbe Untergrenze aus.
    for rate, lim, e in zip((mx, my), targets[1], (ex, ey), strict=True):
        low, high = map(Q, lim)
        error = max(low/2, rate.h*length/(2*389)-low/2, high-low/2)
        assert error < e
    assert 2**8 < 367 <= 389 <= 2**9
    print('PASS Zusatz U N26 | Endwahl durch Sender, nur D unbekannt. 367 bis 389 Nachrichten, genau 9 Bit.')


if __name__ == '__main__':
    schalter()
    zusatz(haupt())
