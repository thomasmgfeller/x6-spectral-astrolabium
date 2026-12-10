#!/usr/bin/env python3
"""Read-only input gate: provenance and existing records, no new mathematics.

No density sum/difference, division, K/E construction or box evaluation is
performed. --emit-json only writes the deterministic report to stdout.
Default and --check compare it with the already stored Quellenaudit.json.
"""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'quellen/delta45'
COMMIT = 'bf51cabad93f304cd58778ef061b40206838c30c'
TREE = '6bd7eed3f65303ae6e36d7a6b167b8033bcbdff2'
MANIFEST = '797f12b520411c21007689b10c2b2c22bfe4f63d00f12535e27565d2ab4c4920'
CONTRACT = 'b49dff77c76c5911119108b66d298007ab2c72a881b9f225f34a1132880f07ba'
OLD_GATE = '57c08113134b7572988ce8d0d453c05a66cce08f3edf70b1a63b7de9b65a9683'
PINS = {
    'quellen/faktorzeugen/Anschlussvertrag.md': '8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d',
    'quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json': '56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881',
    'quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json': '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
    'quellen/faktorzeugen/Faktor_Intervallregister.json': 'c6f298a7201ebc7fb5114b319e25096a1394edf09b7b39d7248547c6cc6245f6',
    'Symbolregister.json': '07c08ea7675159f63c9631b5ba94d69b2059dd71119e23872aeb764bb8a840cf',
    'audit_unabhaengig/Symbolregister.json': '7cd2a31cf305f416e0a4323897267c3c707f1db921b9f8eb710975cbc1827740',
    'Symbolvergleich.json': 'f4681600e59a1836b3eba7f0bb19d3c8e1cb45f2454574736620cf208f9b32a4',
    'Intervallregister.json': 'd08e02a53ccc64232d1651d0b5046ec687d0321dcdb016abe2f41eac4b9bffc7',
    'audit_unabhaengig/Intervallregister.json': '037454d067897362edb96c3e2b097524f29bb21118372be94218289e954fc958',
    'Integrationsregister.json': '1f5bb94bb19bc0c179cd7289f934fa3616c09e8af8e420f3aa8a870a9bfb9b61',
}
EVIDENCE_PINS = {
    'Vorstudie_Validierung.json': '97f8de21d2a3c7c79c1b18ad772c6a92df8b1a83938184db19fac71f74d79803',
    'belege/PR471_MAIN_QUELLEN.json': '257a55ec5ba2385cc93c4b46119aaa18400c1e77b727b3cc44cc544739c29753',
    'belege/PR471_MERGE_VERIFIED.json': 'd52ccd093e698441c5e54b9edda742e70215f2ec8f9204f74b99a1814373a2e7',
    'belege/PR471_PUBLICATION_COMPLETE.json': '2d2c759845d2b3186d96313e4b825bf80a3b2c15c83b1b7b2600834239412cf2',
}
CASES = [f'N{n}_{side}_{m}' for n in (25, 26)
         for side in ('heavy', 'light') for m in range(20, 28)]
STAGES = [
    'source_audit', 'complete_inherited_factor_study',
    'primary_synthetic_controls', 'independent_synthetic_controls',
    'logical_rule_synthetic_controls', 'primary_symbolic_replay',
    'independent_symbolic_replay', 'complete_symbolic_comparison',
    'primary_interval_replay', 'independent_interval_replay',
    'complete_interval_comparison_and_logical_classification',
    'report_reproduction',
]
MIXED_REL = 'quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie'
INPUT_REL = 'quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json'


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(',', ':')).encode()


def rendered(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2)
            + '\n').encode()


def read(path):
    return json.loads(path.read_bytes())


def snapshot(root):
    result = {}
    for p in sorted(root.rglob('*')):
        require(not p.is_symlink(), f'Symlink: {p}')
        if p.is_file():
            s = p.stat()
            result[p.relative_to(root).as_posix()] = {
                'sha256': sha(p.read_bytes()), 'bytes': s.st_size,
                'mtime_ns': s.st_mtime_ns, 'mode': s.st_mode}
    return result


def manifest_check(path):
    root = path.parent
    rows = {}
    for line in path.read_text().splitlines():
        digest, rel = line.split('  ', 1)
        require(len(digest) == 64 and all(c in '0123456789abcdef' for c in digest),
                'Invalid digest')
        require(rel not in rows and not Path(rel).is_absolute()
                and '..' not in Path(rel).parts, 'Invalid manifest path')
        require((root / rel).is_file()
                and sha((root / rel).read_bytes()) == digest, f'Manifest: {rel}')
        rows[rel] = digest
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    require(actual == set(rows) | {'SHA256SUMS'}, 'Manifest membership')
    return {'entries': len(rows), 'files_including_manifest': len(actual),
            'sha256': sha(path.read_bytes())}


def pair(value, label):
    require(isinstance(value, list) and len(value) == 2
            and all(isinstance(v, str) for v in value), f'Interval schema: {label}')
    a, b = map(Fraction, value)
    require(a <= b and [str(a), str(b)] == value, f'Interval canonicality: {label}')
    return a, b


def check_publication(before):
    for rel, digest in EVIDENCE_PINS.items():
        require(sha((HERE / rel).read_bytes()) == digest, f'External evidence pin: {rel}')
    receipt = read(HERE / 'belege/PR471_MAIN_QUELLEN.json')
    merge = read(HERE / 'belege/PR471_MERGE_VERIFIED.json')
    complete = read(HERE / 'belege/PR471_PUBLICATION_COMPLETE.json')
    require(receipt['commit'] == merge['pr']['merge_commit_sha']
            == merge['merge']['sha'] == complete['main'] == complete['merge']['sha']
            == COMMIT, 'Published commit chain')
    require(receipt['tree'] == merge['auditedTree'] == complete['tree'] == TREE,
            'Published tree chain')
    require(receipt['pr'] == merge['pr']['number'] == 471
            and merge['pr']['merged'] and merge['merge']['merged']
            and complete['merge']['merged'], 'Published PR merge evidence')
    require(set(receipt['files']) == set(before) and receipt['source_members'] == 369,
            'Published source membership')
    for rel, record in receipt['files'].items():
        raw = (SOURCE / rel).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        require(record['sha256'] == before[rel]['sha256']
                and record['bytes'] == len(raw) and record['git_mode'] == '100644'
                and record['git_blob_sha'] == blob, f'Published source blob: {rel}')
    return receipt


def check_actual_replays(before, receipt):
    delivery = read(HERE / 'Vorstudie_Validierung.json')
    require(delivery['execution_status'] == 'PASS'
            and delivery['record_role'] == 'ACTUAL_OBSERVED_FINAL_REPLAYS_AND_DELIVERY_INTEGRITY',
            'Actual delivery evidence role')
    require(delivery['manifest_sha256'] == MANIFEST
            and delivery['next_contract_sha256'] == CONTRACT, 'Actual evidence source pins')
    evpath = 'research/rax_cqg/dust_collapse/reports/CST_DUST_Stationaere_Differenzgleichung_Validierung.json'
    evraw = (HERE / 'Vorstudie_Validierung.json').read_bytes()
    require(receipt['separate_published_evidence'][evpath]['sha256'] == sha(evraw),
            'Published external evidence bytes')
    require(delivery['original_and_fresh_zip_stdout_byte_equal'] is True
            and delivery['archive_crc_and_all_member_bytes_verified'] is True,
            'Stored delivery comparisons')
    observersha = sha(delivery['observer_source'].encode())
    summaries = {}
    for role in ('original_replay', 'fresh_zip_replay'):
        record = delivery[role]
        require(record['execution_status'] == 'PASS' and record['exit_code'] == 0
                and record['timed_out'] is False and record['stderr'] == '',
                f'Observed replay status: {role}')
        require(record['command'][1:] == ['-B', 'alles_pruefen.py'], 'Observed default command')
        require(record['observer_sha256'] == observersha, 'Actual observer code hash')
        require(record['stdout_sha256'] == sha(record['stdout'].encode())
                and record['stderr_sha256'] == sha(record['stderr'].encode()), 'Actual output hash')
        require(record['snapshot_before'] == record['snapshot_after']
                and record['package_membership_bytes_mtimes_modes_unchanged'] is True,
                'Observed read-only replay')
        require(set(record['snapshot_after']) == set(before), 'Observed package members')
        for rel, entry in before.items():
            prior = record['snapshot_after'][rel]
            require(prior['sha256'] == entry['sha256'] and prior['bytes'] == entry['bytes'],
                    f'Observed package bytes: {rel}')
        summary = record['replay_summary']
        require(json.loads(record['stdout']) == summary, 'Actual stdout/summary identity')
        require(summary['execution_status'] == 'PASS' and summary['stages_passed'] == 12
                and summary['files_unchanged'] == 369 and summary['source_files_preserved'] == 310
                and summary['manifest_sha256'] == MANIFEST, 'Actual replay counters')
        require([s['stage'] for s in summary['stages']] == STAGES, 'Actual replay stage order')
        for stage in summary['stages']:
            require(stage['exit_code'] == 0 and not stage['stderr']
                    and stage['stdout_sha256'] == sha(stage['stdout'].encode()),
                    'Actual recorded stage outcome')
        summaries[role] = {key: record[key] for key in
                           ('start_utc', 'finish_utc', 'elapsed_seconds', 'exit_code',
                            'timed_out', 'stdout_sha256', 'observer_sha256')}
        summaries[role].update(stages_passed=12, preserved_files=369,
                               membership_bytes_mtimes_modes_preserved=True)
    require(delivery['original_replay']['stdout'] == delivery['fresh_zip_replay']['stdout'],
            'Both actual stdout bytes')
    for name, record in delivery['actual_first_runs'].items():
        require(record == read(SOURCE / 'Erstlaeufe' / (name + '.json')),
                f'Embedded historical first-run record: {name}')
    html = SOURCE / 'CST_DUST_Stationaere_Differenzgleichung.html'
    require(delivery['delivered_artifacts'][html.name]
            == {'bytes': html.stat().st_size, 'sha256': sha(html.read_bytes())}, 'Delivered HTML')
    zipname = 'CST_DUST_Stationaere_Differenzgleichung_Reproduktion.zip'
    ziprecord = receipt['separate_published_evidence']['research/rax_cqg/dust_collapse/packages/' + zipname]
    require(delivery['delivered_artifacts'][zipname]
            == {key: ziprecord[key] for key in ('bytes', 'sha256')}, 'Published original ZIP pin')
    return {'role': 'SEPARATE_ACTUAL_OBSERVED_PREDECESSOR_EXECUTIONS',
            'sha256': EVIDENCE_PINS['Vorstudie_Validierung.json'], 'replays': summaries,
            'original_zip': delivery['delivered_artifacts'][zipname],
            'new_replays_by_this_gate': 0,
            'scope': 'Stored actual records checked; no replay or archive reconstruction in this gate.'}


def run():
    before = snapshot(SOURCE)
    external_before = {rel: (HERE / rel).read_bytes() for rel in EVIDENCE_PINS}
    require(len(before) == 369, 'Exactly 369 inherited files required')
    require(before['SHA256SUMS']['sha256'] == MANIFEST, 'Complete source manifest pin')
    require(before['Anschlussvertrag.md']['sha256'] == CONTRACT, 'Governing contract pin')
    contract = (SOURCE / 'Anschlussvertrag.md').read_text()
    manifests = {p.relative_to(SOURCE).as_posix(): manifest_check(p)
                 for p in sorted(SOURCE.rglob('SHA256SUMS'))}
    require(len(manifests) == 8, 'Eight complete inherited manifests')
    for rel, digest in PINS.items():
        require(before[rel]['sha256'] == digest and f'`{rel}` | `{digest}`' in contract,
                f'Contract source pin: {rel}')
    inventory = read(SOURCE / 'Quelleninventar.json')
    require(inventory['source_files'] == 310 and inventory['files']
            == {p: r['sha256'] for p, r in before.items() if p.startswith('quellen/faktorzeugen/')},
            'Inherited factor source inventory')
    seals = {}
    for rel in ('Planversiegelung.json', 'Symbol_Erstversiegelung.json',
                'Symbolversiegelung.json', 'Intervall_Erstversiegelung.json'):
        seal = read(SOURCE / rel)
        for name, digest in seal['files'].items():
            require(before[name]['sha256'] == digest, f'Inherited seal: {rel}/{name}')
        seals[rel] = {'sha256': before[rel]['sha256'], 'members': len(seal['files']),
                      'sealed_utc': seal['sealed_utc']}
    receipt = check_publication(before)
    replays = check_actual_replays(before, receipt)
    require(before['audit_paket/source_audit.py']['sha256'] == OLD_GATE, 'Inherited gate code pin')
    # This hash-bound predecessor routine only checks records, schemas and slots.
    # It never imports a scientific constructor or evaluates a polynomial.
    old_module = runpy.run_path(str(SOURCE / 'audit_paket/source_audit.py'))
    inherited = old_module['run'](SOURCE / 'quellen/faktorzeugen')
    require(rendered(inherited) == (SOURCE / 'audit_paket/QUELLEN_AUDIT.json').read_bytes(),
            'Inherited gate output identity')
    inputs = read(SOURCE / INPUT_REL)
    mixed = read(SOURCE / MIXED_REL / 'Gemischte_Karte_Register.json')
    main_symbol = read(SOURCE / 'Symbolregister.json')
    independent_symbol = read(SOURCE / 'audit_unabhaengig/Symbolregister.json')
    families = {}
    for order, count in (('N25', 46), ('N26', 48)):
        family = mixed['families'][order]
        g, f = family['polynomials']['G'], family['polynomials']['F']
        mapping = inputs['family_variable_maps'][order]['active_variable_to_source_slot']
        names = sorted(mapping)
        active = family['variables']['unknowns'] + family['variables']['e'] + family['variables']['c']
        require(len(active) == len(set(active)) == count and set(active) == set(names),
                'Full active source variable set')
        require(names == main_symbol['families'][order]['variable_order']
                == independent_symbol['families'][order]['variable_order'], 'Inherited lexicographic order')
        require(g['row_labels'] == family['row_labels'], 'Independent G label registry')
        rows = []
        for index, label in enumerate(('density_w4', 'density_w5')):
            require(g['row_labels'][index] == f['row_labels'][index] == label,
                    'Fixed density index and both labels')
            require(g['entries'][index] == f['entries'][index]
                    and len(g['entries'][index]) == 1, 'Exact original F/G row identity')
            row = g['entries'][index][0]
            require(len(row) == 9, 'Exactly nine stored density terms')
            powers, support = [], set()
            for term in row:
                require(set(term) == {'coefficient', 'powers'}, 'Original term schema')
                coefficient = Fraction(term['coefficient'])
                require(coefficient != 0 and str(coefficient) == term['coefficient'],
                        'Original rational coefficient canonicality')
                variables = [v for v, exponent in term['powers']]
                require(variables == sorted(set(variables)) and set(variables) <= set(names),
                        'Original sparse source names')
                require(all(type(e) is int and e > 0 for v, e in term['powers']),
                        'Original source exponent schema')
                require(not any(v.startswith('pbar') for v in variables), 'pbar in original density row')
                powers.append(canonical(term['powers'])); support.update(variables)
            require(len(set(powers)) == 9, 'Duplicate original source monomial')
            rows.append({'index': index, 'label': label, 'terms': 9,
                         'source_pointer': MIXED_REL + '/Gemischte_Karte_Register.json#/families/'
                         + order + '/polynomials/G/entries/' + str(index) + '/0',
                         'source_row_sha256': sha(canonical(row)), 'support': sorted(support),
                         'F_G_row_byte_structure_equal': True, 'pbar_free': True})
        families[order] = {'active_variable_count': count, 'variable_order': names,
                           'active_variable_to_original_slot': mapping, 'density_rows': rows,
                           'source_kernel_sha256': sha(canonical(family['kernel'])),
                           'free_clock_sites': family['free_clock_sites'],
                           'free_weight_sites': family['free_weight_sites'],
                           'fixed_zero_weight_sites': family['fixed_zero_weight_sites']}
    raw_data = {}
    input_base = (SOURCE / INPUT_REL).parent
    for role in ('covector_register', 'response_register', 'original_certificates'):
        raw_data[role] = read(input_base / inputs['source_pins'][role]['relative_to_study'])
    m_integration = read(SOURCE / MIXED_REL / 'Integrationsregister.json')
    m_theory = read(SOURCE / MIXED_REL / 'audit_theorie/Theorieregister.json')
    response_integration = read(SOURCE / MIXED_REL / 'quellen/vorstudie/Integrationsregister.json')
    blocknorm = read(SOURCE / MIXED_REL / 'quellen/vorstudie/Blocknormregister.json')
    for item in (m_integration, m_theory, response_integration, blocknorm):
        require(item['execution_status'] == 'PASS', 'Inherited regularity record status')
    require(m_integration['locally_regular_mixed_charts'] == 32
            and m_integration['identities']['determinant'] == 'det(G_u)=det(J)*det(B)',
            'Inherited exact Schur factorization record')
    for rel, digest in m_integration['input_sha256'].items():
        require(sha((SOURCE / MIXED_REL / rel).read_bytes()) == digest, 'Mixed regularity input pin')
    require(response_integration['combined_rank_counts'] == {'OPEN': 0, 'UNIFORM_RANK_FOUR': 32},
            'Inherited response rank inventory')
    require(blocknorm['source_register_sha256'] == inputs['source_pins']['response_register']['sha256'],
            'Inherited blocknorm response source pin')
    intervals = read(SOURCE / 'Intervallregister.json')
    independent_intervals = read(SOURCE / 'audit_unabhaengig/Intervallregister.json')
    integration = read(SOURCE / 'Integrationsregister.json')
    factors = read(SOURCE / 'quellen/faktorzeugen/Faktor_Intervallregister.json')
    for obj in (inputs, intervals, independent_intervals, integration, factors):
        require(obj['case_order'] == CASES and set(obj['cases']) == set(CASES), 'All 32 cases and order')
    require(set(m_integration['case_register']) == set(m_theory['inherited_regularity_premises'])
            == set(response_integration['combined_cases']) == set(CASES), 'Regularity case membership')
    cases = {}
    for name in CASES:
        source_case = inputs['cases'][name]
        old = inherited['cases'][name]
        statehash = old['source_final_state_sha256']
        c, d, summary = intervals['cases'][name], independent_intervals['cases'][name], integration['cases'][name]
        require(statehash == c['source_final_state_sha256'] == d['source_final_state_sha256']
                == summary['source_final_state_sha256'], 'Density input/final-state ancestry')
        order = name.split('_')[0]
        require(c['variable_order'] == d['variable_order'] == families[order]['variable_order'],
                'Inherited A/R variable order')
        require(c['polynomials'] == d['polynomials'], 'Stored A/R complete records agree')
        ai, ri = c['polynomials']['A']['interval'], c['polynomials']['R']['interval']
        require(ai == summary['A_interval'] and ri == summary['R_interval'], 'Inherited A/R interval records')
        require(pair(ai, name + '/A')[0] > 0, 'Inherited positive A bound')
        rlo, rhi = pair(ri, name + '/R')
        require(rlo < 0 < rhi and summary['delta_conclusion'] == 'UNDECIDED'
                and summary['rank_status'] == 'OPEN', 'Inherited undetermined remainder status')
        require(len(main_symbol['families'][order]['polynomials']['R']) == 8,
                'Inherited eight-term remainder')
        require(summary['inherited_delta_interval'] == old['source_delta_interval']
                == factors['cases'][name]['factor_intervals'][3]['factor_interval'], 'Inherited delta interval')
        certificate = raw_data['original_certificates']['replayed_archived_certificates'][name]
        response = raw_data['response_register']['cases'][name]
        covector = raw_data['covector_register']['cases'][name]
        require(certificate['archive_box_root_retention'] == old['inherited_existence_status'] == 'PASS',
                'Inherited existence/root retention')
        require(response['original_q'] == certificate['contraction_upper']
                == covector['original_contraction_upper'] and 0 <= Fraction(response['original_q']) < 1,
                'Inherited inner-J regularity bound')
        regular = m_integration['case_register'][name]
        premise = m_theory['inherited_regularity_premises'][name]
        combined = response_integration['combined_cases'][name]
        require(regular['interior_J'] == premise['inner_J'] == 'INHERITED_REGULAR'
                and premise['response_B'] == 'INHERITED_REGULAR'
                and premise['rank'] == combined['rank'] == 4
                and regular['response_B'] == premise['source'] == combined['certificate'],
                'Separate inherited M regularity premise chain')
        require(regular['mixed_Jacobian'] == 'REGULAR_BY_EXACT_SCHUR_FACTORIZATION',
                'Inherited M status')
        if name in blocknorm['cases']:
            bound = blocknorm['cases'][name]
            require(bound['status'] == combined['certificate'] == 'UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM'
                    and 0 <= Fraction(bound['r4']) < 1, 'Inherited four-block norm bound')
            bound_record = {'kind': 'STORED_BLOCK_NORM_LESS_THAN_ONE', 'r4': bound['r4'],
                            'source_pointer': MIXED_REL + '/quellen/vorstudie/Blocknormregister.json#/cases/' + name}
        else:
            lo, hi = pair(response['minor_bounds'], name + '/existing_minor')
            require(response['minor_status'] == 'UNIFORM_RANK_FOUR' and (hi < 0 or lo > 0)
                    and combined['certificate'] == 'ORIGINAL_FIXED_LEIBNIZ_INTERVAL',
                    'Inherited original nonzero determinant enclosure')
            bound_record = {'kind': 'STORED_ZERO_FREE_DETERMINANT_INTERVAL',
                            'interval_sha256': sha(canonical(response['minor_bounds'])),
                            'source_pointer': (input_base / inputs['source_pins']['response_register']['relative_to_study']).relative_to(SOURCE).as_posix() + '#/cases/' + name + '/minor_bounds'}
        certpath = (input_base / inputs['source_pins']['original_certificates']['relative_to_study']).relative_to(SOURCE).as_posix()
        covpath = (input_base / inputs['source_pins']['covector_register']['relative_to_study']).relative_to(SOURCE).as_posix()
        cases[name] = {
            'source_final_state_sha256': statehash,
            'original_source_case_sha256': old['source_case_sha256'],
            'source_case_sha256': old['source_case_sha256'],
            'variable_intervals_sha256': old['variable_intervals_sha256'],
            'source_final_state_pointer': covpath + '#/cases/' + name + '/final_state',
            'source_input_pointer': INPUT_REL + '#/cases/' + name,
            'slots': old['slots'], 'delta_slots': old['delta_slots'],
            'inherited_existence_status': 'PASS',
            'inherited_existence_source_pointer': certpath + '#/replayed_archived_certificates/' + name,
            'inherited_existence_record_sha256': sha(canonical(certificate)),
            'inherited_existence_scope': certificate['proof_status'],
            'inherited_M_regularity_status': regular['mixed_Jacobian'],
            'inherited_M_regularity_source_pointer': MIXED_REL + '/Integrationsregister.json#/case_register/' + name,
            'inherited_M_regularity_record_sha256': sha(canonical(regular)),
            'inherited_M_inner_J_original_q': response['original_q'],
            'inherited_M_response_B_certificate': combined['certificate'],
            'inherited_M_response_B_bound': bound_record,
            'inherited_M_scope': 'Existing exact Schur factorization and original J/B certificates at the inherited stationary solutions; no new M evaluation.',
            'archived_A_interval': ai, 'archived_R_interval': ri,
            'archived_delta_interval': old['source_delta_interval'],
            'inherited_delta_status': 'UNDECIDED', 'inherited_rank_status': 'OPEN',
            'source_box_and_masks': 'PASS_UNCHANGED',
        }
    require(len(blocknorm['cases']) == 8, 'Exactly eight prior norm cases')
    require(snapshot(SOURCE) == before, 'Source membership, bytes, mtimes or modes changed')
    require(all((HERE / p).read_bytes() == raw for p, raw in external_before.items()),
            'External evidence changed')
    return {
        'schema': 'native_density_delta45_input_gate_v0_1', 'execution_status': 'PASS',
        'source_directory': 'quellen/delta45', 'source_files': 369,
        'source_manifest_sha256': MANIFEST, 'contract_sha256': CONTRACT,
        'ten_contract_pins': PINS, 'all_source_manifests': manifests,
        'inherited_scientific_seals': seals,
        'source_files_sha256': {p: r['sha256'] for p, r in before.items()},
        'source_publication': {'repository': receipt['repository'], 'pr': 471,
                               'merge_commit': COMMIT, 'tree': TREE,
                               'all_369_git_blob_identities': 'PASS',
                               'source_subtree_git_sha': receipt['source_subtree_git_sha']},
        'external_evidence_pins': EVIDENCE_PINS, 'actual_predecessor_replays': replays,
        'inherited_source_gate_code_sha256': OLD_GATE,
        'inherited_source_gate_result_sha256': sha(rendered(inherited)),
        'inherited_original_source_files': inherited['input_source_files'],
        'inherited_state_checks': inherited['counts'],
        'families': families, 'case_order': CASES, 'cases': cases,
        'inherited_existence_cases': 32, 'inherited_M_regular_cases': 32,
        'inherited_M_certificate_split': {'original_fixed_determinant_intervals': 24, 'fixed_block_norm': 8},
        'source_mutations': 0, 'new_polynomial_constructions': 0,
        'new_polynomial_interval_evaluations': 0, 'new_roots': 0,
        'new_contractions': 0, 'new_minor_selections': 0,
        'claim_scope': 'Input, provenance and stored-record consistency only; neither density sum/difference/division nor K/E or any other new box evaluation.',
        'historical_status_handling': 'Historical NOT_YET_PUBLISHED and pending replay fields remain unchanged; separate PR471 and actual execution records establish their later completion.',
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--check', action='store_true')
    group.add_argument('--emit-json', action='store_true')
    args = parser.parse_args()
    result = run()
    raw = rendered(result)
    if args.emit_json:
        sys.stdout.buffer.write(raw)
        return
    require((HERE / 'Quellenaudit.json').read_bytes() == raw, 'Stored source gate report differs')
    print(json.dumps({'execution_status': 'PASS', 'source_files': 369, 'cases': 32,
                      'inherited_existence_cases': 32, 'inherited_M_regular_cases': 32,
                      'new_polynomial_constructions': 0, 'new_polynomial_interval_evaluations': 0,
                      'source_gate_sha256': sha(raw), 'mode': 'READ_ONLY_CHECK'}, sort_keys=True))


if __name__ == '__main__':
    try:
        main()
    except Exception as exc:
        print(json.dumps({'execution_status': 'NOT_CERTIFIED', 'error': str(exc)},
                         sort_keys=True), file=sys.stderr)
        raise SystemExit(1)
