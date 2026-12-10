"""Deterministic synthetic controls only. No study input is opened."""
import json
from copy import deepcopy
from itertools import product, combinations_with_replacement

from arithmetik import (pair, times, plus, ONE, ZERO, IZERO, require, add_term,
                        multiply_intervals, interval_power, spans_zero)
from rechnen import symbol, intervals, parse, read_poly, multiply, verify_factors


def must_fail(f, *args):
    try:
        f(*args)
    except ValueError:
        return
    raise AssertionError('invalid fixture accepted')


def interval_controls():
    # All integer endpoint sign combinations, checked against independent min/max.
    endpoints = list(combinations_with_replacement(range(-4, 5), 2))
    count_products = count_powers = 0
    for a, b in endpoints:
        first = (pair(a), pair(b))
        for c, d in endpoints:
            values = [l * r for l, r in product((a, b), (c, d))]
            require(multiply_intervals(first, (pair(c), pair(d))) ==
                    (pair(min(values)), pair(max(values))), 'sign chart multiplication')
            count_products += 1
        for k in range(9):
            values = [r**k for r in range(a, b + 1)]
            require(interval_power(first, k) == (pair(min(values)), pair(max(values))),
                    'power enclosure')
            count_powers += 1
    require(interval_power((pair(-7, 11), pair(9, 17)), 2) == (ZERO, pair(49, 121)),
            'even power across zero')
    require(multiply_intervals((pair(-3, 5), pair(4, 7)), (pair(-8, 3), pair(1, 2))) ==
            (pair(-32, 21), pair(8, 5)), 'asymmetric mixed interval')
    return count_products, count_powers


def synthetic():
    def linear(index, a, b):
        e = [0, 0]
        e[index] = 1
        return [[[0, 0], a], [e, b]]
    f = linear(0, '-1/1', '1/1')
    g = linear(1, '2/1', '1/1')
    proposal = {
        'family': 'control', 'ref': 'synthetic', 'names': ['x', 'y'],
        'gamma': '-3/4', 'raw_gamma': '-3/4',
        'raw': [
            {'m': 1, 'terms': linear(1, '-5/1', '-5/2'), 'content': '-5/2', 'primitive': g},
            {'m': 1, 'terms': linear(0, '2/3', '-2/3'), 'content': '-2/3', 'primitive': f},
            {'m': 1, 'terms': linear(0, '-3/5', '3/5'), 'content': '3/5', 'primitive': f},
        ],
        'factors': [{'m': 2, 'terms': f}, {'m': 1, 'terms': g}],
    }
    data = {
        'ref': 'synthetic', 'names': ['x', 'y'],
        'terms': [[[0, 0], '-3/2'], [[0, 1], '-3/4'], [[1, 0], '3/1'],
                  [[1, 1], '3/2'], [[2, 0], '-3/2'], [[2, 1], '-3/4']],
        'cases': [{'id': str(i), 'state_hash': 'synthetic', 'old': ['-100/1', '100/1'],
                   'box': [[str(v) + '/1' for v in bounds] for bounds in xy]}
                  for i, xy in enumerate([((-1, 2), (0, 2)), ((2, 3), (-5, -4)),
                                          ((1, 1), (0, 2)), ((0, 2), (-3, 0))])],
    }
    out = symbol('control', data, proposal)
    require(out['terms'] == data['terms'] and len(out['products']) == 3, 'synthetic expansion')
    variants = []
    for mutation in ('gamma', 'raw_content', 'reorder', 'zero_m', 'bad_primitive',
                     'variable_order', 'false_witness', 'zero_factor', 'boolean_m'):
        q = deepcopy(proposal)
        d = deepcopy(data)
        if mutation == 'gamma':
            q['gamma'] = '3/4'
        elif mutation == 'raw_content':
            q['raw'][0]['content'] = '5/2'
        elif mutation == 'reorder':
            q['factors'].reverse()
        elif mutation == 'zero_m':
            q['raw'][1]['m'] = 0
        elif mutation == 'bad_primitive':
            q['raw'][0]['primitive'] = linear(1, '4/1', '2/1')
        elif mutation == 'variable_order':
            q['names'].reverse()
        elif mutation == 'false_witness':
            d['terms'][0][1] = '-3/1'
        elif mutation == 'zero_factor':
            q['raw'][2]['terms'] = []
        else:
            q['factors'][1]['m'] = True
        must_fail(symbol, 'control', d, q)
        variants.append(mutation)
    cases = intervals('control', data, proposal)['cases']
    require([(c['result'], c['zero'], c['verdict']) for c in cases] == [
        (['-12/1', '0/1'], [0], 'OPEN'),
        (['3/2', '9/1'], [], 'RANK_6'),
        (['0/1', '0/1'], [0], 'ZERO_WITNESS'),
        (['-3/2', '3/4'], [0, 1], 'OPEN')], 'synthetic case verdicts')
    require(cases[0]['factors'][0]['pow'] == ['0/1', '4/1'], 'factor power m=2')
    require(cases[0]['factors'][0]['terms'][1]['powers'][0] ==
            {'i': 0, 'n': 1, 'base': ['-1/1', '2/1'], 'pow': ['-1/1', '2/1'],
             'prod': ['-1/1', '2/1']}, 'term trace')
    return variants


def main():
    require(times(pair(111, -14), pair(28, 37)) == (-6, 1), 'cross cancellation')
    require(plus(pair(4, 7), pair(11, 21)) == pair(23, 21), 'denominator gcd')
    for s in ('1', '00/1', '1/0', '1/-2', '-0/1', '5/10', 'x/y'):
        must_fail(parse, s)
    must_fail(read_poly, [[[1], '1/1'], [[1], '2/1']], 1)
    must_fail(read_poly, [[[0], '0/1']], 1)
    must_fail(read_poly, [[[1], '1/1']], 2)
    require(multiply({(0,): ONE, (1,): ONE}, {(0,): (-1, 1), (1,): ONE}) ==
            {(0,): (-1, 1), (2,): ONE}, 'intermediate cancellation')
    products, powers = interval_controls()
    rejected = synthetic()
    print(json.dumps({'status': 'PASS', 'scope': 'synthetic_only',
                      'integer_interval_products': products,
                      'integer_interval_powers': powers, 'rejected_mutations': rejected,
                      'synthetic_cases': 4, 'synthetic_factor_multiplications': 3},
                     sort_keys=True))


if __name__ == '__main__':
    main()
