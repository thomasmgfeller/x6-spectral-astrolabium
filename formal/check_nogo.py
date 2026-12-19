#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Exact finite controls, Python 3.9+. Add --lean to require kernel checking."""

from fractions import Fraction
from itertools import product
from pathlib import Path
import argparse
import json
import shutil
import subprocess
import sys


def require(test, case):
    if not test:
        raise ValueError(case)


def birth_odds(n, common):
    # Parent 0 < 1. If n == 3, event 2 is an isolated spectator.
    # Enumerate every down-set with its own label, then normalize exactly.
    ideals = [mask for mask in range(1 << n) if not (mask & 2) or mask & 1]
    weights = {mask: 2 ** bin(mask).count("1") *
               (n + 1 if common or bin(mask).count("1") == 2 else 1)
               for mask in ideals}
    total = sum(weights.values())
    p = {m: Fraction(w, total) for m, w in weights.items()}
    require(sum(p.values()) == 1, ("normalizer", n))
    # Precursors {0,1} and {0} have union {0,1}.
    return p[3] / p[1]


def symmetry_count(outcomes, inputs):
    # The input swap fixes 00,11 and interchanges 01,10 (binary notation).
    # The output swap exchanges the arms 0,1 and fixes 2 (abstention).
    swap_x = (0, 2, 1, 3)
    swap_y = (1, 0, 2)
    count = 0
    for values in product(range(outcomes), repeat=len(inputs)):
        f = dict(zip(inputs, values))
        count += all(f[swap_x[x]] == swap_y[f[x]] for x in inputs)
    return count


def controls():
    odds = [[birth_odds(n, common) for n in (3, 2)] for common in (True, False)]
    require(odds == [[2, 2], [8, 6]], odds)
    counts = [symmetry_count(2, range(4)), symmetry_count(3, range(4)),
              symmetry_count(2, (1, 2))]
    require(counts == [0, 3, 2], counts)
    pairs = 0
    for a, b, k, l in product(range(1, 9), repeat=4):
        require(Fraction(k*a, k*b) == Fraction(l*a, l*b), (a, b, k, l))
        require((Fraction(k*a, b) == Fraction(l*a, b)) == (k == l), (a, b, k, l))
        pairs += 1
    samples = 0
    changed = 0
    empty = 0
    for a, b in product(range(1, 9), repeat=2):
        for r, s in product(range(9), repeat=2):
            # Retention probabilities r/8 and s/8.
            ar, bs = a * Fraction(r, 8), b * Fraction(s, 8)
            if ar + bs == 0:
                require(r == s == 0, (r, s))
                empty += 1
                continue
            differs = ar / (ar + bs) != Fraction(a, a+b)
            require(differs == (r != s), (a, b, r, s))
            samples += 1
            changed += differs
    return dict(bell_full_reduced=[[str(x) for x in row] for row in odds],
                scaled_weight_pairs=pairs, equivariant_rule_counts=counts,
                retention_pairs_defined=samples, changed=changed,
                undefined_empty=empty)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--lean", action="store_true",
                     help="also require a successful local Lean run")
    args = cli.parse_args()
    print(json.dumps(controls(), sort_keys=True), flush=True)
    if not args.lean:
        print("Finite controls PASS. Lean NOT_RUN.")
        return 0
    lean = shutil.which("lean")
    if not lean:
        print("Lean NOT_RUN. Executable missing.", file=sys.stderr)
        return 2
    folder = Path(__file__).resolve().parent
    subprocess.run([lean, "--version"], cwd=folder, check=True)
    subprocess.run([lean, "-DwarningAsError=true", "NoGo.lean"], cwd=folder, check=True)
    print("Lean PASS. Inspect the axiom reports above.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
