"""Two fixed canonical Q factorizations; no stationary factor interval reads.

Default/--check repeats only the same sealed symbolic computation read-only.
No alternative witnesses, substitutions, factor algorithms or orderings.
"""
from __future__ import annotations
import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
from functools import reduce
from hashlib import sha256
from math import gcd, lcm
import json
import os
from pathlib import Path
import signal
import sys

if not __debug__:
    raise RuntimeError('Active assertions are required.')
sys.dont_write_bytecode = True
import sympy as sp
from sympy.core.cache import USE_CACHE
from sympy.core.random import seed
from sympy.external.gmpy import GROUND_TYPES
from quellen_pruefen import (ROOT, SOURCE_COMMIT, WITNESS_PINS, digest,
                            encoded, verify_sources, verify_plan, verify_seal)
from ressourcenwache import PolynomialBudget

OUTPUT = ROOT / 'Faktorisierungsregister.json'
FIRST = ROOT / 'Faktorisierung_Erstversiegelung.json'
MAX_TERMS = 200000
VARIABLES = ['W','y10','y11','y12','y14','y4','y5','y6','y7','y8','y9']
CODE_FILES = ['faktorisieren.py', 'faktorintervalle_pruefen.py', 'quellen_pruefen.py',
              'ressourcenwache.py']


def canonical_terms(poly):
    result = [{'coefficient': str(coefficient), 'exponents': list(exponents)}
              for exponents, coefficient in sorted(poly.as_dict().items()) if coefficient]
    assert len(result) <= MAX_TERMS
    return result


def poly_from_terms(terms, symbols):
    coefficients = {}
    for term in terms:
        exponents = tuple(term['exponents'])
        assert len(exponents) == len(symbols) and all(type(x) is int and x >= 0 for x in exponents)
        q = Q(term['coefficient'])
        assert q and str(q) == term['coefficient'] and exponents not in coefficients
        coefficients[exponents] = sp.Rational(q.numerator, q.denominator)
    assert len(coefficients) <= MAX_TERMS
    return sp.Poly.from_dict(coefficients, *symbols, domain=sp.QQ)


def normalize(terms):
    coefficients = [Q(t['coefficient']) for t in terms]
    denominator = lcm(*(c.denominator for c in coefficients))
    integers = [int(c * denominator) for c in coefficients]
    content = reduce(gcd, (abs(c) for c in integers))
    assert content > 0
    sign = 1 if integers[-1] > 0 else -1
    normalized = [{'coefficient': str(sign * integer // content), 'exponents': t['exponents']}
                  for t, integer in zip(terms, integers)]
    scalar = Q(sign * content, denominator)
    assert Q(normalized[-1]['coefficient']) > 0
    for raw, normal in zip(coefficients, normalized):
        assert raw == scalar * Q(normal['coefficient'])
    return normalized, scalar, denominator, content, sign


def factor_key(terms):
    return tuple((tuple(t['exponents']), int(t['coefficient'])) for t in terms)


def controls():
    normal, scalar, den, content, sign = normalize([
        {'coefficient': '-3/10', 'exponents': [0]},
        {'coefficient': '-6/5', 'exponents': [1]},
    ])
    assert (scalar, den, content, sign) == (Q(-3,10), 10, 3, -1)
    assert normal == [{'coefficient':'1','exponents':[0]}, {'coefficient':'4','exponents':[1]}]
    assert scalar ** 2 == Q(9,100)
    assert factor_key(normal) == (((0,),1),((1,),4))
    return {'execution_status':'PASS', 'normalization_controls':3, 'scientific_factorizations':0}


def timeout_handler(signum, frame):
    raise TimeoutError('Fixed 240-second per-order budget exceeded; NOT_CERTIFIED, no replacement algorithm.')


def family(witness, label):
    n = int(label[1:])
    old_terms = witness['witness_polynomial']
    assert sha256(encoded(old_terms)).hexdigest() == WITNESS_PINS[label]
    variables = sorted({v for term in old_terms for v, exponent in term['powers']})
    assert variables == VARIABLES
    source_terms = []
    for term in old_terms:
        powers = dict(term['powers'])
        source_terms.append({'coefficient': term['coefficient'],
                             'exponents': [powers.get(v, 0) for v in variables]})
    source_terms.sort(key=lambda t: tuple(t['exponents']))
    symbols = tuple(sp.Symbol(v) for v in variables)
    generator_seed = 2026120900 + n
    seed(generator_seed)
    monitor = PolynomialBudget(limit=MAX_TERMS)
    with monitor:
        monitor.observe(source_terms, label+':source_terms')
        polynomial = poly_from_terms(source_terms, symbols)
        monitor.observe(polynomial, label+':source_polynomial')
        # Exactly one top-level factorization for this prescribed order.
        prefactor, supplied = polynomial.factor_list()
        gamma = Q(str(prefactor))
        assert gamma
        raw_factors, normalization, grouped = [], [], {}
        for index, (raw_factor, multiplicity) in enumerate(supplied):
            multiplicity = int(multiplicity)
            assert 1 <= multiplicity <= 6 and raw_factor.total_degree() > 0
            monitor.observe(raw_factor, label+':raw_factor')
            terms = canonical_terms(raw_factor)
            monitor.observe(terms, label+':raw_factor_terms')
            normal, scalar, den, content, sign = normalize(terms)
            monitor.observe(normal, label+':normalized_terms')
            raw_factors.append({'terms':terms, 'multiplicity':multiplicity})
            normalization.append({'raw_factor_index':index, 'denominator_lcm':str(den),
                                  'integer_content_gcd':str(content), 'lex_leading_sign':sign,
                                  'normalization_scalar':str(scalar), 'canonical_terms':normal,
                                  'multiplicity':multiplicity})
            gamma *= scalar ** multiplicity
            key = factor_key(normal)
            if key in grouped:
                grouped[key]['multiplicity'] += multiplicity
            else:
                grouped[key] = {'terms':normal, 'multiplicity':multiplicity}
        factors = []
        for index, key in enumerate(sorted(grouped)):
            item = grouped[key]
            terms = item['terms']
            factors.append({'id':f'f{index+1}', 'terms':terms,
                            'multiplicity':item['multiplicity'],
                            'polynomial_sha256':sha256(encoded(terms)).hexdigest(),
                            'total_degree':max(sum(t['exponents']) for t in terms),
                            'term_count':len(terms)})
        monitor.observe(factors, label+':canonical_factors')
        product = sp.Poly(sp.Rational(gamma.numerator, gamma.denominator), *symbols, domain=sp.QQ)
        trace = []
        for factor in factors:
            part = poly_from_terms(factor['terms'], symbols)
            for repetition in range(1, factor['multiplicity']+1):
                product = product * part
                monitor.observe(product, label+':product')
                terms = canonical_terms(product)
                monitor.observe(terms, label+':product_terms')
                trace.append({'factor_id':factor['id'], 'repetition':repetition,
                              'term_count':len(terms), 'polynomial':terms,
                              'polynomial_sha256':sha256(encoded(terms)).hexdigest()})
        assert product == polynomial and canonical_terms(product) == source_terms
        assert sum(f['multiplicity']*f['total_degree'] for f in factors) == 6
    result = {'N':n, 'variables':variables,
              'source_witness_polynomial_sha256':WITNESS_PINS[label],
              'selected_row_indices':witness['selected_row_indices'],
              'selected_column_indices':witness['selected_column_indices'],
              'source_column_labels':witness['selected_column_labels'],
              'source_terms_in_full_vector_order':source_terms,
              'raw_factorization':{'prefactor':str(prefactor), 'factors':raw_factors},
              'normalization':normalization, 'gamma':str(gamma), 'factors':factors,
              'expanded_product':canonical_terms(product), 'product_trace':trace,
              'exact_product_identity':'PASS_ALL_COEFFICIENT_CELLS',
              'source_witness_total_degree':6, 'source_witness_terms':32,
              'top_level_factorization_calls':1, 'sympy_random_seed':generator_seed,
              'resource_monitor':monitor.summary(), 'time_limit_seconds':240,
              'irreducibility_basis':'SymPy 1.14.0 Poly.factor_list over QQ; no independent irreducibility proof claimed.',
              'stationary_factor_evaluations':0}
    assert result['resource_monitor']['monitor_result'] == 'PASS_OBSERVED_CONTAINERS'
    return result


def build():
    source = verify_sources()
    verify_plan()
    assert sp.__version__ == '1.14.0' and GROUND_TYPES == 'python' and USE_CACHE == 'no'
    assert os.environ.get('PYTHONHASHSEED') == '0'
    check_controls = controls()
    old = json.loads((ROOT / 'quellen/vorstudie/Abhaengigkeitsregister.json').read_bytes())
    families = {}
    old_handler = signal.signal(signal.SIGALRM, timeout_handler)
    try:
        for label in ('N25','N26'):
            signal.alarm(240)
            try:
                families[label] = family(old['rank_witnesses'][label], label)
            finally:
                signal.alarm(0)
    finally:
        signal.signal(signal.SIGALRM, old_handler)
    return {'schema':'fixed_witness_canonical_factorization_v0_1', 'execution_status':'PASS',
            'source_commit':SOURCE_COMMIT, 'source_pr':469, 'plan_sha256':digest(ROOT/'Pruefplan.md'),
            'source_integrity':source, 'sympy_version':sp.__version__, 'ground_types':GROUND_TYPES,
            'sympy_use_cache':USE_CACHE, 'python_hash_seed':os.environ['PYTHONHASHSEED'],
            'implementation_controls':check_controls,
            'factorization_order':['N25','N26'], 'families':families,
            'summary':{'prescribed_scientific_factorizations':2, 'new_stationary_interval_evaluations':0,
                       'independent_product_identity':'REQUIRES_SEPARATE_REGISTER',
                       'alternative_witnesses':0, 'new_roots':0, 'new_parameter_points':0},
            'P3':'HOLD', 'pilot_radii':'8 NOT_RUN', 'P3_checkpoints':'60 NOT_RUN'}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--write',action='store_true')
    mode.add_argument('--check',action='store_true')
    args=parser.parse_args()
    if args.write:
        assert not (ROOT/'SHA256SUMS').exists() and not OUTPUT.exists() and not FIRST.exists()
        assert not (ROOT/'Faktorversiegelung.json').exists()
    started=datetime.now(timezone.utc).isoformat()
    value=build()
    raw=encoded(value)
    if args.write:
        OUTPUT.write_bytes(raw)
        first={'role':'PRIMARY_FACTOR_FIRST_SEAL_BEFORE_INDEPENDENT_PRODUCT_AND_INTERVALS',
               'created_utc':datetime.now(timezone.utc).isoformat(), 'started_at_utc':started,
               'plan_sha256':digest(ROOT/'Pruefplan.md'),
               'files':{name:digest(ROOT/name) for name in CODE_FILES+['Pruefplan.md','Planversiegelung.json','Quellen.json','Faktorisierungsregister.json']},
               'new_stationary_factor_interval_evaluations':0,
               'scientific_factorizations':2}
        FIRST.write_bytes(encoded(first))
    else:
        assert OUTPUT.read_bytes()==raw, 'Factorization register differs'
        verify_seal('Faktorisierung_Erstversiegelung.json','PRIMARY_FACTOR_FIRST_SEAL_BEFORE_INDEPENDENT_PRODUCT_AND_INTERVALS')
    print(json.dumps({'execution_status':'PASS','mode':'WRITE_FIRST_RESULT' if args.write else 'READ_ONLY_REPLAY',
                      'register_sha256':sha256(raw).hexdigest(),
                      'summary':{label:{'gamma':f['gamma'],'factors':len(f['factors']),
                                        'maximum_observed_leaves':f['resource_monitor']['maximum_conservative_nonzero_scalar_leaves']}
                                 for label,f in value['families'].items()}},sort_keys=True))


if __name__=='__main__':
    main()
