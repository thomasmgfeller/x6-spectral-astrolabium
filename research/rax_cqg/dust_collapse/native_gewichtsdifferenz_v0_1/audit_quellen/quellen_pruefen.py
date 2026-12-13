#!/usr/bin/env python3
"""Read-only provenance gate for the fixed flow/weight-difference contract.

This program checks stored objects and their bindings. It never imports a
scientific implementation, constructs a new polynomial, or evaluates one.
"""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'quellen/c_rang'
DENSITY = SOURCE / 'quellen/dichte'
DEPS = DENSITY / 'quellen/delta45/quellen/faktorzeugen/quellen/vorstudie'
CASES = [f'N{n}_{side}_{m}' for n in (25, 26) for side in ('heavy', 'light') for m in range(20, 28)]
MANIFEST_SHA256 = '6161c67e829966b89c3b29713b8d59b642d90b20d70961f77fab0a1ed0aabd0a'
CONTRACT_SHA256 = '6dce3b5ad00608d735e934bad04f9936c376be6ae83d83295bd8db600f74ff1e'
EXPECTED_SOURCE_FILES = 493
EXTERNAL_PINS = {
    'CST_DUST_Vollstaendiger_C_Rang_Publikation.md': '019d3fe0f28f0091daa465850f5056ba86121583870432886ae1a58872c83f31',
    'CST_DUST_Vollstaendiger_C_Rang_Validierung.json': '24a49238788f44ec9407ec462f26aabd50f18b343014c6edcc25220102f0900b',
    'GITHUB_Anschlussvertrag.md': CONTRACT_SHA256,
    'GITHUB_SHA256SUMS': MANIFEST_SHA256,
    'GITHUB_SOURCE_BINDING.json': 'b167f9968c3d3a419cf993b82b090faa00e2f718c6ee47eda92fe6ad4cb5679a',
}


def require(condition, label):
    if not condition:
        raise RuntimeError(label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def read(path):
    return json.loads(path.read_bytes())


def inventory(directory):
    items = {}
    for path in sorted(directory.rglob('*')):
        require(not path.is_symlink(), 'Symlink in source inventory: ' + str(path))
        if path.is_file():
            stat = path.stat()
            items[path.relative_to(directory).as_posix()] = {
                'sha256': sha(path.read_bytes()), 'bytes': stat.st_size,
                'mode': stat.st_mode, 'mtime_ns': stat.st_mtime_ns,
            }
    return items


def check_manifest(path):
    rows = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        digest, name = line.split('  ', 1)
        require(re.fullmatch(r'[0-9a-f]{64}', digest), 'Malformed manifest digest')
        require(name not in rows and not Path(name).is_absolute() and '..' not in Path(name).parts,
                'Unsafe/duplicate manifest name')
        child = path.parent / name
        require(child.is_file() and not child.is_symlink(), 'Missing manifest member: ' + name)
        require(sha(child.read_bytes()) == digest, 'Manifest bytes differ: ' + str(child))
        rows[name] = digest
    members = {p.relative_to(path.parent).as_posix() for p in path.parent.rglob('*') if p.is_file()}
    require(members == set(rows) | {'SHA256SUMS'}, 'Manifest membership differs: ' + str(path))
    return {'sha256': sha(path.read_bytes()), 'entries': len(rows), 'members': len(members)}


def rational_pair(value):
    require(isinstance(value, list) and len(value) == 2 and all(isinstance(x, str) for x in value),
            'Stored interval schema')
    pair = tuple(map(Fraction, value))
    require(pair[0] <= pair[1] and list(map(str, pair)) == value, 'Stored interval canonical order')
    return pair


def resolve(pointer, base):
    path_text, pointer_text = pointer.split('#', 1)
    require(not Path(path_text).is_absolute() and '..' not in Path(path_text).parts, 'Unsafe stored pointer')
    obj = read(base / path_text)
    for token in pointer_text.strip('/').split('/'):
        token = token.replace('~1', '/').replace('~0', '~')
        obj = obj[int(token)] if isinstance(obj, list) else obj[token]
    return obj


def check_raw_polynomial(terms, names):
    powers_seen = set()
    for term in terms:
        require(set(term) == {'coefficient', 'powers'}, 'Original polynomial term fields')
        coefficient = Fraction(term['coefficient'])
        require(coefficient and str(coefficient) == term['coefficient'], 'Original nonzero canonical coefficient')
        powers = term['powers']
        variables = [x[0] for x in powers]
        require(variables == sorted(set(variables)) and set(variables) <= set(names), 'Original variable names/order')
        require(all(type(power) is int and power > 0 for variable, power in powers), 'Original exponent domain')
        key = canonical(powers)
        require(key not in powers_seen, 'Duplicate original monomial')
        powers_seen.add(key)


def core_source_audit():
    before = inventory(SOURCE)
    require(len(before) == EXPECTED_SOURCE_FILES, 'Expected exactly 493 source files')
    require(before['SHA256SUMS']['sha256'] == MANIFEST_SHA256, 'Frozen full source manifest pin')
    require(before['Anschlussvertrag.md']['sha256'] == CONTRACT_SHA256, 'Frozen next-contract pin')
    manifests = {p.relative_to(SOURCE).as_posix(): check_manifest(p) for p in sorted(SOURCE.rglob('SHA256SUMS'))}
    require(len(manifests) == 10, 'Expected ten inherited complete manifests')
    pins = dict(re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|$',
                           (SOURCE / 'Anschlussvertrag.md').read_text(), re.M))
    require(len(pins) == 12, 'Expected twelve governing-contract source pins')
    for name, digest in pins.items():
        require(before[name]['sha256'] == digest, 'Contract source pin: ' + name)
    seals = {}
    for name in ('Planversiegelung.json', 'Symbol_Erstversiegelung.json',
                 'Symbolversiegelung.json', 'Intervall_Erstversiegelung.json'):
        seal = read(SOURCE / name)
        for member, digest in seal['files'].items():
            require(before[member]['sha256'] == digest, 'Inherited phase-seal member: ' + name + '/' + member)
        seals[name] = {'sha256': before[name]['sha256'], 'members': len(seal['files']),
                       'created_utc': seal['created_utc']}

    inputs = read(DEPS / 'Eingabenregister.json')
    mixed = read(DEPS / 'quellen/vorstudie/Gemischte_Karte_Register.json')
    old_audit = read(SOURCE / 'audit_quellen/Quellenaudit.json')
    rank = read(SOURCE / 'Integrationsregister.json')
    rank_comparison = read(SOURCE / 'Symbolvergleich.json')
    rank_intervals = [read(SOURCE / name) for name in ('Intervallregister.json', 'audit_unabhaengig/Intervallregister.json')]
    rank_symbols = [read(SOURCE / name) for name in ('Symbolregister.json', 'audit_unabhaengig/Symbolregister.json')]
    density = read(DENSITY / 'Integrationsregister.json')
    density_symbols = [read(DENSITY / name) for name in ('Symbolregister.json', 'audit_unabhaengig/Symbolregister.json')]
    density_intervals = [read(DENSITY / name) for name in ('Intervallregister.json', 'audit_unabhaengig/Intervallregister.json')]
    density_comparison = read(DENSITY / 'Symbolvergleich.json')
    require(all(x['execution_status'] == 'PASS' for x in
                (inputs, old_audit, rank, rank_comparison, density, density_comparison,
                 *rank_symbols, *rank_intervals, *density_symbols, *density_intervals)), 'Stored source outcomes')
    require(rank['differences'] == rank_comparison['differences'] == density['differences']
            == density_comparison['differences'] == 0, 'Stored zero-difference comparisons')
    require(rank_symbols[0]['families'] == rank_symbols[1]['families'], 'Inherited complete C symbolic payload equality')
    for data in (inputs, old_audit, rank, density, *rank_intervals, *density_intervals):
        require(data['case_order'] == CASES and set(data['cases']) == set(CASES), 'Exactly 32 source cases in fixed order')

    pinned_inputs = {}
    raw = {}
    for role, spec in inputs['source_pins'].items():
        path = DEPS / spec['relative_to_study']
        data = path.read_bytes()
        require(sha(data) == spec['sha256'] and len(data) == spec['bytes'], 'Original input pin: ' + role)
        pinned_inputs[role] = {'path': path.relative_to(SOURCE).as_posix(), 'sha256': sha(data), 'bytes': len(data)}
        if role in ('covector_register', 'response_register', 'original_certificates'):
            raw[role] = json.loads(data)
    require(raw['response_register']['source_covector_register_sha256'] == pinned_inputs['covector_register']['sha256'],
            'Stored response/covector binding')
    require(raw['response_register']['source_original_certificates_sha256'] == pinned_inputs['original_certificates']['sha256'],
            'Stored response/certificate binding')
    mixed_root = DEPS / 'quellen/vorstudie'
    mixed_integr = read(mixed_root / 'Integrationsregister.json')
    mixed_theory = read(mixed_root / 'audit_theorie/Theorieregister.json')
    block_integr = read(mixed_root / 'quellen/vorstudie/Integrationsregister.json')
    block_norm = read(mixed_root / 'quellen/vorstudie/Blocknormregister.json')
    require(all(x['execution_status'] == 'PASS' for x in (mixed_integr, mixed_theory, block_integr, block_norm)),
            'Stored regularity records PASS')
    require(mixed_integr['identities']['determinant'] == 'det(G_u)=det(J)*det(B)'
            and mixed_integr['locally_regular_mixed_charts'] == 32, 'Stored mixed Jacobian identity and chart count')
    for path, digest in mixed_integr['input_sha256'].items():
        require(sha((mixed_root / path).read_bytes()) == digest, 'Stored M proof input pin: ' + path)

    families = {}
    for n, rows, expected_names, expected_shape in ((25, [12, 13], 46, [32, 1]), (26, [13, 14], 48, [34, 1])):
        key = f'N{n}'
        family = mixed['families'][key]
        mapping = inputs['family_variable_maps'][key]['active_variable_to_source_slot']
        names = sorted(mapping)
        require(len(names) == expected_names and not any(v.startswith('pbar') for v in names), 'Original active variable set')
        require(names == old_audit['families'][key]['variable_order'], 'Inherited variable order')
        G = family['polynomials']['G']
        require(G['shape'] == expected_shape and G['row_labels'] == family['row_labels'], 'Original G schema')
        labels = ['flow_y4', 'flow_y5']
        row_bindings = []
        for row, label in zip(rows, labels):
            require(G['row_labels'][row] == label and family['polynomials']['F']['row_labels'][row] == label,
                    'Original flow row label/index')
            require(G['entries'][row] == family['polynomials']['F']['entries'][row]
                    and len(G['entries'][row]) == 1, 'Original G/F row equality')
            terms = G['entries'][row][0]
            check_raw_polynomial(terms, names)
            row_bindings.append({'row': row, 'column': 0, 'label': label, 'stored_terms': len(terms),
                                 'stored_terms_sha256': sha(canonical(terms))})
        for symbols in density_symbols:
            f = symbols['families'][key]
            require(f['variable_order'] == names and f['polynomials']['E'] == [] and all(f['identities'].values()),
                    'Inherited density symbolic premises')
        require(density_symbols[0]['families'][key]['polynomials'] == density_symbols[1]['families'][key]['polynomials'],
                'Inherited density complete polynomial equality')
        K = density_symbols[0]['families'][key]['polynomials']['K']
        require(all(len(t['exponents']) == expected_names for t in K), 'Inherited K exponent dimensions')
        summary = rank_comparison['families'][key]
        require(summary['rank_over_fraction_field'] == summary['global_rank_upper_bound'] == 6
                and rank['restricted_fraction_field_ranks'][key] == 6, 'Stored full-C rank six')
        require(rank_symbols[0]['families'][key]['variable_order'] == names, 'C and flow source variable order')
        families[key] = {'variable_order': names, 'variable_count': expected_names,
                         'active_variable_to_source_slot': mapping, 'original_G_shape': expected_shape,
                         'original_flow_rows': row_bindings, 'inherited_K_sha256': sha(canonical(K)),
                         'inherited_K_implementations_equal': True, 'inherited_C_generic_rank': 6,
                         'fixed_zero_weight_sites': family['fixed_zero_weight_sites']}

    cases = {}
    for name in CASES:
        c = inputs['cases'][name]
        old = old_audit['cases'][name]
        key = name.split('_')[0]
        n = int(key[1:])
        state = c['final_state']
        state_hash = sha(canonical(state))
        covector = raw['covector_register']['cases'][name]
        response = raw['response_register']['cases'][name]
        original_certificate = raw['original_certificates']['replayed_archived_certificates'][name]
        require(state == covector['final_state'], 'Stored final-state object equality: ' + name)
        require(state_hash == c['final_state_sha256'] == c['source_final_state_sha256']
                == covector['final_state_sha256'] == response['source_final_state_sha256']
                == old['source_final_state_sha256'] == density['cases'][name]['source_final_state_sha256']
                == rank['cases'][name]['source_final_state_sha256'], 'Archived state hash chain: ' + name)
        case_hash = sha(canonical(covector))
        require(case_hash == c['full_source_case_sha256'] == response['source_case_sha256'] == old['source_case_sha256'],
                'Archived full case hash chain: ' + name)
        interval_hash = sha(canonical(c['variable_intervals']))
        require(interval_hash == c['variable_intervals_sha256'] == old['variable_intervals_sha256']
                == rank['cases'][name]['variable_intervals_sha256'], 'Archived variable interval hash chain')
        mapping = families[key]['active_variable_to_source_slot']
        require(mapping == c['variable_to_state_slot'] and set(mapping) == set(c['variable_intervals']), 'Original variable map')
        for variable, (kind, slot) in mapping.items():
            require(c['variable_intervals'][variable] == state[kind][slot], 'Original box slot preserved')
            rational_pair(state[kind][slot])
        for variable, bounds in c['original_held_parameter_intervals'].items():
            require(bounds == c['variable_intervals'][variable], 'Held parameter interval preserved')
        for site in families[key]['fixed_zero_weight_sites']:
            require(state['w'][site] == c['fixed_zero_weight_intervals'][f'w{site}'] == ['0', '0'], 'Fixed zero weight preserved')
        require(c['terminal_weight'] == state['w'][n-1] == c['variable_intervals']['W']
                and c['terminal_clock'] == state['y'][n-1] == c['variable_intervals']['tau'], 'Original terminal slots')
        existence = resolve(old['existence_source_pointer'], DENSITY)
        require(existence == original_certificate and sha(canonical(existence)) == old['existence_record_sha256'],
                'Resolved exact original existence record')
        require(existence['archive_case'] == name and existence['archive_box_root_retention'] == old['existence_status'] == 'PASS'
                and existence['archive_box_subset_of_original_full_box'] is True, 'Stored existence scope')
        require(response['original_q'] == existence['contraction_upper'] == covector['original_contraction_upper']
                and 0 <= Fraction(response['original_q']) < 1, 'Stored original inner-J contraction bound')
        regularity = resolve(old['M_source_pointer'], DENSITY)
        premise = mixed_theory['inherited_regularity_premises'][name]
        combined = block_integr['combined_cases'][name]
        require(regularity == mixed_integr['case_register'][name]
                and sha(canonical(regularity)) == old['M_regularity_record_sha256'], 'Resolved original M regularity record')
        require(regularity['mixed_Jacobian'] == old['M_regularity_status'] == 'REGULAR_BY_EXACT_SCHUR_FACTORIZATION'
                and regularity['interior_J'] == premise['inner_J'] == 'INHERITED_REGULAR'
                and premise['response_B'] == 'INHERITED_REGULAR' and premise['rank'] == combined['rank'] == 4,
                'Stored M proof premises')
        require(regularity['response_B'] == premise['source'] == combined['certificate'] == old['M_response_certificate'],
                'Stored response-B certificate chain')
        if name in block_norm['cases']:
            b = block_norm['cases'][name]
            require(b['status'] == combined['certificate'] == 'UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM'
                    and 0 <= Fraction(b['r4']) < 1, 'Stored block norm certificate')
        else:
            lo, hi = rational_pair(response['minor_bounds'])
            require((lo > 0 or hi < 0) and response['minor_status'] == 'UNIFORM_RANK_FOUR'
                    and combined['certificate'] == 'ORIGINAL_FIXED_LEIBNIZ_INTERVAL', 'Stored fixed determinant certificate')
        equality = resolve(old['equality_source_pointer'], DENSITY)
        require(equality == density['cases'][name] and sha(canonical(equality)) == old['equality_record_sha256'],
                'Resolved stationary y4=y5 record')
        a, b = (table['cases'][name] for table in density_intervals)
        require(a['polynomials'] == b['polynomials'] and a['variable_order'] == b['variable_order'] == families[key]['variable_order']
                and a['source_final_state_sha256'] == b['source_final_state_sha256'] == state_hash,
                'Stored density intervals and state binding')
        lo, hi = rational_pair(a['polynomials']['K']['interval'])
        require(hi < 0 and a['polynomials']['E']['interval'] == ['0', '0']
                and equality['K_interval'] == a['polynomials']['K']['interval']
                and equality['K_zero_free'] is True and equality['E_exactly_zero_interval'] is True,
                'Stored density equality premises')
        require(equality['delta_conclusion'] == old['equality_status'] == 'DELTA_ZERO_ON_STATIONARY_SET'
                and equality['equal_weights_claimed'] is False, 'Inherited equality scope')
        c_rank = rank['cases'][name]
        ra, rb = (table['cases'][name] for table in rank_intervals)
        require(ra == rb and ra['source_final_state_sha256'] == state_hash, 'Stored entire C witness interval equality')
        require(c_rank['rank_status'] == 'UPPER_BOUND_ONLY_EXACT_RANK_OPEN'
                and c_rank['certified_exact_C_rank'] is None and c_rank['D_q_u_rank_under_inherited_M_regularity'] is None
                and c_rank['global_restricted_rank_upper_bound'] == 6 and c_rank['witness_zero_free'] is False
                and c_rank['equal_weights_assumed_or_tested'] is False, 'Stored exact stationary rank remains open')
        lo, hi = rational_pair(c_rank['witness_interval'])
        require(lo <= 0 <= hi and c_rank['inherited_stationary_equality'] == equality['delta_conclusion']
                and c_rank['inherited_existence_status'] == 'PASS'
                and c_rank['inherited_M_regularity_status'] == regularity['mixed_Jacobian'], 'Stored C source premises')
        cases[name] = {
            'source_final_state_sha256': state_hash, 'source_case_sha256': case_hash,
            'variable_intervals_sha256': interval_hash, 'variable_slots_verified': len(mapping),
            'original_held_parameter_count': len(c['original_held_parameter_intervals']),
            'existence_status': 'PASS', 'existence_record_sha256': old['existence_record_sha256'],
            'existence_source_pointer': 'quellen/dichte/' + old['existence_source_pointer'],
            'M_regularity_status': regularity['mixed_Jacobian'], 'M_regularity_record_sha256': old['M_regularity_record_sha256'],
            'M_source_pointer': 'quellen/dichte/' + old['M_source_pointer'],
            'M_response_certificate': combined['certificate'],
            'stationary_equality': 'y4=y5', 'stationary_equality_status': equality['delta_conclusion'],
            'equality_record_sha256': old['equality_record_sha256'],
            'equality_source_pointer': 'quellen/dichte/' + old['equality_source_pointer'],
            'source_input_pointer': (DEPS / 'Eingabenregister.json').relative_to(SOURCE).as_posix() + '#/cases/' + name,
            'inherited_full_C_rank_status': 'OPEN', 'inherited_exact_C_rank': None,
            'equal_weights_previously_assumed_or_tested': False,
            'original_boxes_held_data_terminal_slots_preserved': True,
        }
    require(inventory(SOURCE) == before, 'Source files changed during read-only audit')
    return {
        'schema': 'native_weight_difference_source_gate_v0_1', 'execution_status': 'PASS',
        'claim_scope': 'Stored bytes, schemas, ancestry, proof-record bindings and execution evidence; no new scientific calculation.',
        'source_directory': 'quellen/c_rang', 'source_files': EXPECTED_SOURCE_FILES,
        'source_manifest_sha256': MANIFEST_SHA256, 'governing_contract_sha256': CONTRACT_SHA256,
        'twelve_contract_pins': pins, 'nested_manifests': manifests, 'inherited_phase_seals': seals,
        'source_files_sha256': {name: row['sha256'] for name, row in before.items()},
        'original_input_pins': pinned_inputs, 'families': families, 'case_order': CASES, 'cases': cases,
        'inherited_existence_cases': 32, 'inherited_M_regular_cases': 32, 'inherited_y4_equals_y5_cases': 32,
        'inherited_stationary_C_ranks_open': 32,
        'inherited_M_certificate_split': dict(Counter(c['M_response_certificate'] for c in cases.values())),
        'source_mutations': 0, 'new_scientific_replays': 0, 'new_polynomial_constructions': 0,
        'new_restrictions': 0, 'new_interval_evaluations': 0, 'new_minor_selections': 0,
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN', 'blockers': [],
    }


def audit_execution_evidence(result):
    """Verify received records; this does not itself repeat a scientific run."""
    evidence = ROOT / 'quellen/ausfuehrung'
    require({p.name for p in evidence.iterdir() if p.is_file()} == set(EXTERNAL_PINS), 'Exactly five external evidence files')
    for name, digest in EXTERNAL_PINS.items():
        require(sha((evidence / name).read_bytes()) == digest, 'External evidence pin: ' + name)
    require((evidence / 'GITHUB_Anschlussvertrag.md').read_bytes() == (SOURCE / 'Anschlussvertrag.md').read_bytes(),
            'Published and inherited next-contract bytes')
    require((evidence / 'GITHUB_SHA256SUMS').read_bytes() == (SOURCE / 'SHA256SUMS').read_bytes(),
            'Published and inherited full-manifest bytes')
    publication = read(evidence / 'GITHUB_SOURCE_BINDING.json')
    current_main = '39ed9c195c6b1da8c4eaccdf5665dbd2e46dcd77'
    merged_science = '1e728481b329ae58b5779ddf211e6e86c881d5da'
    require(publication['retrieved_main'] == current_main, 'Recorded retrieved main commit')
    prs = {r['number']: r for r in publication['pulls']}
    require(set(prs) == {473, 474} and prs[473]['state'] == prs[474]['state'] == 'closed'
            and prs[473]['merged_at'] and prs[474]['merged_at']
            and prs[473]['merge_commit_sha'] == merged_science
            and prs[474]['merge_commit_sha'] == current_main, 'Recorded scientific and website merge chain')
    remote_map = {'Anschlussvertrag.md': 'GITHUB_Anschlussvertrag.md', 'SHA256SUMS': 'GITHUB_SHA256SUMS',
                  'CST_DUST_Vollstaendiger_C_Rang_Validierung.json': 'CST_DUST_Vollstaendiger_C_Rang_Validierung.json',
                  'CST_DUST_Vollstaendiger_C_Rang_Publikation.md': 'CST_DUST_Vollstaendiger_C_Rang_Publikation.md'}
    git_objects = {}
    require(len(publication['files']) == 4, 'Exactly four retrieved published file bindings')
    for row in publication['files']:
        require(row['url'].startswith('https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/' + current_main + '/'),
                'Published file pinned to retrieved main')
        filename = row['url'].rsplit('/', 1)[1]
        require(filename in remote_map and filename not in git_objects, 'Published file identity')
        local_name = remote_map[filename]
        data = (evidence / local_name).read_bytes()
        blob_sha = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        require(blob_sha == row['git_blob_sha'], 'Git object bytes: ' + local_name)
        git_objects[filename] = {'local_name': local_name, 'url': row['url'], 'git_blob_sha': blob_sha,
                                 'sha256': sha(data), 'bytes': len(data)}
    require(set(git_objects) == set(remote_map), 'All four retrieved Git objects verified')

    delivery_path = evidence / 'CST_DUST_Vollstaendiger_C_Rang_Validierung.json'
    delivery = read(delivery_path)
    require(delivery['execution_status'] == 'PASS' and delivery['is_actual_final_execution_evidence'] is True
            and delivery['record_role'] == 'ACTUAL_OBSERVED_FINAL_EXECUTION_EVIDENCE', 'Actual final-evidence role and status')
    require(delivery['package_files'] == 493 and delivery['source_files_preserved'] == 428
            and delivery['final_manifest_sha256'] == MANIFEST_SHA256, 'Actual final-evidence package binding')
    require(delivery['scientific_summary_record_sha256'] == sha((SOURCE / 'Wissenschaftliche_Validierung.json').read_bytes()),
            'Actual final-evidence scientific summary binding')
    require(delivery['final_observer_source'].encode() == (SOURCE / 'abschluss_beobachten.py').read_bytes()
            and sha(delivery['final_observer_source'].encode()) == delivery['final_observer_sha256'], 'Actual observer source identity')
    for name, digest in delivery['phase_seals'].items():
        require(sha((SOURCE / name).read_bytes()) == digest, 'Actual final-evidence phase seal: ' + name)
    require(delivery['stationary_conclusions'] == read(SOURCE / 'Integrationsregister.json')['cases']
            and delivery['stationary_summary'] == {'UPPER_BOUND_ONLY_EXACT_RANK_OPEN': 32},
            'Actual final-evidence scientific conclusion scope')
    observer = delivery['final_observer_sha256']
    replays = delivery['actual_final_replays']
    require(set(replays) == {'original', 'fresh_final_zip'}, 'Both actual final replay roles')
    current = inventory(SOURCE)
    replay_summaries = {}
    for role, record in replays.items():
        require(sha(encoded(record)) == delivery['raw_final_replay_record_sha256'][role], 'Actual raw replay record hash')
        require(record['execution_status'] == 'PASS' and record['exit_code'] == 0 and record['timed_out'] is False
                and record['stderr'] == '' and record['observer_sha256'] == observer, 'Actual replay completion')
        require(record['command'][1:] == ['-B', 'alles_pruefen.py'], 'Actual replay command')
        require(record['stdout_sha256'] == sha(record['stdout'].encode())
                and record['stderr_sha256'] == sha(record['stderr'].encode()), 'Actual replay output digests')
        require(record['snapshot_before'] == record['snapshot_after']
                and record['package_membership_bytes_mtimes_modes_unchanged'] is True, 'Actual within-run immutability')
        require(set(record['snapshot_after']) == set(current), 'Actual replay package membership')
        for name, snapshot in record['snapshot_after'].items():
            require(snapshot['sha256'] == current[name]['sha256'] and snapshot['bytes'] == current[name]['bytes'],
                    'Actual replay matches inherited source bytes: ' + name)
        summary = record['replay_summary']
        require(summary == json.loads(record['stdout']) and summary['execution_status'] == 'PASS'
                and summary['stages_passed'] == 12 and summary['files_unchanged'] == 493
                and summary['copied_source_files_preserved'] == 428 and summary['manifest_sha256'] == MANIFEST_SHA256,
                'Actual replay summary')
        require(len(summary['stages']) == len({x['stage'] for x in summary['stages']}) == 12, 'Actual replay twelve distinct stages')
        for stage in summary['stages']:
            require(stage['exit_code'] == 0 and not stage['stderr']
                    and stage['stdout_sha256'] == sha(stage['stdout'].encode()), 'Actual replay stage outcome/output')
        replay_summaries[role] = {key: record[key] for key in
                                 ('start_utc', 'finish_utc', 'elapsed_seconds', 'exit_code', 'timed_out',
                                  'stdout_sha256', 'observer_sha256')}
        replay_summaries[role].update(stages_passed=12, preserved_files=493,
                                      record_sha256=delivery['raw_final_replay_record_sha256'][role],
                                      inherited_source_bytes_match=True,
                                      membership_bytes_mtimes_modes_preserved_within_recorded_run=True)
    require(replays['original']['stdout'] == replays['fresh_final_zip']['stdout']
            and delivery['final_replay_stdout_byte_identical'] is True
            and delivery['same_final_member_names_and_bytes_across_both_replays'] is True
            and delivery['full_member_metadata_unchanged_within_each_replay'] is True, 'Both recorded final replay conclusions')
    require(delivery['final_replay_stdout_sha256'] == replays['original']['stdout_sha256'], 'Common recorded replay output hash')
    first = {}
    require(len(delivery['observed_first_processes']) == 6, 'Six recorded actual first science processes')
    for name, record in delivery['observed_first_processes'].items():
        require(record == read(SOURCE / name), 'Actual first process identity: ' + name)
        require(record['exit_code'] == 0 and record['execution_status'] == 'PASS' and record['timed_out'] is False
                and record['stderr'] == '' and record['stdout_sha256'] == sha(record['stdout'].encode())
                and record['stderr_sha256'] == sha(record['stderr'].encode()), 'Actual first process outcome/output')
        first[name] = {'sha256': sha((SOURCE / name).read_bytes()), 'exit_code': record['exit_code'],
                       'start_utc': record['start_utc'], 'finish_utc': record['finish_utc']}
    html_name = 'CST_DUST_Vollstaendiger_C_Rang.html'
    require(delivery['deliverable_files'][html_name] == {'bytes': (SOURCE / html_name).stat().st_size,
                                                       'sha256': sha((SOURCE / html_name).read_bytes())},
            'Final delivered HTML source bytes')
    archive = delivery['deliverable_files']['CST_DUST_Vollstaendiger_C_Rang_Reproduktion.zip']
    require(archive == {'bytes': 10564302, 'sha256': '4d160013b36adc28177b69153daca99e0fe1c0f4bab2f2ef1009dd47e22ba0ec'},
            'Recorded original ZIP identity')
    result.update(
        all_copied_source_files=498, external_evidence_pins=EXTERNAL_PINS,
        actual_execution_evidence_sha256=EXTERNAL_PINS['CST_DUST_Vollstaendiger_C_Rang_Validierung.json'],
        actual_final_replays=replay_summaries, actual_first_processes=first,
        original_zip={'sha256': archive['sha256'], 'bytes': archive['bytes'], 'members': 493,
                      'binding': 'RECORDED_ACTUAL_FINAL_ZIP_REPLAY_WITH_MATCHING_MEMBER_BYTES',
                      'archive_reconstructed_by_this_gate': False},
        source_publication={'repository': 'thomasmgfeller/x6-spectral-astrolabium', 'science_pr': 473,
                            'science_merge_commit': merged_science, 'retrieved_main': current_main,
                            'website_pr': 474, 'published_file_git_objects': git_objects,
                            'new_network_requests_by_this_gate': 0,
                            'scope': 'Recorded repository retrieval and matching Git object bytes; no fresh CI or Pages claim.'},
        historical_status_handling='Historical pending/reported-publication fields remain unchanged. Actual final replay records and recorded GitHub publication bindings are verified separately.',
    )


def run():
    before = inventory(ROOT / 'quellen')
    require(len(before) == 498, '493 original files plus five evidence files')
    result = core_source_audit()
    audit_execution_evidence(result)
    require(inventory(ROOT / 'quellen') == before, 'All 498 copied sources changed during read-only audit')
    result['all_copied_source_files_sha256'] = {name: data['sha256'] for name, data in before.items()}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--output', type=Path)
    group.add_argument('--check', action='store_true')
    group.add_argument('--emit-json', action='store_true')
    args = parser.parse_args()
    payload = encoded(run())
    if args.output:
        with args.output.open('xb') as stream:
            stream.write(payload)
    elif args.emit_json:
        sys.stdout.buffer.write(payload)
        return
    else:
        require(payload == (ROOT / 'audit_quellen/Quellenaudit.json').read_bytes(), 'Stored source report differs')
    print(json.dumps({'execution_status': 'PASS', 'mode': 'FIRST_SOURCE_REPORT' if args.output else 'READ_ONLY_CHECK',
                      'source_files': 493, 'cases': 32, 'new_polynomial_constructions': 0,
                      'new_interval_evaluations': 0, 'report_sha256': sha(payload)}, sort_keys=True))


if __name__ == '__main__':
    main()
