#!/usr/bin/env python3
"""Fixed density_w4/density_w5 delta45 contract: exact sparse construction and archived-box arithmetic.

Scientific modes require an immutable pre-execution plan seal. No source module
is imported. Rational coefficients and complete exponent vectors are retained.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import signal
import sys
import time

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'quellen/delta45'
MIX = 'quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json'
INPUT = 'quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json'
CASE_ORDER = [f'N{n}_{s}_{m}' for n in (25, 26) for s in ('heavy', 'light') for m in range(20, 28)]
PINS = {'quellen/faktorzeugen/Anschlussvertrag.md': '8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d', 'quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json': '56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881', 'quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json': '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5', 'quellen/faktorzeugen/Faktor_Intervallregister.json': 'c6f298a7201ebc7fb5114b319e25096a1394edf09b7b39d7248547c6cc6245f6', 'Symbolregister.json': '07c08ea7675159f63c9631b5ba94d69b2059dd71119e23872aeb764bb8a840cf', 'audit_unabhaengig/Symbolregister.json': '7cd2a31cf305f416e0a4323897267c3c707f1db921b9f8eb710975cbc1827740', 'Symbolvergleich.json': 'f4681600e59a1836b3eba7f0bb19d3c8e1cb45f2454574736620cf208f9b32a4', 'Intervallregister.json': 'd08e02a53ccc64232d1651d0b5046ec687d0321dcdb016abe2f41eac4b9bffc7', 'audit_unabhaengig/Intervallregister.json': '037454d067897362edb96c3e2b097524f29bb21118372be94218289e954fc958', 'Integrationsregister.json': '1f5bb94bb19bc0c179cd7289f934fa3616c09e8af8e420f3aa8a870a9bfb9b61'}


def encode(obj):
    return (json.dumps(obj, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def compact_hash(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False,
                                     separators=(',', ':')).encode()).hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def verify_seal(name):
    seal = read(ROOT / name)
    for rel, h in seal['files'].items():
        assert digest(ROOT / rel) == h, ('seal mismatch', name, rel)
    return digest(ROOT / name)


def sources():
    assert digest(SRC / 'Anschlussvertrag.md') == 'b49dff77c76c5911119108b66d298007ab2c72a881b9f225f34a1132880f07ba'
    assert digest(SRC / 'SHA256SUMS') == '797f12b520411c21007689b10c2b2c22bfe4f63d00f12535e27565d2ab4c4920'
    for rel, expected in PINS.items():
        assert digest(SRC / rel) == expected, ('source pin', rel)
    entries = {}
    for line in (SRC / 'SHA256SUMS').read_text().splitlines():
        h, rel = line.split('  ', 1)
        entries[rel] = h
    actual = {p.relative_to(SRC).as_posix() for p in SRC.rglob('*') if p.is_file()}
    assert actual == set(entries) | {'SHA256SUMS'}, 'source membership'
    for rel, h in entries.items():
        assert digest(SRC / rel) == h, ('source manifest', rel)
    return read(SRC / MIX), read(SRC / INPUT)


class Budget:
    """Every dictionary mutation producing a polynomial is monitored."""
    def __init__(self):
        self.maximum = 0
        self.observations = 0
        self.start = time.monotonic()

    def observe(self, p):
        self.observations += 1
        self.maximum = max(self.maximum, len(p))
        if len(p) > 200000:
            raise RuntimeError('NOT_CERTIFIED: explicit polynomial exceeds 200000 monomials')
        if time.monotonic() - self.start > 240:
            raise RuntimeError('NOT_CERTIFIED: construction exceeds 240 seconds')

    def add(self, p, exponents, coefficient):
        if not coefficient:
            self.observe(p)
            return
        value = p.get(exponents, Q(0)) + coefficient
        if value:
            p[exponents] = value
        else:
            p.pop(exponents, None)
        self.observe(p)


def load_poly(terms, names, budget):
    index = {v: i for i, v in enumerate(names)}
    result = {}
    for term in terms:
        exp = [0] * len(names)
        seen = set()
        for variable, power in term['powers']:
            assert variable in index and not variable.startswith('pbar')
            assert variable not in seen and isinstance(power, int) and power > 0
            seen.add(variable)
            exp[index[variable]] = power
        budget.add(result, tuple(exp), Q(term['coefficient']))
    return result


def scaled_sum(parts, budget):
    result = {}
    for scalar, poly in parts:
        for exp in sorted(poly):
            budget.add(result, exp, scalar * poly[exp])
    return result


def multiply(p, q, budget):
    result = {}
    for e in sorted(p):
        for f in sorted(q):
            budget.add(result, tuple(x+y for x, y in zip(e, f)), p[e]*q[f])
    return result


def terms(p):
    return [{'coefficient': str(p[e]), 'exponents': list(e)} for e in sorted(p)]


def timeout_handler(*_):
    raise RuntimeError('NOT_CERTIFIED: per-order 240 second wall limit')


def divide_monic(poly, names, budget):
    """The fixed expanded monomial rule; no variable expression is inverted."""
    i4, i5 = names.index('y4'), names.index('y5')
    quotient, remainder = {}, {}
    for exp in sorted(poly):
        c, e = poly[exp], exp[i4]
        r = list(exp)
        r[i4] = 0
        r[i5] += e
        budget.add(remainder, tuple(r), c)
        for k in range(e):
            q = list(exp)
            q[i4] = e-1-k
            q[i5] += k
            budget.add(quotient, tuple(q), c)
    return quotient, remainder


def construct():
    plan_hash = verify_seal('Planversiegelung.json')
    mixed, inputs = sources()
    families = {}
    for n in (25, 26):
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.setitimer(signal.ITIMER_REAL, 240)
        try:
            b = Budget()
            key = f'N{n}'
            fam = mixed['families'][key]
            G = fam['polynomials']['G']
            names = sorted(inputs['family_variable_maps'][key]['active_variable_to_source_slot'])
            assert len(names) == {25: 46, 26: 48}[n] and 'pbar' not in names
            indices = [0, 1]
            labels = ['density_w4', 'density_w5']
            for i, label in zip(indices, labels):
                assert G['row_labels'][i] == label and fam['row_labels'][i] == label
                assert fam['polynomials']['F']['row_labels'][i] == label
                assert G['entries'][i] == fam['polynomials']['F']['entries'][i]
                assert len(G['entries'][i]) == 1 and len(G['entries'][i][0]) == 9
            D4, D5 = [load_poly(G['entries'][i][0], names, b) for i in indices]
            Srho = scaled_sum([(Q(1), D4), (Q(1), D5)], b)
            Hrho = scaled_sum([(Q(1), D4), (Q(-1), D5)], b)
            i4, i5 = names.index('y4'), names.index('y5')
            K, E = divide_monic(Hrho, names, b)
            delta = {}
            for i, c in ((i4, Q(1)), (i5, Q(-1))):
                exp = [0] * len(names)
                exp[i] = 1
                b.add(delta, tuple(exp), c)
            substitution = {}
            for exp in sorted(Hrho):
                r = list(exp)
                r[i5] += r[i4]
                r[i4] = 0
                b.add(substitution, tuple(r), Hrho[exp])
            checks = {
                'Srho_equals_D4_plus_D5': Srho == scaled_sum([(Q(1), D4), (Q(1), D5)], b),
                'Hrho_equals_D4_minus_D5': Hrho == scaled_sum([(Q(1), D4), (Q(-1), D5)], b),
                'D4_recovered': D4 == scaled_sum([(Q(1, 2), Srho), (Q(1, 2), Hrho)], b),
                'D5_recovered': D5 == scaled_sum([(Q(1, 2), Srho), (Q(-1, 2), Hrho)], b),
                'Hrho_equals_K_delta_plus_E': Hrho == scaled_sum([(Q(1), multiply(K, delta, b)), (Q(1), E)], b),
                'E_equals_substitution': E == substitution,
                'E_y4_free': all(e[i4] == 0 for e in E),
                'source_pbar_free': True,
            }
            assert all(checks.values()), ('identity', key, checks)
            families[key] = {
                'N': n, 'variable_order': names, 'row_indices': indices, 'row_labels': labels,
                'polynomials': {label: terms(poly) for label, poly in
                                [('D4', D4), ('D5', D5), ('Srho', Srho), ('Hrho', Hrho), ('K', K), ('E', E)]},
                'identities': checks,
                'monitor': {'maximum_explicit_dictionary_monomials': b.maximum,
                            'dictionary_observations': b.observations,
                            'limit_monomials': 200000, 'limit_seconds': 240,
                            'per_order_wall_limit_pass': True,
                            'scope': 'Every explicit polynomial dictionary update; not process memory.'},
            }
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
    return {'schema': 'native_density_delta45_main_symbolic_v0_1', 'execution_status': 'PASS',
            'plan_sha256': plan_hash, 'implementation_sha256': digest(__file__),
            'source_pins': PINS, 'families': families, 'symbolic_constructions': 2}


def fmt(interval):
    return [str(v) for v in interval]


def mul(x, y):
    ps = [a*b for a in x for b in y]
    return min(ps), max(ps)


def power(interval, e):
    a, b = interval
    assert e >= 0 and a <= b
    if e == 0:
        return Q(1), Q(1)
    if e % 2:
        return a**e, b**e
    return (Q(0) if a <= 0 <= b else min(a**e, b**e)), max(a**e, b**e)


def evaluate(poly, names, box):
    total = (Q(0), Q(0))
    records = []
    assert [t['exponents'] for t in poly] == sorted(t['exponents'] for t in poly)
    for term in poly:
        c, exp = Q(term['coefficient']), term['exponents']
        assert len(exp) == len(names)
        product = c, c
        steps = []
        for v, e in zip(names, exp):
            if not e:
                continue
            pw = power(box[v], e)
            after = mul(product, pw)
            steps.append({'variable': v, 'exponent': e, 'source_interval': fmt(box[v]),
                          'power_interval': fmt(pw), 'product_before': fmt(product),
                          'product_after': fmt(after)})
            product = after
        after_sum = (total[0]+product[0], total[1]+product[1])
        records.append({'coefficient': str(c), 'exponents': exp,
                        'power_steps': steps, 'sum_before': fmt(total),
                        'term_interval': fmt(product), 'sum_after': fmt(after_sum)})
        total = after_sum
    return {'interval': fmt(total), 'term_records': records}


def intervals():
    plan_hash = verify_seal('Planversiegelung.json')
    symbolic_seal = verify_seal('Symbolversiegelung.json')
    _, inputs = sources()
    symbolic = read(ROOT / 'Symbolregister.json')
    assert inputs['case_order'] == CASE_ORDER
    cases = {}
    for key in CASE_ORDER:
        case = inputs['cases'][key]
        family = 'N'+str(case['n'])
        data = symbolic['families'][family]
        names = data['variable_order']
        state = case['final_state']
        h = compact_hash(state)
        assert h == case['source_final_state_sha256'] == case['final_state_sha256']
        mapping = inputs['family_variable_maps'][family]['active_variable_to_source_slot']
        assert mapping == case['variable_to_state_slot']
        box = {}
        for name in names:
            kind, index = mapping[name]
            raw = state[kind][index]
            assert raw == case['variable_intervals'][name], ('archived interval', key, name)
            box[name] = tuple(Q(v) for v in raw)
            assert len(box[name]) == 2 and box[name][0] <= box[name][1]
        for i in (15, 17, 20, 22):
            assert list(map(Q, state['w'][i])) == [Q(0), Q(0)]
        polynomials = {}
        for label in ('K', 'E'):
            polynomials[label] = evaluate(data['polynomials'][label], names, box)
        cases[key] = {'N': case['n'], 'source_final_state_sha256': h,
                      'variable_order': names, 'polynomials': polynomials}
    return {'schema': 'native_density_delta45_main_intervals_v0_1', 'execution_status': 'PASS',
            'plan_sha256': plan_hash, 'symbol_seal_sha256': symbolic_seal,
            'implementation_sha256': digest(__file__), 'case_order': CASE_ORDER,
            'cases': cases, 'polynomial_interval_evaluations': 64,
            'term_interval_evaluations': sum(len(p['term_records']) for c in cases.values() for p in c['polynomials'].values()),
            'new_boxes': 0, 'new_roots': 0, 'new_witnesses': 0}


def controls():
    # Synthetic arithmetic only, never scientific sources or candidate rows.
    assert power((Q(-3), Q(2)), 2) == (0, 9)
    assert power((Q(-3), Q(2)), 3) == (-27, 8)
    assert mul((Q(-2), Q(1)), (Q(-4), Q(3))) == (-6, 8)
    assert evaluate([], ['x'], {'x': (Q(-1), Q(1))}) == {'interval': ['0', '0'], 'term_records': []}
    b = Budget()
    p = {}; b.add(p, (1,), Q(2)); b.add(p, (1,), Q(-2)); assert p == {}
    quotient, remainder = divide_monic({(2, 0): Q(1), (0, 2): Q(-1)}, ['y4','y5'], Budget())
    assert quotient == {(1,0): Q(1), (0,1): Q(1)} and remainder == {}
    quotient, remainder = divide_monic({(0,0): Q(3)}, ['y4','y5'], Budget())
    assert quotient == {} and remainder == {(0,0): Q(3)}
    print(json.dumps({'synthetic_controls': 7, 'execution_status': 'PASS', 'scientific_evaluations': 0}))


def main():
    assert __debug__, 'python -O unsupported'
    parser = argparse.ArgumentParser()
    parser.add_argument('phase', choices=['symbolic', 'intervals', 'controls'])
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.phase == 'controls':
        controls(); return
    assert args.output is not None
    if not args.check:
        assert not args.output.exists(), 'first-run output already exists; refuse before any calculation'
    value = construct() if args.phase == 'symbolic' else intervals()
    payload = encode(value)
    if args.check:
        assert args.output.read_bytes() == payload, ('record mismatch', str(args.output))
    else:
        with args.output.open('xb') as stream:
            stream.write(payload)
    print(json.dumps({'phase': args.phase, 'execution_status': 'PASS',
                      'mode': 'check' if args.check else 'first_run',
                      'record_sha256': hashlib.sha256(payload).hexdigest()}, sort_keys=True))


if __name__ == '__main__':
    main()
