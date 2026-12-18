# SPDX-License-Identifier: Apache-2.0
"""Numerische Gegenrechnung zum lokalen Federabschluss.

Für die Eingänge und die Impulsbelegung verwenden wir #559 (probe.py).
Die aktive Bewegung wird aus der Energiebilanz mit Simpson integriert.
Den freien Federweg löst RK4 bis zum ersten Vorzeichenwechsel. Eine
Bisektion auf dem letzten Schritt bestimmt die Dauer und die Stosswärme.
Weder Gang noch Feldabstände gelangen in den mechanischen Löser.
"""
from importlib.util import module_from_spec, spec_from_file_location
from math import fsum, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "vorstudie" / "probe.py"
spec = spec_from_file_location("winkelprobe", SOURCE)
base = module_from_spec(spec)
spec.loader.exec_module(base)
PAIRS = (("t16", "t17"), ("t11", "t20"))
ETA, BETA = 1 / 8192, 1 / 16


def discharge(C, H, inertia, n):
    """Rückgabe von erster Nullstelle und kinetischer Energie dort."""
    assert C > 0 and H > 0 and inertia >= 0 and n > 0
    mass = inertia + C / (16 * H)
    stiffness = C / 8
    w2 = stiffness / mass
    dt = 1 / (4 * n * sqrt(w2))

    def rk4(x, v, h):
        k1, a1 = v, -w2 * x
        k2, a2 = v + h * a1 / 2, -w2 * (x + h * k1 / 2)
        k3, a3 = v + h * a2 / 2, -w2 * (x + h * k2 / 2)
        k4, a4 = v + h * a3, -w2 * (x + h * k3)
        return (x + h * (k1 + 2 * (k2 + k3) + k4) / 6,
                v + h * (a1 + 2 * (a2 + a3) + a4) / 6)

    x, v = 1.0, 0.0
    for j in range(12 * n):
        u, r = rk4(x, v, dt)
        assert r < 0 and u < x
        assert abs(u * u + r * r / w2 - 1) < 1e-11
        if u <= 0:
            lo, hi = 0.0, dt
            for _ in range(48):
                mid = (lo + hi) / 2
                if rk4(x, v, mid)[0] > 0:
                    lo = mid
                else:
                    hi = mid
            root = (lo + hi) / 2
            end, velocity = rk4(x, v, root)
            kinetic = mass * velocity**2 / 2
            assert abs(end) < 1e-14 and velocity < 0
            assert abs(16 * kinetic / C - 1) < 1e-11
            return j * dt + root, kinetic
        x, v = u, r
    raise ArithmeticError("Kein Nulldurchgang im Suchfenster")


def simulate(contacts, H, inertia, n):
    """Energie und Phasen für eine Nulllastfolge. D umfasst die Stosswärme."""
    assert n > 0 and n % 2 == 0
    bank, q, Y = {}, sqrt(128), [0.0, 0.0]
    D = M = 0.0
    results = []

    def wheel_pickup():
        nonlocal D, M, q
        initial = q
        q /= 1 + ETA
        p = ETA * q
        D += initial * p / 2
        M += p * p / (2 * ETA)

    def check(stored=0.0):
        total = fsum((q * q / 2, base.energy(bank), D, M, stored))
        assert abs(total - 64) < 1e-11 and q > 0

    for i, (j, C) in enumerate(contacts, 8):
        post = bank.copy()
        for key, increment in j.items():
            post[key] = bank.get(key, 0.0) + increment
        before, after = base.energy(bank), base.energy(post)
        start, change = base.omega(bank), base.omega(j)
        motion = [(bank.get(k, 0.0), j.get(k, 0.0)) for k in post]
        S = 0.0
        if i > 8:
            wheel_pickup()
        check()
        for phase in range(3):

            def speed(u):
                if phase == 0:
                    stored = before + C * u * u
                elif phase == 1:
                    stored = C + fsum((p + u * dj)**2 for p, dj in motion) / 2
                else:
                    # Aktive Entspannung mit 1/16 verbleibender Energie.
                    stored = after + C * (1 - 15 * u * (2 - u) / 16)
                return sqrt(2 * fsum((64.0, -D, -M, -stored)))

            for half in range(2):
                assert abs(speed(half / 2) - q) < 1e-11
                times, moments = [], []
                for k in range(n + 1):
                    u = (half * n + k) / (2 * n)
                    weight = 1 if k in (0, n) else (4 if k % 2 else 2)
                    ds = weight / speed(u)
                    times.append(ds)
                    if phase == 1:
                        moments.append(u * ds)
                duration = fsum(times) / (6 * n)
                ramp = (0.0, fsum(moments) / (6 * n), duration)[phase]
                S += duration
                for a in range(2):
                    Y[a] += start[a] * duration + change[a] * ramp
                q = speed((half + 1) / 2)
                if i > 8:
                    wheel_pickup()
        bank = post
        check(C / 16)
        tail, heat = discharge(C, H, inertia, n)
        S += tail
        for a, w in enumerate(base.omega(bank)):
            Y[a] += tail * w
        D += heat
        check()

        for (a, b), y in zip(PAIRS, Y, strict=True):
            J = y / 32
            bank[a] -= J
            bank[b] += J
            M += J * J
            q = sqrt(q * q + 2 * J * (bank[a] - bank[b]))
            check()
        if i == 8:
            for a, b in PAIRS:
                old = bank[a] - bank[b]
                p = BETA * old / (2 * (1 + BETA))
                bank[a] -= p
                bank[b] += p
                D += old * p / 2
                M += p * p / BETA
                check()
        results.append(dict(q=q, Y=Y.copy(), O=base.omega(bank), S=S,
                            D=D, M=M, tail=tail))
    return results


def entries(t):
    return [t["q"], *t["Y"], *t["O"], t["S"], t["D"], t["M"], t["tail"]]


def probe():
    if not __debug__:
        raise SystemExit("Assertions erforderlich")
    results = {}
    for tag, mode, H, series in base.h.cases():
        contacts = [base.increment(series["0" * (i - 7)][0], H, i) for i in (8, 9, 10)]
        value = (H.a + H.b) / (2 * base.h.B)
        for label, inertia in (("einzeln", 0.0), ("gekoppelt", ETA)):
            coarse = simulate(contacts, value, inertia, 128)
            fine = simulate(contacts, value, inertia, 256)
            for a, b in zip(coarse, fine, strict=True):
                assert all(abs(x - y) < 1e-10
                           for x, y in zip(entries(a), entries(b), strict=True))
            results[(tag + "/" + mode, label)] = fine
    assert len(results) == 112
    return results


if __name__ == "__main__":
    probe()
    print("PASS 56 Nulllastfolgen, zwei Varianten, 336 Abschlüsse, Simpson und RK4")
