"""Test future interval and link diagnostics on the archived N23 material window."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json

DUST = Path(__file__).resolve().parents[2]
INPUTS = DUST / "p3_schritt_3_flaeche_der_stauboberflaeche_v0_1" / "quellen"


def n23_order():
    n22, n23 = (json.loads((INPUTS / name).read_bytes()) for name in ("N22.json", "N23.json"))
    order = {tuple(pair) for pair in n22["relation"]}
    order.update((i, 22) for i in n23["Vergangenheit_22"])
    order.update((22, j) for j in n23["Zukunft_22"])
    return order


def neighborhoods(order, n):
    past = [set() for _ in range(n)]
    future = [set() for _ in range(n)]
    for i, j in order:
        assert 0 <= i < n and 0 <= j < n and i != j
        past[j].add(i)
        future[i].add(j)
    assert all(past[i] <= past[j] for i, j in order)
    return past, future


def outgoing(site, past, future):
    region = future[site]
    links = sum(not (region & past[j]) for j in region)
    pairs = sum(len(future[j] & region) for j in region)
    fraction = Fraction(pairs, comb(len(region), 2)) if len(region) >= 2 else None
    return len(region), links, fraction


def main():
    if not __debug__:
        raise SystemExit("Run Python without -O.")
    order = n23_order()
    past, future = neighborhoods(order, 23)
    maxima = [i for i in range(23) if not future[i]]
    total_links = sum(outgoing(i, past, future)[1] for i in range(23))
    assert len(order) == 161 and total_links == 35 and maxima == [10, 21]
    assert all(outgoing(i, past, future) == (0, 0, None) for i in maxima)
    print("N23: 161 strict pairs, 35 links, maxima 10 and 21; future fraction undefined at both.")
    for r in (2, 5, 77, 977):
        extra = {(i, j) for i in past[21] | {21} for j in range(23, 23 + r)}
        fine_past, fine_future = neighborhoods(order | extra, 23 + r)
        assert outgoing(21, fine_past, fine_future) == (r, r, Fraction(0))
        print(f"N={23+r}: {r} future events and {r} outgoing links at 21, all to empty receivers.")


if __name__ == "__main__":
    main()
