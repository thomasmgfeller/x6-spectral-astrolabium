"""Replay the exact four-layer product identity on the two archived N23 preparations.

From the repository root, use Python 3.10 or later:
    python -B research/rax_cqg/dust_collapse/methods/checks/bd_identity.py .
This compares rational midpoint evaluations. It does not validate stationarity.
"""

import argparse
import json
import sys
from fractions import Fraction
from importlib import import_module
from pathlib import Path


LAYER = (1, -9, 16, -8)
DEVICE_PAIRS = ((15, 16), (16, 18), (17, 18), (18, 7))


def midpoints(intervals):
    return [(Fraction(lo) + Fraction(hi)) / 2 for lo, hi in intervals]


def check_equal(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label}: {actual} != {expected}")


def compare(checkout):
    base = checkout / "research/rax_cqg/dust_collapse/y2_randantwort_v0_1"
    pair = json.loads((base / "inputs/N22.json").read_text(encoding="utf-8"))
    archive = json.loads((base / "inputs/N23.json").read_text(encoding="utf-8"))
    sys.path.insert(0, str(base))
    prepared = import_module("rand")
    model = import_module("original.modell")

    events = range(23)
    order = set(map(tuple, pair["relation"]))
    order.update((i, 22) for i in archive["Vergangenheit_22"])
    order.update((22, j) for j in archive["Zukunft_22"])
    check_equal(prepared.rel, order, "strict order")
    past = [{i for i, upper in order if upper == j} for j in events]
    future = [{j for lower, j in order if lower == i} for i in events]
    layers = {}
    for i, j in order:
        count = len(future[i] & past[j])
        layers[i, j] = LAYER[count] if count < len(LAYER) else 0

    # Both operators and squared gaps are expressed in the project's Y coordinates.
    # The dimensionless operator below is the physical B divided by 4/(sqrt(6) l^2).
    def dimensionless_bd(field, j):
        return -field[j] + sum(layers[i, j] * field[i] for i in past[j])

    corrections = {edge: -Fraction(1, 10**11) for edge in DEVICE_PAIRS}
    corrections[22, 7] = Fraction(archive["Zusatzkoeffizienten"]["eta"])
    corrections[22, 21] = Fraction(archive["Zusatzkoeffizienten"]["lambda"])
    expected_edges = {
        edge: coefficient + corrections.get(edge, 0) for edge, coefficient in layers.items()
    }
    check_equal(prepared.edges, {e: k for e, k in expected_edges.items() if k}, "edge weights")

    for side in ("heavy", "light"):
        box = archive["Randpraeparationen"][side]["Zwei_Links_Parameterrechteck"]
        y = midpoints(box["rohe_Uhren"])
        w = midpoints(box["Gewichte"])
        check_equal((len(y), len(w)), (len(events), len(events)), f"{side} field sizes")
        residuals, _, _ = model.evaluate(y, w, prepared.edges, Fraction(0))
        positive_d = dict(zip(model.POS, residuals[:len(model.POS)], strict=True))
        y_squared = [v**2 for v in y]
        one = [1] * len(events)
        for j in events:
            product = (dimensionless_bd(y_squared, j)
                       - 2 * y[j] * dimensionless_bd(y, j)
                       + y[j]**2 * dimensionless_bd(one, j))
            gaps = {i: (y[j] - y[i])**2 for i in past[j]}
            unmarked = sum(layers[i, j] * gap for i, gap in gaps.items())
            check_equal(product, unmarked, f"{side} product at {j}")
            if j in positive_d:
                marked = sum(corrections.get((i, j), 0) * gap for i, gap in gaps.items())
                check_equal(positive_d[j], 19 + product + marked, f"{side} density at {j}")
        print(f"{side}: {len(events)} product identities, {len(positive_d)} marked density rows exact")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path, help="root of the X6 Git checkout")
    compare(parser.parse_args().checkout.resolve())
