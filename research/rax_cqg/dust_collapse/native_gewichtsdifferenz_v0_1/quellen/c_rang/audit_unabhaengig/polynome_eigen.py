#!/usr/bin/env python3
"""Independent sparse rational arithmetic; no imports from the primary code.

The clock and support guard is called after every coefficient contribution,
including cancellation/deletion and every long-division intermediate.  The
support bound is per explicit polynomial dictionary, not total process memory.
"""
from fractions import Fraction
import time


class ContractFailure(RuntimeError):
    pass


class Guard:
    def __init__(self, variables, seconds=240, monomials=200000):
        self.names = tuple(variables)
        self.dimension = len(variables)
        self.started = time.monotonic()
        self.seconds = seconds
        self.monomials = monomials
        self.max_support = 0
        self.contributions = 0
        self.observations = 0

    def check(self, poly=None):
        self.observations += 1
        if poly is not None:
            self.max_support = max(self.max_support, len(poly))
            if len(poly) > self.monomials:
                raise ContractFailure('MONOMIAL_BUDGET_EXCEEDED')
        if time.monotonic() - self.started > self.seconds:
            raise ContractFailure('TIME_BUDGET_EXCEEDED')

    def data(self):
        self.check()
        return {
            'wall_seconds': time.monotonic() - self.started,
            'wall_limit_seconds': self.seconds,
            'maximum_explicit_polynomial_dictionary_monomials': self.max_support,
            'monomial_limit': self.monomials,
            'coefficient_contributions': self.contributions,
            'guard_observations': self.observations,
            'global_process_memory_bound_claimed': False,
        }


class Ring:
    def __init__(self, guard):
        self.g = guard
        self.zero_exp = (0,) * guard.dimension

    def put(self, target, exponent, coefficient):
        """One checked contribution, rather than a post-hoc size check."""
        self.g.check(target)
        assert len(exponent) == self.g.dimension
        assert all(isinstance(v, int) and v >= 0 for v in exponent)
        value = target.get(exponent, Fraction(0)) + coefficient
        if value:
            target[exponent] = value
        else:
            target.pop(exponent, None)
        self.g.contributions += 1
        self.g.check(target)

    def constant(self, coefficient):
        result = {}
        self.put(result, self.zero_exp, Fraction(coefficient))
        return result

    def clone(self, source):
        result = {}
        for exponent in sorted(source):
            self.put(result, exponent, source[exponent])
        return result

    def plus(self, left, right, sign=1):
        result = self.clone(left)
        for exponent in sorted(right):
            self.put(result, exponent, sign * right[exponent])
        return result

    def times(self, left, right):
        result = {}
        self.g.check(result)
        for a in sorted(left):
            for b in sorted(right):
                exponent = tuple(a[k] + b[k] for k in range(self.g.dimension))
                self.put(result, exponent, left[a] * right[b])
        return result

    def scale(self, poly, coefficient):
        result = {}
        for exponent in sorted(poly):
            self.put(result, exponent, coefficient * poly[exponent])
        return result

    def divide(self, dividend, divisor):
        """Lexicographic single-divisor long division with explicit remainder."""
        if not divisor:
            raise ContractFailure('ZERO_POLYNOMIAL_DIVISOR')
        lead = max(divisor)
        lead_coefficient = divisor[lead]
        work = self.clone(dividend)
        quotient = {}
        remainder = {}
        while work:
            self.g.check(work)
            top = max(work)
            coefficient = work[top]
            if all(top[k] >= lead[k] for k in range(self.g.dimension)):
                shift = tuple(top[k] - lead[k] for k in range(self.g.dimension))
                multiple = coefficient / lead_coefficient
                self.put(quotient, shift, multiple)
                for term in sorted(divisor, reverse=True):
                    exponent = tuple(term[k] + shift[k] for k in range(self.g.dimension))
                    self.put(work, exponent, -multiple * divisor[term])
                if work and max(work) >= top:
                    raise ContractFailure('LEX_DIVISION_NOT_DECREASING')
            else:
                self.put(remainder, top, coefficient)
                self.put(work, top, -coefficient)
        self.g.check(quotient)
        self.g.check(remainder)
        return quotient, remainder

    def parse_source(self, terms):
        result = {}
        index = {name: i for i, name in enumerate(self.g.names)}
        for term in terms:
            exponents = [0] * self.g.dimension
            seen = set()
            for variable, power in term['powers']:
                if variable not in index or variable in seen:
                    raise ContractFailure('UNEXPECTED_SOURCE_VARIABLE')
                if not isinstance(power, int) or power <= 0:
                    raise ContractFailure('INVALID_SOURCE_EXPONENT')
                seen.add(variable)
                exponents[index[variable]] = power
            self.put(result, tuple(exponents), Fraction(term['coefficient']))
        return result

    def deserialize(self, terms):
        result = {}
        for term in terms:
            self.put(result, tuple(term['exponents']), Fraction(term['coefficient']))
        return result

    def serialize(self, poly):
        self.g.check(poly)
        return [
            {'exponents': list(exponents), 'coefficient': str(poly[exponents])}
            for exponents in sorted(poly)
        ]

    def restrict_equal_clock(self, poly):
        source = self.g.names.index('y4')
        target = self.g.names.index('y5')
        result = {}
        for exponent in sorted(poly):
            changed = list(exponent)
            changed[target] += changed[source]
            changed[source] = 0
            self.put(result, tuple(changed), poly[exponent])
        return result

    def laplace(self, square):
        """Independent determinant: recursive first-row Laplace expansion."""
        self.g.check()
        n = len(square)
        if any(len(row) != n for row in square):
            raise ContractFailure('NON_SQUARE_WITNESS')
        if n == 0:
            return self.constant(1)
        if n == 1:
            return self.clone(square[0][0])
        result = {}
        for column in range(n):
            # Zero entries give an identically zero summand; no alternative
            # row/column choice or numerical decision is used.
            if not square[0][column]:
                self.g.check()
                continue
            submatrix = [row[:column] + row[column + 1:] for row in square[1:]]
            cofactor = self.laplace(submatrix)
            contribution = self.times(square[0][column], cofactor)
            result = self.plus(result, contribution, -1 if column % 2 else 1)
        return result
