"""Check that archived N28 obstruction witnesses extend by zero to a fixed larger family.

The extra vertices are mutually incomparable maximal sites of fixed zero weight.
Each has precisely the old past down to and including site 21. Old clock boxes,
positive weights, marked edges and all old variational equations are retained.
This checks the hypotheses for lifting the existing proof, not a new search for
witnesses on graphs with additional positive matter. See also the N28 full replay.
"""
import argparse
import json
from pathlib import Path


def read(path):
    return json.loads(path.read_bytes())


def old_order(base, row):
    order = base | {(i, 23) for i in row["P"]} | {(23, j) for j in row["U"]}
    order |= {(i, 24) for i in row["Q"]} | {(23, 24)}
    for j, label in enumerate(("R_e", "R_c", "R_d"), 25):
        order.update((i, j) for i in set(row[label]) | {23, 24})
    return order | {(25, 26), (25, 27), (26, 27)}


def reachability(order, n):
    past = [0] * n
    future = [0] * n
    for i, j in order:
        past[j] |= 1 << i
        future[i] |= 1 << j
    assert all(not (past[i] & (1 << i)) for i in range(n))
    assert all(not (past[i] & ~past[j]) for i, j in order)
    return past, future


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    args = parser.parse_args()
    dust = args.checkout / "research/rax_cqg/dust_collapse"
    inputs = dust / "y2_randantwort_v0_1/inputs"
    n23 = read(inputs / "N23.json")
    base = {tuple(pair) for pair in read(inputs / "N22.json")["relation"]}
    base.update((i, 22) for i in n23["Vergangenheit_22"])
    base.update((22, j) for j in n23["Zukunft_22"])
    audit = dust / "n28_gemeinsame_uhrbilanz_v0_1"
    rows = read(audit / "Ergebnisse.json")["Einzelfaelle"]
    seeds = read(audit / "Uhrzeugen.json")
    assert len(rows) == 58
    for n in (100, 1000):
        for row in rows:
            original = old_order(base, row)
            past, future = reachability(original, 28)
            ideal = {i for i in range(28) if (i, 21) in original} | {21}
            additions = {(i, j) for i in ideal for j in range(28, n)}
            expanded = original | additions
            new_past, new_future = reachability(expanded, n)
            assert all(new_past[i] == past[i] for i in range(28))
            assert all((future[i] & past[j]) == (new_future[i] & new_past[j])
                       for i, j in original)
            # Every new edge terminates at a fixed zero weight, so J_ij vanishes.
            assert all(j >= 28 and not new_future[j] for _, j in additions)
            witness = seeds[row["Uhrzeuge"]]["Faktoren"]
            assert all(0 <= int(i) < 28 for i in witness)
            # Extending phi by zero leaves both its one-norm and the old pairing unchanged.
        print(f"N={n}: verified structural hypotheses on all {len(rows)} archived N28 cases.")


if __name__ == "__main__":
    main()
