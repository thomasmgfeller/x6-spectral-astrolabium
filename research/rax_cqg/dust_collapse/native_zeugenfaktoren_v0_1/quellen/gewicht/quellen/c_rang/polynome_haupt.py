#!/usr/bin/env python3
"""Primary exact rational polynomial arithmetic, guarded after every contribution."""
from fractions import Fraction as Q
import hashlib
import itertools
import json
import time


class NotCertified(RuntimeError):
    pass


class Budget:
    def __init__(self, limit_seconds=240, limit_monomials=200000):
        self.start = time.monotonic()
        self.limit_seconds = limit_seconds
        self.limit_monomials = limit_monomials
        self.maximum = 0
        self.observations = 0

    def observe(self, poly):
        self.observations += 1
        self.maximum = max(self.maximum, len(poly))
        if len(poly) > self.limit_monomials:
            raise NotCertified('MONOMIAL_LIMIT')
        if time.monotonic() - self.start > self.limit_seconds:
            raise NotCertified('TIME_LIMIT')

    def put(self, poly, exponent, coefficient):
        self.observe(poly)
        value = poly.get(exponent, Q(0)) + coefficient
        if value:
            poly[exponent] = value
        else:
            poly.pop(exponent, None)
        self.observe(poly)

    def report(self):
        return {'maximum_explicit_dictionary_monomials': self.maximum,
                'dictionary_observations': self.observations,
                'limit_monomials': self.limit_monomials,
                'limit_seconds': self.limit_seconds,
                'scope': 'Explicit polynomial dictionaries after each contribution; not total process memory.'}


def constant(value, dimension, budget):
    result = {}
    budget.put(result, (0,) * dimension, Q(value))
    return result


def source_poly(records, names, budget):
    indices = {name: index for index, name in enumerate(names)}
    result = {}
    for record in records:
        exponent = [0] * len(names)
        seen = set()
        for name, power in record['powers']:
            assert name in indices and not name.startswith('pbar')
            assert name not in seen and isinstance(power, int) and power > 0
            seen.add(name)
            exponent[indices[name]] = power
        budget.put(result, tuple(exponent), Q(record['coefficient']))
    budget.observe(result)
    return result


def restrict(poly, names, budget):
    source, target = names.index('y4'), names.index('y5')
    result = {}
    for exponent in sorted(poly):
        new = list(exponent)
        new[target] += new[source]
        new[source] = 0
        budget.put(result, tuple(new), poly[exponent])
    budget.observe(result)
    return result


def add(left, right, budget, sign=Q(1)):
    result = {}
    for poly, scalar in ((left, Q(1)), (right, sign)):
        for exponent in sorted(poly):
            budget.put(result, exponent, scalar * poly[exponent])
    budget.observe(result)
    return result


def multiply(left, right, budget):
    result = {}
    for e in sorted(left):
        for f in sorted(right):
            budget.put(result, tuple(a + b for a, b in zip(e, f)), left[e] * right[f])
    budget.observe(result)
    return result


def divide(numerator, divisor, budget):
    """Single-divisor lexicographic multivariate division, including exact remainder."""
    if not divisor:
        raise NotCertified('ZERO_FORMAL_DIVISOR')
    pending = {}
    for exponent in sorted(numerator):
        budget.put(pending, exponent, numerator[exponent])
    quotient, remainder = {}, {}
    lead_divisor = max(divisor)
    while pending:
        lead = max(pending)
        if all(a >= b for a, b in zip(lead, lead_divisor)):
            offset = tuple(a - b for a, b in zip(lead, lead_divisor))
            coefficient = pending[lead] / divisor[lead_divisor]
            budget.put(quotient, offset, coefficient)
            for exponent in sorted(divisor):
                destination = tuple(a + b for a, b in zip(offset, exponent))
                budget.put(pending, destination, -coefficient * divisor[exponent])
        else:
            coefficient = pending[lead]
            budget.put(remainder, lead, coefficient)
            budget.put(pending, lead, -coefficient)
    budget.observe(quotient)
    budget.observe(remainder)
    return quotient, remainder


def serial(poly):
    return [{'coefficient': str(poly[e]), 'exponents': list(e)} for e in sorted(poly)]


def compact_hash(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(',', ':')).encode()).hexdigest()


class Registry:
    def __init__(self):
        self.table = {}

    def ref(self, poly):
        terms = serial(poly)
        key = compact_hash(terms)
        if key in self.table:
            assert self.table[key] == terms
        else:
            self.table[key] = terms
        return key

    def matrix(self, matrix):
        return [[self.ref(poly) for poly in row] for row in matrix]


def eliminate(matrix, names, budget, registry, partial=None):
    """Exactly the fixed contract: original columns, first nonzero current row."""
    rows, columns = len(matrix), len(matrix[0])
    current = [[dict(poly) for poly in row] for row in matrix]
    for row in current:
        for poly in row:
            budget.observe(poly)
    order = list(range(rows))
    rank = 0
    divisor = constant(1, len(names), budget)
    pivot_rows, pivot_columns, stages = [], [], []
    if partial is not None:
        partial['completed_stages'] = stages
    for column in range(columns):
        stage = {'column': column, 'rank_before': rank,
                 'row_order_before': list(order),
                 'previous_divisor_ref': registry.ref(divisor),
                 'candidate_refs': [registry.ref(current[i][column]) for i in range(rank, rows)],
                 'action': 'SKIP_ZERO_COLUMN', 'selected_position': None,
                 'selected_original_row': None, 'row_order_after': list(order),
                 'pivot_ref': None, 'updates': [], 'matrix_after_refs': None}
        if partial is not None:
            partial['current_stage'] = stage
        selected = next((i for i in range(rank, rows) if current[i][column]), None)
        if selected is None:
            stage['matrix_after_refs'] = registry.matrix(current)
            stages.append(stage)
            continue
        original_index = order[selected]
        current[rank], current[selected] = current[selected], current[rank]
        order[rank], order[selected] = order[selected], order[rank]
        pivot = current[rank][column]
        assert pivot
        stage.update(action='PIVOT', selected_position=selected,
                     selected_original_row=original_index, row_order_after=list(order),
                     pivot_ref=registry.ref(pivot))
        next_matrix = [[dict(poly) for poly in row] for row in current]
        for row in next_matrix:
            for poly in row:
                budget.observe(poly)
        for i in range(rank + 1, rows):
            for k in range(column + 1, columns):
                numerator = add(multiply(pivot, current[i][k], budget),
                                multiply(current[i][column], current[rank][k], budget),
                                budget, sign=Q(-1))
                quotient, remainder = divide(numerator, divisor, budget)
                identity = multiply(divisor, quotient, budget)
                record = {'row_position': i, 'column': k,
                          'source_ik_ref': registry.ref(current[i][k]),
                          'source_ij_ref': registry.ref(current[i][column]),
                          'source_rk_ref': registry.ref(current[rank][k]),
                          'numerator_ref': registry.ref(numerator),
                          'quotient_ref': registry.ref(quotient),
                          'divisor_times_quotient_ref': registry.ref(identity),
                          'remainder_ref': registry.ref(remainder)}
                stage['updates'].append(record)
                if remainder or identity != numerator:
                    raise NotCertified('NONEXACT_DIVISION_OR_IDENTITY')
                next_matrix[i][k] = quotient
            next_matrix[i][column] = {}
            budget.observe(next_matrix[i][column])
        current = next_matrix
        pivot_rows.append(original_index)
        pivot_columns.append(column)
        divisor = pivot
        rank += 1
        stage['matrix_after_refs'] = registry.matrix(current)
        stages.append(stage)
    trailing = [row[:] for row in current[rank:]]
    trailing_zero = all(not cell for row in trailing for cell in row)
    if not trailing_zero:
        raise NotCertified('NONZERO_TRAILING_BLOCK')
    result = {'stages': stages, 'rank': rank,
              'pivot_original_rows': pivot_rows, 'pivot_columns': pivot_columns,
              'final_row_order': order, 'final_matrix_refs': registry.matrix(current),
              'trailing_block_refs': registry.matrix(trailing),
              'trailing_block_is_zero': trailing_zero}
    if partial is not None:
        partial.pop('current_stage', None)
    return result


def determinant_leibniz(matrix, dimension, budget):
    size = len(matrix)
    assert all(len(row) == size for row in matrix)
    total = {}
    for permutation in itertools.permutations(range(size)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(size) for j in range(i + 1, size))
        product = constant(-1 if inversions % 2 else 1, dimension, budget)
        for i, j in enumerate(permutation):
            product = multiply(product, matrix[i][j], budget)
        total = add(total, product, budget)
    budget.observe(total)
    return total


def interval_product(x, y):
    values = [a * b for a in x for b in y]
    return min(values), max(values)


def interval_power(interval, exponent):
    lower, upper = interval
    assert lower <= upper and isinstance(exponent, int) and exponent >= 0
    if exponent == 0:
        return Q(1), Q(1)
    if exponent % 2:
        return lower ** exponent, upper ** exponent
    low = Q(0) if lower <= 0 <= upper else min(lower ** exponent, upper ** exponent)
    return low, max(lower ** exponent, upper ** exponent)


def interval_serial(interval):
    return [str(value) for value in interval]


def evaluate_witness(terms, names, box):
    assert [t['exponents'] for t in terms] == sorted(t['exponents'] for t in terms)
    total = Q(0), Q(0)
    records = []
    for term in terms:
        coefficient = Q(term['coefficient'])
        exponents = term['exponents']
        assert len(exponents) == len(names) and coefficient
        product = coefficient, coefficient
        record = {'coefficient': str(coefficient), 'exponents': exponents,
                  'coefficient_interval': interval_serial(product), 'steps': []}
        for name, exponent in zip(names, exponents):
            if not exponent:
                continue
            source = tuple(map(Q, box[name]))
            power = interval_power(source, exponent)
            product = interval_product(product, power)
            record['steps'].append({'variable': name, 'exponent': exponent,
                                    'input_interval': interval_serial(source),
                                    'power_interval': interval_serial(power),
                                    'product_interval': interval_serial(product)})
        total = total[0] + product[0], total[1] + product[1]
        record['term_interval'] = interval_serial(product)
        record['running_sum'] = interval_serial(total)
        records.append(record)
    return {'witness_interval': interval_serial(total),
            'zero_free': total[1] < 0 or total[0] > 0, 'terms': records}
