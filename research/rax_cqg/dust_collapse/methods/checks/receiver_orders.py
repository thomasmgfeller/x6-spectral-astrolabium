"""Replay the receiver-order statistics for N = 23, 28, 100, 1000.

From the repository root:
    python3 -B research/rax_cqg/dust_collapse/methods/checks/receiver_orders.py .

All r new maximal events have the same ten old predecessors. No two receivers
are comparable. The fraction of comparable unordered pairs is therefore
(161+10r)/binom(23+r,2), which tends to zero. A uniform sample of m events
without replacement has a relation only if it contains an old event. For
fixed m that probability is bounded by 23m/(23+r) and tends to zero.

For the certified N23 states S*, each extension E_r retains the old fields.
On the image I_r=E_r(S*), its inverse forgets the receivers. A compatible
sequence is exactly (E_r(s))_r for s in S*, so the inverse limit of these
images is canonically in bijection with S*. This replay checks order statistics.
"""

import argparse
import json
from collections import Counter
from fractions import Fraction
from math import comb
from pathlib import Path


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_equal(actual, expected, description):
    if actual != expected:
        raise ValueError(f"{description}: {actual} != {expected}")


def order_statistics(order, size):
    past = [set() for _ in range(size)]
    future = [set() for _ in range(size)]
    for lower, upper in order:
        if not (0 <= lower < size and 0 <= upper < size) or lower == upper:
            raise ValueError(f"Invalid strict pair {(lower, upper)}")
        past[upper].add(lower)
        future[lower].add(upper)
    for lower, upper in order:
        if not past[lower] <= past[upper]:
            raise ValueError(f"Transitivity fails at {(lower, upper)}")

    # In a strict transitive order the past grows along every related pair.
    heights = [0] * size
    for upper in sorted(range(size), key=lambda i: len(past[i])):
        heights[upper] = 1 + max((heights[i] for i in past[upper]), default=0)
    interior_sizes = {(i, j): len(future[i] & past[j]) for i, j in order}
    return heights, interior_sizes


def compare(checkout):
    archive = checkout / (
        "research/rax_cqg/dust_collapse/p3_schritt_3_flaeche_der_stauboberflaeche_v0_1")
    base = read_json(archive / "quellen/N22.json")
    probe = read_json(archive / "quellen/N23.json")
    two_receivers = read_json(archive / "Ergebnisse.json")["leere_Empfaenger"]
    old = set(map(tuple, base["relation"]))
    old.update((i, 22) for i in probe["Vergangenheit_22"])
    old.update((22, j) for j in probe["Zukunft_22"])
    receiver_past = {i for i, j in old if j == 21} | {21}
    check_equal(sorted(receiver_past), two_receivers["Vergangenheit_je_Empfaenger"],
                "receiver past from the archived two-receiver test")
    check_equal(len(old) + 2 * len(receiver_past), two_receivers["Relationen"],
                "archived N25 relation count")
    old_heights, old_interiors = order_statistics(old, 23)
    check_equal((len(old), len(receiver_past), old_heights[21], max(old_heights)),
                (161, 10, 7, 12), "N23 source data")

    print("N,relations,comparable_pair_fraction,height,n0,n1,n2,n3,B4")
    for size in (23, 28, 100, 1000):
        receivers = range(23, size)
        r = len(receivers)
        order = old | {(i, j) for i in receiver_past for j in receivers}
        heights, interiors = order_statistics(order, size)
        check_equal({p: interiors[p] for p in old}, old_interiors, "old interval sizes")
        for j in receivers:
            new_layers = Counter(interiors[i, j] for i in receiver_past)
            check_equal(new_layers, {0: 1, 1: 2, 2: 3, 3: 1, 4: 1, 6: 1, 9: 1},
                        f"interval sizes ending at receiver {j}")
        check_equal((len(order), max(heights)), (161 + 10 * r, 12), "relations and height")
        hist = Counter(interiors.values())
        n0, n1, n2, n3 = (hist[k] for k in range(4))
        # Open-interval convention of benchmark-v0.2.0/MODEL_CONTRACT.md, section 3.
        b4 = size - n0 + 9 * n1 - 16 * n2 + 8 * n3
        check_equal(b4, 35 - 22 * r, "dimensionless BDG interval bracket")
        fraction = Fraction(len(order), comb(size, 2))
        print(size, len(order), fraction, max(heights), n0, n1, n2, n3, b4, sep=",")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("checkout", type=Path, help="root of the X6 Git checkout")
    compare(parser.parse_args().checkout.resolve())
