"""Search or replay signed clock certificates for the 58 N28 residual cases.

python witness_search.py                   # exact replay, standard library only
python witness_search.py --search out.json # propose via SciPy/HiGHS, then check exactly
"""
import argparse
from collections import defaultdict
from fractions import Fraction
import json
from math import gcd
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[1] / "n28_gemeinsame_uhrbilanz_v0_1"
TARGET = Fraction(2481, 10_000_000)
KEY_FIELDS = ("P", "Q", "U", "R_e", "R_c", "R_d")


def instances(parent):
    """Rebuild the necessary clock boxes and reconcile labeled cases with PR439."""
    import rechnung as rc

    old, n22, n23, origins = rc.inputs()
    boundary = {i: rc.I(*n22["heavy"]["weight_box"][i]) for i in rc.COLLAR}
    data = json.loads((parent / "Ergebnisse.json").read_bytes())
    candidates = json.loads((parent / "Offene_N28.json").read_bytes())
    expected = {rc.case_key(row) for row in candidates}
    assert len(expected) == len(candidates) == 58
    seen = set()
    for origin, previous in zip(origins["heavy"], data["Schwere_Faelle"], strict=True):
        assert all(origin[k] == previous[k] for k in KEY_FIELDS[:3])
        rows = [row for row in previous["N28_Lineare_Uhrpruefung"] if row["Gesamtstatus"] == "OFFEN"]
        if not rows:
            continue
        graph = rc.extended(old, origin)
        clocks = rc.negative_clock(origin, graph, n22, n23)
        for row in rows:
            pasts = [previous["Alte_Ideale"][i] for i in row["Ideale"]]
            key = tuple(map(tuple, (origin["P"], origin["Q"], origin["U"], *pasts)))
            assert key in expected and key not in seen
            seen.add(key)
            relation = graph | {(i, j) for j, past in zip((25, 26, 27), pasts, strict=True)
                                for i in set(past) | {rc.A, rc.B}}
            relation.update(((25, 26), (25, 27), (26, 27)))
            edges = rc.kernel(relation, rc.WIDTH)
            local = [rc.local_rows(relation, j) for j in (26, 27)]
            bounds = rc.projections(rc.inequalities(pasts, local, clocks))
            assert [[str(a), None if b is None else str(b)] for a, b in bounds] == row["Dichteprobe"]["Projektion"]
            yield key, (edges, clocks, boundary, [lo for lo, _ in bounds])
    assert seen == expected


def interval_terms(data):
    """Yield each path's columns as (signed site or edge, interval) lists."""
    from strom import FREE, COLUMNS, balance_matrix, via_edges

    edges, times, boundary, lower = data
    rows = balance_matrix(*data)
    for col in COLUMNS:
        yield col, [((i, None), rows[i][col]) for i in FREE if rows[i][col].l or rows[i][col].h]
    forms = defaultdict(list)
    for edge, value in edges.items():
        i, j = edge
        if i not in FREE and j not in FREE:
            continue
        pair = (i if i in FREE else None, j if j in FREE else None)
        # A unit signed incidence isolates the full interval multiplier for this edge.
        coefficients = via_edges({edge: value}, times, boundary, lower, {i: 1})
        for col, interval in coefficients.items():
            if interval.l or interval.h:
                forms[col].append((pair, interval))
    for col in COLUMNS:
        yield col, forms[col]


def margin(data, phi):
    from strom import prove

    proofs = prove(*data, phi)
    return min(Fraction(path["Max_Absolut_G_unten"]) for path in proofs.values())


def search(data):
    """Propose integers. Only the two archived rational checks can accept them."""
    import numpy as np
    from scipy.optimize import linprog
    from strom import FREE

    sites = {i: k for k, i in enumerate(FREE)}
    singles = [(i, None) for i in sites]
    terms = list(interval_terms(data))
    pairs = dict.fromkeys(singles + [p for _, items in terms for p, iv in items if iv.l != iv.h])
    magnitude = {p: len(sites) + k for k, p in enumerate(pairs)}
    dim = len(sites) + len(pairs) + 1  # potentials, absolute-value bounds, common margin
    matrix, rhs = [], []

    def add(row, limit):
        scale = max(np.abs(row).max(), abs(limit))
        if scale:
            matrix.append(row / scale)
            rhs.append(limit / scale)

    for (i, j), k in magnitude.items():
        z = np.zeros(dim)
        if i is not None:
            z[sites[i]] += 1
        if j is not None:
            z[sites[j]] -= 1
        for signed in (z, -z):
            row = signed.copy()
            row[k] = -1
            add(row, 0)
    row = np.zeros(dim)
    for pair in singles:
        row[magnitude[pair]] = 1
    add(row, 1)  # sum |phi_i| <= 1

    optional_slack = []
    for col, items in terms:
        coefficients = defaultdict(Fraction)
        for (i, j), iv in items:
            mid = (iv.l + iv.h) / 2
            if i is not None:
                coefficients[sites[i]] -= mid
            if j is not None:
                coefficients[sites[j]] += mid
            if iv.l != iv.h:
                coefficients[magnitude[i, j]] += (iv.h - iv.l) / 2
        row = np.zeros(dim)
        for k, value in coefficients.items():
            row[k] = float(value)
        if col == "Rand":
            row[-1] = 1
        elif np.any(row):
            optional_slack.append(len(matrix))
        add(row, 0)  # minus the lower endpoint, plus the margin for boundary columns

    obj = np.zeros(dim)
    obj[-1] = -1
    bounds = [(None, None)] * len(sites) + [(0, None)] * (dim - len(sites))
    for offset in (1e-7, 1e-9, 0):
        targets = np.array(rhs)
        targets[optional_slack] -= offset
        candidate = linprog(obj, A_ub=matrix, b_ub=targets, bounds=bounds, method="highs")
        if not candidate.success:
            continue
        for scale in (10**8, 10**10, 10**12, 10**6):
            integers = {i: round(candidate.x[k] * scale) for i, k in sites.items()}
            divisor = gcd(*integers.values())
            if not divisor:
                continue
            phi = {i: v // divisor for i, v in integers.items() if v}
            try:
                value = margin(data, phi)
            except AssertionError:
                continue
            if value >= TARGET:
                return phi
    raise RuntimeError("No integer proposal passed the exact checks in this case.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--search", type=Path, metavar="OUT", help="Find new witnesses and save the register.")
    mode.add_argument("--replay", type=Path, default=HERE / "witness_search.json", metavar="FILE")
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Run without -O so that the archival assertions remain enabled.")
    sys.path.insert(0, str(ARCHIVE))
    from pruefen import GRANDPARENT_SHA, PARENT_SHA, unpack

    if args.search is None:
        saved = json.loads(args.replay.read_bytes())
        assert len(saved["cases"]) == 58 and Fraction(saved["target"]) == TARGET
        assert saved["case_order"] == list(KEY_FIELDS)
    results = []
    with TemporaryDirectory() as tmp:
        parent, grandparent = Path(tmp) / "parent", Path(tmp) / "grandparent"
        unpack(ARCHIVE / "quellen/PR439.zip", PARENT_SHA, parent)
        unpack(parent / "quellen/PR438.zip", GRANDPARENT_SHA, grandparent)
        sys.path.extend((str(parent), str(grandparent)))
        for key, data in instances(parent):
            case = [list(indices) for indices in key]
            if args.search is None:
                entry = saved["cases"][len(results)]
                assert entry["case"] == case
                assert all(str(int(i)) == i and type(v) is int and v for i, v in entry["phi"].items())
                phi = {int(i): v for i, v in entry["phi"].items()}
            else:
                phi = search(data)
            value = margin(data, phi)
            assert value >= TARGET
            if args.search is None:
                assert value == Fraction(entry["margin"])
            results.append(dict(case=case, phi=phi, margin=str(value)))
    assert len(results) == 58
    floor = min(Fraction(r["margin"]) for r in results)
    if args.search is None:
        assert floor == Fraction(saved["minimum"])
    else:
        import numpy, scipy
        record = dict(python=sys.version.split()[0], scipy=scipy.__version__, numpy=numpy.__version__,
                      case_order=KEY_FIELDS, target=str(TARGET), minimum=str(floor), cases=results)
        args.search.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: 58/58 cases, both exact representations; minimum {float(floor):.15g}.")
    print(f"Exact minimum: {floor}")


if __name__ == "__main__":
    main()
