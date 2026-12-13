"""Independent exact audit of the bounded early-boundary-covector calculation.

This module imports neither of the new scientific implementations nor an old
Python implementation.  It reads the pinned original JSON data and implements
endpoint interval arithmetic and the full residual/Jacobian anew.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
import gzip
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
EARLY = (0, 1, 2, 3)
LATE = (7, 8, 9, 10)
ZERO = (15, 17, 20, 22)
BOUNDARY = tuple([f"y{i}" for i in EARLY] + [f"w{i}" for i in EARLY]
                 + [f"y{i}" for i in LATE] + [f"w{i}" for i in LATE] + ["tau", "W"])
GRID = 10**28


class Interval:
    __slots__ = ("lo", "hi")

    def __init__(self, lo=0, hi=None):
        if isinstance(lo, Interval):
            self.lo, self.hi = lo.lo, lo.hi
        else:
            self.lo, self.hi = F(lo), F(lo if hi is None else hi)
        assert self.lo <= self.hi

    def __add__(self, other):
        other = Interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-Interval(other))

    def __rsub__(self, other):
        return Interval(other) - self

    def __mul__(self, other):
        other = Interval(other)
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = F(other)
        assert other
        return self * (1 / other)

    def mag(self):
        return max(abs(self.lo), abs(self.hi))

    def data(self):
        return [str(self.lo), str(self.hi)]

    def contains_zero(self):
        return self.lo <= 0 <= self.hi


def read(path):
    data = Path(path).read_bytes()
    return json.loads(gzip.decompress(data) if str(path).endswith(".gz") else data)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def ceil_fraction(value):
    value = F(value)
    return -((-value.numerator) // value.denominator)


def ceil_grid(value, scale):
    return F(ceil_fraction(value * scale), scale)


def sparse_dot(row, column):
    result = Interval()
    for index, weight in row:
        result = result + column[index] * weight
    return result


def fields(state, slots, centre, radii):
    result = {key: [Interval(*q) for q in state[key]] for key in ("y", "w")}
    for (key, site), point, radius in zip(slots, centre, radii, strict=True):
        result[key][site] = Interval(point - radius, point + radius)
    return result


def full_rows(box, edges, slots, residual_slots):
    """Differentiate site-defined D and G rows, separately from source code."""
    y, w = box["y"], box["w"]
    size = len(slots)
    values, jacobian = [], []
    for kind, site in residual_slots:
        value = Interval(19 if kind == "D" else 0)
        derivative = [Interval() for _ in range(size)]
        for a, b, k in edges:
            dt = y[b] - y[a]
            if kind == "D" and b == site:
                value = value + k * dt * dt
                for col, (key, index) in enumerate(slots):
                    if key == "y":
                        sign = int(index == b) - int(index == a)
                        if sign:
                            derivative[col] = derivative[col] + 2 * sign * k * dt
            elif kind == "G" and site in (a, b):
                sign = 1 if site == a else -1
                value = value + sign * k * w[b] * dt
                for col, (key, index) in enumerate(slots):
                    if key == "y":
                        ds = int(index == b) - int(index == a)
                        if ds:
                            derivative[col] = derivative[col] + sign * k * ds * w[b]
                    elif index == b:
                        derivative[col] = derivative[col] + sign * k * dt
        values.append(value)
        jacobian.append(derivative)
    return values, jacobian


def errors(jacobian, preconditioner):
    cols = list(zip(*jacobian, strict=True))
    return [[Interval(int(i == j)) - sparse_dot(row, column)
             for j, column in enumerate(cols)]
            for i, row in enumerate(preconditioner)]


def boundary_covectors(box, edges, n):
    """Full explicit partial derivatives of Q/38; tau is its own slot."""
    y, w = box["y"], box["w"]
    out = {}
    for key in BOUNDARY:
        is_clock = key.startswith("y") or key == "tau"
        site = n - 1 if key in ("tau", "W") else int(key[1:])
        numerator = Interval(0 if is_clock else 19)
        for a, b, k in edges:
            dt = y[b] - y[a]
            if is_clock and site in (a, b):
                sign = 1 if site == b else -1
                numerator = numerator + 2 * sign * k * w[b] * dt
            elif not is_clock and site == b:
                numerator = numerator + k * dt * dt
        out[key] = numerator / 38
    return out


def early_remainder(box, edges, site, free_clocks, free_weights):
    """Remove only old held-only terms, whose matching is separately checked."""
    value = Interval()
    cancelled = []
    retained = []
    y, w = box["y"], box["w"]
    for a, b, k in edges:
        if site not in (a, b):
            continue
        held_only = (a not in free_clocks and b not in free_clocks
                     and b not in free_weights and a < 23 and b < 23)
        if held_only:
            cancelled.append([a, b, str(k)])
        else:
            retained.append([a, b, str(k)])
            sign = 1 if site == b else -1
            value = value + 2 * sign * k * w[b] * (y[b] - y[a])
    return value / 38, cancelled, retained


def audit_case(name, snapshot, cert):
    n = int(name.split("_")[0][1:])
    state = snapshot["states"][name]
    edges = [(a, b, F(k)) for a, b, k in snapshot["old_coefficients"][str(n)]]
    order = snapshot["old_orders"][str(n)]
    slots = cert["variable_order"]
    residual_slots = cert["residual_order"]
    centre = list(map(F, cert["stored_centre"]))
    radii = list(map(F, cert["original_radii"]))
    pre = [[(j, F(q)) for j, q in row] for row in cert["rational_preconditioner"]]
    assert len(slots) == len(radii) == len(centre) == len(pre) == (28 if n == 25 else 30)
    assert set(cert["free_clock_sites"]) | set(EARLY + LATE) | {n-1} == set(range(n))
    assert not set(cert["free_weight_sites"]) & set(ZERO)
    assert set(cert["free_weight_sites"]) | set(EARLY + LATE + ZERO) | {n-1} == set(range(n))
    assert cert["original_radii"] == [str(F(1, 10**7))] * len(cert["free_clock_sites"]) + [str(F(1, 10**10))] * len(cert["free_weight_sites"])
    center_box = fields(state, slots, centre, [F(0)] * len(radii))
    initial_box = fields(state, slots, centre, radii)
    f0, _ = full_rows(center_box, edges, slots, residual_slots)
    _, j0 = full_rows(initial_box, edges, slots, residual_slots)
    e0 = errors(j0, pre)
    noise = [sparse_dot(row, f0).mag() for row in pre]
    qrows = [sum(e.mag() * r for e, r in zip(row, radii, strict=True)) / radii[i]
             for i, row in enumerate(e0)]
    brows = [q + e/r for q, e, r in zip(qrows, noise, radii, strict=True)]
    assert max(qrows) < 1 and max(brows) < 1, name
    assert [str(ceil_grid(q,10**18)) for q in qrows] == cert["row_contraction_upper"], name
    assert [str(ceil_grid(q,10**18)) for q in brows] == cert["row_image_upper"], name
    assert F(cert["original_printed_contraction_upper"]) == ceil_grid(max(qrows),10**14)
    assert F(cert["original_printed_image_upper"]) == ceil_grid(max(brows),10**14)
    steps = []
    for index in range(5):
        current = fields(state, slots, centre, radii)
        _, jac = full_rows(current, edges, slots, residual_slots)
        err = errors(jac, pre)
        image = [noise[i] + sum(v.mag() * r for v, r in zip(row, radii, strict=True))
                 for i, row in enumerate(err)]
        rounded = [max(F(1, GRID), ceil_grid(v, GRID)) for v in image]
        next_radii = [min(r, b) for r, b in zip(radii, rounded, strict=True)]
        assert all(0 < v <= r for v, r in zip(next_radii, radii, strict=True))
        assert all(v <= b for v, b in zip(image, rounded, strict=True))
        steps.append({"iteration": index + 1, "input_radii": list(map(str, radii)),
                      "rounded_image_radii": list(map(str, rounded)),
                      "output_radii": list(map(str, next_radii)),
                      "exact_image_sha256": sha256(canonical(list(map(str, image)))).hexdigest()})
        radii = next_radii
    prior_steps = cert["replayed_tightening_steps"]
    if prior_steps:
        assert len(prior_steps) == 5
        for old, new in zip(prior_steps, steps, strict=True):
            assert old["iteration"] == new["iteration"] and old["radii"] == new["output_radii"], name
        assert list(map(F, cert["final_archive_radii"])) == radii, name
    else:
        assert cert["final_archive_radii"] == cert["original_radii"], name
    final_box = fields(state, slots, centre, radii)
    for field in ("y", "w"):
        for old, new in zip(initial_box[field], final_box[field], strict=True):
            assert old.lo <= new.lo <= new.hi <= old.hi, name
    for a, b in order:
        assert (final_box["y"][b] - final_box["y"][a]).lo > 0, (name, a, b)
    for i in range(n):
        if i in ZERO:
            assert final_box["w"][i].lo == final_box["w"][i].hi == 0
        else:
            assert 0 < final_box["w"][i].lo <= final_box["w"][i].hi < 1
    if prior_steps:
        assert all(final_box[key][i].data() == state[key][i] for key in ("y","w") for i in range(n))
    values = boundary_covectors(final_box, edges, n)
    remainders = {}
    cancellation = {}
    for i in EARLY:
        remainder, cancel, retained = early_remainder(final_box, edges, i, cert["free_clock_sites"], cert["free_weight_sites"])
        remainders[f"y{i}"] = remainder
        cancellation[f"y{i}"] = {"cancelled": cancel, "retained": retained}
    return {"n": n, "box": final_box, "steps": steps, "covectors": values,
            "remainders": remainders, "cancellation": cancellation,
            "initial_contraction_upper": str(ceil_grid(max(qrows),10**18)),
            "initial_selfmap_upper": str(ceil_grid(max(brows),10**18)),
            "prior_five_steps": bool(prior_steps), "final_radii": list(map(str,radii))}


def inputs(source):
    pinned = read(HERE / "Quellen.json")
    assert pinned["source_publication_commit"] == "ca2fb584f8d97ff360415f757d4aae9c004339b1"
    for entry in pinned["files"]:
        data = (source / entry["relative_to_vorstudie"]).read_bytes()
        assert len(data) == entry["bytes"]
        assert sha256(data).hexdigest() == entry["sha256"]
    snapshot_path = source / "quellen/Stationaritaetsdaten.json.gz"
    cert_path = source / "audit_herkunft/Zertifikatsregister.json"
    snapshot, certificate = read(snapshot_path), read(cert_path)
    assert sha256(snapshot_path.read_bytes()).hexdigest() == certificate["snapshot_sha256"]
    certificates = certificate["replayed_archived_certificates"]
    assert len(certificates) == 32
    return snapshot, certificates


def independent_run(source):
    snapshot, certs = inputs(source)
    cases = {}
    for name, cert in sorted(certs.items()):
        cases[name] = audit_case(name, snapshot, cert)
        print("independent case", name, flush=True)
    pairs = {}
    for side in ("heavy", "light"):
        for m in range(20, 28):
            a, b = (cases[f"N{n}_{side}_{m}"] for n in (25, 26))
            for field in ("y", "w"):
                held = EARLY + LATE + (() if field == "y" else ZERO)
                assert all(a["box"][field][i].data() == b["box"][field][i].data() for i in held)
            assert a["box"]["y"][-1].data() == b["box"]["y"][-1].data() == ["2", "2"]
            assert a["box"]["w"][-1].data() == b["box"]["w"][-1].data() == [str(F(1,2**m))]*2
            entries = {}
            for i in EARLY:
                key = f"y{i}"
                assert a["cancellation"][key]["cancelled"] == b["cancellation"][key]["cancelled"]
                difference = b["remainders"][key] - a["remainders"][key]
                status = "OPEN" if difference.contains_zero() else "UNIFORMLY_SEPARATED"
                entries[key] = {"interval": difference.data(), "status": status}
            # Equality of these particular interval evaluations is an audit of
            # shared inputs only; exact functional equality is proved separately.
            assert all(a["covectors"][f"w{i}"].data() == b["covectors"][f"w{i}"].data() for i in EARLY)
            pairs[f"{side}_{m}"] = entries
    return cases, pairs


def serialise(cases, pairs):
    return {
        "schema": "independent_boundary_covector_audit_v0_1",
        "difference_orientation": "N26_minus_N25",
        "boundary_order": list(BOUNDARY),
        "input_independence": "Only pinned source JSON is loaded; no new or old scientific Python modules are imported.",
        "cases": {name: {"n": rec["n"],
            "y": [i.data() for i in rec["box"]["y"]],
            "w": [i.data() for i in rec["box"]["w"]],
            "five_steps": rec["steps"],
            "final_radii": rec["final_radii"],
            "covectors": {key: value.data() for key, value in rec["covectors"].items()},
            "early_remainders": {key: value.data() for key, value in rec["remainders"].items()},
            "cancellation": rec["cancellation"],
            "initial_contraction_upper": rec["initial_contraction_upper"],
            "initial_selfmap_upper": rec["initial_selfmap_upper"],
            "prior_five_steps": rec["prior_five_steps"]} for name, rec in cases.items()},
        "pairs": pairs,
        "counts": {"cases": len(cases), "initial_uniform_certificates": len(cases),
            "image_intersections": sum(len(c["steps"]) for c in cases.values()),
            "replayed_prior_cases": sum(c["prior_five_steps"] for c in cases.values()),
            "new_five_step_cases": sum(not c["prior_five_steps"] for c in cases.values()),
            "covector_intervals": sum(len(c["covectors"]) for c in cases.values()),
            "pair_comparisons": len(pairs),
            "early_clock_differences": sum(len(x) for x in pairs.values()),
            "difference_statuses": dict(Counter(v["status"] for p in pairs.values() for v in p.values()))},
        "P3": "HOLD", "pilot_radii": "8 NOT_RUN", "P3_checkpoints": "60 NOT_RUN",
    }


def default_source():
    packaged = HERE.parent / "quellen/vorstudie"
    if packaged.exists():
        return packaged
    return HERE.parents[1] / "source_reduced/native_reduzierte_verklebung_v0_1"


def add_term(poly, variables, coefficient):
    powers = Counter(variables)
    monomial = tuple(sorted(powers.items()))
    poly[monomial] = poly.get(monomial, F(0)) + coefficient
    if not poly[monomial]:
        del poly[monomial]


def full_polynomial(snapshot, n):
    """Independent formal polynomial construction, without a CAS."""
    poly = {}
    yn = lambda i: "tau" if i == n - 1 else f"y{i}"
    wn = lambda i: "W" if i == n - 1 else f"w{i}"
    for i in range(n):
        if i not in ZERO:
            add_term(poly, [wn(i)], F(19))
    for a, b, k in snapshot["old_coefficients"][str(n)]:
        if b in ZERO:
            continue
        k = F(k)
        add_term(poly, [wn(b), yn(b), yn(b)], k)
        add_term(poly, [wn(b), yn(a), yn(b)], -2*k)
        add_term(poly, [wn(b), yn(a), yn(a)], k)
    return poly


def derivative(poly, variable, scale=F(1)):
    result = {}
    for monomial, coefficient in poly.items():
        powers = dict(monomial)
        exponent = powers.get(variable, 0)
        if exponent:
            powers[variable] -= 1
            if not powers[variable]:
                del powers[variable]
            result[tuple(sorted(powers.items()))] = coefficient*exponent*scale
    return result


def add_poly(target, source, scale=F(1), renames=None):
    for monomial, coefficient in source.items():
        variables = []
        for name, exponent in monomial:
            variables += [(renames or {}).get(name, name)] * exponent
        add_term(target, variables, coefficient*scale)


def polynomial_from_terms(terms):
    result = {}
    for term in terms:
        variables = [name for name, exponent in term["powers"] for _ in range(exponent)]
        add_term(result, variables, F(term["coefficient"]))
    return result


def expect_rejection(operation):
    try:
        operation()
    except AssertionError:
        return True
    raise AssertionError("Negative control was not rejected")


def assert_equal(a, b):
    assert a == b


def assert_radius_transition(input_radii, rounded_images, output_radii):
    expected = [min(F(a), F(b)) for a,b in zip(input_radii,rounded_images,strict=True)]
    assert list(map(F,output_radii)) == expected
    assert all(F(b)*GRID == int(F(b)*GRID) and F(b)>=F(1,GRID) for b in rounded_images)


def assert_shared_held(a, b):
    for field in ("y","w"):
        sites = EARLY + LATE + (() if field == "y" else ZERO)
        assert all(a[field][i] == b[field][i] for i in sites)
        assert a[field][-1] == b[field][-1]


def cross_checks(result, source, numeric_path, theory_path):
    """Cross outputs plus formal identities and targeted corruption controls."""
    numeric, theory = read(numeric_path), read(theory_path)
    snapshot, certs = inputs(source)
    assert numeric["boundary_order"] == list(BOUNDARY)
    components = steps = differences = parameters = 0
    for name, actual in result["cases"].items():
        reference = numeric["cases"][name]
        assert actual["y"] == reference["final_state"]["y"], (name, "y")
        assert actual["w"] == reference["final_state"]["w"], (name, "w")
        assert actual["covectors"] == reference["covectors"], (name, "covectors")
        assert actual["early_remainders"] == reference["early_clock_remainders"], (name,"remainders")
        components += len(actual["covectors"])
        for a,b in zip(actual["five_steps"],reference["tightening_steps"],strict=True):
            assert_radius_transition(a["input_radii"],a["rounded_image_radii"],a["output_radii"])
            assert a["input_radii"] == b["input_radii"]
            assert a["output_radii"] == b["output_radii"]
            assert a["rounded_image_radii"] == b["image_upper_outward"]
            steps += 1
        # Independently confirm that every nonfree slot is unchanged.
        free = set(map(tuple,certs[name]["variable_order"]))
        for key in ("y","w"):
            for i, bounds in enumerate(actual[key]):
                if (key,i) not in free:
                    assert bounds == snapshot["states"][name][key][i]
                    parameters += 1
    for name, entries in result["pairs"].items():
        assert_shared_held(result["cases"][f"N25_{name}"],result["cases"][f"N26_{name}"])
        for key, actual in entries.items():
            reference = numeric["comparisons"][name]["clock_differences"][key]
            assert actual["interval"] == reference["bounds"]
            assert actual["status"] == reference["status"]
            differences += 1
    assert (components,steps,differences)==(576,160,64)
    polynomials = {n: full_polynomial(snapshot,n) for n in (25,26)}
    derived = {n: {key:derivative(poly,key,F(1,38)) for key in BOUNDARY}
               for n,poly in polynomials.items()}
    symbolic = 0
    for n in (25,26):
        reported = theory["families"][f"N{n}"]["boundary_components"]
        assert [x["label"] for x in reported] == list(BOUNDARY)
        for row in reported:
            assert derivative(polynomials[n],row["label"],F(1,38)) == polynomial_from_terms(row["raw_covector"]["terms"])
            symbolic += 1
        shift = {}
        for i in range(n):
            add_poly(shift,derivative(polynomials[n],"tau" if i==n-1 else f"y{i}"))
        assert not shift, "Full clock-shift polynomial identity"
        # Omitting the terminal clock must fail this off-shell exact identity.
        omitted = {}
        for i in range(n-1):
            add_poly(omitted,derivative(polynomials[n],f"y{i}"))
        assert omitted and omitted == {m:-c for m,c in derivative(polynomials[n],"tau").items()}
    for i in EARLY:
        assert derived[25][f"w{i}"] == derived[26][f"w{i}"]
    for row in theory["pair_comparison"]["clock_differences"]:
        key = row["component"]
        diff = {}
        common = None
        for n,sign in ((25,-1),(26,1)):
            cert = certs[f"N{n}_heavy_20"]
            free = {f"{kind}{i}" for kind,i in cert["variable_order"]}
            rename = {x:f"{x}_N{n}" for x in free}
            add_poly(diff,derived[n][key],F(sign),rename)
            held_only = {m:c for m,c in derived[n][key].items() if not set(dict(m)) & free}
            if common is None:
                common = held_only
            else:
                assert held_only == common
        assert diff == polynomial_from_terms(row["cancelled_difference"]["terms"])
        assert common == polynomial_from_terms(row["shared_boundary_only_term"]["terms"])
    # Targeted corruptions: absent normalization, reversed sign, absent tau,
    # one-grid alteration of the mandated radius update, and a changed common
    # held parameter all fail independent identities or exact comparisons.
    negative = {}
    target = derived[25]["tau"]
    negative["missing_factor_1_over_38"] = expect_rejection(lambda:assert_equal(target,derivative(polynomials[25],"tau")))
    negative["reversed_covector_sign"] = expect_rejection(lambda:assert_equal(target,{m:-c for m,c in target.items()}))
    negative["omitted_terminal_clock"] = expect_rejection(lambda:assert_equal(omitted,{}))
    step = result["cases"]["N25_heavy_20"]["five_steps"][0]
    changed_radii = step["output_radii"].copy()
    changed_radii[0] = str(F(changed_radii[0])-F(1,GRID))
    negative["one_grid_radius_change"] = expect_rejection(lambda:assert_radius_transition(step["input_radii"],step["rounded_image_radii"],changed_radii))
    a = result["cases"]["N25_heavy_20"]
    b = result["cases"]["N26_heavy_20"]
    changed_b = {key: [list(v) for v in b[key]] for key in ("y","w")}
    changed_b["y"][0][1] = str(F(changed_b["y"][0][1])+F(1,GRID))
    negative["changed_common_parameter"] = expect_rejection(lambda:assert_shared_held(a,changed_b))
    return {"status":"PASS","exact_interval_matches":components,"exact_difference_matches":differences,
            "exact_image_step_matches":steps,"unchanged_held_coordinate_checks":parameters,
            "formal_boundary_polynomial_matches":symbolic,"clock_shift_polynomial_identities":2,
            "formal_early_weight_equalities":4,"formal_cancelled_clock_differences":4,
            "negative_controls":negative,
            "numeric_register_sha256":sha256(numeric_path.read_bytes()).hexdigest(),
            "theory_register_sha256":sha256(theory_path.read_bytes()).hexdigest(),
            "independent_register_sha256":sha256((HERE/"Unabhaengiges_Register.json").read_bytes()).hexdigest(),
            "independence_limit":"Pinned source JSON and Fraction are shared. No old/new scientific code is imported; this is internal computational checking, not independent personnel replication or proof-assistant verification."}


def main():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled; do not use python -O.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=default_source())
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true",help="Explicit alias for the default read-only full replay")
    parser.add_argument("--only-cross-check", action="store_true")
    args = parser.parse_args()
    output = HERE / "Unabhaengiges_Register.json"
    if args.only_cross_check:
        result = read(output)
    else:
        cases, pairs = independent_run(args.source)
        result = serialise(cases, pairs)
        if args.write:
            output.write_text(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2)+"\n")
        else:
            assert read(output) == result, "Independent exact replay differs from saved register"
    cross = cross_checks(result,args.source,HERE.parent/"audit_intervalle/Intervallregister.json",HERE.parent/"audit_theorie/Theorieregister.json")
    summary = {"counts":result["counts"],"cross_checks":cross,"P3":"HOLD","pilot_radii":"8 NOT_RUN","P3_checkpoints":"60 NOT_RUN"}
    if args.write:
        (HERE/"SUMMARY.json").write_text(json.dumps(summary,ensure_ascii=False,sort_keys=True,indent=2)+"\n")
    else:
        assert read(HERE/"SUMMARY.json") == summary
    print(json.dumps(result["counts"], sort_keys=True))
    print(json.dumps(cross,sort_keys=True))


if __name__ == "__main__":
    main()
