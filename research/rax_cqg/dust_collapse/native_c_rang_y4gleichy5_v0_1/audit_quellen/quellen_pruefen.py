#!/usr/bin/env python3
"""Read-only provenance audit. Does not import or run a scientific constructor."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re

CASES = [f'N{n}_{side}_{m}' for n in (25, 26) for side in ('heavy', 'light') for m in range(20, 28)]
MANIFEST = '7f931db32234c549dff7b817d67dc620721e6719e839747b04d62998e456e1a3'
CONTRACT = '3b8ce518a3d0f78b3ec4d8544afbef62e14ffbf11eee77e77d0dd21d21c8a98c'
DELIVERY = '164c20bfafab0b049743da00e8d42e8a356649be8afcf4a179e9289a63cf54fb'
ZIP_SHA = '2a775d51ce70505a30ee487c3556e3076b3bc7322988cadd90efe6f55d6494b1'
ROOT = Path(__file__).resolve().parents[1]
EXTERNAL_PINS = {
    'CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Validierung.json': DELIVERY,
    'Original_Replay.json': '0f26b9ae8437af6d294e4afee654c7df08c01d50456c7029a02a542d057378ef',
    'ZIP_Replay.json': '80104f9af85e0f493957711ed242eeac94758ded79fb18385592d4315abadfa5',
    'GITHUB_PUBLICATION_EVIDENCE.json': '2c49b555869e8ce6ac9dfb1821ce66968ca61a3ca9d8372abf725b138197807c',
    'PUBLIC_HTML_VERIFICATION.json': '75088ea79cbc68093677aa5f3ea9d64fd47753fb34ab447900dc5e607b2590a4',
}
COMMIT = '93806d1969d8bcfeff94dd0a6914e65a9011805e'
TREE = 'ae1322036364a052f3d0838b22b803a6e3dd0350'


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def read(path):
    return json.loads(path.read_bytes())


def snapshot(root):
    result = {}
    for p in sorted(root.rglob('*')):
        require(not p.is_symlink(), 'Symlink: ' + str(p))
        if p.is_file():
            s = p.stat()
            result[p.relative_to(root).as_posix()] = {'sha256': sha(p.read_bytes()), 'bytes': s.st_size,
                                                    'mtime_ns': s.st_mtime_ns, 'mode': s.st_mode}
    return result


def manifest_check(path):
    entries = {}
    for line in path.read_text().splitlines():
        digest, rel = line.split('  ', 1)
        require(re.fullmatch('[0-9a-f]{64}', digest) is not None, 'Bad manifest digest')
        require(rel not in entries and not Path(rel).is_absolute() and '..' not in Path(rel).parts,
                'Bad manifest path')
        p = path.parent / rel
        require(p.is_file() and sha(p.read_bytes()) == digest, 'Manifest hash: ' + str(p))
        entries[rel] = digest
    actual = {p.relative_to(path.parent).as_posix() for p in path.parent.rglob('*') if p.is_file()}
    require(actual == set(entries) | {'SHA256SUMS'}, 'Manifest exact membership: ' + str(path))
    return {'entries': len(entries), 'files': len(actual), 'sha256': sha(path.read_bytes())}


def pair(value):
    require(isinstance(value, list) and len(value) == 2 and all(isinstance(x, str) for x in value), 'Interval schema')
    a, b = map(Fraction, value)
    require(a <= b and list(map(str, (a, b))) == value, 'Interval canonicality')
    return a, b


def audit_sources(source, delivery_path, original_replay_path, zip_replay_path):
    before = snapshot(source)
    require(len(before) == 423, '423 source files')
    require(before['SHA256SUMS']['sha256'] == MANIFEST, 'Final source manifest pin')
    require(before['Anschlussvertrag.md']['sha256'] == CONTRACT, 'Governing contract pin')
    manifests = {p.relative_to(source).as_posix(): manifest_check(p) for p in sorted(source.rglob('SHA256SUMS'))}
    require(len(manifests) == 9, 'Nine complete source manifests')
    pins = dict(re.findall(r'^\| `([^`]+)` \| `([0-9a-f]{64})` \|$', (source / 'Anschlussvertrag.md').read_text(), re.M))
    require(len(pins) == 11, 'Exactly eleven contract pins')
    for rel, digest in pins.items():
        require(before[rel]['sha256'] == digest, 'Contract pin: ' + rel)
    seals = {}
    for rel in ('Planversiegelung.json', 'Symbol_Erstversiegelung.json', 'Symbolversiegelung.json', 'Intervall_Erstversiegelung.json'):
        seal = read(source / rel)
        for path, digest in seal['files'].items():
            require(before[path]['sha256'] == digest, 'Phase seal pin: ' + rel + '/' + path)
        seals[rel] = {'sha256': before[rel]['sha256'], 'members': len(seal['files']), 'sealed_utc': seal['sealed_utc']}
    depbase = source / 'quellen/delta45/quellen/faktorzeugen/quellen/vorstudie'
    input_path = depbase / 'Eingabenregister.json'
    inputs = read(input_path)
    dependency = read(depbase / 'Abhaengigkeitsregister.json')
    mixed = read(depbase / 'quellen/vorstudie/Gemischte_Karte_Register.json')
    old_audit = read(source / 'audit_quellen/Quellenaudit.json')
    symbols = [read(source / p) for p in ('Symbolregister.json', 'audit_unabhaengig/Symbolregister.json')]
    intervals = [read(source / p) for p in ('Intervallregister.json', 'audit_unabhaengig/Intervallregister.json')]
    comparison = read(source / 'Symbolvergleich.json')
    integration = read(source / 'Integrationsregister.json')
    require(dependency['execution_status'] == 'PASS' and dependency['direct_derivative_comparisons'] == 396,
            'Stored original derivative comparison record')
    require(dependency['source_mixed_register_sha256'] == sha((depbase / 'quellen/vorstudie/Gemischte_Karte_Register.json').read_bytes()),
            'Original derivative source pin')
    require(dependency['families_sha256'] == sha((json.dumps(dependency['families'], ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode()), 'Dependency family hash')
    require(comparison['execution_status'] == integration['execution_status'] == 'PASS'
            and comparison['differences'] == integration['differences'] == 0, 'Density comparison records')
    for item in (inputs, old_audit, *intervals, integration):
        require(item['case_order'] == CASES and set(item['cases']) == set(CASES), 'All 32 ordered cases')
    raw = {}
    source_pins = {}
    for role, record in inputs['source_pins'].items():
        path = depbase / record['relative_to_study']
        data = path.read_bytes()
        require(len(data) == record['bytes'] and sha(data) == record['sha256'], 'Input pin: ' + role)
        source_pins[role] = {'relative_to_density': path.relative_to(source).as_posix(), 'sha256': sha(data), 'bytes': len(data)}
        if role in ('covector_register', 'response_register', 'original_certificates'):
            raw[role] = json.loads(data)
    require(raw['response_register']['source_covector_register_sha256'] == source_pins['covector_register']['sha256'], 'Response/covector pin')
    require(raw['response_register']['source_original_certificates_sha256'] == source_pins['original_certificates']['sha256'], 'Response/certificate pin')
    mixedbase = depbase / 'quellen/vorstudie'
    m_integr = read(mixedbase / 'Integrationsregister.json')
    m_theory = read(mixedbase / 'audit_theorie/Theorieregister.json')
    b_integr = read(mixedbase / 'quellen/vorstudie/Integrationsregister.json')
    blocknorm = read(mixedbase / 'quellen/vorstudie/Blocknormregister.json')
    require(all(x['execution_status'] == 'PASS' for x in (m_integr, m_theory, b_integr, blocknorm)), 'Stored M regularity records')
    require(m_integr['identities']['determinant'] == 'det(G_u)=det(J)*det(B)' and m_integr['locally_regular_mixed_charts'] == 32,
            'Stored Schur factorization and regularity count')
    require(b_integr['combined_rank_counts'] == {'OPEN': 0, 'UNIFORM_RANK_FOUR': 32}, 'Stored B regularity count')
    for rel, digest in m_integr['input_sha256'].items():
        require(sha((mixedbase / rel).read_bytes()) == digest, 'Mixed regularity input pin: ' + rel)
    families = {}
    for family, expected_shape, count in [('N25', [32, 6], 46), ('N26', [34, 6], 48)]:
        c = dependency['families'][family]['C']
        names = sorted(inputs['family_variable_maps'][family]['active_variable_to_source_slot'])
        require(len(names) == count and c['shape'] == expected_shape and len(c['entries']) == expected_shape[0], 'C shape and variables')
        require(c['column_labels'] == dependency['families'][family]['q'] == ['w7', 'w8', 'w9', 'w10', 'tau', 'W'], 'Original q order')
        require(c['row_labels'] == mixed['families'][family]['row_labels'], 'C row labels')
        gc = mixed['families'][family]['polynomials']['G_c']
        indices = [gc['column_labels'].index(name) for name in c['column_labels']]
        for i, row in enumerate(c['entries']):
            require(len(row) == 6, 'C row width')
            for j, cell in enumerate(row):
                require(cell == gc['entries'][i][indices[j]], 'Stored original C/G_c byte structure equality')
                monomials = []
                for term in cell:
                    require(set(term) == {'coefficient', 'powers'} and str(Fraction(term['coefficient'])) == term['coefficient']
                            and Fraction(term['coefficient']) != 0, 'C coefficient schema')
                    variables = [name for name, power in term['powers']]
                    require(variables == sorted(set(variables)) and set(variables) <= set(names), 'C variable schema')
                    require(all(type(power) is int and power > 0 for name, power in term['powers']), 'C exponent schema')
                    monomials.append(canonical(term['powers']))
                require(len(monomials) == len(set(monomials)), 'C duplicate original monomial')
        for sym in symbols:
            f = sym['families'][family]
            require(f['variable_order'] == names and f['polynomials']['E'] == [], 'Inherited density symbol structure')
            require(all(f['identities'].values()), 'Inherited density identity flags')
        require(symbols[0]['families'][family]['polynomials'] == symbols[1]['families'][family]['polynomials'], 'Density complete symbol equality')
        families[family] = {'shape': c['shape'], 'column_labels': c['column_labels'], 'row_labels': c['row_labels'],
                            'variable_order': names, 'active_variable_count': count,
                            'original_C_sha256': sha(canonical(c)), 'C_matches_original_G_c_columns': True,
                            'active_variable_to_original_slot': inputs['family_variable_maps'][family]['active_variable_to_source_slot'],
                            'fixed_zero_weight_sites': mixed['families'][family]['fixed_zero_weight_sites'],
                            'original_free_generic_rank': dependency['summaries'][family]['generic_rank']}
    cases = {}
    for name in CASES:
        source_case = inputs['cases'][name]
        old = old_audit['cases'][name]
        state = source_case['final_state']
        statehash = sha(canonical(state))
        family = name.split('_')[0]
        n = int(family[1:])
        covector = raw['covector_register']['cases'][name]
        response = raw['response_register']['cases'][name]
        cert = raw['original_certificates']['replayed_archived_certificates'][name]
        require(state == covector['final_state'], 'Original final state object equality')
        require(statehash == source_case['final_state_sha256'] == source_case['source_final_state_sha256']
                == covector['final_state_sha256'] == response['source_final_state_sha256']
                == old['source_final_state_sha256'] == integration['cases'][name]['source_final_state_sha256'], 'State hash chain: ' + name)
        require(source_case['full_source_case_sha256'] == sha(canonical(covector)) == response['source_case_sha256'] == old['source_case_sha256'],
                'Original full source case hash: ' + name)
        require(sha(canonical(source_case['variable_intervals'])) == source_case['variable_intervals_sha256'] == old['variable_intervals_sha256'], 'Variable interval hash')
        mapping = source_case['variable_to_state_slot']
        require(mapping == families[family]['active_variable_to_original_slot'] and set(source_case['variable_intervals']) == set(mapping), 'All active original slots')
        for variable, (kind, slot) in mapping.items():
            require(source_case['variable_intervals'][variable] == state[kind][slot], 'Unchanged variable interval slot')
            pair(state[kind][slot])
        for variable, value in source_case['original_held_parameter_intervals'].items():
            require(value == source_case['variable_intervals'][variable], 'Original held parameter')
        for site in families[family]['fixed_zero_weight_sites']:
            require(state['w'][site] == ['0', '0'] == source_case['fixed_zero_weight_intervals']['w'+str(site)], 'Original zero weight')
        require(source_case['terminal_weight'] == state['w'][n-1] == source_case['variable_intervals']['W']
                and source_case['terminal_clock'] == state['y'][n-1] == source_case['variable_intervals']['tau'], 'Terminal slots')
        require(cert['archive_box_root_retention'] == old['inherited_existence_status'] == integration['cases'][name]['inherited_existence_status'] == 'PASS', 'Stored existence chain')
        require(cert['archive_box_subset_of_original_full_box'] is True and cert['proof_status'] == old['inherited_existence_scope'], 'Stored existence scope')
        require(sha(canonical(cert)) == old['inherited_existence_record_sha256'], 'Existence record hash')
        require(response['original_q'] == cert['contraction_upper'] == covector['original_contraction_upper'] == old['inherited_M_inner_J_original_q']
                and 0 <= Fraction(response['original_q']) < 1, 'Inherited inner J bound')
        regular = m_integr['case_register'][name]
        premise = m_theory['inherited_regularity_premises'][name]
        combined = b_integr['combined_cases'][name]
        require(regular['interior_J'] == premise['inner_J'] == 'INHERITED_REGULAR' and premise['response_B'] == 'INHERITED_REGULAR'
                and premise['rank'] == combined['rank'] == 4, 'Stored independent M premises')
        require(regular['response_B'] == premise['source'] == combined['certificate'] == old['inherited_M_response_B_certificate'], 'Stored B certificate chain')
        require(sha(canonical(regular)) == old['inherited_M_regularity_record_sha256'], 'M record hash')
        require(regular['mixed_Jacobian'] == old['inherited_M_regularity_status'] == integration['cases'][name]['inherited_M_regularity_status']
                == 'REGULAR_BY_EXACT_SCHUR_FACTORIZATION', 'M status')
        if name in blocknorm['cases']:
            bound = blocknorm['cases'][name]
            require(bound['status'] == combined['certificate'] == 'UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM'
                    and 0 <= Fraction(bound['r4']) < 1, 'Stored block norm bound')
        else:
            lo, hi = pair(response['minor_bounds'])
            require((hi < 0 or lo > 0) and response['minor_status'] == 'UNIFORM_RANK_FOUR'
                    and combined['certificate'] == 'ORIGINAL_FIXED_LEIBNIZ_INTERVAL', 'Stored determinant bound')
        a, b = (item['cases'][name] for item in intervals)
        require(a['source_final_state_sha256'] == b['source_final_state_sha256'] == statehash, 'Density-state hash chain')
        require(a['variable_order'] == b['variable_order'] == families[family]['variable_order'], 'Density variable order')
        require(a['polynomials'] == b['polynomials'], 'Stored complete K/E records agree')
        klo, khi = pair(a['polynomials']['K']['interval'])
        require(khi < 0 and a['polynomials']['E']['interval'] == ['0', '0'], 'Stored density K/E enclosure signs')
        conclusion = integration['cases'][name]
        require(conclusion['K_interval'] == a['polynomials']['K']['interval'] and conclusion['K_zero_free'] is True
                and conclusion['E_exactly_zero_interval'] is True and conclusion['E_interval'] == ['0', '0'], 'Stored logical premises')
        require(conclusion['delta_conclusion'] == 'DELTA_ZERO_ON_STATIONARY_SET' and conclusion['rank_status'] == 'OPEN'
                and conclusion['C_rank'] is None and not conclusion['equal_weights_claimed'], 'Inherited conclusion scope')
        cases[name] = {'source_final_state_sha256': statehash, 'source_case_sha256': sha(canonical(covector)),
                       'variable_intervals_sha256': source_case['variable_intervals_sha256'], 'original_slots_verified': len(mapping),
                       'source_input_pointer': input_path.relative_to(source).as_posix()+'#/cases/'+name,
                       'existence_status': 'PASS', 'existence_record_sha256': old['inherited_existence_record_sha256'],
                       'existence_source_pointer': 'quellen/delta45/'+old['inherited_existence_source_pointer'],
                       'M_regularity_status': regular['mixed_Jacobian'], 'M_regularity_record_sha256': old['inherited_M_regularity_record_sha256'],
                       'M_source_pointer': 'quellen/delta45/'+old['inherited_M_regularity_source_pointer'],
                       'M_response_certificate': combined['certificate'],
                       'stationary_equality': 'y4=y5', 'equality_status': conclusion['delta_conclusion'],
                       'equality_source_pointer': 'Integrationsregister.json#/cases/'+name,
                       'equality_record_sha256': sha(canonical(conclusion)), 'full_C_rank_status': 'OPEN',
                       'original_held_parameters_preserved': len(source_case['original_held_parameter_intervals']),
                       'terminal_slots_and_zero_weights': 'PASS_UNCHANGED'}
    delivery_raw = delivery_path.read_bytes()
    require(sha(delivery_raw) == DELIVERY, 'Actual final execution evidence pin')
    delivery = json.loads(delivery_raw)
    require(delivery['execution_status'] == 'PASS' and delivery['is_actual_final_execution_evidence'] is True, 'Actual evidence role')
    require(delivery['package']['manifest_sha256'] == MANIFEST and delivery['package']['files'] == 423,
            'Actual evidence package binding')
    for rel, digest in delivery['frozen_record_sha256'].items():
        require(before[rel]['sha256'] == digest, 'Actual frozen record: ' + rel)
    observer_sha = sha(delivery['observer_source'].encode())
    require(observer_sha == before['abschluss_beobachten.py']['sha256'], 'Actual observer code identity')
    replay_summaries = {}
    for role, path in [('original_final_replay', original_replay_path), ('fresh_zip_final_replay', zip_replay_path)]:
        record = read(path)
        require(record == delivery[role], 'External actual record equality: ' + role)
        require(record['execution_status'] == 'PASS' and record['exit_code'] == 0 and record['timed_out'] is False
                and record['stderr'] == '', 'Actual replay outcome')
        require(record['observer_sha256'] == observer_sha and record['command'][1:] == ['-B', 'alles_pruefen.py'], 'Actual command/observer')
        require(record['stdout_sha256'] == sha(record['stdout'].encode()) and record['stderr_sha256'] == sha(record['stderr'].encode()), 'Actual output digest')
        require(record['snapshot_before'] == record['snapshot_after'] and record['package_membership_bytes_mtimes_modes_unchanged'] is True, 'Actual read-only snapshots')
        require(set(record['snapshot_after']) == set(before), 'Actual replay exact membership')
        for rel, info in before.items():
            old = record['snapshot_after'][rel]
            require(old['sha256'] == info['sha256'] and old['bytes'] == info['bytes'], 'Actual replay current bytes')
        summary = record['replay_summary']
        require(summary == json.loads(record['stdout']) and summary['execution_status'] == 'PASS' and summary['stages_passed'] == 12
                and summary['files_unchanged'] == 423 and summary['source_files_preserved'] == 369 and summary['manifest_sha256'] == MANIFEST, 'Actual replay summary')
        require(len(summary['stages']) == 12 and len({x['stage'] for x in summary['stages']}) == 12, 'Actual stage membership')
        for stage in summary['stages']:
            require(stage['exit_code'] == 0 and not stage['stderr'] and stage['stdout_sha256'] == sha(stage['stdout'].encode()), 'Actual stage outcome/output')
        replay_summaries[role] = {key: record[key] for key in ('start_utc', 'finish_utc', 'elapsed_seconds', 'exit_code', 'timed_out', 'stdout_sha256', 'observer_sha256')}
        replay_summaries[role].update(stages_passed=12, preserved_files=423, record_sha256=sha(path.read_bytes()),
                                      source_membership_and_bytes_match=True, within_run_membership_bytes_mtimes_modes_preserved=True)
    require(delivery['original_final_replay']['stdout'] == delivery['fresh_zip_final_replay']['stdout']
            and delivery['final_stdout_byte_identical'] is True and delivery['final_package_unchanged_each_replay'] is True, 'Both actual replay outputs')
    first = {}
    for name, record in delivery['actual_first_processes'].items():
        require(record == read(source / 'prozesse' / name), 'First-process immutable record')
        require(record['exit_code'] == 0 and not record['timed_out'] and not record['stderr']
                and record['stdout_sha256'] == sha(record['stdout'].encode()) and record['stderr_sha256'] == sha(record['stderr'].encode()), 'First-process evidence')
        first[name] = {'sha256': before['prozesse/'+name]['sha256'], 'exit_code': record['exit_code'], 'start_utc': record['start_utc'], 'finish_utc': record['finish_utc']}
    require(len(first) == 6, 'Six actual first processes')
    require(delivery['package']['zip_sha256'] == ZIP_SHA and delivery['package']['zip_bytes'] == 6951810, 'Original ZIP identity in actual evidence')
    require(delivery['fresh_zip_member_comparison'] == {'all_member_bytes_equal_original': True, 'files': 423, 'status': 'PASS', 'zip_sha256': ZIP_SHA}, 'Actual fresh-ZIP member comparison')
    require(snapshot(source) == before, 'Source membership, bytes, mtimes or modes changed during audit')
    return {'schema': 'full_C_rank_prelaunch_source_audit_v0_1', 'execution_status': 'PASS',
            'claim_scope': 'Stored source, schema, ancestry, old proof-record and actual execution-record verification only.',
            'source_files': 423, 'source_manifest_sha256': MANIFEST, 'governing_contract_sha256': CONTRACT,
            'eleven_contract_pins': pins, 'nested_manifests': manifests, 'inherited_phase_seals': seals,
            'source_files_sha256': {p: x['sha256'] for p, x in before.items()}, 'original_input_pins': source_pins,
            'families': families, 'case_order': CASES, 'cases': cases,
            'inherited_existence_cases': 32, 'inherited_M_regular_cases': 32, 'inherited_y4_equals_y5_cases': 32,
            'inherited_M_certificate_split': dict(Counter(x['M_response_certificate'] for x in cases.values())),
            'actual_execution_evidence_sha256': DELIVERY, 'actual_final_replays': replay_summaries,
            'actual_first_processes': first, 'original_zip': {'sha256': ZIP_SHA, 'bytes': 6951810, 'members': 423, 'binding': 'STORED_ACTUAL_FINAL_ZIP_EXECUTION_AND_MEMBER_COMPARISON', 'new_archive_reconstruction': False},
            'source_mutations': 0, 'new_scientific_replays': 0, 'new_polynomial_constructions': 0,
            'new_restrictions': 0, 'new_eliminations': 0, 'new_interval_evaluations': 0, 'new_minor_selections': 0,
            'historical_status_handling': 'Frozen density report/reference pending-publication fields are historical. Actual execution records are separate and verified. No source status is rewritten.',
            'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN', 'blockers': []}


def run():
    evidence = ROOT / 'quellen/ausfuehrung'
    source = ROOT / 'quellen/dichte'
    all_before = snapshot(ROOT / 'quellen')
    require(len(all_before) == 428, 'Exactly 423 original source files plus five evidence files')
    require({p.name for p in evidence.iterdir() if p.is_file()} == set(EXTERNAL_PINS), 'Five evidence members')
    for name, digest in EXTERNAL_PINS.items():
        require(sha((evidence / name).read_bytes()) == digest, 'Evidence pin: '+name)
    result = audit_sources(source, evidence / 'CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit_Validierung.json',
                           evidence / 'Original_Replay.json', evidence / 'ZIP_Replay.json')
    publication = read(evidence / 'GITHUB_PUBLICATION_EVIDENCE.json')
    public_html = read(evidence / 'PUBLIC_HTML_VERIFICATION.json')
    require(publication['status'] == 'COMPLETE_MAIN_MERGED_ALL_CHECKS_PASS_PAGES_LIVE'
            and publication['repository'] == 'thomasmgfeller/x6-spectral-astrolabium', 'Publication record status/repository')
    require(publication['merge']['merged'] is True and publication['merge']['sha'] == publication['main_verified']
            == publication['final_main_verified'] == publication['merge_commit']['sha'] == COMMIT, 'Published commit chain')
    require(publication['audited_tree'] == publication['github_tree'] == publication['merge_commit']['tree'] == TREE
            and publication['tree_match'] is True, 'Published audited tree chain')
    require(publication['pr']['number'] == publication['pr_merged']['number'] == 472, 'Published PR number')
    require(len(publication['premerge_checks']) == 14 and len(publication['premerge_workflows']) == 9
            and len(publication['postmerge_workflows']) == 8, 'Published CI counts')
    for group in ['premerge_checks', 'premerge_workflows', 'postmerge_workflows']:
        for item in publication[group]:
            require(item['status'] == 'completed' and item['conclusion'] == 'success', 'Recorded CI pass')
            expected = COMMIT if group == 'postmerge_workflows' else publication['remote_commit']
            require(item['head_sha'] == expected, 'Recorded CI exact commit')
    html = source / 'CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit.html'
    require(public_html == publication['public_html'] and public_html['status'] == 200
            and public_html['sha256'] == public_html['expected_sha256'] == sha(html.read_bytes())
            and public_html['bytes'] == public_html['expected_bytes'] == html.stat().st_size, 'Recorded public HTML byte identity')
    require(snapshot(ROOT / 'quellen') == all_before, 'All 428 copied sources unchanged during audit')
    result['schema'] = 'native_C_rank_y4equalsy5_source_gate_v0_1'
    result['source_directory'] = 'quellen/dichte'
    result['all_copied_source_files'] = 428
    result['external_evidence_pins'] = EXTERNAL_PINS
    result['source_publication'] = {'repository': publication['repository'], 'pr': 472, 'merge_commit': COMMIT, 'tree': TREE,
                                    'recorded_premerge_checks': 14, 'recorded_postmerge_workflows_including_pages': 8,
                                    'recorded_public_HTML_bytes_and_hash': 'PASS', 'new_network_requests_by_this_gate': 0}
    result['all_copied_source_files_sha256'] = {p: value['sha256'] for p, value in all_before.items()}
    return result


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)+'\n').encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--output', type=Path)
    group.add_argument('--check', action='store_true')
    group.add_argument('--emit-json', action='store_true')
    args = parser.parse_args()
    result = run()
    raw = encoded(result)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_bytes(raw)
    elif args.emit_json:
        import sys
        sys.stdout.buffer.write(raw)
        return
    else:
        require(raw == (ROOT / 'audit_quellen/Quellenaudit.json').read_bytes(), 'Stored source gate report differs')
    print(json.dumps({'execution_status': 'PASS', 'mode': 'WRITE_SOURCE_REPORT' if args.output else 'READ_ONLY_CHECK',
                      'source_files': 423, 'all_copied_sources': 428, 'cases': 32,
                      'inherited_existence_cases': 32, 'inherited_M_regular_cases': 32, 'inherited_stationary_equality_cases': 32,
                      'new_scientific_replays': 0, 'new_polynomial_constructions': 0, 'new_interval_evaluations': 0,
                      'source_gate_report_sha256': sha(raw)}, sort_keys=True))


if __name__ == '__main__':
    main()
