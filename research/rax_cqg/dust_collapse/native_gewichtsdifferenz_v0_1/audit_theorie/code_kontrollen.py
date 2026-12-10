#!/usr/bin/env python3
"""Preseal synthetic code controls; never reads original scientific data."""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

def fake_inputs():
    mixed = {'families': {}}
    inputs = {'family_variable_maps': {}}
    old = {'families': {}}
    for n, first in ((25, 12), (26, 13)):
        key = f'N{n}'
        names = sorted(['w4', 'w5', 'y4', 'y5'] + [f'x{i:02d}' for i in range((46 if n == 25 else 48)-4)])
        labels = ['synthetic_unused'] * (32 if n == 25 else 34)
        labels[first:first+2] = ['flow_y4', 'flow_y5']
        entries = [[[]] for _ in labels]
        entries[first] = [[{'coefficient': '1', 'powers': [['w4', 1]]}]]
        entries[first+1] = [[{'coefficient': '1', 'powers': [['w5', 1]]}]]
        if n == 25:
            labels[first] = 'synthetic_deliberate_bad_label'
        mixed['families'][key] = {'row_labels': labels,
            'polynomials': {'G': {'shape': [len(labels), 1], 'row_labels': labels, 'entries': entries}}}
        inputs['family_variable_maps'][key] = {'active_variable_to_source_slot': {name: ['y', 0] for name in names}}
        old['families'][key] = {'variable_order': names,
            'polynomials': {'K': [{'coefficient': '1', 'exponents': [0]*len(names)}]}}
    return mixed, inputs, old

def run():
    main = load('weight_primary_synthetic_audit', 'hauptrechnung.py')
    other = load('weight_independent_synthetic_audit', 'audit_unabhaengig/unabhaengig_pruefen.py')
    integration = load('weight_integration_synthetic_audit', 'integration_pruefen.py')
    main_controls = main.controls()
    other_controls = other.controls()
    rule_controls = integration.controls()
    mixed, inputs, old = fake_inputs()
    # Replace every scientific data access before invoking the control flow.
    main.verify_seal = lambda _: 'SYNTHETIC_SEAL'
    main.sources = lambda: (mixed, inputs)
    main.read = lambda _: old
    main_result = main.construct()
    assert main_result['execution_status'] == 'NOT_CERTIFIED'
    assert set(main_result['failures']) == {'N25'} and set(main_result['families']) == {'N26'}
    other.verify_seal = lambda _: 'SYNTHETIC_SEAL'
    other.verify_sources = lambda: {'execution_status': 'SYNTHETIC'}
    def fake_read(path):
        if Path(path).name == 'Gemischte_Karte_Register.json':
            return mixed
        if Path(path).name == 'Eingabenregister.json':
            return inputs
        return old
    other.read = fake_read
    other_result = other.symbolic()
    assert other_result['execution_status'] == 'NOT_CERTIFIED'
    assert set(other_result['failures']) == {'N25'} and set(other_result['families']) == {'N26'}
    assert main_result['families']['N26'] == other_result['families']['N26']
    # Original scientific sources have not been opened by the checks above.
    paths = ['hauptrechnung.py', 'integration_pruefen.py', 'Serialisierung.md',
             'audit_unabhaengig/unabhaengig_pruefen.py']
    return {
        'schema': 'native_weight_difference_preseal_code_audit_v0_1',
        'audit_status': 'PASS_CODE_AND_SCHEMA',
        'scientific_computations': 0,
        'source_data_opened_by_synthetic_controls': False,
        'scope': 'Core primary calculator, independent calculator, full comparison/classification and serialization; orchestration and report builder require their separate operational review.',
        'files': {rel: hashlib.sha256((ROOT/rel).read_bytes()).hexdigest() for rel in paths},
        'primary_synthetic_controls': main_controls,
        'independent_synthetic_controls': other_controls,
        'conclusion_synthetic_controls': rule_controls,
        'synthetic_failure_continuation': {
            'primary': 'N25 failure preserved; N26 attempted and passed',
            'independent': 'N25 failure preserved; N26 attempted and passed',
            'shared_synthetic_N26_payload_equal': True,
            'source_fixtures': 'Entirely synthetic; original files replaced before family functions'},
        'interval_phase_explicit_gates': ['plan seal', 'symbol seal', 'both symbolic PASS',
            'both families and attempts', 'same plan', 'comparison PASS', 'zero differences',
            'full common payload equality', 'first symbol seal binding'],
        'no_new_C_rank_or_other_scientific_interval_calls_in_core': True,
        'contradiction_precedence_review': 'PASS',
        'per_dictionary_and_per_family_resource_guard_review': 'PASS',
        'blocking_findings': [],
        'resolved_preexecution_finding': 'Both engines explicitly require the other symbolic PASS and a successful complete comparison before interval evaluation; hash validity alone is not treated as a scientific PASS.',
        'limitations': ['Static human-readable code review and synthetic controls, not a formal proof assistant.',
            'The audit does not prove any weight relation and does not execute the scientific data.',
            'Per-dictionary monomial limit is not a global process-memory limit.'],
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()
    result = run()
    data = (json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode()
    target = Path(__file__).with_name('CODE_VORABAUDIT.json')
    if args.check:
        assert target.read_bytes() == data
    else:
        with target.open('xb') as stream:
            stream.write(data)
    print(json.dumps({'audit_status': result['audit_status'], 'scientific_computations': 0,
        'synthetic_both_family_failure_continuation': 'PASS'}, sort_keys=True))

if __name__ == '__main__':
    main()
