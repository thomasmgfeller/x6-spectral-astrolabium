"""Integrate existing sealed records; no factorization or polynomial evaluation."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SELF = 'integration_pruefen.py'
PLAN = 'Integrationsplan.md'
PLAN_SEAL = 'Integrationsplanversiegelung.json'
OUTPUT = 'Integrationsregister.json'
FIRST_SEAL = 'Integration_Erstversiegelung.json'
SOURCE_COMMIT = '199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf'
SOURCE_TREE = '78ba539598cfb00d87c0edd9098c2ce67dc3f4d7'
SOURCE_MANIFEST = 'f3d5503342a20fd9d961d5ac8090b3b065d48ced05fef3b87ca22aa197cbed4a'
SOURCE_PINS = {
    'Anschlussvertrag.md': '1f6e9b0186ab8caf7ad16a0c4950e1597ef929d224b9ade44c16914c065afd81',
    'Abhaengigkeitsregister.json': '6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938',
    'Eingabenregister.json': '7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5',
    'Zeugen_Intervallregister.json': '0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952',
}
WITNESS_PINS = {
    'N25': '913daf17fa59293b2a7759697debbd933b466588b59b3cfc184abd00173d33fe',
    'N26': 'e53eaaafe8ab467d3f36a385631f48d72b17063955639a81d5bbb3e520a912be',
}
VARIABLES = ['W', 'y10', 'y11', 'y12', 'y14', 'y4', 'y5', 'y6', 'y7', 'y8', 'y9']
ROWS = {'N25': [14, 15, 16, 18, 12, 13], 'N26': [15, 16, 17, 19, 13, 14]}
CASES = [f'N{n}_{side}_{m}' for n in (25, 26) for side in ('heavy', 'light') for m in range(20, 28)]
SCIENTIFIC_CODES = {
    'Pruefplan.md', 'Quellen.json', 'quellen_pruefen.py', 'ressourcenwache.py',
    'faktorisieren.py', 'faktorintervalle_pruefen.py', 'audit_unabhaengig/PLAN.md',
    'audit_unabhaengig/fraction_core.py', 'audit_unabhaengig/produkt_pruefen.py',
    'audit_unabhaengig/intervalle_pruefen.py',
}
RECORDS = {
    'factorization': ('Faktorisierungsregister.json', 'fixed_witness_canonical_factorization_v0_1'),
    'product': ('audit_unabhaengig/Produktregister.json', 'independent_fixed_factor_product_v0_1'),
    'primary': ('Faktor_Intervallregister.json', 'fixed_witness_primary_factor_intervals_v0_1'),
    'independent': ('audit_unabhaengig/Faktor_Intervallregister.json', 'independent_fixed_factor_intervals_v0_1'),
    'comparison': ('audit_unabhaengig/Vergleichsregister.json', 'independent_fixed_factor_full_comparison_v0_1'),
    'theory': ('audit_theorie/Theorieregister.json', 'fixed_factor_theory_result_audit_v0_1'),
}
SEALS = {
    'plan': ('Planversiegelung.json', 'CODE_AND_PLAN_BEFORE_TWO_CANONICAL_FACTORIZATIONS'),
    'factorization': ('Faktorisierung_Erstversiegelung.json', 'PRIMARY_FACTOR_FIRST_SEAL_BEFORE_INDEPENDENT_PRODUCT_AND_INTERVALS'),
    'product': ('audit_unabhaengig/PRODUKT_ERSTVERSIEGELUNG.json', 'INDEPENDENT_PRODUCT_FIRST_SEAL_BEFORE_INTERVAL_EVALUATION'),
    'fixed': ('Faktorversiegelung.json', 'FIXED_FACTORS_CODES_AND_INPUTS_BEFORE_FIRST_FACTOR_INTERVAL_EVALUATION'),
    'primary': ('Faktorintervalle_Erstversiegelung.json', 'PRIMARY_FACTOR_INTERVAL_FIRST_SEAL_BEFORE_CROSS_COMPARISON'),
    'independent': ('audit_unabhaengig/INTERVALL_ERSTVERSIEGELUNG.json', 'INDEPENDENT_FACTOR_INTERVAL_FIRST_SEAL_BEFORE_CROSS_COMPARISON'),
    'comparison_plan': ('audit_unabhaengig/Vergleichsplanversiegelung.json', 'INDEPENDENT_FULL_COMPARISON_PLAN_BEFORE_RESULT_INSPECTION'),
    'comparison': ('audit_unabhaengig/VERGLEICHSERSTVERSIEGELUNG.json', 'INDEPENDENT_FULL_COMPARISON_FIRST_SEAL'),
    'theory': ('audit_theorie/THEORIE_PRUEFSIEGEL.json', 'THEORY_RESULT_AUDIT_CODE_AND_INPUTS_BEFORE_FIRST_AUDIT'),
}
COMMON_CASE_FIELDS = [
    'N', 'family', 'm', 'source_final_state_sha256', 'variable_intervals_sha256',
    'source_witness_polynomial_sha256', 'gamma_interval', 'witness_interval',
    'old_expanded_witness_interval', 'old_expanded_witness_status', 'witness_status',
    'rank_status', 'zero_free', 'fixed_witness_identically_zero_on_box',
    'certified_exact_rank', 'global_rank_upper_bound',
    'scientific_witness_evaluations_for_this_case', 'new_state_refinements',
    'new_roots', 'alternative_witnesses',
]
PHYSICAL_SCOPE = {
    'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
    'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
    'retarded_dynamics': 'NOT_DERIVED', 'common_physical_initial_preparation': 'NOT_PROVED',
    'common_image_overlap': 'NOT_PROVED',
}


def need(condition, message):
    if not condition:
        raise RuntimeError(message)


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode()


def compact(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def safe(root, name):
    need(isinstance(name, str) and name and not any(c in name for c in '\r\n\\'), 'Unsafe artifact name')
    p = Path(name)
    need(not p.is_absolute() and '..' not in p.parts and p.as_posix() == name, 'Noncanonical artifact path')
    target = root / p
    need(target.is_file() and not target.is_symlink(), 'Missing or symlinked artifact: ' + name)
    return target


def read(root, name):
    return json.loads(safe(root, name).read_bytes())


def hashes(root, mapping):
    need(isinstance(mapping, dict) and bool(mapping), 'Nonempty artifact hash map required')
    for name, expected in mapping.items():
        need(isinstance(expected, str) and re.fullmatch(r'[0-9a-f]{64}', expected), 'Invalid artifact digest')
        need(digest(safe(root, name)) == expected, 'Artifact hash mismatch: ' + name)


def seal(root, name, role, required=()):
    value = read(root, name)
    need(value.get('role') == role, 'Wrong seal role: ' + name)
    hashes(root, value.get('files'))
    need(set(required) <= set(value['files']), 'Incomplete seal: ' + name)
    if 'plan_sha256' in value:
        need(value['plan_sha256'] == digest(root / 'Pruefplan.md'), 'Plan digest in seal: ' + name)
    return value


def utc(value):
    need(isinstance(value, str), 'UTC timestamp string required')
    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    need(parsed.tzinfo is not None, 'Timezone-aware timestamp required')
    return parsed.astimezone(timezone.utc)


def rational(value):
    need(isinstance(value, str), 'Rational string required')
    q = Fraction(value)
    need(str(q) == value, 'Canonical rational string required')
    return q


def interval(value):
    need(isinstance(value, list) and len(value) == 2, 'Rational interval pair required')
    lo, hi = map(rational, value)
    need(lo <= hi, 'Reversed interval')
    return lo, hi


def source_check(root):
    base = root / 'quellen/vorstudie'
    inventory = read(root, 'Quellen.json')
    need(inventory['source_commit'] == SOURCE_COMMIT and inventory['source_tree'] == SOURCE_TREE,
         'Published source commit/tree')
    need(inventory['source_pr'] == 469 and inventory['source_files'] == 252, 'Published source membership')
    members = {}
    for p in base.rglob('*'):
        need(not p.is_symlink(), 'Source symlink')
        if p.is_file():
            members[p.relative_to(base).as_posix()] = digest(p)
    need(members == inventory['files'] and len(members) == 252, 'All 252 preserved source files')
    need(members['SHA256SUMS'] == SOURCE_MANIFEST, 'Original source manifest pin')
    manifest = {}
    for line in (base / 'SHA256SUMS').read_text().splitlines():
        found = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        need(found is not None, 'Source manifest syntax')
        expected, name = found.groups()
        need(name not in manifest, 'Duplicate source manifest member')
        safe(base, name)
        manifest[name] = expected
    need(manifest == {p: h for p, h in members.items() if p != 'SHA256SUMS'}, 'Complete original manifest')
    for p, expected in SOURCE_PINS.items():
        need(members[p] == expected, 'Hard source pin: ' + p)
    return {
        'execution_status': 'PASS_ALL_252_SOURCE_BYTES', 'source_files': 252,
        'source_manifest_entries': 251, 'source_manifest_sha256': SOURCE_MANIFEST,
        'source_inventory_sha256': digest(root / 'Quellen.json'), 'source_file_sha256': members,
        'source_commit': SOURCE_COMMIT, 'source_tree': SOURCE_TREE, 'source_pr': 469,
    }


def old_coefficients(witness):
    coefficients = {}
    for term in witness['witness_polynomial']:
        powers = dict(term['powers'])
        need(len(powers) == len(term['powers']) and set(powers) <= set(VARIABLES), 'Old witness powers')
        exponent = tuple(powers.get(v, 0) for v in VARIABLES)
        need(exponent not in coefficients, 'Duplicate old witness exponent')
        coefficients[exponent] = term['coefficient']
        rational(term['coefficient'])
    return [{'exponents': list(e), 'coefficient': coefficients[e]} for e in sorted(coefficients)]


def build(root):
    own_plan = seal(root, PLAN_SEAL, 'INTEGRATION_CODE_AND_PLAN_BEFORE_FIRST_INTEGRATION',
                    [SELF, PLAN, 'Pruefplan.md'])
    need(own_plan['new_scientific_evaluations'] == 0, 'Integration is not scientific evaluation')
    source = source_check(root)
    parsed = {key: seal(root, name, role) for key, (name, role) in SEALS.items()}
    need(SCIENTIFIC_CODES <= set(parsed['plan']['files']), 'Complete original scientific code seal')
    need(parsed['plan']['new_factorization_runs_at_seal'] == 0 and
         parsed['plan']['new_factor_interval_evaluations_at_seal'] == 0, 'Original zero counters')
    fixed_required = SCIENTIFIC_CODES | {SEALS[k][0] for k in ('plan', 'factorization', 'product')}
    fixed_required |= {RECORDS[k][0] for k in ('factorization', 'product')}
    fixed_required |= {'quellen/vorstudie/' + p for p in SOURCE_PINS}
    need(fixed_required <= set(parsed['fixed']['files']), 'Complete factor/input/product seal')
    need(parsed['fixed']['new_factor_interval_evaluations_at_seal'] == 0, 'Factor seal zero counter')
    for key in ('factorization', 'product', 'primary', 'independent', 'comparison'):
        need(RECORDS[key][0] in parsed[key]['files'], 'First seal binds its result: ' + key)
    need(parsed['primary']['independent_interval_results_read_before_first_seal'] is False,
         'Primary interval result independence')
    need(parsed['independent']['main_interval_results_read_before_first_seal'] is False,
         'Independent interval result independence')
    need({'audit_unabhaengig/vergleichen.py', 'audit_unabhaengig/fraction_core.py',
          'audit_unabhaengig/Vergleichsplan.md'} <= set(parsed['comparison_plan']['files']),
         'Comparison code and plan bound')
    need({'audit_theorie/theorie_pruefen.py', RECORDS['factorization'][0], RECORDS['product'][0],
          RECORDS['primary'][0], RECORDS['independent'][0]} <= set(parsed['theory']['files']),
         'Theory audit code and inputs bound')
    times = {
        'plan_seal': parsed['plan']['created_utc'],
        'factorization_start': parsed['factorization']['started_at_utc'],
        'factorization_seal': parsed['factorization']['created_utc'],
        'product_start': parsed['product']['started_at_utc'],
        'product_seal': parsed['product']['completed_at_utc'],
        'fixed_factor_seal': parsed['fixed']['created_utc'],
        'primary_interval_start': parsed['primary']['started_at_utc'],
        'primary_interval_seal': parsed['primary']['created_utc'],
        'independent_interval_start': parsed['independent']['started_at_utc'],
        'independent_interval_seal': parsed['independent']['completed_at_utc'],
        'comparison_plan_seal': parsed['comparison_plan']['created_utc'],
        'comparison_start': parsed['comparison']['started_at_utc'],
        'comparison_seal': parsed['comparison']['completed_at_utc'],
        'theory_audit_preseal': parsed['theory']['created_at_utc'],
        'integration_plan_seal': own_plan['created_utc'],
    }
    t = {k: utc(v) for k, v in times.items()}
    chain = ['plan_seal', 'factorization_start', 'factorization_seal', 'product_start', 'product_seal', 'fixed_factor_seal']
    need(all(t[a] <= t[b] for a, b in zip(chain, chain[1:])), 'Factorization/product seal chronology')
    for branch in ('primary', 'independent'):
        need(t['fixed_factor_seal'] <= t[branch + '_interval_start'] <= t[branch + '_interval_seal'],
             'Factor/interval chronology: ' + branch)
        need(t['comparison_plan_seal'] <= t[branch + '_interval_start'], 'Comparison plan before interval results')
    latest_intervals = max(t['primary_interval_seal'], t['independent_interval_seal'])
    need(latest_intervals <= t['comparison_start'] <= t['comparison_seal'], 'Comparison after both interval seals')
    need(latest_intervals <= t['theory_audit_preseal'], 'Theory audit after both independent interval seals')
    need(max(t.values()) <= datetime.now(timezone.utc), 'No future seal timestamps')

    data = {key: read(root, name) for key, (name, _) in RECORDS.items()}
    plan_hash = digest(root / 'Pruefplan.md')
    for key, record in data.items():
        need(record['schema'] == RECORDS[key][1], 'Record schema: ' + key)
        need(record['execution_status'] == 'PASS' and record['source_commit'] == SOURCE_COMMIT and record['source_pr'] == 469,
             'Successful pinned-source record: ' + key)
        if 'plan_sha256' in record:
            need(record['plan_sha256'] == plan_hash, 'Result plan hash: ' + key)
        for field in ('files', 'implementation_files'):
            if field in record:
                hashes(root, record[field])
        for field in ('P3', 'pilot_radii', 'P3_checkpoints'):
            need(record[field] == PHYSICAL_SCOPE[field], 'Unchanged P3 scope: ' + key)
    f, p, a, b, c, theory = (data[k] for k in ('factorization', 'product', 'primary', 'independent', 'comparison', 'theory'))
    need(f['factorization_order'] == ['N25', 'N26'], 'Exactly the two original families')
    need(f['summary']['prescribed_scientific_factorizations'] == 2 and f['summary']['new_stationary_interval_evaluations'] == 0,
         'Symbolic factorization counters')
    need(f['sympy_version'] == '1.14.0' and f['ground_types'] == 'python' and f['sympy_use_cache'] == 'no'
         and f['python_hash_seed'] == '0', 'Pinned factorization runtime')
    factor_hash = digest(root / RECORDS['factorization'][0])
    product_hash = digest(root / RECORDS['product'][0])
    factor_seal_hash = digest(root / SEALS['fixed'][0])
    need(p['factor_register_sha256'] == a['factor_register_sha256'] == b['factor_register_sha256'] == factor_hash,
         'Same factorization register across results')
    need(a['independent_product_register_sha256'] == b['independent_product_register_sha256'] == product_hash,
         'Same product proof across results')
    need(a['factor_seal_sha256'] == b['factor_seal_sha256'] == factor_seal_hash, 'Same factor seal across interval results')
    need(theory['audit_seal_sha256'] == digest(root / SEALS['theory'][0]), 'Theory input preseal')
    need(c['comparison_plan_seal_sha256'] == digest(root / SEALS['comparison_plan'][0]), 'Comparison plan preseal')
    old = read(root, 'quellen/vorstudie/Abhaengigkeitsregister.json')
    inputs = read(root, 'quellen/vorstudie/Eingabenregister.json')
    old_intervals = read(root, 'quellen/vorstudie/Zeugen_Intervallregister.json')
    for r in (a, b, c, inputs, old_intervals):
        need(r['case_order'] == CASES and set(r['cases']) == set(CASES), 'Complete fixed case membership and order')
    need(set(theory['cases']) == set(CASES), 'Complete theory case membership')
    need(a['summary'] == b['summary'], 'Primary and independent summary equality')
    for field, value in PHYSICAL_SCOPE.items():
        need(theory[field] == value, 'Theory physical scope: ' + field)
    families = {}
    coefficient_cells = 0
    for label in ('N25', 'N26'):
        fam, proof, witness = f['families'][label], p['families'][label], old['rank_witnesses'][label]
        need(fam['variables'] == proof['variables'] == VARIABLES, 'Same ordered variables: ' + label)
        need(fam['factors'] == proof['factors'] and fam['gamma'] == proof['gamma'], 'Same canonical factors: ' + label)
        need(fam['exact_product_identity'] == proof['exact_product_identity'] == 'PASS_ALL_COEFFICIENT_CELLS',
             'Successful complete product identity: ' + label)
        need(sha256(encoded(witness['witness_polynomial'])).hexdigest() == witness['witness_polynomial_sha256'] == WITNESS_PINS[label],
             'Same complete original witness: ' + label)
        need(fam['source_witness_polynomial_sha256'] == proof['original_witness_sha256'] == WITNESS_PINS[label],
             'Factor and proof witness pins: ' + label)
        need(fam['selected_row_indices'] == proof['selected_row_indices'] == ROWS[label], 'Original row order: ' + label)
        need(fam['selected_column_indices'] == proof['selected_column_indices'] == list(range(6)), 'Original column order: ' + label)
        need(fam['expanded_product'] == proof['expanded_polynomial'] == old_coefficients(witness), 'Stored full coefficients: ' + label)
        need(len(proof['coefficient_cells']) == 32 and all(x['equal'] is True and x['original_coefficient'] == x['product_coefficient'] for x in proof['coefficient_cells']),
             'Complete recorded coefficient cell comparisons: ' + label)
        coefficient_cells += len(proof['coefficient_cells'])
        monitor = fam['resource_monitor']
        need(monitor['monitor_result'] == 'PASS_OBSERVED_CONTAINERS' and monitor['failure'] is None,
             'Observed resource monitor: ' + label)
        need(monitor['limit'] == 200000 and monitor['maximum_conservative_nonzero_scalar_leaves'] <= 200000 and
             monitor['formal_global_peak_proof'] is False, 'Honest observed resource scope: ' + label)
        need(fam['top_level_factorization_calls'] == 1 and fam['time_limit_seconds'] == 240,
             'Fixed factorization call and time budget: ' + label)
        need(theory['families'][label]['gamma'] == fam['gamma'], 'Theory same factorization: ' + label)
        families[label] = {
            'N': int(label[1:]), 'variables': VARIABLES, 'gamma': fam['gamma'],
            'factors': fam['factors'], 'factor_count': len(fam['factors']),
            'original_witness_sha256': WITNESS_PINS[label], 'selected_row_indices': ROWS[label],
            'selected_column_indices': list(range(6)), 'product_coefficient_cells': len(proof['coefficient_cells']),
            'exact_product_identity': 'PASS_ALL_COEFFICIENT_CELLS',
            'observed_resource_monitor': monitor, 'formal_global_peak_proof': False,
        }
    counts = Counter()
    results = {}
    held_pairs = zero_pairs = full_state_pairs = active_pairs = 0
    factor_description = {}
    width_ratios = {}
    proper_subsets = strictly_interior = narrower_widths = 0

    def pair(value, category):
        interval(value)
        counts[category] += 1
        counts['all_interval_field_occurrences'] += 1
        counts['all_endpoint_string_occurrences'] += 2

    for name in CASES:
        label, side, mtext = name.split('_')
        n, m = int(label[1:]), int(mtext)
        left, right, item = a['cases'][name], b['cases'][name], inputs['cases'][name]
        need((left['N'], left['family'], left['m']) == (n, side, m), 'Case identity: ' + name)
        for field in COMMON_CASE_FIELDS:
            need(left[field] == right[field], 'Shared case field: ' + name + '/' + field)
            counts['case_scalar_or_container_fields'] += 1
        state = item['final_state']
        state_hash = sha256(compact(state)).hexdigest()
        need(state_hash == item['source_final_state_sha256'] == item['final_state_sha256'] == left['source_final_state_sha256']
             == old_intervals['cases'][name]['source_final_state_sha256'], 'Complete original state hash: ' + name)
        need(len(state['y']) == len(state['w']) == n, 'Full state dimensions: ' + name)
        for coordinate in ('y', 'w'):
            for value in state[coordinate]:
                interval(value)
                full_state_pairs += 1
        mapping = {'tau': ['y', n - 1], 'W': ['w', n - 1]}
        mapping.update({f'y{i}': ['y', i] for i in range(n - 1)})
        mapping.update({f'w{i}': ['w', i] for i in range(n - 1) if i not in (15, 17, 20, 22)})
        need(mapping == item['variable_to_state_slot'], 'Unchanged full variable map: ' + name)
        mapped = {v: state[k][i] for v, (k, i) in mapping.items()}
        need(mapped == item['variable_intervals'], 'Unchanged active source intervals: ' + name)
        need(sha256(compact(mapped)).hexdigest() == item['variable_intervals_sha256'] == left['variable_intervals_sha256'],
             'Active interval hash: ' + name)
        active_pairs += len(mapped)
        for v, value in item['original_held_parameter_intervals'].items():
            need(mapped[v] == value, 'Held interval: ' + name + '/' + v)
            held_pairs += 1
        for i in (15, 17, 20, 22):
            need(state['w'][i] == ['0', '0'], 'Fixed null weight: ' + name)
            zero_pairs += 1
        need(left['old_expanded_witness_interval'] == old_intervals['cases'][name]['witness_interval'] and
             left['old_expanded_witness_status'] == old_intervals['cases'][name]['status'] == 'OPEN', 'Preserved old interval: ' + name)
        need(left['source_witness_polynomial_sha256'] == WITNESS_PINS[label], 'Case witness pin: ' + name)
        need(left['factor_intervals'] == right['factor_intervals'], 'Entire independent interval trace: ' + name)
        for field in ('gamma_interval', 'witness_interval', 'old_expanded_witness_interval'):
            pair(left[field], 'case_interval_fields')
        factors = f['families'][label]['factors']
        need(left['gamma_interval'] == [f['families'][label]['gamma']] * 2, 'Gamma interval: ' + name)
        need(len(left['factor_intervals']) == len(factors), 'One record per fixed factor: ' + name)
        previous = left['gamma_interval']
        local_factors = local_terms = local_powers = 0
        zero_factor_ids = []
        for index, (rec, factor) in enumerate(zip(left['factor_intervals'], factors, strict=True)):
            need(rec['id'] == factor['id'] == f'f{index + 1}', 'Factor order and ID: ' + name)
            need(rec['polynomial_sha256'] == factor['polynomial_sha256'] and rec['multiplicity'] == factor['multiplicity'],
                 'Factor identity and multiplicity: ' + name)
            need(rec['product_before'] == previous, 'Product trace continuity: ' + name)
            previous = rec['product_after']
            for field in ('factor_interval', 'powered_interval', 'product_before', 'product_after'):
                pair(rec[field], 'factor_interval_fields')
            if rec['factor_interval'] == ['0', '0']:
                zero_factor_ids.append(rec['id'])
            flo, fhi = interval(rec['factor_interval'])
            description = factor_description.setdefault(rec['id'], {
                'polynomial_sha256': factor['polynomial_sha256'],
                'cases': 0, 'zero_containing_cases': [], 'exactly_zero_cases': [],
                'positive_cases': [], 'negative_cases': [],
            })
            need(description['polynomial_sha256'] == factor['polynomial_sha256'],
                 'Common factor ID must denote the same polynomial across both families')
            description['cases'] += 1
            if flo <= 0 <= fhi:
                description['zero_containing_cases'].append(name)
            if flo == fhi == 0:
                description['exactly_zero_cases'].append(name)
            if flo > 0:
                description['positive_cases'].append(name)
            if fhi < 0:
                description['negative_cases'].append(name)
            need(len(rec['term_intervals']) == len(rec['term_records']) == factor['term_count'] == len(factor['terms']),
                 'Complete monomial records: ' + name)
            previous_sum = ['0', '0']
            for value, term, original in zip(rec['term_intervals'], rec['term_records'], factor['terms'], strict=True):
                need(term['coefficient'] == original['coefficient'] and term['exponents'] == original['exponents'],
                     'Original factor monomial: ' + name)
                need(value == term['term_interval'] and term['sum_before'] == previous_sum, 'Term and sum trace continuity: ' + name)
                previous_sum = term['sum_after']
                pair(value, 'term_interval_list_entries')
                for field in ('term_interval', 'sum_before', 'sum_after'):
                    pair(term[field], 'term_trace_interval_fields')
                expected_steps = [(v, e) for v, e in zip(VARIABLES, original['exponents'], strict=True) if e]
                need([(step['variable'], step['exponent']) for step in term['power_steps']] == expected_steps,
                     'Fixed variable power order: ' + name)
                previous_product = [term['coefficient']] * 2
                for step in term['power_steps']:
                    need(step['source_interval'] == mapped[step['variable']] and step['product_before'] == previous_product,
                         'Source/power trace continuity: ' + name)
                    previous_product = step['product_after']
                    for field in ('source_interval', 'power_interval', 'product_before', 'product_after'):
                        pair(step[field], 'variable_power_trace_interval_fields')
                    local_powers += 1
                need(previous_product == term['term_interval'], 'Term product endpoint continuity: ' + name)
                local_terms += 1
            need(previous_sum == rec['factor_interval'], 'Factor sum endpoint continuity: ' + name)
            local_factors += 1
        need(previous == left['witness_interval'], 'Final factor product endpoint continuity: ' + name)
        lo, hi = interval(left['witness_interval'])
        old_lo, old_hi = interval(left['old_expanded_witness_interval'])
        old_width, new_width = old_hi - old_lo, hi - lo
        need(old_width > 0, 'Descriptive width ratio requires positive old interval width')
        ratio = new_width / old_width
        width_ratios[name] = ratio
        subset = old_lo <= lo <= hi <= old_hi
        proper = subset and (old_lo < lo or hi < old_hi)
        interior = old_lo < lo <= hi < old_hi
        proper_subsets += int(proper)
        strictly_interior += int(interior)
        narrower_widths += int(new_width < old_width)
        zero_free = lo > 0 or hi < 0
        exact_zero = lo == hi == 0
        witness_status = 'CERTIFIED_RANK_6' if zero_free else 'FIXED_WITNESS_IDENTICALLY_ZERO_ON_BOX' if exact_zero else 'OPEN'
        rank_status = 'CERTIFIED_RANK_6' if zero_free else 'OPEN'
        need(left['witness_status'] == witness_status and left['rank_status'] == rank_status and left['zero_free'] == zero_free,
             'Separated witness/rank status: ' + name)
        need(left['fixed_witness_identically_zero_on_box'] == exact_zero and left['certified_exact_rank'] == (6 if zero_free else None)
             and left['global_rank_upper_bound'] == 6, 'Correct rank scope: ' + name)
        for record in (c['cases'][name], theory['cases'][name]):
            need(record['source_final_state_sha256'] == state_hash and record['witness_status'] == witness_status
                 and record['rank_status'] == rank_status, 'Agreement with logical/comparison audit: ' + name)
        need(c['cases'][name]['witness_interval'] == theory['cases'][name]['recorded_interval'] == left['witness_interval'],
             'Agreement of already recorded endpoints: ' + name)
        need(theory['cases'][name]['recorded_exactly_zero_factor_ids'] == zero_factor_ids, 'Recorded zero factors: ' + name)
        need(theory['cases'][name]['exact_width_ratio_to_old_expanded_interval'] == str(ratio)
             and theory['cases'][name]['factor_interval_subset_of_old_expanded_interval'] == subset,
             'Descriptive stored-endpoint comparison agrees with theory audit: ' + name)
        counts.update(cases=1, new_end_intervals=1, factor_records=local_factors,
                      term_records=local_terms, variable_power_records=local_powers)
        results[name] = {
            'N': n, 'family': side, 'm': m, 'source_final_state_sha256': state_hash,
            'variable_intervals_sha256': left['variable_intervals_sha256'],
            'source_witness_polynomial_sha256': WITNESS_PINS[label],
            'witness_interval': left['witness_interval'], 'old_expanded_witness_interval': left['old_expanded_witness_interval'],
            'old_expanded_witness_status': 'OPEN', 'witness_status': witness_status, 'rank_status': rank_status,
            'certified_exact_rank': left['certified_exact_rank'], 'recorded_exactly_zero_factor_ids': zero_factor_ids,
            'factor_records': local_factors, 'term_records': local_terms, 'variable_power_records': local_powers,
            'complete_primary_independent_trace_agreement': True,
            'post_result_endpoint_description': {
                'old_expanded_width': str(old_width), 'factor_width': str(new_width),
                'exact_width_ratio_to_old': str(ratio), 'subset_of_old': subset,
                'proper_subset_of_old': proper, 'strictly_inside_old': interior,
                'interval_intersection_used': False,
            },
            'post_result_theory': {
                key: theory['cases'][name][key] for key in (
                    'exact_cartesian_box_image', 'zero_exists_in_full_cartesian_box',
                    'zero_at_certified_stationary_solution_proved',
                    'same_witness_same_box_zero_free_enclosure_by_representation')
            },
        }
    need(dict(sorted(counts.items())) == c['counts'], 'Independent structural recount of all comparison fields')
    need((full_state_pairs, active_pairs, held_pairs, zero_pairs) == (1632, 1504, 576, 128), 'Complete fixed source-slot accounting')
    need(counts['factor_records'] == a['summary']['factor_evaluations'] and counts['term_records'] == a['summary']['monomial_evaluations'],
         'Scientific factor and monomial evaluation counts')
    need(p['summary']['independently_expanded_products'] == 2 and p['summary']['coefficient_cells'] == coefficient_cells == 64,
         'Exactly two complete recorded product proofs')
    for key in ('new_factorizations', 'alternative_witnesses', 'new_roots', 'new_parameter_points', 'new_image_cuts',
                'new_state_refinements', 'interval_intersections', 'midpoint_substitutions', 'source_box_changes'):
        need(a['summary'][key] == 0, 'No new selection or source transformation: ' + key)
    need(c['summary']['mismatches'] == c['summary']['new_factorizations'] == c['summary']['new_polynomial_evaluations'] == 0,
         'Comparison does not evaluate new polynomials')
    need(theory['summary']['new_factorizations'] == theory['summary']['new_box_polynomial_evaluations'] == 0,
         'Theory audit does not evaluate new polynomials')
    minimum_ratio = min(width_ratios.values())
    maximum_ratio = max(width_ratios.values())
    minimum_cases = [name for name in CASES if width_ratios[name] == minimum_ratio]
    maximum_cases = [name for name in CASES if width_ratios[name] == maximum_ratio]
    need(theory['summary']['exact_width_ratio_min'] == str(minimum_ratio)
         and theory['summary']['exact_width_ratio_max'] == str(maximum_ratio),
         'Descriptive width extrema agree with the separately sealed theory audit')
    for description in factor_description.values():
        description['zero_containing_count'] = len(description['zero_containing_cases'])
        description['exactly_zero_count'] = len(description['exactly_zero_cases'])
        description['positive_count'] = len(description['positive_cases'])
        description['negative_count'] = len(description['negative_cases'])
        description['zero_free_count'] = description['positive_count'] + description['negative_count']
        need(description['zero_containing_count'] + description['zero_free_count'] == description['cases'],
             'Complete existing-factor sign description')
    zero_containing_counts = {key: value['zero_containing_count'] for key, value in factor_description.items()
                              if value['zero_containing_count']}
    need(theory['summary']['zero_containing_factor_id_counts'] == zero_containing_counts,
         'Stored factor null-containment counts agree with theory audit')
    witness_counts = dict(sorted(Counter(x['witness_status'] for x in results.values()).items()))
    rank_counts = dict(sorted(Counter(x['rank_status'] for x in results.values()).items()))
    for record in (a, b, c, theory):
        need(record['summary']['witness_status_counts'] == witness_counts and record['summary']['rank_status_counts'] == rank_counts,
             'Separated global status accounting')
    groups = {}
    for label in ('N25', 'N26'):
        selected = [results[k] for k in CASES if k.startswith(label + '_')]
        families[label].update(cases=16,
            witness_status_counts=dict(sorted(Counter(x['witness_status'] for x in selected).items())),
            rank_status_counts=dict(sorted(Counter(x['rank_status'] for x in selected).items())),
            post_result_theory={key: theory['families'][label][key] for key in (
                'pairwise_disjoint_linear_factor_supports', 'exact_cartesian_range_theorem_applicable')})
        for side in ('heavy', 'light'):
            names = [k for k in CASES if k.startswith(label + '_' + side + '_')]
            rows = [results[k] for k in names]
            need(len(rows) == 8, 'Exactly eight cases per report group')
            groups[label + '_' + side] = {
                'N': int(label[1:]), 'family': side, 'm_values': list(range(20, 28)), 'cases': 8,
                'case_names': names, 'witness_status_counts': dict(sorted(Counter(x['witness_status'] for x in rows).items())),
                'rank_status_counts': dict(sorted(Counter(x['rank_status'] for x in rows).items())),
                'factor_records': sum(x['factor_records'] for x in rows),
                'term_records': sum(x['term_records'] for x in rows),
                'new_end_intervals': 8,
            }
    artifacts = {SELF, PLAN, PLAN_SEAL, 'Pruefplan.md', 'Quellen.json'}
    artifacts |= {name for name, _ in RECORDS.values()} | {name for name, _ in SEALS.values()}
    artifacts |= set(own_plan['files'])
    for value in parsed.values():
        artifacts.update(value['files'])
    for value in data.values():
        artifacts.update(value.get('files', {}))
        artifacts.update(value.get('implementation_files', {}))
    if (root / 'Laufumgebung.json').is_file():
        artifacts.add('Laufumgebung.json')
    need(OUTPUT not in artifacts and FIRST_SEAL not in artifacts, 'No circular integration digest')
    all_hashes = {name: digest(safe(root, name)) for name in sorted(artifacts)}
    return {
        'schema': 'fixed_factor_integrated_results_v0_1', 'execution_status': 'PASS',
        'source_commit': SOURCE_COMMIT, 'source_tree': SOURCE_TREE, 'source_pr': 469,
        'plan_sha256': plan_hash, 'integration_plan_sha256': digest(root / PLAN),
        'integration_preseal_sha256': digest(root / PLAN_SEAL),
        'record_role': 'READ_ONLY_INTEGRATION_OF_PREVIOUSLY_SEALED_RESULTS; NO_NEW_SCIENTIFIC_EVALUATION',
        'source_integrity': source, 'artifact_sha256': all_hashes,
        'seal_sha256': {key: all_hashes[name] for key, (name, _) in SEALS.items()},
        'chronology': {'execution_status': 'PASS_INTERNAL_RECORDED_UTC_ORDER', 'recorded_utc_times': times,
                       'external_or_blind_preregistration': False},
        'case_order': CASES, 'cases': results, 'families': families, 'groups': groups,
        'post_result_description': {
            'record_role': 'POST_RESULT_DESCRIPTION_OF_PREVIOUSLY_RECORDED_ENDPOINTS; NOT_A_NEW_PREDICTION_OR_POLYNOMIAL_EVALUATION',
            'factor_null_containment': factor_description,
            'zero_containing_factor_id_counts': zero_containing_counts,
            'proper_subset_cases': proper_subsets, 'strictly_inside_old_cases': strictly_interior,
            'strictly_narrower_width_cases': narrower_widths,
            'exact_width_ratio_min': str(minimum_ratio), 'exact_width_ratio_min_cases': minimum_cases,
            'exact_width_ratio_max': str(maximum_ratio), 'exact_width_ratio_max_cases': maximum_cases,
            'new_polynomial_evaluations': 0, 'new_case_selections': 0, 'interval_intersections': 0,
        },
        'post_result_theory': {
            'record_role': theory['record_role'],
            'exact_cartesian_range_cases': theory['summary']['exact_cartesian_range_cases'],
            'boxes_proved_containing_witness_zero': theory['summary']['boxes_proved_containing_witness_zero'],
            'stationary_witness_zeros_proved': theory['summary']['stationary_witness_zeros_proved'],
            'logical_rules': theory['logical_rules'],
            'new_factorizations': 0, 'new_box_polynomial_evaluations': 0,
        },
        'summary': {
            'prescribed_scientific_factorizations': 2, 'same_prescribed_cases': 32,
            'independently_expanded_products': 2, 'product_coefficient_cells': coefficient_cells,
            'factor_evaluations': counts['factor_records'], 'monomial_evaluations': counts['term_records'],
            'new_end_intervals': 32, 'comparison_counts': dict(sorted(counts.items())),
            'witness_status_counts': witness_counts, 'rank_status_counts': rank_counts,
            'full_state_interval_pairs': full_state_pairs, 'active_variable_interval_pairs': active_pairs,
            'unchanged_held_interval_pairs': held_pairs, 'unchanged_zero_weight_interval_pairs': zero_pairs,
            'new_factorizations_by_integrator': 0, 'new_polynomial_evaluations_by_integrator': 0,
            'new_scientific_case_selections': 0, 'source_study_files': 252,
            'all_product_and_interval_comparisons': 'PASS',
            'zero_containing_factor_id_counts': zero_containing_counts,
            'proper_subset_cases': proper_subsets,
            'exact_width_ratio_min': str(minimum_ratio), 'exact_width_ratio_min_cases': minimum_cases,
            'exact_width_ratio_max': str(maximum_ratio), 'exact_width_ratio_max_cases': maximum_cases,
        },
        'scope': {
            'object': 'Same two fixed stationary mathematical minors on the same 32 archived final_state boxes.',
            'exact_zero_does_not_prove_rank_drop': True,
            'six_physical_degrees_of_freedom_claimed': False,
            'new_retarded_dynamics_claimed': False,
            'new_physical_initial_rule_claimed': False,
            'resource_monitor_result': 'PASS_OBSERVED_CONTAINERS',
            'formal_global_peak_proof': False,
            'interval_count_note': 'Serialized interval/endpoint field occurrences include repeated values; not distinct scientific evaluations.',
        }, **PHYSICAL_SCOPE,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package-root', type=Path, default=ROOT)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--write', action='store_true')
    modes.add_argument('--check', action='store_true')
    args = parser.parse_args()
    root = args.package_root.resolve()
    if args.write:
        need(not (root / 'SHA256SUMS').exists(), 'Sealed package is read-only')
        need(not (root / OUTPUT).exists() and not (root / FIRST_SEAL).exists(), 'First integration cannot overwrite prior output')
    else:
        seal(root, FIRST_SEAL, 'INTEGRATION_FIRST_SEAL_AFTER_INDEPENDENT_RESULTS',
             [SELF, PLAN, PLAN_SEAL, OUTPUT, 'Pruefplan.md'])
    started = datetime.now(timezone.utc).isoformat()
    value = build(root)
    raw = encoded(value)
    if args.write:
        need(max(utc(v) for v in value['chronology']['recorded_utc_times'].values()) <= utc(started),
             'All prerequisite seals must precede first integration')
        (root / OUTPUT).write_bytes(raw)
        first = {
            'role': 'INTEGRATION_FIRST_SEAL_AFTER_INDEPENDENT_RESULTS',
            'started_at_utc': started, 'created_utc': datetime.now(timezone.utc).isoformat(),
            'plan_sha256': digest(root / 'Pruefplan.md'),
            'files': {**value['artifact_sha256'], OUTPUT: sha256(raw).hexdigest()},
            'new_factorizations': 0, 'new_polynomial_evaluations': 0,
        }
        (root / FIRST_SEAL).write_bytes(encoded(first))
    else:
        need((root / OUTPUT).read_bytes() == raw, 'Integration replay must be byte-identical')
        first = read(root, FIRST_SEAL)
        start, end = utc(first['started_at_utc']), utc(first['created_utc'])
        need(max(utc(v) for v in value['chronology']['recorded_utc_times'].values()) <= start <= end,
             'Integration first-seal chronology')
    print(json.dumps({'execution_status': 'PASS', 'mode': 'WRITE_FIRST_INTEGRATION' if args.write else 'READ_ONLY_REPLAY',
                      'output_sha256': sha256(raw).hexdigest(), 'summary': value['summary']}, sort_keys=True))


if __name__ == '__main__':
    main()
