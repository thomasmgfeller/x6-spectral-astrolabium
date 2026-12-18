# SPDX-License-Identifier: Apache-2.0
"""Nulllastkontrolle über alle Kontakte, einschliesslich des neuen Orts X.

Simpson und RK4 aus #560 verwenden die aktuelle Impulsliste einschliesslich
beider Seiten der Zusatzfeder. Feldzeiten werden nicht ausgewertet.
"""
from math import isfinite
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "vorstudie"))
import versuche as v


def _mid(z):
    return (z.a + z.b) / (2 * v.B)


def pruefe(seq, records, H, inertia=v.Inertia):
    """Maximale absolute Differenz über beide Gitter und neun Werte je Kontakt."""
    if not __debug__:
        raise RuntimeError("Assertions erforderlich")
    assert len(seq) == len(records) and 3 <= len(seq) <= 11
    contacts = [({key: _mid(p) for key, p in j.items()}, _mid(C)) for _, j, C in seq]
    peak = 0.0
    for n in (128, 256):
        points = v.quad.simulate(contacts, _mid(H), _mid(inertia), n)
        for r, point in zip(records, points, strict=True):
            # Die Gegenrechnung fasst Feder- und Messwärme zusammen.
            ref = [r["q"], *r["Y"], *r["O"], r["S"], r["C"] + r["D"],
                   r["M"], r["Nachlauf"]]
            assert len(ref) == 9
            for x, y in zip(ref, v.quad.entries(point), strict=True):
                diff = abs(_mid(x) - y)
                assert isfinite(diff)
                peak = max(peak, diff)
    assert peak < 1e-8, peak
    return peak
