# SPDX-License-Identifier: Apache-2.0
"""Direkte Newtonprobe der vier Gleichungen in (t, v, u, B).

Nur die Mittelpunkte des ankommenden Zustands werden verwendet.
Die Dezimalprobe dient der Rechenkontrolle, nicht dem Intervallbeweis.
"""
from decimal import Decimal as D, localcontext

SCALE = 10**72


def _mid(interval):
    if hasattr(interval, "a"):
        lo, hi = interval.a, interval.b
    else:
        lo, hi = interval
    if lo > hi:
        raise ValueError("Leeres Intervall")
    return D(lo + hi) / (2 * SCALE)


def _linear(jacobian, rhs):
    """Gauss-Elimination mit Spaltenpivotsuche in der aktuellen Spalte."""
    a = [row + [b] for row, b in zip(jacobian, rhs, strict=True)]
    n = len(a)
    for j in range(n):
        i = max(range(j, n), key=lambda k: abs(a[k][j]))
        a[j], a[i] = a[i], a[j]
        if not a[j][j]:
            raise ArithmeticError("Singuläre Newton-Matrix")
        for i in range(j + 1, n):
            ratio = a[i][j] / a[j][j]
            for k in range(j + 1, n + 1):
                a[i][k] -= ratio * a[j][k]
    x = [D(0)] * n
    for i in reversed(range(n)):
        x[i] = (a[i][n] - sum(a[i][k] * x[k] for k in range(i + 1, n))) / a[i][i]
    return x


def solve(state, L, anchor, engaged):
    """Gekoppelte Kraft B = −n H (u−a) mit n = 0, 1, 2 oder 4."""
    with localcontext() as ctx:
        ctx.prec = 60
        S = D(786361718748578919257229775609) / (2 * 10**32)
        jump = D(3) / 2**40
        k, H, prev = (_mid(state[key]) for key in ("k", "H", "u"))
        load = _mid(L)
        if type(engaged) not in (bool, int) or engaged not in (0, 1, 2, 4):
            raise ValueError("Unbekannter Federfaktor")
        spring = int(engaged) * H
        a = _mid(anchor) if engaged else D(0)
        parents = []
        direct = []
        for _, interval, depth in state["active"]:
            if not 0 <= depth <= 3:
                raise ValueError("Unbekannte Schicht")
            c = D((1, -9, 16, -8)[depth])
            p = _mid(interval)
            if depth == 0:
                direct.append(p)
                c += jump
            parents.append((p, c))
        t0, = direct
        m0 = sum(c for p, c in parents)

        def equations(x):
            t, v, u, force = x
            w = S * (1 + v)
            e = t - t0 - 1
            m1 = sum(c * (t - p) for p, c in parents)
            m2 = sum(c * (t - p)**2 for p, c in parents)
            # Die zweite Zeile ist die Gewichtszeile multipliziert mit S.
            residual = [
                k * (u - e) + load - w * m1,
                k * (u - v) - S * (19 + m2) / 2,
                H * (u - prev) - k * (u - e) - k * (u - v) - force,
                force + spring * (u - a),
            ]
            jac = [
                [-k - w * m0, -S * m1, k, D(0)],
                [-S * m1, -k, k, D(0)],
                [k, k, H - 2 * k, D(-1)],
                [D(0), D(0), spring, D(1)],
            ]
            return residual, jac

        x = [t0 + 1, D(0), D(0), D(0)]
        for _ in range(18):
            residual, jac = equations(x)
            delta = _linear(jac, residual)
            x = [v - d for v, d in zip(x, delta, strict=True)]
            if max(map(abs, delta)) < D("1e-53"):
                break
        else:
            raise ArithmeticError("Newtonprobe nicht konvergiert")
        residual, _ = equations(x)
        residual[1] /= S
        if max(map(abs, residual)) >= D("1e-50"):
            raise ArithmeticError("Zu grosser Rest der lokalen Gleichungen")
        t, v, u, force = x
        if not (0 < t - t0 < 2 and all(t > p for p, c in parents) and 0 < S * (1 + v) < 1):
            raise ArithmeticError("Unzulässiger Lösungszweig")
        return x
