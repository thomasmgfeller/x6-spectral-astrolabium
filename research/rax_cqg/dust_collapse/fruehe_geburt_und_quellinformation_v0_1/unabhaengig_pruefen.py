#!/usr/bin/env python3
"""Independent exact set-based audit of the early one-birth observation channel.

No code from ordnung.py or wachstum.py is imported.  All 64 vertex subsets
are tested directly for downward closure; transition probabilities and the
optimal equal-prior single-record decoder are evaluated with Fraction.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
import json
from math import comb
from pathlib import Path


def closure(doc):
    vertices = tuple(doc['nodes'])
    edges = set(map(tuple, doc['edges']))
    while True:
        expanded = edges | {(a, d) for a, b in edges for c, d in edges if b == c}
        if expanded == edges:
            break
        edges = expanded
    if any((v, v) in edges for v in vertices):
        raise ValueError('not a strict order')
    return vertices, edges


def all_ideals(vertices, edges):
    for length in range(len(vertices) + 1):
        for subset in combinations(vertices, length):
            subset = frozenset(subset)
            if all(b not in subset or a in subset for a, b in edges):
                yield subset


def signature(ideal, edges):
    maximal = {v for v in ideal if not any(a == v and b in ideal for a, b in edges)}
    return len(ideal), len(maximal)


def coupling(index, model):
    if model == 'harmonisch':
        return F(1, index + 1)
    p = F(model[2:])
    return (p / (1-p)) ** index


def lam(r, m, model):
    return sum((comb(r-m, i-m) * coupling(i, model) for i in range(m, r+1)), F())


def transition(n, r, m, model):
    result = lam(r, m, model) / lam(n, 0, model)
    if model.startswith('p='):
        p = F(model[2:])
        assert result == p**m * (1-p)**(n-r)
    return result


def channel_summary(rows):
    # rows indexed by k=1,2,3, hence residues code=1,2,0 respectively.
    outputs = sorted(set().union(*(set(row) for row in rows)), key=str)
    success = sum((max(row.get(z, F()) for row in rows) for z in outputs), F()) / 3
    probabilities = {}
    exclusive_outputs = {k: [] for k in (1,2,3)}
    safe_per_code = [F(),F(),F()]
    for z in outputs:
        likelihood = [row.get(z, F()) for row in rows]
        total = sum(likelihood)
        best = max(likelihood)
        probabilities[str(z)] = {
            'likelihoods_k_1_2_3': list(map(str, likelihood)),
            'posterior_uniform_prior': [str(v/total) for v in likelihood],
            'map_k': [k for k, v in enumerate(likelihood, 1) if v == best],
        }
        supported = [i for i,p in enumerate(likelihood) if p > 0]
        if len(supported) == 1:
            i = supported[0]
            exclusive_outputs[i+1].append(str(z))
            safe_per_code[i] += likelihood[i]
    supports = [set(z for z, p in row.items() if p > 0) for row in rows]
    return {
        'map_success': str(success),
        'map_error': str(1-success),
        'chance': '1/3',
        'advantage_over_chance': str(success-F(1,3)),
        'shared_support_all_codes': [str(z) for z in sorted(set.intersection(*supports), key=str)],
        'exclusive_outputs_by_k': exclusive_outputs,
        'safe_decision_probability_by_k': list(map(str,safe_per_code)),
        'safe_decision_probability_uniform_prior': str(sum(safe_per_code)/3),
        'abstention_probability_uniform_prior': str(1-sum(safe_per_code)/3),
        'normalized_row_sums': [str(sum(row.values())) for row in rows],
        'pairwise_total_variation': {
            f'{a+1},{b+1}': str(sum((abs(rows[a].get(z,F())-rows[b].get(z,F())) for z in outputs),F()) / 2)
            for a, b in combinations(range(3), 2)
        },
        'outputs': probabilities,
    }


def main():
    if not __debug__:
        raise SystemExit('Die Gegenprüfung benötigt Python ohne -O.')
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument('data', type=Path, nargs='?', default=root / 'daten')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    counts = []
    documents = []
    for k in (1,2,3):
        vertices, edges = closure(json.loads((args.data / f'Fruehideal_{k}.json').read_text()))
        ideals = list(all_ideals(vertices, edges))
        table = Counter(signature(ideal, edges) for ideal in ideals)
        assert table[2,1] == k
        # Polynomial identity for arbitrary common nonnegative t_i, t_0=1.
        norm_coefficients = []
        for i in range(7):
            total = sum(mult * comb(r-m,i-m) for (r,m),mult in table.items() if m<=i<=r)
            assert total == comb(6,i)
            norm_coefficients.append(total)
        # Arbitrary string relabeling and non-natural vertex list orders.  The
        # closure and subset implementation never assumes a topological order.
        permutation_checks = []
        for labels, sequence in (
            ((17,4,99,2,81,13),(5,4,3,2,1,0)),
            ((22,91,7,14,0,103),(3,5,0,4,2,1)),
        ):
            renamed = {v: f'opaque_{labels[i]}' for i,v in enumerate(vertices)}
            permuted_doc = {'nodes':[renamed[vertices[i]] for i in sequence],
                            'edges':[[renamed[a],renamed[b]] for a,b in reversed(sorted(edges))]}
            new_vertices,new_edges = closure(permuted_doc)
            assert Counter(signature(ideal,new_edges) for ideal in all_ideals(new_vertices,new_edges)) == table
            permutation_checks.append({'permutation':sequence,'signature_counts_preserved':True})
        documents.append({'k':k,'residue':k%3,'ideal_count':len(ideals),
                          'signature_multiplicity':{str(s):c for s,c in sorted(table.items())},
                          'normalization_coefficients_t0_to_t6':norm_coefficients,
                          'expected_binomial_coefficients':[comb(6,i) for i in range(7)],
                          'permutation_checks':permutation_checks})
        counts.append(table)
    results = {'method':'Independent brute-force subsets, set closure, exact Fraction; equal prior is a benchmark assumption.', 'inputs': documents, 'models':{}}
    for model in ('p=1/2','p=1/3','harmonisch'):
        signatures = [{s: mult*transition(6,*s,model) for s,mult in count.items()} for count in counts]
        assert all(sum(row.values()) == 1 for row in signatures)
        hits = [{0:1-row[2,1],1:row[2,1]} for row in signatures]
        record = {'hit_probabilities':[str(row[1]) for row in hits], 'binary_record':channel_summary(hits),'signature_record':channel_summary(signatures)}
        record['late_hit_probabilities_n29'] = [str(k*transition(29,2,1,model)) for k in (1,2,3)]
        results['models'][model]=record
    signature_space = set().union(*(set(row) for row in counts))
    max_counts = {s:max(row.get(s,0) for row in counts) for s in signature_space}
    map_numerator = [sum(mult*comb(r-m,i-m) for (r,m),mult in max_counts.items() if m<=i<=r) for i in range(7)]
    coefficient_ratios = [F(v,3*comb(6,i)) for i,v in enumerate(map_numerator)]
    results['general_coupling_bounds'] = {
        'binary_map_success': '(1+2w)/3, w=(t1+t2)/lambda(6,0)',
        'binary_strict_upper_bound': '4/9',
        'binary_bound_reason': 't0=1, finite nonnegative couplings imply 0 <= w < 1/6.',
        'signature_map_numerator_coefficients_before_factor_1_over_3':map_numerator,
        'signature_map_coefficient_ratios':list(map(str,coefficient_ratios)),
        'signature_map_strict_upper_bound':str(max(coefficient_ratios)),
        'signature_bound_reason':'MAP numerator is linear in couplings; the finite-t0=1 ratio is a weighted mean of the coefficient ratios.',
    }
    # Compare with the separately implemented bit-mask calculation only after
    # every distribution and decision statistic has been computed independently.
    primary = json.loads((root / 'Pruefregister.json').read_bytes())['geburtskanal']
    for entry in documents:
        original = primary['eingaben'][str(entry['k'])]
        assert entry['ideal_count'] == original['idealzahl']
        converted = {str(tuple(map(int,s.split(',')))):v for s,v in original['signaturanzahlen'].items()}
        assert entry['signature_multiplicity'] == converted
    for model, row in results['models'].items():
        original = primary['modelle'][model]
        assert row['hit_probabilities'] == original['treffer_frueh_n6']
        assert row['late_hit_probabilities_n29'] == original['treffer_spaet_n29']
        for own, foreign in (('binary_record','B'),('signature_record','Z')):
            a,b = row[own],original[foreign]
            assert a['map_success'] == b['MAP_erfolg']
            assert a['map_error'] == b['MAP_fehler']
            assert a['safe_decision_probability_by_k'] == b['sicher_je_k']
            assert a['safe_decision_probability_uniform_prior'] == b['sicher_im_mittel']
            assert a['abstention_probability_uniform_prior'] == b['enthaltung_im_mittel']
            for signal,detail in b['ausgaenge'].items():
                key = signal if foreign == 'B' else str(tuple(map(int,signal.split(','))))
                assert a['outputs'][key]['likelihoods_k_1_2_3'] == detail['likelihoods_k_1_2_3']
                assert a['outputs'][key]['posterior_uniform_prior'] == detail['posterior_bei_gleichem_prior']
    assert map_numerator == primary['allgemeine_schranken']['Z_MAP_zaehler_vor_faktor_ein_drittel']
    assert str(max(coefficient_ratios)) == primary['allgemeine_schranken']['Z_striktes_supremum']
    encoded = json.dumps(results,ensure_ascii=False,indent=2,sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(encoded)
    else:
        assert (root / 'Gegenregister.json').read_text() == encoded
    print('Unabhängige Mengenzählung: Verteilungen, Posterior, Decoder, Enthaltung und Schranken bestätigt.')


if __name__=='__main__':
    main()
