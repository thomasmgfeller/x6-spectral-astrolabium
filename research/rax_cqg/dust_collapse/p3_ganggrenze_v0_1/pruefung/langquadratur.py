# SPDX-License-Identifier: Apache-2.0
"""Numerische Gegenprobe mit und ohne Winkelstösse bis X48.

Aus #566 zweitweg.py. Für die freie Kette mit I = 0 berechnet die
Quadratur alle Kontakte aus den Impulslisten und Federenergien der
Punktfolge. Bei ausgelassenem Winkelabgriff ab 10 rechnet sie zusätzlich
die gesamte Folge ab 8 ohne Rad-, Winkel- und Geschwindigkeitstaster.
Die Winkel laufen auch bei fehlendem Abgriff weiter. Keine Feldzeiten,
analytischen Hubdauern oder Zustände aus dem Intervalllauf als Eingang.
"""
from math import fsum, isfinite, sqrt

PAIRS = (("t16", "t17"), ("t11", "t20"))
BETA = 1 / 16
SCALE = 10**72


def _mid(x):
    return (x.a + x.b) / (2 * SCALE)


def _energy(bank):
    return fsum(p*p for p in bank.values()) / 2


def _omega(bank):
    return [bank.get(a, 0.0) - bank.get(b, 0.0) for a, b in PAIRS]


def _discharge(C, H, n):
    """Freie Feder bis zur ersten absteigenden Nullstelle, danach Stosswärme."""
    assert C > 0 and H > 0
    mass = C / (16 * H)
    w2 = (C / 8) / mass
    dt = 1 / (4 * n * sqrt(w2))

    def rk4(x, v, h):
        k1, a1 = v, -w2 * x
        k2, a2 = v + h * a1 / 2, -w2 * (x + h * k1 / 2)
        k3, a3 = v + h * a2 / 2, -w2 * (x + h * k2 / 2)
        k4, a4 = v + h * a3, -w2 * (x + h * k3)
        return (x + h * (k1 + 2*k2 + 2*k3 + k4) / 6,
                v + h * (a1 + 2*a2 + 2*a3 + a4) / 6)

    x, v = 1.0, 0.0
    for i in range(12*n):
        nxt, speed = rk4(x, v, dt)
        assert speed < 0 and nxt < x
        assert abs(nxt*nxt + speed*speed/w2 - 1) < 1e-11
        if nxt <= 0:
            lo, hi = 0.0, dt
            for _ in range(48):
                mid = (lo + hi) / 2
                if rk4(x, v, mid)[0] > 0:
                    lo = mid
                else:
                    hi = mid
            root = (lo + hi) / 2
            end, velocity = rk4(x, v, root)
            heat = mass * velocity**2 / 2
            assert abs(end) < 1e-14 and velocity < 0
            assert abs(16 * heat / C - 1) < 1e-11
            return i*dt + root, heat
        x, v = nxt, speed
    raise ArithmeticError("Kein Nulldurchgang im Suchfenster")


def _simulate(contacts, H, nenner, rates, n, *, passive=False):
    """Simpson mit n Teilintervallen je Halbhub. D umfasst beide Wärmearten."""
    assert n > 0 and n % 2 == 0 and len(rates)==len(contacts) and min(rates)>0
    bank, q, Y = {}, sqrt(128), [0.0, 0.0]
    D = M = 0.0
    result = []

    def wheel_pickup():
        nonlocal D, M, q
        initial = q
        q /= 1 + eta
        p = eta * q
        D += initial * p / 2
        M += p * q / 2  # p²/(2 eta), mit stetigem Grenzwert bei eta = 0

    def balance(stored=0.0):
        e = fsum((q*q/2, _energy(bank), D, M, stored))
        assert abs(e - 64) < 1e-11 and q > 0

    for i, ((j, C), N) in enumerate(zip(contacts, nenner, strict=True)):
        eta = rates[i]
        k = None if passive or N is None else 1 / N
        if i:
            assert all(name not in j for pair in PAIRS for name in pair)
        post = bank.copy()
        for name, increment in j.items():
            post[name] = bank.get(name, 0.0) + increment
        before, after = _energy(bank), _energy(post)
        start, change = _omega(bank), _omega(j)
        motion = [(bank.get(a, 0.0), j.get(a, 0.0)) for a in post]
        S = 0.0
        if i and not passive:
            wheel_pickup()
        balance()
        for phase in range(3):
            def speed(u):
                if phase == 0:
                    stored = before + C*u*u
                elif phase == 1:
                    stored = C + fsum((p + u*dj)**2 for p, dj in motion)/2
                else:
                    stored = after + C*(1 - 15*u*(2-u)/16)
                return sqrt(2 * fsum((64.0, -D, -M, -stored)))

            for half in range(2):
                assert abs(speed(half/2) - q) < 1e-11
                times, moments = [], []
                for index in range(n+1):
                    u = (half*n + index)/(2*n)
                    weight = 1 if index in (0, n) else (4 if index % 2 else 2)
                    ds = weight / speed(u)
                    times.append(ds)
                    if phase == 1:
                        moments.append(u*ds)
                duration = fsum(times)/(6*n)
                ramp = (0.0, fsum(moments)/(6*n), duration)[phase]
                S += duration
                for a in range(2):
                    Y[a] += start[a]*duration + change[a]*ramp
                q = speed((half+1)/2)
                if i and not passive:
                    wheel_pickup()
        bank = post
        balance(C/16)
        tail, heat = _discharge(C, H, n)
        S += tail
        for a, w in enumerate(_omega(bank)):
            Y[a] += tail*w
        D += heat
        balance()

        if k is not None:
            for (a, b), y in zip(PAIRS, Y, strict=True):
                J = k*y
                bank[a] -= J
                bank[b] += J
                assert bank[a] > bank[b] and J > 0
                M += J*J
                q = sqrt(q*q + 2*J*(bank[a] - bank[b]))
                balance()
        if i == 0 and not passive:
            for a, b in PAIRS:
                old = bank[a] - bank[b]
                p = BETA * old / (2*(1+BETA))
                bank[a] -= p
                bank[b] += p
                D += old*p/2
                M += p*p/BETA
                balance()
        result.append((q, *Y, *_omega(bank), S, D, M, tail))
    return result


def pruefe(seq, records, H, nenner, eta):
    """Maximale absolute Differenz über beide Gitter und neun Werte pro Kontakt.

    Verglichen werden Mittelpunkte einzelner Modellläufe. Die Auswahl der
    gültigen Kontakte und der Nachweis für ganze Lastintervalle liegen beim
    Intervallprogramm. Bei Nenner None ab 10 werden zusätzlich die passiven
    Spannen ab 9 geprüft. Gesperrte Abgriffe gehören nicht in die Folge.
    """
    if not __debug__:
        raise RuntimeError("Aktive Assertions erforderlich")
    assert len(seq) == len(records) == len(nenner) and 1 <= len(seq) <= 51
    rad_only = any(N is None for N in nenner)
    if rad_only:
        assert list(nenner[:2]) == [128, 128] and all(N is None for N in nenner[2:])
        assert all(r["J"] == [] for r in records[2:])
    else:
        assert all(type(N) is int and N > 0 for N in nenner)
    contacts = [({key: _mid(p) for key, p in j.items()}, _mid(C)) for _, j, C in seq]
    rates = list(map(_mid,eta)) if isinstance(eta, (list, tuple)) else [_mid(eta)]*len(seq)
    peak = 0.0
    for n in (128, 256):
        points = _simulate(contacts, _mid(H), nenner, rates, n)
        for r, point in zip(records, points, strict=True):
            ref = (r["q"], *r["Y"], *r["O"], r["S"], r["C"]+r["D"],
                   r["M"], r["Nachlauf"])
            assert len(ref) == 9
            for x, y in zip(ref, point, strict=True):
                diff = abs(_mid(x) - y)
                assert isfinite(diff)
                peak = max(peak, diff)
        if rad_only:
            free = _simulate(contacts, _mid(H), nenner, rates, n, passive=True)
            for r, point in zip(records[1:], free[1:], strict=True):
                diff = abs(_mid(r["Frei"]) - point[5])  # S, inklusive Nachlauf
                assert isfinite(diff)
                peak = max(peak, diff)
    assert peak < 1e-8, peak
    return peak
