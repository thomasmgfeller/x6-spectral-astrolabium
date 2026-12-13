"""Blind coverage control for 14 pre-calibrated directions on the same round shell.

Scope: full acceptance or precisely one missing open 90-degree spherical lune.
A confirmed miss requires known emission, a bounded reception window, a live
receiver and coverage as the only source of loss. Unknown reports may be censored.
The input to the reader contains sensor identities and reports only. The protocol
class must be declared in advance. This script tests angular instrument records,
not geometry inferred from a causal set.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import acos, degrees, sqrt


ANGLES = {
    "east": (1, 0, 0), "west": (-1, 0, 0),
    "north": (0, 1, 0), "south": (0, -1, 0),
    "up": (0, 0, 1), "down": (0, 0, -1),
}
ANGLES.update({f"corner{i}": v for i, v in enumerate(product((-1, 1), repeat=3))})

HIT, MISS, UNKNOWN = "hit", "confirmed_miss", "unknown"
LUNE_CLASS, OPEN_CLASS = "full_or_quarter_lune", "arbitrary_mask"


def read(reports, protocol):
    """A negative report certifies loss of coverage, without estimating its area.

    Full or one missing quarter-lune is an experimental model assumption.
    A partial register with no miss receives a conservative undecided answer.
    A certificate of full coverage is never returned for an arbitrary mask.
    """
    if protocol not in (LUNE_CLASS, OPEN_CLASS):
        raise ValueError("Unknown protocol")
    if not set(reports) <= ANGLES.keys() or not set(reports.values()) <= {HIT, MISS, UNKNOWN}:
        raise ValueError("Invalid identity or report")
    if MISS in reports.values():
        return "incomplete"
    if protocol == LUNE_CLASS and all(reports.get(k) == HIT for k in ANGLES):
        return "full within class"
    return "undetermined"


def dot(u, v):
    return sum(a*b for a, b in zip(u, v, strict=True))


def perpendicular_frame(q):
    """First two columns of a quaternion rotation, without the positive divisor."""
    w, x, y, z = q
    u = (w*w+x*x-y*y-z*z, 2*(x*y+w*z), 2*(x*z-w*y))
    v = (2*(x*y-w*z), w*w-x*x+y*y-z*z, 2*(y*z+w*x))
    if dot(u, v) != 0 or dot(u, u) != dot(v, v) or dot(u, u) == 0:
        raise ArithmeticError("Invalid wedge orientation")
    return u, v


def lune_records(q):
    # Its two orthogonal inward normals define an open spherical lune of area pi.
    a, b = perpendicular_frame(q)
    return {key: MISS if dot(a, n) > 0 and dot(b, n) > 0 else HIT
            for key, n in ANGLES.items()}


def band_records():
    # The open band 1/32 < z < 17/32 removes exactly a quarter of the sphere.
    # Its boundaries have positive distance from all 14 directions (point sensors).
    result = {}
    for key, n in ANGLES.items():
        z_squared = Fraction(n[2]**2, dot(n, n))
        lost = n[2] > 0 and Fraction(1, 32)**2 < z_squared < Fraction(17, 32)**2
        result[key] = MISS if lost else HIT
    return result


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable every check.")
    full = {key: HIT for key in ANGLES}
    assert read(full, LUNE_CLASS) == "full within class"
    # Identical observations although the second mask has 75% acceptance.
    assert band_records() == full
    assert read(full, OPEN_CLASS) == read(band_records(), OPEN_CLASS) == "undetermined"
    assert read({}, LUNE_CLASS) == "undetermined"
    assert read({**full, "east": UNKNOWN}, LUNE_CLASS) == "undetermined"
    assert read({k:v for k,v in full.items() if k != "east"}, LUNE_CLASS) == "undetermined"
    assert read({**full, "east": UNKNOWN, "up": MISS}, LUNE_CLASS) == "incomplete"

    frames = set()
    misses = Counter()
    for q in product(range(-2, 3), repeat=4):
        if not any(q):
            continue
        frame = perpendicular_frame(q)
        norm = sum(i*i for i in q)
        key = tuple(tuple(Fraction(x, norm) for x in col) for col in frame)
        if key in frames:
            continue
        frames.add(key)
        records = lune_records(q)
        assert read(records, LUNE_CLASS) == "incomplete"
        misses[tuple(records.values()).count(MISS)] += 1
        # If all negative signals are unavailable, do not call that positive evidence.
        assert read({k: (UNKNOWN if v == MISS else v) for k,v in records.items()},
                    LUNE_CLASS) == "undetermined"
    # Analytic bound: for unit u, a=max|u_i|, b=||u||_1/sqrt(3).
    # a*b >= dot(u,u)/sqrt(3) = 1/sqrt(3), so max(a,b)>=3**(-1/4).
    # A 90-degree lune with normals n_1,n_2 contains the cap of angular radius
    # 45 degrees about (n_1+n_2)/sqrt(2). Hence each orientation hits one sensor.
    covering_radius = degrees(acos(3**(-0.25)))
    assert covering_radius < 45
    print(f"{len(ANGLES)} directions; covering radius <= {covering_radius:.6f} degrees")
    print(f"{len(frames)} distinct test orientations; misses per orientation: {dict(sorted(misses.items()))}")
    print("Full, 75% band with identical records, and censored decision controls passed.")


if __name__ == "__main__":
    main()
