"""Conditional canonical apparatus on existing positive material-marked events.

This is not a new native dust coupling or a shared material initial-value solution.
The local source/read ordering is tested explicitly when their event coincides.
All reference covariance blocks are fixed by the separate written contract.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
from hashlib import sha1, sha256
import gzip
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PIN = '1531a7aaf33afd6f3e1cb3c944e71942fa0bf4f3'
SOURCE = 'v21'
PLAN_SHA = '619d603059859e3de3cc5b353aa5a0eab89aad3a0efbdae6224890bce172bad9'
INPUTS = {'modell.json': 'ebce0531bbfd58f0cec2d41a79c40bf2d2e3a182505a8c4f6d4b23016c6bfb29',
          'Stationaritaetsdaten.json.gz': 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'}


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def inputs():
    assert sha256((ROOT / 'Kanonischer_Pruefvertrag.md').read_bytes()).hexdigest() == PLAN_SHA
    provenance = read(ROOT / 'Quellen.json')
    assert provenance['commit'] == PIN
    for item in provenance['files']:
        b = (ROOT / item['local']).read_bytes()
        assert len(b) == item['bytes']
        assert sha256(b).hexdigest() == item['sha256']
        assert sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest() == item['git_blob_sha1']
    for name, expected in INPUTS.items():
        assert sha256((ROOT / 'quellen' / name).read_bytes()).hexdigest() == expected
    spec = importlib.util.spec_from_file_location('archived_canonical_basis', ROOT / 'quellen/kanonische_basis.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    model = read(ROOT / 'quellen/modell.json')
    snapshot = json.loads(gzip.decompress((ROOT / 'quellen/Stationaritaetsdaten.json.gz').read_bytes()))
    reference = read(ROOT / 'audit_traeger/Traeger_Ergebnisse.json')
    assert reference['status'] == 'PASS'
    return module, model, snapshot, reference


def transpose(matrix):
    return list(map(list, zip(*matrix)))


def multiply(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def sparse(modes, row):
    return {name: value for name, value in zip(modes, row) if value}


def circuit(basis, nodes, relation, source, receiver, transmit=True, listen=True,
            local_order='send_then_read', reverse=False):
    assert local_order in ('send_then_read', 'read_then_send')
    modes = [*nodes, 'probe_A', 'probe_D']
    ids = {name: i for i, name in enumerate(modes)}
    q, p = basis.eye(len(modes)), basis.eye(len(modes))
    coefficients = basis.coefficients(nodes, relation)
    ordered = basis.order(nodes, relation, reverse)
    gates = []

    def gate(control, target, strength):
        i, j = ids[control], ids[target]
        assert i != j
        q[j] = [a + strength * b for a, b in zip(q[j], q[i])]
        p[i] = [a - strength * b for a, b in zip(p[i], p[j])]
        gates.append([control, target, strength])

    stored = None
    for target in ordered:
        for control in ordered:
            if (control, target) in coefficients:
                gate(control, target, coefficients[control, target])
        operations = ('send', 'read') if local_order == 'send_then_read' else ('read', 'send')
        for operation in operations:
            if operation == 'send' and target == source and transmit:
                gate('probe_A', target, -1)
            if operation == 'read' and target == receiver:
                if listen:
                    gate(target, 'probe_D', 1)
                stored = q[ids['probe_D']].copy()
    assert stored is not None and q[ids['probe_D']] == stored
    assert multiply(q, transpose(p)) == basis.eye(len(modes))
    return modes, q, p, gates


def covariance_certificate(modes, q, p):
    """Return integer 4*QQ and 4*PP and certify the full pure Gaussian state."""
    wq = [4 if x in ('probe_A', 'probe_D') else 2 for x in modes]
    wp = [1 if x in ('probe_A', 'probe_D') else 2 for x in modes]
    assert all(a * b == 4 for a, b in zip(wq, wp))
    qq4 = multiply([[a * w for a, w in zip(row, wq)] for row in q], transpose(q))
    pp4 = multiply([[a * w for a, w in zip(row, wp)] for row in p], transpose(p))
    identity = [[4 * int(i == j) for j in range(len(modes))] for i in range(len(modes))]
    assert multiply(qq4, pp4) == identity
    # Invertible q/p maps and strictly positive initial diagonal variances give
    # positive definite Gram factors. Together with symplecticity, this is the
    # exact hbar=1 uncertainty/purity certificate; no numerical eigenvalues.
    return qq4, pp4


def statistics(modes, q, p, qq4, pp4):
    source, pointer = modes.index('probe_A'), modes.index('probe_D')
    gain = q[pointer][source]
    variance = Q(qq4[pointer][pointer], 4)
    return {'pointer_row': sparse(modes, q[pointer]),
            'unit_source_mean': gain, 'negative_source_mean': -gain,
            'active_zero_source_mean': 0,
            'pointer_variance': str(variance),
            'sender_momentum_variance': str(Q(pp4[source][source], 4)),
            'pointer_momentum_variance': str(Q(pp4[pointer][pointer], 4)),
            'squared_unit_mean_to_variance': str(Q(gain * gain) / variance),
            'q_map_sha256': sha256(json.dumps(q, separators=(',', ':')).encode()).hexdigest(),
            'p_map_sha256': sha256(json.dumps(p, separators=(',', ':')).encode()).hexdigest()}


def selections(material, relation):
    future = {x for x in material if x == SOURCE or (SOURCE, x) in relation}
    strict = future - {SOURCE}
    terminal = {x for x in future if not any((x, y) in relation for y in future)}
    first = {x for x in strict if not any((SOURCE, y) in relation and (y, x) in relation for y in material)}
    further = {x for x in strict if any((SOURCE, y) in relation and (y, x) in relation for y in material)}
    second = {x for x in further if not any((y, x) in relation for y in further)}
    return {'inclusive_positive_future': sorted(future),
            'strict_positive_future': sorted(strict),
            'terminal_including_source': sorted(terminal),
            'first_positive_generation': sorted(first),
            'second_positive_generation': sorted(second)}


def compute_report():
    basis, model, snapshot, reference = inputs()
    counts = {'geometries': 0, 'position_coefficients': 0, 'momentum_coefficients': 0,
              'positive_receiver_cases': 0, 'coincident_receiver_cases': 0,
              'strict_future_receiver_cases': 0, 'symplectic_circuits': 0,
              'full_covariance_certificates': 0, 'alternative_order_comparisons': 0,
              'true_late_source_controls': 0}
    reports = {}

    def checked(*args, **kwargs):
        modes, q, p, gates = circuit(basis, *args, **kwargs)
        qq4, pp4 = covariance_certificate(modes, q, p)
        counts['symplectic_circuits'] += 1
        counts['full_covariance_certificates'] += 1
        return modes, q, p, gates, qq4, pp4

    for kind, base in model['bases'].items():
        states = [x for x in snapshot['states'].values() if x['n'] == base['dust_n']]
        supports = [{f'v{i}' for i, (lo, hi) in enumerate(state['w']) if Q(lo) > 0} for state in states]
        assert supports and all(m == supports[0] for m in supports)
        material = supports[0]
        for variant, edges in base['receivers'].items():
            key = kind + '_r' + variant
            nodes = [*base['nodes'], 'r']
            relation = set(map(tuple, edges))
            ref = reference['original_free_geometries'][key]
            selected = selections(material, relation)
            assert nodes == ref['nodes'] and relation == set(map(tuple, ref['relations']))
            assert material == set(ref['positive_nodes']) and selected == ref['selected_nodes']
            terminal, = selected['terminal_including_source']
            positive_receivers = sorted(set(selected['terminal_including_source'] +
                                             selected['first_positive_generation'] +
                                             selected['second_positive_generation']))
            c = basis.coefficients(nodes, relation)
            a = [[-int(i == j) + c.get((y, x), 0) for j, y in enumerate(nodes)]
                 for i, x in enumerate(nodes)]
            assert a == ref['A']
            modes, q, p, gates, qq4, pp4 = checked(nodes, relation, None, terminal,
                                                  transmit=False, listen=False)
            for i in range(len(nodes)):
                for j in range(len(nodes)):
                    assert q[i][j] == -ref['G'][i][j]
                    assert p[i][j] == -a[j][i]
            counts['position_coefficients'] += len(nodes) ** 2
            counts['momentum_coefficients'] += len(nodes) ** 2
            cases = {}
            for receiver in positive_receivers:
                coincident = receiver == SOURCE
                assert coincident or (SOURCE, receiver) in relation
                arms = {}
                full_on = None
                specifications = {
                    'on': (SOURCE, receiver, True, True, 'send_then_read'),
                    'off': (SOURCE, receiver, False, True, 'send_then_read'),
                    'disconnected': (SOURCE, receiver, True, False, 'send_then_read'),
                    'reversed': (receiver, SOURCE, True, True, 'send_then_read'),
                    'reversed_off': (receiver, SOURCE, False, True, 'send_then_read'),
                    'read_before_send': (SOURCE, receiver, True, True, 'read_then_send'),
                }
                maps = {}
                for arm, (src, rec, tx, rx, local_order) in specifications.items():
                    result = checked(nodes, relation, src, rec, transmit=tx, listen=rx, local_order=local_order)
                    other = checked(nodes, relation, src, rec, transmit=tx, listen=rx,
                                    local_order=local_order, reverse=True)
                    modes, q, p, gates, qq4, pp4 = result
                    assert result[:3] == other[:3]
                    counts['alternative_order_comparisons'] += 1
                    arms[arm] = statistics(modes, q, p, qq4, pp4)
                    maps[arm] = (q, p)
                    if arm == 'on':
                        assert arms[arm]['unit_source_mean'] == ref['G'][nodes.index(receiver)][nodes.index(SOURCE)]
                        full_on = {'modes': modes, 'q_map': q, 'p_map': p,
                                   'four_times_covariance_QQ': qq4, 'four_times_covariance_PP': pp4,
                                   'covariance_QP': 'EXACT_ZERO', 'covariance_rank': 2 * len(modes),
                                   'reference_state': 'Explicit old N19 pure independent Gaussian product, hbar=1',
                                   'receiver_final_momentum': sparse(modes, p[modes.index(receiver)]),
                                   'sender_final_momentum': sparse(modes, p[modes.index('probe_A')])}
                assert arms['disconnected']['pointer_row'] == {'probe_D': 1}
                assert Q(arms['on']['pointer_variance']) == Q(arms['off']['pointer_variance']) + arms['on']['unit_source_mean'] ** 2
                if coincident:
                    assert arms['on']['unit_source_mean'] == -1
                    assert arms['read_before_send']['unit_source_mean'] == 0
                    assert arms['read_before_send']['pointer_row'] == arms['off']['pointer_row']
                    assert maps['on'] != maps['read_before_send']
                    assert arms['reversed']['unit_source_mean'] == -1
                    counts['coincident_receiver_cases'] += 1
                else:
                    assert maps['on'] == maps['read_before_send']
                    assert arms['reversed']['pointer_row'] == arms['reversed_off']['pointer_row']
                    assert arms['reversed']['unit_source_mean'] == 0
                    counts['strict_future_receiver_cases'] += 1
                # Later scalar control only: no new material weight or clock is assigned.
                tail = 'control_after_read'
                past = {receiver} | {x for x, y in relation if y == receiver}
                tail_nodes = [*nodes, tail]
                tail_relation = relation | {(x, tail) for x in past}
                late = {}
                for tx in (False, True):
                    result = checked(tail_nodes, tail_relation, tail, receiver, transmit=tx)
                    other = checked(tail_nodes, tail_relation, tail, receiver, transmit=tx, reverse=True)
                    assert result[:3] == other[:3]
                    counts['alternative_order_comparisons'] += 1
                    modes, q, p, gates, qq4, pp4 = result
                    late[str(tx)] = statistics(modes, q, p, qq4, pp4)
                for field in ('pointer_row', 'pointer_variance', 'unit_source_mean'):
                    assert late['True'][field] == late['False'][field]
                assert late['True']['pointer_row'] == arms['off']['pointer_row']
                counts['true_late_source_controls'] += 1
                cases[receiver] = {'is_positive_material_mark': True, 'coincident_source': coincident,
                                   'receiver_roles': [name for name, values in selected.items()
                                                      if name in ('terminal_including_source', 'first_positive_generation', 'second_positive_generation') and receiver in values],
                                   'arms': arms, 'full_on_state': full_on,
                                   'late_source_after_saved_read': late['True'],
                                   'native_coupled_matter_equations': 'NOT_SOLVED_BY_THIS_ADDITIONAL_APPARATUS'}
                counts['positive_receiver_cases'] += 1
            reports[key] = {'source': SOURCE, 'field_pairs': len(nodes),
                            'total_canonical_pairs': len(nodes) + 2, 'phase_dimension': 2 * (len(nodes) + 2),
                            'selection': selected, 'terminal_record': cases[terminal]['arms']['on'],
                            'cases': cases}
            counts['geometries'] += 1
    assert counts == {'geometries': 6, 'position_coefficients': 4602, 'momentum_coefficients': 4602,
                      'positive_receiver_cases': 12, 'coincident_receiver_cases': 2,
                      'strict_future_receiver_cases': 10, 'symplectic_circuits': 198,
                      'full_covariance_certificates': 198, 'alternative_order_comparisons': 96,
                      'true_late_source_controls': 12}
    for kind in ('N23', 'N25', 'N26'):
        left, right = reports[kind + '_r11'], reports[kind + '_r13']
        for receiver in left['cases']:
            for arm in left['cases'][receiver]['arms']:
                for field in ('pointer_row', 'unit_source_mean', 'pointer_variance'):
                    assert left['cases'][receiver]['arms'][arm][field] == right['cases'][receiver]['arms'][arm][field]
    return {'status': 'PASS_AS_CONDITIONAL_ADDITIONAL_APPARATUS', 'source_commit': PIN,
            'contract_sha256': PLAN_SHA, 'input_sha256': INPUTS,
            'geometry_reference_sha256': sha256((ROOT / 'audit_traeger/Traeger_Ergebnisse.json').read_bytes()).hexdigest(),
            'counts': counts, 'cases': reports,
            'scope': ['Positive marks are not a native detector interaction.',
                      'Terminal selection is retrospective, not a past-measurable stopping rule.',
                      'Coincident source/read order is additional local protocol data.',
                      'The full N19 reference state is explicitly adopted here, not retroactively inferred.',
                      'The stationary dust histories are not a shared retarded material preparation.'],
            'physical_material_transfer': 'NOT_DERIVED', 'classification': 'NOT_ESTABLISHED',
            'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O: exact assertions are part of this audit.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    report = compute_report()
    content = json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + '\n'
    target = ROOT / 'Kanonische_Traegerkontrolle.json'
    if args.check:
        assert target.read_text(encoding='utf-8') == content
    else:
        target.write_text(content, encoding='utf-8')
    print(json.dumps({'status': report['status'], 'counts': report['counts'],
                      'terminal_records': {k: {'mean': v['terminal_record']['unit_source_mean'],
                                                'variance': v['terminal_record']['pointer_variance']}
                                           for k, v in report['cases'].items()}}, ensure_ascii=False, indent=2))
