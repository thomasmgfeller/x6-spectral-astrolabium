#!/usr/bin/env python3
"""Independent fixed fraction-free rectangular elimination and exact records."""
import hashlib
import json
from polynome_eigen import ContractFailure


class PolynomialTable:
    def __init__(self, ring):
        self.ring = ring
        self.entries = {}

    def reference(self, polynomial):
        terms = self.ring.serialize(polynomial)
        raw = json.dumps(terms, sort_keys=True, ensure_ascii=False,
                         separators=(',', ':')).encode()
        key = hashlib.sha256(raw).hexdigest()
        if key in self.entries and self.entries[key] != terms:
            raise ContractFailure('POLYNOMIAL_HASH_COLLISION')
        self.entries[key] = terms
        self.ring.g.check()
        return key

    def matrix(self, matrix):
        return [[self.reference(cell) for cell in row] for row in matrix]


def eliminate(ring, original_matrix, table, progress=None):
    height = len(original_matrix)
    width = len(original_matrix[0]) if height else 0
    if any(len(row) != width for row in original_matrix):
        raise ContractFailure('RAGGED_MATRIX')
    matrix = [[ring.clone(cell) for cell in row] for row in original_matrix]
    order = list(range(height))
    rank = 0
    divisor = ring.constant(1)
    stages = []
    chosen_rows = []
    chosen_columns = []
    if progress is None:
        progress = {}
    progress['completed_stages'] = stages
    for column in range(width):
        ring.g.check()
        before_order = list(order)
        candidates = [table.reference(matrix[position][column])
                      for position in range(rank, height)]
        selected = next((position for position in range(rank, height)
                         if matrix[position][column]), None)
        stage = {
            'column': column,
            'rank_before': rank,
            'row_order_before': before_order,
            'previous_divisor_ref': table.reference(divisor),
            'candidate_refs': candidates,
            'action': 'SKIP_ZERO_COLUMN' if selected is None else 'PIVOT',
            'selected_position': selected,
            'selected_original_row': None if selected is None else order[selected],
            'row_order_after': list(order),
            'pivot_ref': None,
            'updates': [],
            'matrix_after_refs': [],
        }
        progress['current_stage'] = stage
        if selected is None:
            stage['matrix_after_refs'] = table.matrix(matrix)
            stages.append(stage)
            progress.pop('current_stage', None)
            continue
        selected_original = order[selected]
        matrix[rank], matrix[selected] = matrix[selected], matrix[rank]
        order[rank], order[selected] = order[selected], order[rank]
        stage['row_order_after'] = list(order)
        # Ring operations never mutate their arguments. Row copies therefore
        # preserve every input polynomial from the unchanged stage snapshot.
        stage_input = [list(row) for row in matrix]
        pivot = stage_input[rank][column]
        if not pivot or not divisor:
            raise ContractFailure('INVALID_PIVOT_OR_DENOMINATOR')
        stage['pivot_ref'] = table.reference(pivot)
        for row in range(rank + 1, height):
            for later_column in range(column + 1, width):
                first_product = ring.times(pivot, stage_input[row][later_column])
                second_product = ring.times(stage_input[row][column],
                                            stage_input[rank][later_column])
                numerator = ring.plus(first_product, second_product, -1)
                quotient, remainder = ring.divide(numerator, divisor)
                multiplied_back = ring.times(divisor, quotient)
                item = {
                    'row_position': row,
                    'column': later_column,
                    'source_ik_ref': table.reference(stage_input[row][later_column]),
                    'source_ij_ref': table.reference(stage_input[row][column]),
                    'source_rk_ref': table.reference(stage_input[rank][later_column]),
                    'numerator_ref': table.reference(numerator),
                    'quotient_ref': table.reference(quotient),
                    'divisor_times_quotient_ref': table.reference(multiplied_back),
                    'remainder_ref': table.reference(remainder),
                }
                stage['updates'].append(item)
                if remainder or multiplied_back != numerator:
                    raise ContractFailure('NONEXACT_POLYNOMIAL_DIVISION')
                matrix[row][later_column] = quotient
            matrix[row][column] = {}
            ring.g.check(matrix[row][column])
        stage['matrix_after_refs'] = table.matrix(matrix)
        stages.append(stage)
        progress.pop('current_stage', None)
        chosen_rows.append(selected_original)
        chosen_columns.append(column)
        divisor = pivot
        rank += 1
        progress['completed_pivot_rows'] = list(chosen_rows)
        progress['completed_pivot_columns'] = list(chosen_columns)
    trailing = matrix[rank:]
    if any(cell for row in trailing for cell in row):
        raise ContractFailure('NONZERO_FINAL_LOWER_BLOCK')
    result = {
        'stages': stages,
        'rank': rank,
        'pivot_original_rows': chosen_rows,
        'pivot_columns': chosen_columns,
        'final_row_order': order,
        'final_matrix_refs': table.matrix(matrix),
        'trailing_block_refs': table.matrix(trailing),
        'trailing_block_is_zero': True,
    }
    progress['elimination'] = result
    witness_matrix = [[original_matrix[i][j] for j in chosen_columns]
                      for i in chosen_rows]
    witness = ring.laplace(witness_matrix)
    if not witness:
        raise ContractFailure('ZERO_SELECTED_PIVOT_WITNESS')
    return result, witness_matrix, witness
