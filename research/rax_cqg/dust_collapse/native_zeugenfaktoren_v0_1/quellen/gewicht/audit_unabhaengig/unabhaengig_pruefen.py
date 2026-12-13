#!/usr/bin/env python3
"""Independent exact implementation of the frozen flow/weight-difference test.

No primary or inherited calculator is imported. The only shared input is frozen
JSON data. New science requires a pre-execution plan seal. Every first output is
exclusive, and --check is a read-only deterministic replay.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Rational
import hashlib
import json
from pathlib import Path
import signal
import sys
import time


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'quellen/c_rang'
MIXED = 'quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json'
INPUTS = 'quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json'
PINS = {
    'Anschlussvertrag.md': '6dce3b5ad00608d735e934bad04f9936c376be6ae83d83295bd8db600f74ff1e',
    'SHA256SUMS': '6161c67e829966b89c3b29713b8d59b642d90b20d70961f77fab0a1ed0aabd0a',
    'Symbolregister.json': 'd01da7ddec269038688391fa3ee870457fbbaaf9d35b5edafbcadf1b54764c99',
    'audit_unabhaengig/Symbolregister.json': '299f51bf33e6a907055c7f3de8c87f65fcd93f95ff3dcb494b9cc7de103d3976',
    'Symbolvergleich.json': '49b53fb8090162a412bf4579e02dd3ace2f7127031b6c4d37db373eb392fd2c4',
    'Intervallregister.json': '2f8e5124ecf5c3c0651acf54a1766af68fbc8a0688e62cc4954141f0ff66d47c',
    'audit_unabhaengig/Intervallregister.json': 'b541da7518515b2159acffe0e158d98b8d9cea4f8501d644f3e63bfbdf8b0a96',
    'Integrationsregister.json': '69a4fef3228e48719d584ab3a4c487b6e14b6fd6c48d0e2e6e37209de74aba97',
    'quellen/dichte/Symbolregister.json': '1fc5eda3c8dfee6013144a39d32491269957f2709538f98ff1b85e12083ead62',
    'quellen/dichte/audit_unabhaengig/Symbolregister.json': 'b089013745ddeaf39f6ff10267653e71692c0d21934f8d852a01a511f3022438',
    'quellen/dichte/Symbolvergleich.json': 'a8ae0aa7375a756f423bd769dcfda1d15491e29de14b0811a74b40997f49e5ef',
    'quellen/dichte/Integrationsregister.json': '6ba1d8d3922a694aea9617939f42bbc8151e46bbb4ac1c6f7839e633b95949af',
    INPUTS: '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
    MIXED: '56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881',
}
CASE_ORDER = [f'N{n}_{side}_{m}' for n in (25, 26)
              for side in ('heavy', 'light') for m in range(20, 28)]
MONOMIAL_LIMIT = 200000
SECONDS_LIMIT = 240


def demand(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def compact(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':')).encode('utf-8')


def encode(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode('utf-8')


def rational(value):
    demand(isinstance(value, str), 'rational must be encoded as a string')
    parsed = Rational(value)
    demand(str(parsed) == value, 'noncanonical rational string')
    return parsed


def safe_relative(relative):
    path = Path(relative)
    demand(isinstance(relative, str) and not path.is_absolute()
           and '..' not in path.parts, 'unsafe relative path')
    return path


def verify_seal(name):
    path = ROOT / name
    seal = read(path)
    demand(isinstance(seal.get('files'), dict) and seal['files'], 'invalid or empty seal')
    for relative, expected in seal['files'].items():
        target = ROOT / safe_relative(relative)
        demand(target.is_file() and not target.is_symlink(), 'missing or symlinked sealed member')
        demand(digest(target.read_bytes()) == expected, f'{name}: hash differs for {relative}')
    return digest(path.read_bytes())


def verify_sources():
    for relative, expected in PINS.items():
        demand(digest((SOURCE / relative).read_bytes()) == expected,
               f'frozen source hash differs: {relative}')
    manifest = SOURCE / 'SHA256SUMS'
    entries = {}
    for line in manifest.read_text(encoding='utf-8').splitlines():
        expected, relative = line.split('  ', 1)
        relative = relative.removeprefix('./')
        safe_relative(relative)
        demand(relative not in entries, 'duplicate source manifest member')
        target = SOURCE / relative
        demand(target.is_file() and not target.is_symlink(), 'missing source member')
        demand(digest(target.read_bytes()) == expected, f'source manifest hash differs: {relative}')
        entries[relative] = expected
    actual = {p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob('*') if p.is_file()}
    demand(actual == set(entries) | {'SHA256SUMS'}, 'inherited source membership differs')
    demand(len(actual) == 493, 'inherited source package must have 493 files')
    return {'source_file_count': len(actual), 'manifest_sha256': digest(manifest.read_bytes()),
            'pinned_source_hashes': PINS, 'execution_status': 'PASS'}


class Budget:
    """Observe every explicit polynomial dictionary after each contribution."""
    def __init__(self, limit=MONOMIAL_LIMIT, seconds=SECONDS_LIMIT):
        self.limit = limit
        self.seconds = seconds
        self.started = time.monotonic()
        self.observations = 0
        self.contributions = 0
        self.maximum = 0

    def watch(self, polynomial):
        self.observations += 1
        self.maximum = max(self.maximum, len(polynomial))
        demand(len(polynomial) <= self.limit, 'explicit polynomial monomial limit exceeded')
        demand(time.monotonic() - self.started <= self.seconds, 'symbolic family time limit exceeded')

    def contribute(self, polynomial, exponent, coefficient):
        demand(type(exponent) is tuple and isinstance(coefficient, Rational),
               'malformed polynomial contribution')
        self.contributions += 1
        old = polynomial.get(exponent, Rational(0))
        updated = old + coefficient
        if updated:
            polynomial[exponent] = updated
        elif exponent in polynomial:
            del polynomial[exponent]
        self.watch(polynomial)

    def empty(self):
        result = {}
        self.watch(result)
        return result

    def record(self, success):
        return {'maximum_explicit_dictionary_monomials': self.maximum,
                'dictionary_observations': self.observations,
                'monomial_contributions': self.contributions,
                'limit_monomials': self.limit, 'limit_seconds': self.seconds,
                'per_order_wall_limit_pass': success,
                'scope': 'Each explicit polynomial dictionary after every monomial contribution; no process-memory bound.'}


def load_original(raw, names, budget):
    positions = {name: index for index, name in enumerate(names)}
    result = budget.empty()
    for term in raw:
        powers = term['powers']
        demand(powers == sorted(powers), 'source powers are not sorted')
        exponent = [0] * len(names)
        used = set()
        for name, power in powers:
            demand(name in positions and name not in used and not name.startswith('pbar'),
                   'unknown, duplicate, or forbidden source variable')
            demand(type(power) is int and power > 0, 'invalid source power')
            used.add(name)
            exponent[positions[name]] = power
        exponent = tuple(exponent)
        coefficient = rational(term['coefficient'])
        demand(coefficient and exponent not in result, 'zero or duplicate source term')
        budget.contribute(result, exponent, coefficient)
    return result


def load_serialized(raw, dimension, budget):
    result = budget.empty()
    for term in raw:
        exponent = tuple(term['exponents'])
        demand(len(exponent) == dimension and all(type(e) is int and e >= 0 for e in exponent),
               'invalid full exponent vector')
        coefficient = rational(term['coefficient'])
        demand(coefficient and exponent not in result, 'zero or duplicate serialized monomial')
        budget.contribute(result, exponent, coefficient)
    demand(serialize(result) == raw, 'serialized polynomial is not canonical')
    return result


def serialize(polynomial):
    return [{'coefficient': str(polynomial[exponent]), 'exponents': list(exponent)}
            for exponent in sorted(polynomial)]


def combine(left, right, budget, multiplier=Rational(1)):
    result = budget.empty()
    for polynomial, factor in ((left, Rational(1)), (right, multiplier)):
        for exponent in sorted(polynomial):
            budget.contribute(result, exponent, factor * polynomial[exponent])
    return result


def negate(polynomial, budget):
    result = budget.empty()
    for exponent in sorted(polynomial):
        budget.contribute(result, exponent, -polynomial[exponent])
    return result


def product(left, right, budget):
    result = budget.empty()
    for e in sorted(left):
        for f in sorted(right):
            demand(len(e) == len(f), 'multiplication dimensions differ')
            budget.contribute(result, tuple(ei + fi for ei, fi in zip(e, f)), left[e] * right[f])
    return result


def transport(polynomial, source_index, target_index, budget):
    result = budget.empty()
    for exponent in sorted(polynomial):
        mapped = list(exponent)
        mapped[target_index] += mapped[source_index]
        mapped[source_index] = 0
        budget.contribute(result, tuple(mapped), polynomial[exponent])
    return result


def monic_division(polynomial, source_index, target_index, budget):
    """Fixed monomial formula; no polynomial factor search or variable division."""
    quotient, remainder = budget.empty(), budget.empty()
    contributions = []
    for exponent in sorted(polynomial):
        coefficient = polynomial[exponent]
        degree = exponent[source_index]
        quotient_exponents = []
        for transferred in range(degree):
            monomial = list(exponent)
            monomial[source_index] = degree - transferred - 1
            monomial[target_index] += transferred
            budget.contribute(quotient, tuple(monomial), coefficient)
            quotient_exponents.append(monomial)
        residue = list(exponent)
        residue[source_index] = 0
        residue[target_index] += degree
        budget.contribute(remainder, tuple(residue), coefficient)
        contributions.append({'original_exponents': list(exponent), 'coefficient': str(coefficient),
                              'quotient_exponents': quotient_exponents, 'remainder_exponents': residue})
    return quotient, remainder, contributions


def coefficient_identity(left, right, title):
    cells = []
    for exponent in sorted(set(left) | set(right)):
        lhs, rhs = left.get(exponent, Rational(0)), right.get(exponent, Rational(0))
        demand(lhs == rhs, f'{title}: coefficient differs at {exponent}')
        cells.append({'exponents': list(exponent), 'left': str(lhs), 'right': str(rhs),
                      'difference': str(lhs-rhs)})
    return {'all_equal': True, 'coefficient_cell_count': len(cells), 'coefficient_cells': cells}


def alarm_handler(*_):
    raise TimeoutError('symbolic family exceeded the hard 240-second time limit')


def symbolic():
    plan = verify_seal('Planversiegelung.json')
    source_integrity = verify_sources()
    mixed, inputs = read(SOURCE / MIXED), read(SOURCE / INPUTS)
    inherited_main = read(SOURCE / 'quellen/dichte/Symbolregister.json')
    inherited_independent = read(SOURCE / 'quellen/dichte/audit_unabhaengig/Symbolregister.json')
    result = {'schema': 'native_weight_difference_independent_symbolic_v0_1',
              'execution_status': 'PASS', 'plan_sha256': plan,
              'implementation_sha256': digest(Path(__file__).read_bytes()),
              'source_integrity': source_integrity, 'families': {}, 'symbolic_constructions': 2,
              'failures': {}, 'monitors': {}, 'identity_coefficient_records': {},
              'monic_division_contributions': {}}
    for n, first_row in ((25, 12), (26, 13)):
        key = f'N{n}'
        budget = Budget()
        partial = {}
        previous = signal.signal(signal.SIGALRM, alarm_handler)
        signal.setitimer(signal.ITIMER_REAL, SECONDS_LIMIT)
        try:
            source = mixed['families'][key]
            names = sorted(inputs['family_variable_maps'][key]['active_variable_to_source_slot'])
            demand(len(names) == (46 if n == 25 else 48), 'wrong active variable count')
            demand(not any(name.startswith('pbar') for name in names), 'pbar variable introduced')
            labels = ['flow_y4', 'flow_y5']
            rows = [first_row, first_row+1]
            matrix = source['polynomials']['G']
            demand(matrix['shape'] == [32 if n == 25 else 34, 1], 'wrong source G shape')
            demand(source['row_labels'][first_row:first_row+2] == labels, 'family row labels differ')
            demand(matrix['row_labels'][first_row:first_row+2] == labels, 'G row labels differ')
            f4 = load_original(matrix['entries'][first_row][0], names, budget)
            partial['F4'] = serialize(f4)
            f5 = load_original(matrix['entries'][first_row+1][0], names, budget)
            partial['F5'] = serialize(f5)
            h = combine(f4, f5, budget, Rational(-1))
            partial['H'] = serialize(h)
            iy4, iy5, iw4, iw5 = (names.index(name) for name in ('y4', 'y5', 'w4', 'w5'))
            t = transport(h, iy4, iy5, budget)
            partial['T'] = serialize(t)
            b, e, division_records = monic_division(t, iw4, iw5, budget)
            partial['B'], partial['E'] = serialize(b), serialize(e)
            delta = budget.empty()
            for position, coefficient in ((iw4, Rational(1)), (iw5, Rational(-1))):
                exponent = [0] * len(names)
                exponent[position] = 1
                budget.contribute(delta, tuple(exponent), coefficient)
            partial['delta_w'] = serialize(delta)
            main_k, other_k = inherited_main['families'][key], inherited_independent['families'][key]
            demand(main_k['variable_order'] == names == other_k['variable_order'], 'inherited K variable order differs')
            demand(main_k['polynomials']['K'] == other_k['polynomials']['K'], 'inherited K sources differ')
            k = load_serialized(other_k['polynomials']['K'], len(names), budget)
            partial['K'] = serialize(k)
            identity_records = {
                'H_equals_F4_minus_F5': coefficient_identity(h, combine(f4, f5, budget, Rational(-1)), 'H=F4-F5'),
                'T_equals_phi_H': coefficient_identity(t, transport(h, iy4, iy5, budget), 'T=phi(H)'),
                'T_equals_B_delta_w_plus_E': coefficient_identity(t, combine(product(b, delta, budget), e, budget), 'T=B*delta_w+E'),
                'E_equals_weight_substitution': coefficient_identity(e, transport(t, iw4, iw5, budget), 'E=T|w4=w5'),
            }
            identities = {name: value['all_equal'] for name, value in identity_records.items()}
            identities.update({'T_y4_free': all(exponent[iy4] == 0 for exponent in t),
                               'B_y4_free': all(exponent[iy4] == 0 for exponent in b),
                               'E_y4_free': all(exponent[iy4] == 0 for exponent in e),
                               'E_w4_free': all(exponent[iw4] == 0 for exponent in e),
                               'K_sources_equal': True, 'source_pbar_free': True})
            demand(all(identities.values()), 'independence or identity gate failed')
            fixed_comparisons = {'B_equals_K': b == k, 'B_equals_negative_K': b == negate(k, budget)}
            for polynomial in (f4, f5, h, t, delta, b, e, k):
                budget.watch(polynomial)
            result['families'][key] = {
                'N': n, 'variable_order': names,
                'row_indices': rows, 'row_labels': labels, 'polynomials': partial,
                'identities': identities, 'fixed_comparisons': fixed_comparisons}
            result['identity_coefficient_records'][key] = identity_records
            result['monic_division_contributions'][key] = division_records
            result['monitors'][key] = budget.record(True)
        except Exception as exc:
            result['execution_status'] = 'NOT_CERTIFIED'
            result['failures'][key] = {'N': n, 'execution_status': 'NOT_CERTIFIED',
                                      'error_type': type(exc).__name__, 'error': str(exc),
                                      'partial_polynomials': partial}
            result['monitors'][key] = budget.record(False)
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, previous)
    return result


def interval(raw):
    demand(type(raw) is list and len(raw) == 2, 'interval must be a two-element list')
    lo, hi = rational(raw[0]), rational(raw[1])
    demand(lo <= hi, 'interval is reversed')
    return lo, hi


def fmt(pair):
    return [str(pair[0]), str(pair[1])]


def interval_product(left, right):
    """Sign partition, independent of the primary four-endpoint enumeration."""
    a, b = left
    c, d = right
    demand(a <= b and c <= d, 'reversed product operand')
    if a >= 0:
        if c >= 0:
            return a*c, b*d
        if d <= 0:
            return b*c, a*d
        return b*c, b*d
    if b <= 0:
        if c >= 0:
            return a*d, b*c
        if d <= 0:
            return b*d, a*c
        return a*d, a*c
    if c >= 0:
        return a*d, b*d
    if d <= 0:
        return b*c, a*c
    return min(a*d, b*c), max(a*c, b*d)


def scalar_power(value, exponent):
    demand(type(exponent) is int and exponent >= 0, 'invalid scalar exponent')
    answer = Rational(1)
    factor = value
    while exponent:
        if exponent & 1:
            answer *= factor
        factor *= factor
        exponent >>= 1
    return answer


def interval_power(pair, exponent):
    demand(type(exponent) is int and exponent >= 0, 'invalid interval exponent')
    lo, hi = pair
    demand(lo <= hi, 'reversed power operand')
    if exponent == 0:
        return Rational(1), Rational(1)
    low_power, high_power = scalar_power(lo, exponent), scalar_power(hi, exponent)
    if exponent & 1:
        return low_power, high_power
    if lo <= 0 <= hi:
        return Rational(0), max(low_power, high_power)
    return min(low_power, high_power), max(low_power, high_power)


def evaluate(serialized, names, variables):
    demand([term['exponents'] for term in serialized] == sorted(term['exponents'] for term in serialized),
           'noncanonical evaluation order')
    total = (Rational(0), Rational(0))
    records = []
    for term in serialized:
        coefficient = rational(term['coefficient'])
        exponents = term['exponents']
        demand(len(exponents) == len(names), 'evaluation dimension differs')
        value = (coefficient, coefficient)
        steps = []
        for name, exponent in zip(names, exponents):
            demand(type(exponent) is int and exponent >= 0, 'invalid evaluation exponent')
            if exponent:
                source = interval(variables[name])
                raised = interval_power(source, exponent)
                multiplied = interval_product(value, raised)
                steps.append({'variable': name, 'exponent': exponent,
                              'source_interval': fmt(source), 'power_interval': fmt(raised),
                              'product_before': fmt(value), 'product_after': fmt(multiplied)})
                value = multiplied
        after = total[0]+value[0], total[1]+value[1]
        records.append({'coefficient': str(coefficient), 'exponents': exponents,
                        'power_steps': steps, 'sum_before': fmt(total),
                        'term_interval': fmt(value), 'sum_after': fmt(after)})
        total = after
    return {'interval': fmt(total), 'term_records': records}


def intervals():
    plan = verify_seal('Planversiegelung.json')
    first_symbol_seal = verify_seal('Symbol_Erstversiegelung.json')
    symbolic_seal = verify_seal('Symbolversiegelung.json')
    source_integrity = verify_sources()
    symbol_path = Path(__file__).resolve().parent / 'Symbolregister.json'
    symbol = read(symbol_path)
    main_symbol = read(ROOT / 'Symbolregister.json')
    comparison = read(ROOT / 'Symbolvergleich.json')
    for saved in (symbol, main_symbol):
        demand(saved['execution_status'] == 'PASS' and saved['failures'] == {},
               'one symbolic implementation did not pass completely')
        demand(saved['plan_sha256'] == plan and saved['symbolic_constructions'] == 2,
               'symbolic plan binding or family-attempt count differs')
        demand(set(saved['families']) == {'N25', 'N26'}, 'symbolic family membership differs')
    demand(comparison['execution_status'] == 'PASS'
           and comparison['differences'] == 0
           and comparison['entire_family_payloads_equal'] is True,
           'full symbolic comparison did not pass')
    demand(comparison['plan_sha256'] == plan
           and comparison['first_symbol_seal_sha256'] == first_symbol_seal,
           'symbolic comparison seal bindings differ')
    demand(symbol['execution_status'] == 'PASS', 'independent symbolic record did not pass')
    demand(symbol['implementation_sha256'] == digest(Path(__file__).read_bytes()), 'symbolic implementation differs')
    demand(symbol['source_integrity'] == source_integrity, 'source integrity record differs')
    inputs = read(SOURCE / INPUTS)
    demand(inputs['case_order'] == CASE_ORDER and set(inputs['cases']) == set(CASE_ORDER), 'case inventory differs')
    result = {'schema': 'native_weight_difference_independent_intervals_v0_1',
              'execution_status': 'PASS', 'plan_sha256': plan, 'symbol_seal_sha256': symbolic_seal,
              'implementation_sha256': digest(Path(__file__).read_bytes()),
              'source_integrity': source_integrity, 'symbol_register_sha256': digest(symbol_path.read_bytes()),
              'case_order': CASE_ORDER, 'cases': {}, 'polynomial_interval_evaluations': 0,
              'new_boxes': 0, 'new_roots': 0, 'new_witnesses': 0}
    for case_name in CASE_ORDER:
        case = inputs['cases'][case_name]
        n, family = case['n'], f"N{case['n']}"
        names = symbol['families'][family]['variable_order']
        mapping = inputs['family_variable_maps'][family]['active_variable_to_source_slot']
        demand(names == sorted(mapping) and mapping == case['variable_to_state_slot'], 'source variable map differs')
        state = case['final_state']
        state_hash = digest(compact(state))
        demand(state_hash == case['source_final_state_sha256'] == case['final_state_sha256'], 'state binding differs')
        demand(digest(compact(case['variable_intervals'])) == case['variable_intervals_sha256'], 'box hash differs')
        demand(len(state['y']) == n == len(state['w']), 'state dimension differs')
        variables = {}
        for name in names:
            kind, index = mapping[name]
            demand(kind in ('y', 'w') and type(index) is int and 0 <= index < n, 'invalid source slot')
            raw = state[kind][index]
            interval(raw)
            demand(raw == case['variable_intervals'][name], 'original interval changed')
            variables[name] = raw
        for name, raw in case['original_held_parameter_intervals'].items():
            demand(variables[name] == raw, 'held parameter interval changed')
        for index in (15, 17, 20, 22):
            demand(state['w'][index] == ['0', '0'], 'fixed zero-weight slot changed')
        evaluated = {}
        for label in ('B', 'E'):
            evaluated[label] = evaluate(symbol['families'][family]['polynomials'][label], names, variables)
            result['polynomial_interval_evaluations'] += 1
        result['cases'][case_name] = {'N': n, 'source_final_state_sha256': state_hash,
                                     'variable_intervals_sha256': case['variable_intervals_sha256'],
                                     'variable_order': names, 'polynomials': evaluated}
    demand(result['polynomial_interval_evaluations'] == 64, 'wrong evaluation count')
    result['term_interval_evaluations'] = sum(len(p['term_records']) for c in result['cases'].values()
                                             for p in c['polynomials'].values())
    return result


def controls():
    """Synthetic arithmetic only: this function never opens scientific sources."""
    products = 0
    endpoints = [Rational(i) for i in range(-3, 4)]
    pairs = [(a, b) for a in endpoints for b in endpoints if a <= b]
    for x in pairs:
        for y in pairs:
            corners = [a*b for a in x for b in y]
            demand(interval_product(x, y) == (min(corners), max(corners)), 'synthetic product failure')
            products += 1
    powers = 0
    for pair in pairs:
        for exponent in range(7):
            lo, hi = pair
            if exponent == 0:
                expected = Rational(1), Rational(1)
            elif exponent % 2:
                expected = lo**exponent, hi**exponent
            else:
                expected = (Rational(0) if lo <= 0 <= hi else min(lo**exponent, hi**exponent),
                            max(lo**exponent, hi**exponent))
            demand(interval_power(pair, exponent) == expected, 'synthetic power failure')
            powers += 1
    budget = Budget()
    p = budget.empty()
    budget.contribute(p, (2, 0), Rational(3, 2))
    budget.contribute(p, (0, 2), Rational(-3, 2))
    quotient, remainder, records = monic_division(p, 0, 1, budget)
    demand(quotient == {(1, 0): Rational(3, 2), (0, 1): Rational(3, 2)} and remainder == {},
           'synthetic quadratic division failed')
    p2 = budget.empty()
    budget.contribute(p2, (3, 1), Rational(2))
    budget.contribute(p2, (0, 0), Rational(-7))
    q2, r2, _ = monic_division(p2, 0, 1, budget)
    demand(q2 == {(2, 1): Rational(2), (1, 2): Rational(2), (0, 3): Rational(2)}, 'synthetic cubic quotient failed')
    demand(r2 == {(0, 4): Rational(2), (0, 0): Rational(-7)}, 'synthetic cubic remainder failed')
    delta = budget.empty()
    budget.contribute(delta, (1, 0), Rational(1))
    budget.contribute(delta, (0, 1), Rational(-1))
    demand(combine(product(q2, delta, budget), r2, budget) == p2, 'synthetic reconstruction failed')
    demand(transport(p, 0, 1, budget) == {}, 'synthetic transport cancellation failed')
    demand(evaluate([], ['x'], {'x': ['-1', '1']}) == {'interval': ['0', '0'], 'term_records': []},
           'empty polynomial interval failed')
    demand(evaluate([{'coefficient': '-2', 'exponents': [2]}], ['x'], {'x': ['-3', '2']})['interval'] == ['-18', '0'],
           'signed even-power evaluation failed')
    tiny = Budget(limit=1)
    small = tiny.empty()
    tiny.contribute(small, (0,), Rational(1))
    try:
        tiny.contribute(small, (1,), Rational(1))
    except ValueError:
        pass
    else:
        raise ValueError('synthetic monomial budget did not reject excess')
    expired = Budget(seconds=-1)
    try:
        expired.empty()
    except ValueError:
        pass
    else:
        raise ValueError('synthetic time budget did not reject expiry')
    return {'execution_status': 'PASS', 'scientific_evaluations': 0,
            'synthetic_interval_products': products, 'synthetic_interval_powers': powers,
            'synthetic_polynomial_and_guard_checks': 9,
            'implementation_sha256': digest(Path(__file__).read_bytes())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=('symbolic', 'intervals', 'controls'))
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true')
    arguments = parser.parse_args()
    demand(sys.flags.optimize == 0, 'optimized Python is unsupported')
    if arguments.phase != 'controls':
        demand(arguments.output is not None, 'scientific phase requires --output')
    if arguments.output is not None and not arguments.check:
        demand(not arguments.output.exists(), 'refusing to overwrite first-run output')
    result = {'symbolic': symbolic, 'intervals': intervals, 'controls': controls}[arguments.phase]()
    payload = encode(result)
    if arguments.output is not None:
        if arguments.check:
            demand(arguments.output.read_bytes() == payload, 'read-only replay differs from stored record')
        else:
            with arguments.output.open('xb') as stream:
                stream.write(payload)
    print(json.dumps({'execution_status': result['execution_status'], 'phase': arguments.phase,
                      'mode': 'check' if arguments.check else 'first_run', 'record_sha256': digest(payload),
                      'families': len(result.get('families', {})),
                      'polynomial_interval_evaluations': result.get('polynomial_interval_evaluations', 0)},
                     sort_keys=True))
    if result['execution_status'] != 'PASS':
        sys.exit(2)


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(json.dumps({'execution_status': 'NOT_CERTIFIED', 'error_type': type(error).__name__,
                          'error': str(error)}, sort_keys=True), file=sys.stderr)
        sys.exit(1)
