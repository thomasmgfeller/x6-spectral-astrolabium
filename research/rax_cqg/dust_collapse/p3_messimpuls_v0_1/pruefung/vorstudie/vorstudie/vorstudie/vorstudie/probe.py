# SPDX-License-Identifier: Apache-2.0
"""Gleitkomma-Gegenprobe für 56 Wege mit externen Lasten null, ohne Bogenformeln.

Simpson-Integration der Zeit und der beiden fortlaufenden Winkeldifferenzen
in sechs Halbphasen. Die Radgeschwindigkeit folgt an jedem Stützpunkt aus
der Energiebilanz. Die Gitterkontrolle ersetzt keinen Intervallnachweis.
"""
import sys
from math import fsum, pi, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = ROOT / 'vorstudie'
sys.path[:0] = [str(BASE)]
import laufzeit as l

h = l.h
PAIRS = (('t16', 't17'), ('t11', 't20'))
ETA = 1 / 8192
BETA = 1 / 16


def increment(row, H, i):
    """Nur die Eingänge des Kontakts und die Materialkonstante übernehmen."""
    def midpoint(x):
        return (x[0] + x[1]) / (2 * h.B)

    assert row['parent'] == str(i - 1)
    j = {'t' + key: midpoint(z) for key, z in row['F'].items()}
    j['t' + str(i)] = midpoint(row['T'])
    j['u' + row['parent']] = midpoint(row['U'])
    j['u' + str(i)] = midpoint(row['V'])
    j['t*'] = 0.0
    j['u*'] = -midpoint(row['U']) - midpoint(row['V'])
    spring = (H.a + H.b) / (2 * h.B) * fsum(midpoint(z)**2 for z in row['s'].values())
    if i > 8:
        assert all(x not in j for pair in PAIRS for x in pair)
    return j, spring


def energy(p):
    return fsum(x*x for x in p.values()) / 2


def omega(p):
    return [p.get(a, 0.0) - p.get(b, 0.0) for a, b in PAIRS]


def simulate(contacts, n):
    assert n > 0 and n % 2 == 0
    P = {}
    q = sqrt(128.0)
    Y = [0.0, 0.0]
    D = M = 0.0
    result = []

    def tap():
        nonlocal q, D, M
        old = q
        q = old / (1 + ETA)
        p = ETA * q
        D += old * p / 2
        M += p*p / (2 * ETA)

    def balance():
        assert abs(fsum([q*q/2, energy(P), D, M]) - 64) < 1e-11

    for i, (j, C) in enumerate(contacts, 8):
        p1 = P.copy()
        for k, z in j.items():
            p1[k] = P.get(k, 0.0) + z
        before, after = energy(P), energy(p1)
        O = omega(P)
        dO = omega(j)
        mid = [(P.get(k, 0.0), j.get(k, 0.0)) for k in p1]
        S = 0.0
        if i > 8:
            tap()  # Winkel null

        for phase in range(3):
            def speed(u):
                if phase == 0:
                    # Feder aufziehen.
                    stored = before + C*u*u
                elif phase == 1:
                    # Alle Arbeitsrotoren einschliesslich der Gegenrotoren.
                    stored = C + fsum((v + u*d)**2 for v, d in mid)/2
                else:
                    # Verbleibende Federenergie und bereits angefallene Wärme.
                    stored = after + C*(1-u)**2 + C*u*(2-u)/16
                return sqrt(2 * fsum((64.0, -D, -M, -stored)))

            for half in (0, 1):
                assert abs(speed(half/2) - q) < 1e-11
                times, moments = [], []
                for k in range(n + 1):
                    u = (half*n + k) / (2*n)
                    weight = 1 if k in (0, n) else (4 if k % 2 else 2)
                    ds = weight / speed(u)
                    times.append(ds)
                    if phase == 1:
                        moments.append(u*ds)
                duration = fsum(times) / (6*n)
                ramp = (0.0, fsum(moments)/(6*n), duration)[phase]
                S += duration
                for a in (0, 1):
                    Y[a] += O[a]*duration + dO[a]*ramp
                q = speed((half+1)/2)
                if i > 8:
                    tap()  # Je ein Kontakt bei 1/2, 1, ..., 3

        P = p1
        D += C/16
        balance()
        free = (2*pi - 3) / q
        S += free
        for a, w in enumerate(omega(P)):
            Y[a] += free*w

        # Zuerst beide Winkel ablesen. Die Phasen bleiben über alle
        # Ereignisse erhalten, die Impulse ändern sich jeweils paarweise.
        for (a, b), y in zip(PAIRS, Y, strict=True):
            J = y / 32
            P[a] -= J
            P[b] += J
            M += J*J
            q = sqrt(q*q + 2*J*(P[a]-P[b]))
            balance()

        if i == 8:
            for a, b in PAIRS:
                old = P[a]-P[b]
                p = BETA * (old/(1+BETA)) / 2
                P[a] -= p
                P[b] += p
                D += old*p/2
                M += p*p/BETA
                balance()
        result.append(dict(q=q, Y=Y.copy(), O=omega(P), S=S, D=D, M=M))
    return result


def probe():
    results = {}
    for tag, mode, H, series in h.cases():
        contacts = [increment(series['0'*(i-7)][0], H, i) for i in (8, 9, 10)]
        coarse = simulate(contacts, 256)
        fine = simulate(contacts, 512)
        for a, b in zip(coarse, fine, strict=True):
            def entries(t):
                return [t['q'], *t['Y'], *t['O'], t['S'], t['D'], t['M']]
            assert all(abs(x-y) < 1e-10 for x,y in zip(entries(a),entries(b),strict=True))
        results[tag + '/' + mode] = fine
    assert len(results) == 56
    return results


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions erforderlich.')
    probe()
    print('PASS 56 Nullwörter · 168 Umläufe · Simpson mit 256 und 512 Schritten je Halbphase')
