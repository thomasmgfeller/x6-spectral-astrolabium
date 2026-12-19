# Comparing a solver vector

Run the certificate audit first. This optional Python tool compares the submitted
numbers with one specific local solution for the selected boundary reactions.
It does not check residuals, global uniqueness, convergence or other solutions.

```sh
python3 compare.py --self-test
python3 compare.py --example 25 > candidate.json
python3 compare.py candidate.json --atol 5e-73
```

The example contains the reference centre. Replace only the entries of
`values` with the solver output. Use `--example 26` for the other case, or
pass `-` as the filename to read standard input. The complete UTF-8 JSON object
contains exactly these fields.

| Field | Required format |
|---|---|
| `N` | Integer 25 or 26 |
| `variables` | Exact ordered integer list from the example, 33 or 35 entries. ID `i` is time at archive event `i`, ID `N+i` its weight. |
| `values` | One string per ID, e.g. `"3.125"`, `"-4e-12"` or `"1/8"`. Use a positive denominator without leading zeroes. |

Inputs are limited to 65,536 bytes and 512 characters per number. Decimal
exponents have at most three digits and magnitude at most 512. Duplicate
keys, numeric JSON values in the vector and invalid IDs are rejected.
The comparison treats strings as exact rationals. To compare an actual
Python float without decimal conversion, export `str(Fraction.from_float(x))`.

Let `d` be the largest absolute difference from the published centre. The
audited bound gives a closed outer box of radius `r = 5e-73`. The absolute
maximum error to the local root lies in `[max(0,d-r), d+r]`. The same
tolerance applies to every coordinate in the model's original units.
JSON output gives both bounds as fractions. The IDs attaining `d` refer to
the centre and can be tied.

| Result | Exit code | Rule | Example for either case |
|---|---:|---|---|
| `WITHIN` | 0 | Upper bound ≤ tolerance | Centre at tolerance `5e-73` |
| `OUTSIDE` | 1 | Lower bound > tolerance | Change first value to `"0"` at tolerance `1e-12` |
| Input error | 2 | Invalid input or reference digest | Delete one value |
| `UNRESOLVED` | 3 | Bounds straddle the inclusive threshold | Centre at zero tolerance |

The built-in tests include a lower bound equal to the tolerance, swapped
or repeated IDs, a wrong case, malformed numbers, duplicate JSON keys and
negative tolerance. Example output for `--self-test` follows.

```text
PASS N25 and N26: box boundaries, overlapping tolerances and invalid inputs
```
