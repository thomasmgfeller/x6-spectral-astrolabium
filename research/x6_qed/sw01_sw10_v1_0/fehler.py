"""SW06. Six-state test with exact rational path weights. No input files."""
from fractions import Fraction as Q
from itertools import product
import json

STATES = {axis+sign: tuple(direction*int(a == axis) for a in "XYZ")
          for axis in "XYZ" for sign, direction in [("+",1),("-", -1)]}


def rotate(axis, state):
    """Pauli conjugation of a Bloch vector."""
    return tuple(x if a == axis else -x for a, x in zip("XYZ",state))


def enumerate_paths(s, e):
    assert 0 <= s <= 1 and 0 <= e <= Q(1,2)
    result = {}
    for name, state in STATES.items():
        averaged = [Q(0)] * 3
        weights = [Q(0), Q(0)]
        for a, b in product("XY", repeat=2):
            target = rotate(b, rotate(a, state))
            negative = a != b
            for flip, likelihood in [(False, 1-e), (True, e)]:
                reading = negative ^ flip
                weights[reading] += likelihood / 4
                decoded = rotate("Z", target) if reading else target
                for j, x in enumerate(decoded):
                    averaged[j] += likelihood * s * x / 4
        assert weights == [Q(1,2)] * 2
        result[name] = (1 + sum(x*y for x,y in zip(state,averaged))) / 2
    return result


def run():
    points = []
    cases = dict(above=0, equal=0, below=0)
    for i, j in product(range(41), repeat=2):
        v, s = Q(i,40), Q(j,40)
        e = (1-v)/2
        f = enumerate_paths(s, e)
        mean = sum(f.values()) / len(f)
        assert mean == Q(1,2) + s*(1+2*v)/6
        assert (mean > Q(2,3)) == (s*(1+2*v) > 1)
        assert (mean == Q(2,3)) == (s*(1+2*v) == 1)
        cases["above" if mean > Q(2,3) else "below" if mean < Q(2,3) else "equal"] += 1
        if i % 10 == 0 and j % 10 == 0:
            points.append(dict(v=v, s=s, e=e, state_fidelities=f, mean=mean))
    thresholds = []
    for i in range(101):
        v = Q(i,100)
        boundary = 1 / (1+2*v)
        assert sum(enumerate_paths(boundary, (1-v)/2).values()) == 4
        if i % 10 == 0:
            thresholds.append(dict(v=v, equality_s=boundary))
    return dict(step="SW06", grid_counts=cases, exact_boundary_checks=101,
                selected_points=points, thresholds=thresholds)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(run(), default=str, sort_keys=True, indent=2))
