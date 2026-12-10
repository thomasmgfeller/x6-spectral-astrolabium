"""Independent fixed Bareiss run over the rational polynomial ring.

Input: the independently first-sealed G_q matrix, itself reconstructed again
from the original action source. No new primary code or result is imported.
The only primary-study file read is the previously fixed execution plan.
No stationary state or interval is evaluated by this program.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from hashlib import sha256
import itertools
import json
from pathlib import Path
import sys
import time

if not __debug__:
    raise RuntimeError("Active assertions are required; Python -O is unsupported.")
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
MAIN_PLAN_SHA = "3632297809c18425298e7b62fe323fc9e0053bd792a67db58ae183cdb12c59ac"
SYMBOLIC_SEAL_SHA = "2a0f9538e03617af08c7723d96dec0b66e69da8318a84779257f4ed554b7c458"
MAX_SECONDS = 240
MAX_MONOMIALS = 200000


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def terms(poly):
    return [{"coefficient": str(c), "powers": [[v, e] for v, e in m]}
            for m, c in sorted(poly.items())]


def polynomial(cell):
    value = {}
    for term in cell:
        require(set(term) == {"coefficient", "powers"}, "Unexpected term fields")
        coefficient = F(term["coefficient"])
        require(coefficient and str(coefficient) == term["coefficient"], "Noncanonical coefficient")
        monomial = tuple(tuple(pair) for pair in term["powers"])
        require(all(isinstance(name, str) and isinstance(exp, int) and not isinstance(exp, bool)
                    and exp > 0 for name, exp in monomial), "Invalid monomial")
        require(tuple(sorted(monomial)) == monomial and len(dict(monomial)) == len(monomial), "Noncanonical powers")
        require(monomial not in value, "Duplicate monomial")
        value[monomial] = coefficient
    require(terms(value) == cell, "Unsorted polynomial terms")
    return value


def matrix_record(matrix, rows, columns):
    require(len(matrix) == len(rows) and all(len(row) == len(columns) for row in matrix), "Matrix shape mismatch")
    return {"shape": [len(rows), len(columns)], "row_labels": list(rows),
            "column_labels": list(columns), "entries": [[terms(cell) for cell in row] for row in matrix]}


class RankOpen(Exception):
    """The prescribed calculation cannot certify a symbolic rank."""


class Algebra:
    """Exact sparse Fraction arithmetic with an admissible graded-lex order.

    Canonical output uses lexicographic sparse powers, as in the shared data
    schema. Long division instead uses graded lex on the FULL exponent vector;
    ordering the sparse powers tuple is not a valid monomial division order.
    """
    def __init__(self, variables):
        self.variables = tuple(sorted(variables))
        self.started = time.monotonic()
        self.peak_monomials = 0
        self.exact_divisions = 0

    def check(self, poly=None):
        if time.monotonic() - self.started > MAX_SECONDS:
            raise RankOpen("TIME_LIMIT_240_SECONDS")
        if poly is not None:
            self.peak_monomials = max(self.peak_monomials, len(poly))
            if len(poly) > MAX_MONOMIALS:
                raise RankOpen("MONOMIAL_LIMIT_200000")

    def accumulate(self, target, monomial, coefficient):
        target[monomial] = target.get(monomial, F(0)) + coefficient
        if not target[monomial]:
            del target[monomial]
        self.check(target)

    def add(self, left, right, sign=1):
        result = dict(left)
        self.check(result)
        for monomial, coefficient in right.items():
            self.accumulate(result, monomial, sign * coefficient)
        return result

    def multiply(self, left, right):
        self.check()
        result = {}
        for lm, lc in left.items():
            for rm, rc in right.items():
                powers = dict(lm)
                for variable, exponent in rm:
                    powers[variable] = powers.get(variable, 0) + exponent
                self.accumulate(result, tuple(sorted(powers.items())), lc * rc)
        return result

    def monomial_key(self, monomial):
        powers = dict(monomial)
        return (sum(powers.values()), tuple(powers.get(name, 0) for name in self.variables))

    def divide(self, numerator, denominator):
        self.check(numerator)
        self.check(denominator)
        if not denominator:
            raise RankOpen("IDENTICALLY_ZERO_SYMBOLIC_DIVISOR")
        self.exact_divisions += 1
        if not numerator:
            return {}
        if set(denominator) == {()}:
            result = {m: c / denominator[()] for m, c in numerator.items()}
            self.check(result)
            return result
        divisor_lead = max(denominator, key=self.monomial_key)
        divisor_powers = dict(divisor_lead)
        quotient, remainder = {}, dict(numerator)
        while remainder:
            self.check(remainder)
            remainder_lead = max(remainder, key=self.monomial_key)
            powers = dict(remainder_lead)
            if any(powers.get(name, 0) < exponent for name, exponent in divisor_powers.items()):
                raise RankOpen("NONEXACT_POLYNOMIAL_DIVISION")
            for name, exponent in divisor_powers.items():
                powers[name] -= exponent
                if not powers[name]:
                    del powers[name]
            monomial = tuple(sorted(powers.items()))
            coefficient = remainder[remainder_lead] / denominator[divisor_lead]
            self.accumulate(quotient, monomial, coefficient)
            product = self.multiply({monomial: coefficient}, denominator)
            remainder = self.add(remainder, product, -1)
        # An independent multiplication identity guards the long-division code.
        require(self.multiply(quotient, denominator) == numerator, "Exact division reconstruction failed")
        return quotient


def direct_determinant(matrix, algebra):
    size = len(matrix)
    require(all(len(row) == size for row in matrix), "Minor must be square")
    result = {}
    for permutation in itertools.permutations(range(size)):
        term = {(): F(1)}
        inversions = sum(permutation[i] > permutation[j] for i in range(size) for j in range(i + 1, size))
        for row, column in enumerate(permutation):
            term = algebra.multiply(term, matrix[row][column])
        result = algebra.add(result, term, -1 if inversions % 2 else 1)
    return result


def calculate_family(family):
    record = family["C"]
    original = [[polynomial(cell) for cell in row] for row in record["entries"]]
    require(record["shape"] == [len(original), 6], "Six-column matrix required")
    require(record["row_labels"] == family["row_labels"] and record["column_labels"] == family["variables"]["q"], "Matrix labels differ")
    variables = {name for row in original for cell in row for m in cell for name, _ in m}
    require(not any(name.startswith("pbar") for name in variables), "C depends on pbar")
    algebra = Algebra(variables)
    working = [[dict(cell) for cell in row] for row in original]
    row_order = list(range(len(original)))
    previous = {(): F(1)}
    pivots, skipped = [], []
    selected_rows, selected_columns = [], []
    try:
        for column in range(6):
            algebra.check()
            position = len(pivots)
            candidate = next((i for i in range(position, len(working)) if working[i][column]), None)
            if candidate is None:
                skipped.append({"column_index": column, "column_label": record["column_labels"][column],
                                "remaining_original_row_indices": row_order[position:],
                                "all_remaining_entries_identically_zero": True})
                continue
            before_swap = list(row_order)
            working[position], working[candidate] = working[candidate], working[position]
            row_order[position], row_order[candidate] = row_order[candidate], row_order[position]
            pivot = dict(working[position][column])
            require(bool(pivot), "Selected pivot is zero")
            for row in range(position + 1, len(working)):
                below = dict(working[row][column])
                for following in range(column + 1, 6):
                    numerator = algebra.add(algebra.multiply(pivot, working[row][following]),
                                            algebra.multiply(below, working[position][following]), -1)
                    working[row][following] = algebra.divide(numerator, previous)
                working[row][column] = {}
            selected_rows.append(row_order[position])
            selected_columns.append(column)
            remaining = matrix_record([row[column + 1:] for row in working[position + 1:]],
                                      [record["row_labels"][i] for i in row_order[position + 1:]],
                                      record["column_labels"][column + 1:])
            full = matrix_record(working, [record["row_labels"][i] for i in row_order], record["column_labels"])
            pivots.append({"pivot_number": position + 1, "working_row_index": position,
                           "working_candidate_row_index": candidate, "column_index": column,
                           "column_label": record["column_labels"][column], "original_row_index": row_order[position],
                           "original_row_label": record["row_labels"][row_order[position]],
                           "row_order_before_swap": before_swap, "row_order_after_swap": list(row_order),
                           "swap_positions": [position, candidate], "pivot": terms(pivot),
                           "previous_divisor": terms(previous), "previous_divisor_identically_nonzero": True,
                           "remaining_matrix": remaining, "remaining_matrix_sha256": sha256(encode(remaining)).hexdigest(),
                           "whole_working_matrix_sha256": sha256(encode(full)).hexdigest()})
            previous = pivot
        rank = len(pivots)
        require(all(not cell for row in working[rank:] for cell in row), "Nonzero eliminated remainder")
        minor = [[original[row][column] for column in selected_columns] for row in selected_rows]
        determinant = direct_determinant(minor, algebra)
        require(bool(determinant), "Selected direct minor is identically zero")
        require(determinant == previous, "Last Bareiss pivot and direct Leibniz determinant differ")
        require(rank or all(not cell for row in original for cell in row), "Rank-zero matrix not zero")
        return {"N": family["N"], "status": "PASS", "generic_rank": rank,
                "rational_function_field_variables": sorted(variables),
                "C_sha256": sha256(encode(record)).hexdigest(), "pivots": pivots,
                "skipped_columns": skipped, "final_row_order": row_order,
                "original_pivot_row_indices": selected_rows, "original_pivot_column_indices": selected_columns,
                "original_pivot_row_labels": [record["row_labels"][i] for i in selected_rows],
                "original_pivot_column_labels": [record["column_labels"][i] for i in selected_columns],
                "minor": matrix_record(minor, [record["row_labels"][i] for i in selected_rows],
                                       [record["column_labels"][i] for i in selected_columns]),
                "witness_polynomial": terms(determinant), "witness_sha256": sha256(encode(terms(determinant))).hexdigest(),
                "witness_matches_final_bareiss_pivot": True,
                "direct_determinant_method": "LEXICOGRAPHIC_PERMUTATIONS_LEIBNIZ_EXPANDED_FRACTION",
                "all_rows_below_rank_identically_zero": True,
                "generic_upper_bound_reason": "NUMBER_OF_COLUMNS" if rank == 6 else "EXACT_FRACTION_FREE_ELIMINATION_OVER_FUNCTION_FIELD",
                "uncancelled_variable_denominators_in_witness": [],
                "local_conditions_from_cleared_symbolic_pivots": [],
                "peak_intermediate_monomials": algebra.peak_monomials,
                "polynomial_divisions": algebra.exact_divisions,
                "stationary_interval_evaluation": "NOT_RUN"}
    except RankOpen as error:
        return {"N": family["N"], "status": "OPEN", "reason": str(error),
                "generic_rank": None, "completed_pivots": pivots, "skipped_columns": skipped,
                "stationary_interval_evaluation": "NOT_RUN", "alternative_pivots_or_minors": "NOT_RUN"}


def inputs(source_study, main_plan):
    require(sha256(main_plan.read_bytes()).hexdigest() == MAIN_PLAN_SHA, "Prescribed execution plan differs")
    seal_bytes = (HERE / "ERSTVERSIEGELUNG.json").read_bytes()
    require(sha256(seal_bytes).hexdigest() == SYMBOLIC_SEAL_SHA, "Independent symbolic first seal differs")
    seal = json.loads(seal_bytes)
    for filename, expected in seal["files"].items():
        require(sha256((HERE / filename).read_bytes()).hexdigest() == expected, "Independent symbolic file differs: " + filename)
    import symbolisch_pruefen as symbolic
    register = symbolic.build(source_study)
    require(encode(register) == (HERE / "Symbolisches_Register.json").read_bytes(), "Fresh raw-edge C reconstruction differs")
    return register


def build(source_study, main_plan):
    register = inputs(source_study, main_plan)
    families = {key: calculate_family(value) for key, value in register["families"].items()}
    return {"schema": "six_argument_independent_rank_v0_1",
            "execution_status": "PASS" if all(value["status"] == "PASS" for value in families.values()) else "OPEN",
            "main_execution_plan_sha256": MAIN_PLAN_SHA, "independent_symbolic_seal_sha256": SYMBOLIC_SEAL_SHA,
            "source_symbolic_register_sha256": sha256(encode(register)).hexdigest(),
            "method": "FIRST_NONZERO_REMAINING_ROW_FIXED_Q_COLUMN_ORDER_FRACTION_FREE_BAREISS",
            "polynomial_division_monomial_order": "GRADED_LEX_FULL_EXPONENT_VECTOR_SORTED_VARIABLE_NAMES",
            "budget": {"seconds_per_order": MAX_SECONDS, "maximum_monomials_in_intermediate_polynomial": MAX_MONOMIALS,
                       "scientific_runs": 2, "max_pivots_per_order": 6, "alternate_witnesses": 0},
            "families": families, "families_sha256": sha256(encode(families)).hexdigest(),
            "new_main_results_read_or_imported": False, "stationary_interval_evaluations": 0,
            "numeric_rank_or_pivot_selection": "NOT_RUN", "P3": "HOLD", "pilot_radii": "8 NOT_RUN",
            "P3_checkpoints": "60 NOT_RUN"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-study", type=Path, required=True)
    parser.add_argument("--main-plan", type=Path, required=True)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--write", action="store_true")
    group.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        require(not (HERE / "RANGVERSIEGELUNG.json").exists(), "Refusing to rewrite the independently sealed rank result")
    value = build(args.source_study.resolve(), args.main_plan.resolve())
    data = encode(value)
    path = HERE / "Rangregister.json"
    if args.write:
        path.write_bytes(data)
    else:
        require(path.read_bytes() == data, "Independent symbolic rank register differs")
    print(json.dumps({"execution_status": value["execution_status"], "schema": value["schema"],
                      "register_sha256": sha256(data).hexdigest(), "families_sha256": value["families_sha256"]}, sort_keys=True))


if __name__ == "__main__":
    main()
