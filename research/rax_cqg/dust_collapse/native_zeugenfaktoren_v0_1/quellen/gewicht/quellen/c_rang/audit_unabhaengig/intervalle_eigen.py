#!/usr/bin/env python3
"""Independent exact interval arithmetic over Fraction endpoints."""
from fractions import Fraction


def read_interval(encoded):
    result = tuple(Fraction(value) for value in encoded)
    if len(result) != 2 or result[0] > result[1]:
        raise ValueError('Invalid rational interval')
    return result


def encode(interval):
    return [str(interval[0]), str(interval[1])]


def add_interval(left, right):
    return left[0] + right[0], left[1] + right[1]


def multiply_interval(left, right):
    products = [a * b for a in left for b in right]
    return min(products), max(products)


def power_interval(interval, exponent):
    if not isinstance(exponent, int) or exponent < 0:
        raise ValueError('Non-natural exponent')
    if exponent == 0:
        return Fraction(1), Fraction(1)
    lower, upper = interval
    if exponent % 2:
        return lower ** exponent, upper ** exponent
    candidates = [lower ** exponent, upper ** exponent]
    if lower <= 0 <= upper:
        candidates.append(Fraction(0))
    return min(candidates), max(candidates)


def evaluate_terms(terms, variable_order, original_box):
    """A single full expanded-monomial-sum evaluation with every step saved."""
    previous_exponent = None
    total = Fraction(0), Fraction(0)
    records = []
    for term in terms:
        exponents = tuple(term['exponents'])
        if len(exponents) != len(variable_order):
            raise ValueError('Term dimension mismatch')
        if previous_exponent is not None and not previous_exponent < exponents:
            raise ValueError('Term list is not strictly canonical')
        previous_exponent = exponents
        coefficient = Fraction(term['coefficient'])
        if not coefficient:
            raise ValueError('Explicit zero coefficient')
        product = coefficient, coefficient
        steps = []
        for variable, exponent in zip(variable_order, exponents):
            if not isinstance(exponent, int) or exponent < 0:
                raise ValueError('Invalid exponent')
            if exponent:
                source = read_interval(original_box[variable])
                powered = power_interval(source, exponent)
                product = multiply_interval(product, powered)
                steps.append({
                    'variable': variable,
                    'exponent': exponent,
                    'input_interval': encode(source),
                    'power_interval': encode(powered),
                    'product_interval': encode(product),
                })
        total = add_interval(total, product)
        records.append({
            'coefficient': str(coefficient),
            'exponents': list(exponents),
            'coefficient_interval': [str(coefficient), str(coefficient)],
            'steps': steps,
            'term_interval': encode(product),
            'running_sum': encode(total),
        })
    return {'witness_interval': encode(total), 'terms': records}
