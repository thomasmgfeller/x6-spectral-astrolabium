# SPDX-License-Identifier: Apache-2.0
"""Compare one full solver vector with the certified X6 reference box."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ANCHOR = Path(__file__).resolve().parent / "p3" / "Anker.json"
DIGEST = "bec2da9e0891626054a3523413a81bf237e58593c834186ef2f3ce7f51d492a6"
SCALE = 10**72
# The audit proves eta/(1-q) < 1/(2*SCALE). Use its closed outer box.
RADIUS = Q(1, 2*SCALE)
LIMIT = 65536
NUMBER = re.compile(r"[+-]?(?:[0-9]+/[1-9][0-9]*|(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE]([+-]?[0-9]{1,3}))?)")


def number(s):
    match = NUMBER.fullmatch(s) if type(s) is str and len(s) <= 512 else None
    if not match or abs(int(match.group(1) or 0)) > 512:
        raise ValueError("expected a quoted decimal or fraction within the input limits")
    return Q(s)


def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError("duplicate JSON key")
        result[k] = v
    return result


def reject(_):
    raise ValueError("use quoted strings for values; non-finite numbers are invalid")


def parse(raw):
    if len(raw) > LIMIT:
        raise ValueError("input exceeds 65536 bytes")
    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique,
                      parse_float=reject, parse_constant=reject)


def references():
    raw = ANCHOR.read_bytes()
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError("reference digest mismatch")
    return {r["N"]: r for r in parse(raw)}


def example(r):
    return {"N": r["N"], "variables": r["variables"][:],
            "values": [str(z)+"e-72" for z in r["center72"]]}


def compare(refs, obj, atol):
    if atol < 0:
        raise ValueError("absolute tolerance must be nonnegative")
    if type(obj) is not dict or set(obj) != {"N", "variables", "values"}:
        raise ValueError("expected exactly N, variables, values")
    n = obj["N"]
    if type(n) is not int or n not in refs:
        raise ValueError("N must be the integer 25 or 26")
    r = refs[n]
    ids, vals = obj["variables"], obj["values"]
    if (type(ids) is not list or any(type(k) is not int for k in ids)
            or ids != r["variables"]):
        raise ValueError("variable IDs must match the full ordered reference list")
    if type(vals) is not list or len(vals) != len(ids):
        raise ValueError("expected exactly one value per ID")
    distances = [abs(number(v) - Q(c, SCALE)) for v, c in zip(vals, r["center72"])]
    d = max(distances)
    lo, hi = max(Q(0), d - RADIUS), d + RADIUS
    label, code = ("WITHIN", 0) if hi <= atol else (
        ("OUTSIDE", 1) if lo > atol else ("UNRESOLVED", 3))
    return code, {"N": n, "comparison": label, "atol": str(atol),
                  "error_inf_lower": str(lo), "error_inf_upper": str(hi),
                  "max_center_distance_ids": [i for i, v in zip(ids, distances) if v == d]}


def self_test(refs):
    def invalid(fn):
        try:
            fn()
        except ValueError:
            return
        raise RuntimeError("invalid example accepted")

    invalid(lambda: parse(b'{"N":25,"N":26}'))
    invalid(lambda: parse(b'{"bad":NaN}'))
    invalid(lambda: parse(b'{"bad":0.125}'))
    invalid(lambda: parse(b" " * (LIMIT+1)))
    for r in refs.values():
        sample = parse(json.dumps(example(r)).encode())
        for offset, tol, expected in [(0, 1, 0), (0, 0, 3), (1, 2, 0),
                                      (2, 1, 3), (2, 2, 3), (3, 1, 1)]:
            sample["values"][0] = str(Q(r["center72"][0], SCALE) + offset*RADIUS)
            code, out = compare(refs, sample, tol*RADIUS)
            if (code != expected or Q(out["error_inf_lower"]) != max(0, offset-1)*RADIUS
                    or Q(out["error_inf_upper"]) != (offset+1)*RADIUS):
                raise RuntimeError("interval classification failed")
        ids, vals = sample["variables"], sample["values"]
        for bad in ({"N": True}, {"N": 27}, {"N": 51-r["N"]}, {"extra": 0},
                    {"variables": ids[::-1]}, {"variables": [ids[1]]+ids[1:]},
                    {"values": vals[:-1]}, {"values": vals+["0"]}):
            invalid(lambda: compare(refs, {**sample, **bad}, RADIUS))
        for v in (1, False, "", "nan", "1/0", "1e513", "1"*513, "1,5"):
            bad = {**sample, "values": [v]+vals[1:]}
            invalid(lambda: compare(refs, bad, RADIUS))
        invalid(lambda: compare(refs, sample, -RADIUS))
    print("PASS N25 and N26: box boundaries, overlapping tolerances and invalid inputs")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--example", type=int, choices=(25, 26), help="print a complete input example")
    group.add_argument("--self-test", action="store_true")
    group.add_argument("file", nargs="?", help="UTF-8 JSON input, or - for stdin")
    parser.add_argument("--atol", help="inclusive absolute error tolerance, required for comparison")
    args = parser.parse_args()
    if (args.atol is None) != (args.file is None):
        parser.error("supply --atol with a solver file only")
    refs = references()
    if args.self_test:
        self_test(refs)
        return 0
    if args.example:
        print(json.dumps(example(refs[args.example]), indent=2))
        return 0
    if args.file == "-":
        raw = sys.stdin.buffer.read(LIMIT+1)
    else:
        with open(args.file, "rb") as f:
            raw = f.read(LIMIT+1)
    code, report = compare(refs, parse(raw), number(args.atol))
    print(json.dumps(report))
    return code


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RecursionError) as exc:
        print("Input error:", exc, file=sys.stderr)
        sys.exit(2)
