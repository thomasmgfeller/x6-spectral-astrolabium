# SPDX-License-Identifier: Apache-2.0
"""N12. Retrospective check using Lagrange bases and worst-case rounding.

For a prediction with weights L, each of the inputs and the target
may be wrong by 1/2 tick. The absolute error can change by at most
(1 + sum(abs(L))) / 2 ticks. The observed full travel has 1 tick
uncertainty. Times are exact. No claim about measurement noise.
"""
import json
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O")
p = Path(__file__).resolve().parent.parent / "n12"


def read(name):
    return json.loads((p / (name + ".json")).read_bytes())


def estimate(nodes, k, radii):
    prediction = Q(0)
    uncertainty = Q(1, 2)
    for i in nodes:
        weight = Q(1)
        for j in nodes:
            if j != i:
                weight *= Q(k-j, i-j)
        prediction += weight * radii[i]
        uncertainty += abs(weight) / 2
    return prediction, uncertainty


guesses = {(label, k): values for label, k, *values in read("forecast")}
measurements = {label: (Q(m), radii) for label, m, *radii in read("targets")}
assert len(guesses) == 39 and len(measurements) == 13
corners = []
for label, *initial in read("inputs"):
    mass, radii = measurements.pop(label)
    for k, target in zip((4, 6, 8), radii, strict=True):
        models = [(2,), (0, 2), (0, 1, 2)]
        predictions, bounds = zip(*(estimate(s, k, initial) for s in models))
        assert list(predictions) == guesses.pop((label, k))
        errors = [abs(x-target) for x in predictions]
        if mass == 0:
            assert max(errors) == 0
            continue
        travel = initial[0]-target
        upper = errors[2]+bounds[2]
        margin = min(errors[i]-bounds[i] for i in (0, 1))-upper
        assert travel > 1
        corners.append((upper/(travel-1), margin, bounds[2]))
assert len(corners) == 36 and not guesses and not measurements
fractions, margins, uncertainties = zip(*corners)
assert max(fractions) < Q(1, 1000) and min(margins) > 100
print("PASS | 117 predictions | Lagrange basis")
print("worst quadratic error uncertainty in ticks", max(uncertainties))
print("minimum certified advantage in ticks", min(margins))
print("maximum relative error bound in ppm, rounded up", -((-max(fractions)*10**6)//1))
