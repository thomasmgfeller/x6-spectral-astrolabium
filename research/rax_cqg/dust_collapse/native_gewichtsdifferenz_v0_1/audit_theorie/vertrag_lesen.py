#!/usr/bin/env python3
"""Read-only contract/source inspection; no new scientific polynomial arithmetic."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'quellen/c_rang'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def build():
    contract = SRC / 'Anschlussvertrag.md'
    pins = re.findall(r'\| `([^`]+)` \| `([0-9a-f]{64})` \|', contract.read_text())
    assert len(pins) == 12
    for rel, expected in pins:
        assert sha(SRC / rel) == expected, rel
    prefix = 'quellen/dichte/quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/'
    files = [
        'Anschlussvertrag.md',
        prefix + 'quellen/vorstudie/Gemischte_Karte_Register.json',
        prefix + 'Eingabenregister.json',
        prefix + 'Abhaengigkeitsregister.json',
        'quellen/dichte/audit_theorie/HERLEITUNG.md',
        'quellen/dichte/audit_theorie/NACHAUDIT.json',
        'audit_theorie/THEORIE_VERTRAG_AUDIT.md',
        'audit_theorie/ERGEBNISAUDIT.md',
    ]
    def read(rel):
        return json.loads((SRC / rel).read_text())
    mixed = read(prefix + 'quellen/vorstudie/Gemischte_Karte_Register.json')
    inputs = read(prefix + 'Eingabenregister.json')
    original = read(prefix + 'Abhaengigkeitsregister.json')
    old = read('quellen/dichte/audit_theorie/NACHAUDIT.json')
    inspection = {}
    for key, rows in [('N25', [12, 13]), ('N26', [13, 14])]:
        f = mixed['families'][key]
        g = f['polynomials']['G']
        labels = ['flow_y4', 'flow_y5']
        for row, label in zip(rows, labels):
            assert g['row_labels'][row] == label == f['row_labels'][row]
            assert len(g['entries'][row]) == 1
        names = sorted(inputs['family_variable_maps'][key]['active_variable_to_source_slot'])
        assert len(names) == {'N25': 46, 'N26': 48}[key]
        assert not any('pbar' in name for name in names)
        c = original['families'][key]['C']
        support = sorted({name for row in c['entries'] for cell in row for term in cell
                          for name, exponent in term['powers'] if exponent})
        prior = old['next_step_source_inspection']['families'][key]
        assert support == prior['stored_variable_names']
        assert 'w4' not in support and 'w5' not in support
        inspection[key] = {
            'flow_row_indices': rows,
            'flow_row_labels': labels,
            'stored_row_term_counts': [len(g['entries'][row][0]) for row in rows],
            'active_variable_count': len(names),
            'original_C_shape': c['shape'],
            'original_C_column_labels': c['column_labels'],
            'original_C_stored_variable_support': support,
            'w4_and_w5_absent_from_original_C': True,
            'matches_inherited_support_audit': True,
        }
    return {
        'schema': 'native_weight_difference_contract_theory_audit_v0_1',
        'audit_status': 'PASS_CONTRACT_LOGIC',
        'scientific_execution_status': 'NOT_RUN_AT_THIS_AUDIT',
        'date_europe_zurich': '2026-12-10',
        'scope': 'Read-only source and contract inspection, plus general algebraic reasoning; no new scientific H/T, division, factorization, matrix restriction, rank calculation or interval evaluation.',
        'contract_sha256': sha(contract),
        'source_pins_checked': len(pins),
        'all_contract_pins_match': True,
        'files': {'quellen/c_rang/' + rel: sha(SRC / rel) for rel in files},
        'source_inspection': inspection,
        'scientific_polynomial_constructions': 0,
        'scientific_interval_evaluations': 0,
        'new_rank_computations': 0,
        'weight_equality_assumed_or_concluded': False,
        'contradiction_gate_precedes_scientific_conclusions': True,
        'later_rank_under_weight_equality_alone': 'NO_MATRIX_CHANGE_BY_STORED_SUPPORT',
        'code_audit_status': 'PENDING_SEPARATE_CODE_REVIEW',
        'P3': 'HOLD',
        'pilot_radii': 'NOT_RUN',
        'P3_checkpoints': 'NOT_RUN',
        'physical_boundary_impulse': 'NOT_DERIVED',
        'physical_material_transfer': 'NOT_DERIVED',
        'retarded_dynamics': 'NOT_DERIVED',
        'common_physical_initial_preparation': 'NOT_PROVED',
        'common_image_overlap': 'NOT_PROVED',
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    args = p.parse_args()
    result = build()
    raw = (json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()
    target = Path(__file__).with_name('VORAB_AUDIT.json')
    if args.check:
        assert target.read_bytes() == raw
    else:
        with target.open('xb') as stream:
            stream.write(raw)
    print(json.dumps({'audit_status': result['audit_status'], 'scientific_computations': 0,
                      'contract_pins': 12, 'C_weight_support_absent': True}, sort_keys=True))

if __name__ == '__main__':
    main()
