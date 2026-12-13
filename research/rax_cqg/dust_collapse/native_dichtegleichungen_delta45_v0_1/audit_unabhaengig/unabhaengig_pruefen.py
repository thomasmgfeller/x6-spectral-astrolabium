#!/usr/bin/env python3
"""Independent exact density-equation delta45 audit. Standard library only; no primary imports.

The command line validates the execution plan's seal before every phase.
symbolic constructs only the two registered polynomial identities; intervals
reads that sealed symbolic record and evaluates exactly K,E for 32 source boxes.
--check repeats the requested calculation without writing any package file.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import signal
import sys
import time
from fractions import Fraction


ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / 'quellen' / 'delta45'
MIXED = 'quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json'
INPUTS = 'quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json'
PINS = {
    'Anschlussvertrag.md': 'b49dff77c76c5911119108b66d298007ab2c72a881b9f225f34a1132880f07ba',
    'SHA256SUMS': '797f12b520411c21007689b10c2b2c22bfe4f63d00f12535e27565d2ab4c4920',
    'quellen/faktorzeugen/Anschlussvertrag.md': '8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d',
    MIXED: '56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881',
    INPUTS: '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
    'quellen/faktorzeugen/Faktor_Intervallregister.json': 'c6f298a7201ebc7fb5114b319e25096a1394edf09b7b39d7248547c6cc6245f6',
    'Symbolregister.json': '07c08ea7675159f63c9631b5ba94d69b2059dd71119e23872aeb764bb8a840cf',
    'audit_unabhaengig/Symbolregister.json': '7cd2a31cf305f416e0a4323897267c3c707f1db921b9f8eb710975cbc1827740',
    'Symbolvergleich.json': 'f4681600e59a1836b3eba7f0bb19d3c8e1cb45f2454574736620cf208f9b32a4',
    'Intervallregister.json': 'd08e02a53ccc64232d1651d0b5046ec687d0321dcdb016abe2f41eac4b9bffc7',
    'audit_unabhaengig/Intervallregister.json': '037454d067897362edb96c3e2b097524f29bb21118372be94218289e954fc958',
    'Integrationsregister.json': '1f5bb94bb19bc0c179cd7289f934fa3616c09e8af8e420f3aa8a870a9bfb9b61',
}
CASE_ORDER = [f'N{n}_{side}_{m}' for n in (25, 26)
              for side in ('heavy', 'light') for m in range(20, 28)]
MONOMIAL_LIMIT = 200000
SECONDS_LIMIT = 240


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def canonical(data):
    return json.dumps(data, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':')).encode('utf-8')


def encoded(data):
    return (json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def verify_seal(name):
    """Independent seal reader; no code imported from the primary implementation."""
    seal_path = ROOT / name
    seal = read(seal_path)
    require(isinstance(seal, dict) and isinstance(seal.get('files'), dict)
            and seal['files'], f'invalid or empty seal: {name}')
    for relative, wanted in seal['files'].items():
        require(isinstance(relative, str) and not Path(relative).is_absolute()
                and '..' not in Path(relative).parts, f'unsafe seal path: {relative}')
        require(isinstance(wanted, str) and len(wanted) == 64
                and all(c in '0123456789abcdef' for c in wanted),
                f'invalid digest in seal: {relative}')
        target = ROOT / relative
        require(target.is_file() and not target.is_symlink(),
                f'missing or symlinked sealed file: {relative}')
        require(digest(target.read_bytes()) == wanted,
                f'seal hash mismatch in {name}: {relative}')
    return digest(seal_path.read_bytes())


def number(value):
    require(isinstance(value, str), 'rational coefficient/endpoint must be a string')
    result = Fraction(value)
    require(str(result) == value, 'noncanonical rational string')
    return result


def verify_sources():
    for relative, wanted in PINS.items():
        require(digest((SOURCE / relative).read_bytes()) == wanted,
                f'fixed source hash mismatch: {relative}')
    listed = set()
    manifest = SOURCE / 'SHA256SUMS'
    for line in manifest.read_text(encoding='utf-8').splitlines():
        wanted, relative = line.split('  ', 1)
        relative = relative.removeprefix('./')
        target = SOURCE / relative
        require(not Path(relative).is_absolute() and '..' not in Path(relative).parts,
                'unsafe source manifest path')
        require(relative not in listed, 'duplicate source manifest path')
        require(target.is_file() and not target.is_symlink(), 'missing source manifest member')
        require(digest(target.read_bytes()) == wanted, f'source manifest hash mismatch: {relative}')
        listed.add(relative)
    actual = {str(p.relative_to(SOURCE)) for p in SOURCE.rglob('*') if p.is_file()}
    require(actual == listed | {'SHA256SUMS'}, 'source membership differs from manifest')
    require(len(actual) == 369, 'source package must contain exactly 369 files')
    return {'pinned_source_hashes': PINS,
            'manifest_sha256': digest(manifest.read_bytes()),
            'source_files': len(actual), 'execution_status': 'PASS'}


class Budget:
    """Observe every explicit result dictionary after each monomial contribution."""
    def __init__(self):
        self.started = time.monotonic()
        self.maximum = 0
        self.observations = 0
        self.updates = 0

    def watch(self, polynomial):
        self.observations += 1
        self.maximum = max(self.maximum, len(polynomial))
        require(len(polynomial) <= MONOMIAL_LIMIT, 'explicit polynomial monomial budget exceeded')
        require(time.monotonic() - self.started <= SECONDS_LIMIT,
                'symbolic per-order time budget exceeded')

    def add(self, polynomial, exponent, coefficient):
        require(isinstance(exponent, tuple), 'exponent key must be tuple')
        require(isinstance(coefficient, Fraction), 'coefficient must be Fraction')
        self.updates += 1
        polynomial[exponent] = polynomial.get(exponent, Fraction(0)) + coefficient
        self.watch(polynomial)
        if not polynomial[exponent]:
            del polynomial[exponent]
        self.watch(polynomial)

    def copy(self, polynomial):
        result = {}
        self.watch(result)
        for exponent in sorted(polynomial):
            self.add(result, exponent, polynomial[exponent])
        return result

    def record(self):
        return {'maximum_explicit_dictionary_monomials': self.maximum,
                'dictionary_observations': self.observations,
                'monomial_contribution_updates': self.updates,
                'monomial_limit': MONOMIAL_LIMIT,
                'seconds_limit_per_order': SECONDS_LIMIT,
                'time_budget_passed': True,
                'scope': 'Every explicit result-dictionary state after each monomial contribution; no allocator-wide memory claim.'}


def plus(budget, left, right, right_multiplier=Fraction(1)):
    result = budget.copy(left)
    for exponent in sorted(right):
        budget.add(result, exponent, right_multiplier * right[exponent])
    return result


def scale(budget, polynomial, coefficient):
    result = {}
    budget.watch(result)
    for exponent in sorted(polynomial):
        budget.add(result, exponent, coefficient * polynomial[exponent])
    return result


def times(budget, left, right):
    result = {}
    budget.watch(result)
    for e1 in sorted(left):
        for e2 in sorted(right):
            require(len(e1) == len(e2), 'polynomial variable dimensions differ')
            budget.add(result, tuple(a+b for a, b in zip(e1, e2)), left[e1]*right[e2])
    return result


def parse_source(budget, raw, names):
    positions = {name: i for i, name in enumerate(names)}
    result = {}
    budget.watch(result)
    for term in raw:
        exponents = [0] * len(names)
        powers = term['powers']
        require(powers == sorted(powers), 'source powers are not canonical')
        seen = set()
        for name, exponent in powers:
            require(not name.startswith('pbar'), 'pbar occurs in selected source row')
            require(name in positions and name not in seen, 'unknown or repeated source variable')
            require(isinstance(exponent, int) and exponent > 0, 'invalid source exponent')
            seen.add(name)
            exponents[positions[name]] = exponent
        coefficient = number(term['coefficient'])
        require(coefficient != 0, 'zero coefficient in source term')
        require(tuple(exponents) not in result, 'duplicate source monomial')
        budget.add(result, tuple(exponents), coefficient)
    return result


def serialize(polynomial):
    return [{'coefficient': str(polynomial[e]), 'exponents': list(e)}
            for e in sorted(polynomial)]


def deserialize(raw, dimension):
    result = {}
    for term in raw:
        exponent = tuple(term['exponents'])
        require(len(exponent) == dimension and all(type(e) is int and e >= 0 for e in exponent),
                'invalid full exponent vector')
        require(exponent not in result, 'duplicate serialized monomial')
        coefficient = number(term['coefficient'])
        require(coefficient != 0, 'zero coefficient in serialized polynomial')
        result[exponent] = coefficient
    require(serialize(result) == raw, 'serialized polynomial not canonically ordered')
    return result


def divide_monic(budget, polynomial, i4, i5):
    """Sparse long division in y4, with other variables in the coefficient ring.

    At each step remove one y4-leading monomial c*m*y4^d and add the
    remainder contribution c*m*y4^(d-1)*y5. No rational functions arise.
    """
    remainder = budget.copy(polynomial)
    quotient = {}
    budget.watch(quotient)
    steps = []
    while True:
        candidates = [e for e in remainder if e[i4] > 0]
        if not candidates:
            break
        exponent = max(candidates, key=lambda e: (e[i4], e))
        coefficient = remainder[exponent]
        q = list(exponent)
        q[i4] -= 1
        shifted = q.copy()
        shifted[i5] += 1
        budget.add(quotient, tuple(q), coefficient)
        budget.add(remainder, exponent, -coefficient)
        budget.add(remainder, tuple(shifted), coefficient)
        steps.append({'removed_exponents': list(exponent), 'coefficient': str(coefficient),
                      'quotient_exponents': q, 'added_remainder_exponents': shifted})
    return quotient, remainder, steps


def substitute_y4_y5(budget, polynomial, i4, i5):
    result = {}
    budget.watch(result)
    for exponent in sorted(polynomial):
        target = list(exponent)
        target[i5] += target[i4]
        target[i4] = 0
        budget.add(result, tuple(target), polynomial[exponent])
    return result


def identity(left, right, label):
    cells = []
    for exponent in sorted(set(left) | set(right)):
        a, b = left.get(exponent, Fraction(0)), right.get(exponent, Fraction(0))
        require(a == b, f'polynomial identity failed: {label}, exponent={exponent}')
        cells.append({'exponents': list(exponent), 'left': str(a), 'right': str(b),
                      'difference': str(a-b)})
    return {'all_equal': True, 'coefficient_cells': cells,
            'coefficient_cell_count': len(cells)}


def alarm_handler(signum, frame):
    raise TimeoutError('hard symbolic per-order 240-second timeout')


def symbolic():
    integrity = verify_sources()
    mixed, inputs = read(SOURCE / MIXED), read(SOURCE / INPUTS)
    result = {'schema': 'native_density_delta45_independent_symbolic_v0_1',
              'method': 'Independent Fraction sparse monic long division and coefficient-cell identities',
              'execution_status': 'PASS', 'source_integrity': integrity,
              'implementation_sha256': digest(Path(__file__).read_bytes()), 'families': {}}
    for n, row in ((25, 0), (26, 0)):
        family = f'N{n}'
        budget = Budget()
        old_handler = signal.signal(signal.SIGALRM, alarm_handler)
        signal.setitimer(signal.ITIMER_REAL, SECONDS_LIMIT)
        try:
            source = mixed['families'][family]
            names = sorted(inputs['family_variable_maps'][family]['active_variable_to_source_slot'])
            require(len(names) == (46 if n == 25 else 48), 'active variable count mismatch')
            require(not any(name.startswith('pbar') for name in names), 'active list contains pbar')
            require(source['row_labels'][row:row+2] == ['density_w4', 'density_w5'], 'source labels mismatch')
            matrix = source['polynomials']['G']
            require(matrix['row_labels'][row:row+2] == ['density_w4', 'density_w5'], 'G row labels mismatch')
            require(matrix['shape'] == [32 if n == 25 else 34, 1], 'G shape mismatch')
            require(len(matrix['entries'][row][0]) == 9 and len(matrix['entries'][row+1][0]) == 9,
                    'density source rows must each contain exactly nine terms')
            d4 = parse_source(budget, matrix['entries'][row][0], names)
            d5 = parse_source(budget, matrix['entries'][row+1][0], names)
            require(len(d4) == len(d5) == 9, 'parsed density row term count mismatch')
            srho = plus(budget, d4, d5)
            hrho = plus(budget, d4, d5, Fraction(-1))
            i4, i5 = names.index('y4'), names.index('y5')
            k, e, division_steps = divide_monic(budget, hrho, i4, i5)
            delta = {}
            budget.watch(delta)
            delta_exponents = [0]*len(names)
            delta_exponents[i4] = 1
            budget.add(delta, tuple(delta_exponents), Fraction(1))
            delta_exponents = [0]*len(names)
            delta_exponents[i5] = 1
            budget.add(delta, tuple(delta_exponents), Fraction(-1))
            checks = {
                'Srho_equals_D4_plus_D5': identity(srho, plus(budget, d4, d5), 'Srho=D4+D5'),
                'Hrho_equals_D4_minus_D5': identity(hrho, plus(budget, d4, d5, Fraction(-1)), 'Hrho=D4-D5'),
                'D4_recovered': identity(d4, scale(budget, plus(budget, srho, hrho), Fraction(1,2)), 'D4=(Srho+Hrho)/2'),
                'D5_recovered': identity(d5, scale(budget, plus(budget, srho, hrho, Fraction(-1)), Fraction(1,2)), 'D5=(Srho-Hrho)/2'),
                'Hrho_equals_K_delta_plus_E': identity(hrho, plus(budget, times(budget, k, delta), e), 'Hrho=K*delta+E'),
                'E_equals_substitution': identity(e, substitute_y4_y5(budget, hrho, i4, i5), 'E=Hrho|y4=y5'),
            }
            require(all(exponent[i4] == 0 for exponent in e), 'remainder depends on y4')
            checks['E_y4_free'] = True
            checks['source_pbar_free'] = True
            for polynomial in (d4, d5, srho, hrho, k, e):
                budget.watch(polynomial)
            result['families'][family] = {
                'N': n, 'variable_order': names, 'row_indices': [row, row+1],
                'row_labels': ['density_w4', 'density_w5'],
                'polynomials': {key: serialize(poly) for key, poly in
                                [('D4', d4), ('D5', d5), ('Srho', srho), ('Hrho', hrho), ('K', k), ('E', e)]},
                'identities': checks, 'E_independent_of_y4': True,
                'all_polynomials_pbar_free': True, 'long_division_steps': division_steps,
                'monitor': budget.record(),
            }
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, old_handler)
    return result


def interval(pair):
    require(isinstance(pair, list) and len(pair) == 2, 'interval must be pair')
    result = (number(pair[0]), number(pair[1]))
    require(result[0] <= result[1], 'reversed interval')
    return result


def printable(pair):
    return [str(pair[0]), str(pair[1])]


def product(left, right):
    candidates = [a*b for a in left for b in right]
    return min(candidates), max(candidates)


def power(pair, exponent):
    require(type(exponent) is int and exponent >= 0, 'invalid power')
    if exponent == 0:
        return Fraction(1), Fraction(1)
    lower, upper = pair
    if exponent % 2:
        return lower**exponent, upper**exponent
    ends = (lower**exponent, upper**exponent)
    return (Fraction(0) if lower <= 0 <= upper else min(ends), max(ends))


def evaluate(polynomial, names, variables):
    total = (Fraction(0), Fraction(0))
    records = []
    for exponents in sorted(polynomial):
        coefficient = polynomial[exponents]
        term = (coefficient, coefficient)
        steps = []
        for name, exponent in zip(names, exponents):
            if exponent == 0:
                continue
            original = interval(variables[name])
            raised = power(original, exponent)
            before = term
            term = product(term, raised)
            steps.append({'variable': name, 'exponent': exponent,
                          'source_interval': printable(original),
                          'power_interval': printable(raised),
                          'product_before': printable(before), 'product_after': printable(term)})
        before = total
        total = (total[0]+term[0], total[1]+term[1])
        records.append({'coefficient': str(coefficient), 'exponents': list(exponents),
                        'power_steps': steps, 'sum_before': printable(before),
                        'term_interval': printable(term), 'sum_after': printable(total)})
    return {'interval': printable(total), 'term_records': records}


def intervals(symbol_path):
    integrity = verify_sources()
    sym = read(symbol_path)
    require(sym['schema'] == 'native_density_delta45_independent_symbolic_v0_1', 'wrong independent symbolic schema')
    require(sym['execution_status'] == 'PASS', 'symbolic record did not pass')
    require(sym['implementation_sha256'] == digest(Path(__file__).read_bytes()), 'symbolic code hash mismatch')
    require(sym['source_integrity'] == integrity, 'symbolic source integrity mismatch')
    inputs = read(SOURCE / INPUTS)
    require(inputs['case_order'] == CASE_ORDER, 'input case order differs')
    require(set(inputs['cases']) == set(CASE_ORDER), 'input case membership differs')
    result = {'schema': 'native_density_delta45_independent_intervals_v0_1',
              'execution_status': 'PASS', 'source_integrity': integrity,
              'implementation_sha256': digest(Path(__file__).read_bytes()),
              'symbol_register_sha256': digest(Path(symbol_path).read_bytes()),
              'case_order': CASE_ORDER, 'cases': {}, 'polynomial_evaluations': 0}
    for case in CASE_ORDER:
        src = inputs['cases'][case]
        n = src['n']
        family = f'N{n}'
        names = sorted(inputs['family_variable_maps'][family]['active_variable_to_source_slot'])
        require(sym['families'][family]['variable_order'] == names, 'symbolic variable order mismatch')
        require(src['variable_to_state_slot'] == inputs['family_variable_maps'][family]['active_variable_to_source_slot'],
                'case variable map mismatch')
        state = src['final_state']
        state_hash = digest(canonical(state))
        require(state_hash == src['source_final_state_sha256'] == src['final_state_sha256'], 'final_state hash mismatch')
        require(digest(canonical(src['variable_intervals'])) == src['variable_intervals_sha256'], 'variable interval hash mismatch')
        require(len(state['y']) == n == len(state['w']), 'state dimension mismatch')
        for coord in ('y', 'w'):
            for pair in state[coord]:
                interval(pair)
        variables = {}
        for name in names:
            coord, index = src['variable_to_state_slot'][name]
            require(coord in ('y', 'w') and type(index) is int and 0 <= index < n, 'invalid coordinate map')
            variables[name] = state[coord][index]
            require(variables[name] == src['variable_intervals'][name], 'active coordinate interval mismatch')
        for name, pair in src['original_held_parameter_intervals'].items():
            require(variables[name] == pair, 'held source interval changed')
        for i in (15, 17, 20, 22):
            require(state['w'][i] == ['0', '0'], 'fixed zero weight changed')
        evaluated = {}
        for key in ('K', 'E'):
            poly = deserialize(sym['families'][family]['polynomials'][key], len(names))
            evaluated[key] = evaluate(poly, names, variables)
            result['polynomial_evaluations'] += 1
        result['cases'][case] = {'N': n, 'source_final_state_sha256': state_hash,
                                'variable_order': names, 'polynomials': evaluated}
    require(result['polynomial_evaluations'] == 64, 'unexpected polynomial evaluation count')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=('symbolic', 'intervals'))
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    require(sys.flags.optimize == 0, 'optimized Python is unsupported')
    verify_seal('Planversiegelung.json')
    if args.phase == 'intervals':
        verify_seal('Symbolversiegelung.json')
    if not args.check:
        require(not args.output.exists(), 'first-run output already exists; refuse overwrite')
    result = symbolic() if args.phase == 'symbolic' else intervals(Path(__file__).resolve().parent / 'Symbolregister.json')
    payload = encoded(result)
    if args.check:
        require(args.output.read_bytes() == payload, 'read-only replay differs from sealed output')
    else:
        with args.output.open('xb') as handle:
            handle.write(payload)
    print(json.dumps({'execution_status': 'PASS', 'phase': args.phase,
                      'check': args.check, 'output_sha256': digest(payload),
                      'families': len(result.get('families', {})),
                      'polynomial_evaluations': result.get('polynomial_evaluations', 0)}, sort_keys=True))


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print(json.dumps({'execution_status': 'NOT_CERTIFIED', 'error_type': type(exc).__name__,
                          'error': str(exc)}, sort_keys=True), file=sys.stderr)
        sys.exit(1)
