"""Independent check of an archived factor proposal and its interval consequences.

The orchestration verifies phase seals and enforces family process timeouts.
No factor search. Only canonical JSON is sent to stdout.
"""
from pathlib import Path
from hashlib import sha256
import json
import re
import sys

from arithmetik import (
    MAX_TERMS, ZERO, IZERO, pair, require, times, rational_power,
    add_term, primitive, enclosure, spans_zero, add_intervals,
    interval_power, multiply_intervals,
)

ROOT = Path(__file__).resolve().parents[1]
PRIOR = ROOT / 'quellen' / 'gewicht' / 'quellen' / 'c_rang' / 'audit_unabhaengig'
SYMBOL_SHA = '299f51bf33e6a907055c7f3de8c87f65fcd93f95ff3dcb494b9cc7de103d3976'
WITNESSES = {
    'N25': ('9433f4764ea2c8ae4957a116a5d6fb5764f494f3f3f1b88093f9dac5d8df2229',
            [14, 15, 16, 18, 12, 17], 46),
    'N26': ('b2fd9bd52a723e4b40b65dffd4bdcd6d8a23dd5ee2b8dc7ca0bf88c941980280',
            [15, 16, 17, 19, 13, 18], 48),
}


def load_unique(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, 'duplicate JSON key')
        result[k] = v
    return result


def read(path, digest=None):
    data = path.read_bytes()
    if digest is not None:
        require(sha256(data).hexdigest() == digest, 'old register SHA-256')
    return json.loads(data, object_pairs_hook=load_unique)


def show(q):
    return str(q[0]) + '/' + str(q[1])


def parse(s):
    require(isinstance(s, str) and re.fullmatch(r'-?[0-9]+/[0-9]+', s), 'bad fraction')
    a, b = s.split('/')
    value = pair(int(a), int(b))
    require(s == show(value), 'unreduced fraction')
    return value


def encode_interval(iv):
    return [show(iv[0]), show(iv[1])]


def read_interval(iv):
    require(isinstance(iv, list) and len(iv) == 2, 'interval shape')
    return enclosure(parse(iv[0]), parse(iv[1]))


def old_rational(s):
    # Old serialization writes integer n rather than n/1.
    return show(parse(s if '/' in s else s + '/1'))


def check_source(order, data):
    expected_ref, rows, width = WITNESSES[order]
    before = read(PRIOR / 'Symbolregister.json', SYMBOL_SHA)['families'][order]
    w = before['witness']
    require(before['N'] == int(order[1:]) and w['nonzero'] is True, 'old order/witness')
    require(w['polynomial_ref'] == data['ref'] == expected_ref, 'witness reference')
    require(w['row_indices'] == rows and w['column_indices'] == list(range(6)),
            'selected indices')
    require(w['row_labels'] == ['flow_y6', 'flow_y11', 'flow_y12', 'flow_y14',
                                'flow_y4', 'flow_y13'], 'row labels')
    require(w['column_labels'] == ['w7', 'w8', 'w9', 'w10', 'tau', 'W'], 'column labels')
    names = data['names']
    require(names == before['variable_order'] and len(names) == len(set(names)) == width,
            'original variable order')
    terms = before['polynomial_table'][expected_ref]
    packed = json.dumps(terms, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    require(sha256(packed.encode()).hexdigest() == expected_ref and len(terms) == 48,
            'old term digest')
    require(sorted([t['exponents'], old_rational(t['coefficient'])] for t in terms) == data['terms'],
            'archived coefficient cells')


def check_cases(order, data):
    prior = read(PRIOR / 'Intervallregister.json')['cases']
    expected = [(f'{order}/{kind}/m{i}', f'{order}_{kind}_{i}')
                for kind in ('heavy', 'light') for i in range(20, 28)]
    require(len(data['cases']) == len(expected), 'case count')
    for case, (label, previous_id) in zip(data['cases'], expected, strict=True):
        old = prior[previous_id]
        require(case['id'] == label and case['state_hash'] == old['source_final_state_sha256'],
                'case sequence / state')
        packed = json.dumps(old, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
        require(case['source_id'] == previous_id
                and old['variable_intervals_sha256'] == case['source_box_hash']
                and sha256(packed.encode()).hexdigest() == case['records_sha256']['old_trace'],
                'old trace and box hash')
        require(old['witness_ref'] == data['ref'] and old['rank_upper'] == 6, 'old witness')
        require([old_rational(x) for x in old['witness_interval']] == case['old'],
                'old enclosure')
        require(spans_zero(read_interval(case['old'])), 'old interval zero test')


def read_poly(terms, dimension):
    require(isinstance(terms, list) and 0 < len(terms) <= MAX_TERMS, 'polynomial size')
    p = {}
    previous = None
    for row in terms:
        require(isinstance(row, list) and len(row) == 2 and isinstance(row[0], list),
                'term format')
        e = tuple(row[0])
        require(len(e) == dimension and all(type(x) is int and x >= 0 for x in e),
                'full exponent shape')
        require(previous is None or previous < e, 'non-canonical exponent sequence')
        c = parse(row[1])
        require(c != ZERO, 'zero coefficient')
        add_term(p, e, c)
        previous = e
    return p


def show_poly(p):
    require(0 < len(p) <= MAX_TERMS, 'invalid product support')
    out = []
    for exp in sorted(p):
        out.append([list(exp), show(p[exp])])
        require(len(out) <= MAX_TERMS, 'output table size')
    return out


def positive_int(n):
    require(type(n) is int and n >= 1, 'multiplicity')
    return n


def verify_factors(order, data, proposal):
    require(order == proposal['family'] and proposal['names'] == data['names']
            and proposal['ref'] == data['ref'], 'fixed names and witness reference')
    dimension = len(data['names'])
    gamma = parse(proposal['raw_gamma'])
    require(gamma != ZERO and proposal['raw'] and proposal['factors'], 'empty factorization')
    merged = {}
    for raw in proposal['raw']:
        m = positive_int(raw['m'])
        polynomial = read_poly(raw['terms'], dimension)
        signed, core = primitive(polynomial)
        require(signed == parse(raw['content']), 'signed rational content')
        normalized = read_poly(raw['primitive'], dimension)
        require(tuple((e, (c, 1)) for e, c in core) == tuple(normalized.items()),
                'primitive terms do not match')
        for e, z in normalized.items():
            require(times(signed, z) == polynomial[e], 'raw/primitive identity')
        merged[core] = merged.get(core, 0) + m
        gamma = times(gamma, rational_power(signed, m))
    require(gamma != ZERO and parse(proposal['gamma']) == gamma, 'wrong rational prefactor')
    require(len(merged) == len(proposal['factors']), 'incorrect number of merged factors')
    normalized = []
    for record, key in zip(proposal['factors'], sorted(merged), strict=True):
        f = read_poly(record['terms'], dimension)
        require(positive_int(record['m']) == merged[key], 'merged multiplicity')
        actual = tuple((e, c[0]) for e, c in f.items())
        require(all(c[1] == 1 for c in f.values()) and actual == key,
                'factor order or integral coefficients')
        require(primitive(f) == ((1, 1), key), 'normalized factor')
        normalized.append((f, merged[key]))
    return gamma, normalized


def multiply(left, right):
    next_polynomial = {}
    # Iterate first over the right-hand factor, in descending lexicographic order.
    for b in sorted(right, reverse=True):
        for a in sorted(left, reverse=True):
            exp = tuple(u + v for u, v in zip(a, b, strict=True))
            add_term(next_polynomial, exp, times(left[a], right[b]))
    require(next_polynomial, 'unexpected zero intermediate polynomial')
    return next_polynomial


def symbol(order, data, proposal):
    gamma, checked = verify_factors(order, data, proposal)
    dimension = len(data['names'])
    expected = read_poly(data['terms'], dimension)
    current = {}
    add_term(current, (0,) * dimension, gamma)
    products = []
    for j, (poly, count) in enumerate(checked):
        for k in range(1, count + 1):
            current = multiply(current, poly)
            products.append({'j': j, 'power': k, 'terms': show_poly(current)})
    require(current.keys() == expected.keys(), 'expanded witness support')
    for e in expected:
        require(current[e] == expected[e], 'expanded witness coefficient')
    terms = show_poly(current)
    require(terms == data['terms'], 'serialized witness mismatch')
    return {'family': order, 'ref': data['ref'], 'names': data['names'], 'status': 'PASS',
            'gamma': show(gamma), 'factors': proposal['factors'],
            'products': products, 'terms': terms}


def evaluate(poly, box):
    total, records = IZERO, []
    for index, (exp, coeff) in enumerate(poly.items()):
        product = (coeff, coeff)
        powers = []
        for i, n in enumerate(exp):
            if n:
                value = interval_power(box[i], n)
                product = multiply_intervals(product, value)
                powers.append({'i': i, 'n': n, 'base': encode_interval(box[i]),
                               'pow': encode_interval(value), 'prod': encode_interval(product)})
        total = add_intervals(total, product)
        records.append({'index': index, 'coef': show(coeff), 'powers': powers,
                        'value': encode_interval(product), 'sum': encode_interval(total)})
    return total, records


def intervals(order, data, proposal):
    require(order == proposal['family'] and proposal['names'] == data['names']
            and proposal['ref'] == data['ref'], 'interval family binding')
    gamma = parse(proposal['gamma'])
    require(gamma != ZERO and proposal['factors'], 'interval factor input')
    dimension = len(data['names'])
    factors = [(read_poly(f['terms'], dimension), positive_int(f['m']))
               for f in proposal['factors']]
    results = []
    for case in data['cases']:
        box = [read_interval(iv) for iv in case['box']]
        require(len(box) == dimension, 'unmodified box dimension')
        start = product = gamma, gamma
        zeros, records = [], []
        for j, (poly, m) in enumerate(factors):
            value, trace = evaluate(poly, box)
            if spans_zero(value):
                zeros.append(j)
            raised = interval_power(value, m)
            product = multiply_intervals(product, raised)
            records.append({'j': j, 'terms': trace, 'range': encode_interval(value),
                            'm': m, 'pow': encode_interval(raised),
                            'prod': encode_interval(product)})
        require(spans_zero(product) == bool(zeros), 'zero-factor consistency')
        verdict = ('ZERO_WITNESS' if product == IZERO else
                   'OPEN' if spans_zero(product) else 'RANK_6')
        results.append({'id': case['id'], 'state_hash': case['state_hash'], 'old': case['old'],
                        'start': encode_interval(start), 'factors': records,
                        'result': encode_interval(product), 'zero': zeros, 'verdict': verdict})
    return {'family': order, 'ref': data['ref'], 'cases': results, 'status': 'PASS'}


def main():
    mode, order = sys.argv[1:]
    require(mode in ('symbol', 'interval') and order in WITNESSES, 'unknown mode or order')
    data = read(ROOT / 'eingang' / 'Daten.json')['families'][order]
    check_source(order, data)
    proposal = read(ROOT / 'Arbeit' / ('Faktor_' + order + '.json'))
    if mode == 'symbol':
        result = symbol(order, data, proposal)
    else:
        check_cases(order, data)
        result = intervals(order, data, proposal)
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, separators=(',', ':')))


if __name__ == '__main__':
    main()
