#!/usr/bin/env python3
"""Cross-check two witness catalogues on all 58 archived N28 residual cases.

Run with standard Python (without -O). The positional argument is the directory
n28_gemeinsame_uhrbilanz_v0_1. The published register is checked by default. Optional --json writes every
passing pair and its exact residual floor to another file. The six-vector cover uses three archived and three
new integer vectors. Both archived interval evaluation paths and their
original case inputs are retained. The scientific verifier needs no LP solver.
"""
import argparse
import json
import sys
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch


# Candidates found by numerical linear optimization on frozen interval rows.
# Those exploratory calculations suggest vectors only. Every accepted number
# in the report is computed here using the archived rational proof routines.
NEW_WITNESSES = {
    "N00": {15: 6837615, 16: -6581998, 17: 80365208, 18: 96740271,
            19: 93266786, 21: 189391032, 22: 7518829, 23: -4858863,
            25: -325048364, 27: -189391033},
    "N02": {15: 9881439, 17: 193721462, 18: 132092702, 19: 129417450,
            21: 143841195, 22: 57062333, 24: 87945675, 25: -217548718,
            27: -28489025},
    "N03": {15: 6175442, 16: -2702360, 17: 64971041, 18: 85629684,
            19: 82404929, 21: 133356656, 22: 5584799, 23: -4388318,
            25: -395800429, 27: -218986341},
}
SIX = ("Z01", "Z05", "Z09", "N00", "N02", "N03")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def passing_floors(strom, inputs, witnesses):
    edges, clocks, boundary, lower_gaps = inputs
    rows = strom.balance_matrix(edges, clocks, boundary, lower_gaps)
    result = {}
    for name, phi in witnesses.items():
        # Exact lower endpoint of a signed sum of rational intervals.
        row_lower = {
            column: sum(
                min(weight * rows[site][column].l, weight * rows[site][column].h)
                for site, weight in phi.items()
            )
            for column in strom.COLUMNS
        }
        if min(row_lower.values()) < 0 or row_lower["Rand"] <= 0:
            continue
        edge_form = strom.via_edges(edges, clocks, boundary, lower_gaps, phi)
        if min(value.l for value in edge_form.values()) < 0 or edge_form["Rand"].l <= 0:
            continue
        norm = sum(abs(weight) for weight in phi.values())
        result[name] = min(row_lower["Rand"], edge_form["Rand"].l) / norm
    return result


def replay(archive):
    sys.path.insert(0, str(archive))
    import pruefen

    with TemporaryDirectory() as tmp:
        parent, grandparent = Path(tmp) / "PR439", Path(tmp) / "PR438"
        pruefen.unpack(archive / "quellen/PR439.zip", pruefen.PARENT_SHA, parent)
        pruefen.unpack(parent / "quellen/PR438.zip", pruefen.GRANDPARENT_SHA, grandparent)
        sys.path.extend([str(parent), str(grandparent)])
        import rechnung
        import strom

        seeds = read_json(archive / "Uhrzeugen.json")
        archived = {
            name: {int(site): weight for site, weight in seed["Faktoren"].items()}
            for name, seed in seeds.items()
        }
        witnesses = {**archived, **NEW_WITNESSES}
        assert all(set(phi) <= set(strom.FREE) for phi in witnesses.values())
        evaluations = []

        def audit_case(edges, clocks, boundary, lower_gaps, assigned):
            inputs = (edges, clocks, boundary, lower_gaps)
            floors = passing_floors(strom, inputs, witnesses)
            for name, bound in floors.items():
                if name in NEW_WITNESSES and bound > Fraction(3, 12500):
                    # Also check the original rational interior test point and
                    # independent implementation of the row contraction.
                    proof = strom.prove(*inputs, witnesses[name])
                    assert bound == min(Fraction(path["Max_Absolut_G_unten"])
                                        for path in proof.values())
            evaluations.append(floors)
            return strom.prove(*inputs, assigned)

        # Observe the original case loop at its proof step. The archived proof
        # and all its controls still execute with the originally assigned vector.
        with patch.object(rechnung, "prove", audit_case):
            result = rechnung.compute(
                read_json(parent / "Ergebnisse.json"),
                read_json(parent / "Offene_N28.json"),
                seeds,
            )
    assert result == read_json(archive / "Ergebnisse.json")
    assert len(evaluations) == 58 and len(archived) == 9
    return archived, evaluations, result


def cover(names, evaluations, floor):
    # passing_floors already requires a strictly positive fixed column.
    memberships = [
        {name for name in names if name in case and case[name] >= floor}
        for case in evaluations
    ]
    assert all(memberships)
    counts = {name: sum(name in row for row in memberships) for name in names}
    exclusive = {name: memberships.count({name}) for name in names}
    for size in range(1, len(names) + 1):
        covers = [
            group for group in combinations(names, size)
            if all(row.intersection(group) for row in memberships)
        ]
        if covers:
            return {"passing_pairs": sum(counts.values()), "coverage": counts,
                    "exclusive": exclusive, "minimum": size, "minimum_covers": covers}
    raise AssertionError("No cover from the supplied catalogue")


def bit_counts(witnesses):
    # Magnitude bits for stored nonzero integer multipliers, before encoding
    # positions, signs, assignments, case inputs, or other proof data.
    bits = [abs(weight).bit_length() for phi in witnesses.values()
            for weight in phi.values() if weight]
    return {"entries": len(bits), "largest_magnitude_bits": max(bits),
            "sum_magnitude_bits": sum(bits)}


def main():
    if not __debug__:
        sys.exit("Run without -O to enable every archive assertion.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Path to n28_gemeinsame_uhrbilanz_v0_1")
    parser.add_argument("--json", type=Path, help="Write a full case-level register to this file")
    args = parser.parse_args()
    archived, evaluations, result = replay(args.archive.resolve())
    names = tuple(archived)
    all_witnesses = {**archived, **NEW_WITNESSES}
    archive_floor = Fraction(result["Normierte_Untergrenze"])
    six_floor = min(max(bound for name, bound in case.items() if name in SIX)
                    for case in evaluations)
    assert six_floor >= archive_floor
    summary = {
        "cases": len(evaluations),
        "archive_floor": str(archive_floor),
        "original_pairs_tested": len(evaluations) * len(names),
        "original_positive_floor": cover(names, evaluations, Fraction(0)),
        "original_at_archive_floor": cover(names, evaluations, archive_floor),
        "extended_at_archive_floor": cover(tuple(all_witnesses), evaluations, archive_floor),
        "six_witnesses": SIX,
        "six_floor": str(six_floor),
        "original_multipliers": bit_counts(archived),
        "six_multipliers": bit_counts({name: all_witnesses[name] for name in SIX}),
    }
    cases = [
        {"U": record["U"], "Ideale": record["Ideale"],
         "positive_floors": {name: str(bound) for name, bound in values.items()}}
        for record, values in zip(result["Einzelfaelle"], evaluations, strict=True)
    ]
    register = json.dumps({"summary": summary, "cases": cases}, indent=2, ensure_ascii=False) + "\n"
    reference = Path(__file__).with_name("witness_cover.json")
    if register.encode("utf-8") != reference.read_bytes():
        raise SystemExit("Recomputed witness cover differs from the published register.")
    print("PASS: 58 cases, both proof forms, witness_cover.json reproduced byte for byte.")
    if args.json:
        args.json.write_text(register, encoding="utf-8")


if __name__ == "__main__":
    main()
