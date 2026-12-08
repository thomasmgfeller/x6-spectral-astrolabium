"""Independent exact central differences of the complete Gamma dust actions.

These rational control fields are deliberately synthetic, not stationary dust
solutions. The archived and geometric kernels are never identified with each other.
Only the Python standard library is used; no other audit implementation is imported.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import gzip
from hashlib import sha1, sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PIN = 'e02a0df9b43ae70808d640923b0e4f65336d8b6c'
PLAN = '46725d5c790eea029d9d3b91144810a08fb29f2369691ee3e723c160bf3901a7'
ADDENDUM = '4046553037524930120435a8eeac4b1350eb73f3575d7fab9c1d70ea66cc2554'
ZERO_OLD = {15, 17, 20, 22}
COEFF = (1, -9, 16, -8)
SCALES = (Q(1), Q(2, 5), Q(7, 3))
H = Q(1, 1000)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def inputs():
    assert digest(ROOT / 'Pruefplan.md') == PLAN
    assert digest(ROOT / 'Pruefplan_Nachtrag.md') == ADDENDUM
    provenance = json.loads((ROOT / 'Quellen.json').read_text())
    assert provenance['commit'] == PIN
    for item in provenance['files']:
        data = (ROOT / item['local']).read_bytes()
        assert len(data) == item['bytes']
        assert sha256(data).hexdigest() == item['sha256']
        assert sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest() == item['git_blob_sha1']
    snapshot = json.loads(gzip.decompress((ROOT / 'quellen/Stationaritaetsdaten.json.gz').read_bytes()))
    assert snapshot['density_constant'] == 19
    relations, kernels = {}, {}
    for n in (23, 25, 26):
        relation = {tuple(pair) for pair in snapshot['old_orders'][str(n)]}
        assert all(0 <= x < n and 0 <= y < n and x != y for x, y in relation)
        assert all((x, z) in relation for x, y in relation for u, z in relation if y == u)
        archived = {(y, x): Q(value) for y, x, value in snapshot['old_coefficients'][str(n)]}
        assert set(archived) <= relation
        geometric = {}
        for y, x in relation:
            count = sum((y, z) in relation and (z, x) in relation for z in range(n))
            value = Q(COEFF[count]) if count < 4 else Q(0)
            if value:
                geometric[y, x] = value
        relations[n] = relation
        kernels[n] = {'pure_BD': geometric, 'archived_pairs': archived}
    for n in (25, 26):
        assert {(y, x) for y, x in relations[n] if x < 23 and y < 23} == relations[23]
        assert all(y < 23 for y, x in relations[n] if x < 23)
        for name in kernels[n]:
            assert {pair: c for pair, c in kernels[n][name].items() if max(pair) < 23} == kernels[23][name]
        assert {pair: c for pair, c in kernels[n]['pure_BD'].items() if pair[1] >= 23} == {
            pair: c for pair, c in kernels[n]['archived_pairs'].items() if pair[1] >= 23}
    return snapshot, relations, kernels


def natural_order(n, relation):
    remaining = set(range(n))
    result = []
    while remaining:
        ready = [x for x in remaining if not any((y, x) in relation for y in remaining)]
        assert ready, 'Cycle in order'
        x = min(ready)
        result.append(x)
        remaining.remove(x)
    return result


def fields(n, relation, j):
    order = natural_order(n, relation)
    rank = {x: i for i, x in enumerate(order)}
    t = [Q(rank[x] + 1) + Q((rank[x] + 1) ** 2, 100 * (j + 1)) for x in range(n)]
    w = [Q(0) if x in ZERO_OLD else Q(x + 1, 100 * (j + 1)) for x in range(n)]
    assert all(t[y] < t[x] for y, x in relation)
    assert all(t[x] - t[y] > 2 * H for y, x in relation)
    return t, w


def apply_b(coefficients, values, a):
    result = [-a * value for value in values]
    for (y, x), coefficient in coefficients.items():
        result[x] += a * coefficient * values[y]
    return result


def action(coefficients, t, w, a):
    """Full product identity, retaining the diagonal until cancellation."""
    bt = apply_b(coefficients, t, a)
    bt2 = apply_b(coefficients, [value * value for value in t], a)
    b1 = apply_b(coefficients, [Q(1)] * len(t), a)
    gamma = [(bt2[x] - 2 * t[x] * bt[x] + t[x] ** 2 * b1[x]) / 2 for x in range(len(t))]
    return -sum(w[x] * (1 + gamma[x]) for x in range(len(t))) / 2


def increment(kernel, old_kernel, t, w, a):
    return action(kernel, t, w, a) - action(old_kernel, t[:23], w[:23], a)


def central(function, t, w, field, site):
    left_t, right_t, left_w, right_w = t[:], t[:], w[:], w[:]
    left, right = (left_t, right_t) if field == 'T' else (left_w, right_w)
    left[site] -= H
    right[site] += H
    return (function(right_t, right_w) - function(left_t, left_w)) / (2 * H)


def expected_increment_gradient(kernel, t, w, a, field, site):
    """Differentiate the new pair rows analytically, independently of Gamma."""
    if field == 'w':
        if site < 23:
            return Q(0)
        return -Q(1, 2) - a * sum(c * (t[x] - t[y]) ** 2
                                   for (y, x), c in kernel.items() if x == site) / 4
    answer = Q(0)
    for (y, x), c in kernel.items():
        if x < 23:
            continue
        if site == x:
            answer -= a * w[x] * c * (t[x] - t[y]) / 2
        if site == y:
            answer += a * w[x] * c * (t[x] - t[y]) / 2
    return answer


def role(snapshot, n, field, site):
    if site >= 23:
        return 'new_held_terminal' if site == n - 1 else 'new_free'
    free = snapshot['free_clock_sites_N23' if field == 'T' else 'free_weight_sites_N23']
    if site in free:
        return 'old_free'
    if field == 'w' and site in ZERO_OLD:
        return 'old_fixed_null_atom_ambient_derivative_only'
    return 'old_held'


def compute_report():
    snapshot, relations, kernels = inputs()
    corrections = []
    counts = {'geometries': 2, 'synthetic_control_fields': 6, 'kernel_variants': 2,
              'full_action_correction_checks': 0, 'extension_action_equalities': 0,
              'v15_old_stationarity_difference_checks': 0,
              'variant_control_cases': 0, 'central_derivative_checks': 0,
              'old_free_clock_checks': 0, 'old_free_weight_checks': 0,
              'old_held_clock_checks': 0, 'old_held_weight_checks': 0,
              'new_clock_checks': 0, 'new_weight_checks': 0,
              'zero_new_weight_action_controls': 0, 'zero_new_weight_old_clock_controls': 0,
              'zero_new_weight_new_ambient_weight_derivatives': 0}
    full_values = {}
    for j, a in enumerate(SCALES):
        previous = None
        for n in (23, 25, 26):
            t, w = fields(n, relations[n], j)
            old_t, old_w = fields(23, relations[23], j)
            assert t[:23] == old_t and w[:23] == old_w
            bd, archived = kernels[n]['pure_BD'], kernels[n]['archived_pairs']
            values = {name: action(kernel, t, w, a) for name, kernel in kernels[n].items()}
            correction = values['archived_pairs'] - values['pure_BD']
            expected = -a * sum(w[x] * (archived.get((y, x), 0) - bd.get((y, x), 0)) *
                                (t[x] - t[y]) ** 2 for y, x in set(archived) | set(bd)) / 4
            assert correction == expected
            if previous is not None:
                assert correction == previous
            previous = correction
            full_values[n, j] = values
            counts['full_action_correction_checks'] += 1
            corrections.append({'n': n, 'control': j, 'a': str(a),
                                'S_pure_BD': str(values['pure_BD']),
                                'S_archived_pairs': str(values['archived_pairs']),
                                'old_action_correction': str(correction)})
        t, w = fields(23, relations[23], j)
        def difference(tt, ww):
            return action(kernels[23]['archived_pairs'], tt, ww, a) - action(kernels[23]['pure_BD'], tt, ww, a)
        old_v15 = central(difference, t, w, 'T', 15)
        assert old_v15 == -a * w[16] * (t[16] - t[15]) / (2 * 10 ** 11)
        assert old_v15 < 0
        counts['v15_old_stationarity_difference_checks'] += 1

    reports = {}
    for n in (25, 26):
        for j, a in enumerate(SCALES):
            t, w = fields(n, relations[n], j)
            increments = {name: full_values[n, j][name] - full_values[23, j][name] for name in kernels[n]}
            assert increments['pure_BD'] == increments['archived_pairs']
            counts['extension_action_equalities'] += 1
            for name, kernel in kernels[n].items():
                old_kernel = kernels[23][name]
                def delta(tt, ww):
                    return increment(kernel, old_kernel, tt, ww, a)
                assert delta(t, w) == increments[name]
                derivatives = []
                for field in ('T', 'w'):
                    for site in range(n):
                        observed = central(delta, t, w, field, site)
                        expected = expected_increment_gradient(kernel, t, w, a, field, site)
                        assert observed == expected, (n, j, name, field, site)
                        label = role(snapshot, n, field, site)
                        derivatives.append({'field': field, 'site': site, 'role': label,
                                            'value': str(observed)})
                        counts['central_derivative_checks'] += 1
                        if site < 23:
                            free = label == 'old_free'
                            key = 'old_' + ('free_' if free else 'held_') + ('clock_checks' if field == 'T' else 'weight_checks')
                        else:
                            key = 'new_clock_checks' if field == 'T' else 'new_weight_checks'
                        counts[key] += 1
                # This is only an ambient algebraic null substitution, not a vacuum solution.
                zero_w = w[:23] + [Q(0)] * (n - 23)
                assert delta(t, zero_w) == 0
                counts['zero_new_weight_action_controls'] += 1
                for site in (3, 15):
                    assert central(delta, t, zero_w, 'T', site) == 0
                    counts['zero_new_weight_old_clock_controls'] += 1
                new_weight_derivatives = {}
                for site in range(23, n):
                    value = central(delta, t, zero_w, 'w', site)
                    assert value == expected_increment_gradient(kernel, t, zero_w, a, 'w', site)
                    new_weight_derivatives[str(site)] = str(value)
                    counts['zero_new_weight_new_ambient_weight_derivatives'] += 1
                assert any(Q(value) != 0 for value in new_weight_derivatives.values())
                critical = {str(site): expected_increment_gradient(kernel, t, w, a, 'T', site) for site in (3, 15)}
                assert all(value < 0 for value in critical.values())
                reports[f'N{n}/control_{j}/{name}'] = {
                    'n': n, 'control': j, 'kernel_variant': name, 'a': str(a),
                    'T': [str(value) for value in t], 'w': [str(value) for value in w],
                    'full_extension_action': str(full_values[n, j][name]),
                    'full_old_action': str(full_values[23, j][name]),
                    'delta_action': str(increments[name]), 'derivatives': derivatives,
                    'critical_clock_values': {site: str(value) for site, value in critical.items()},
                    'formal_zero_new_weights': {'delta_action': '0',
                        'checked_old_clock_loads': {'3': '0', '15': '0'},
                        'new_ambient_weight_derivatives': new_weight_derivatives,
                        'physical_vacuum_solution': 'NOT_CLAIMED'},
                    'control_field_stationarity': 'NOT_ASSUMED_OR_CLAIMED',
                }
                counts['variant_control_cases'] += 1
    assert counts == {'geometries': 2, 'synthetic_control_fields': 6, 'kernel_variants': 2,
                      'full_action_correction_checks': 9, 'extension_action_equalities': 6,
                      'v15_old_stationarity_difference_checks': 3,
                      'variant_control_cases': 12, 'central_derivative_checks': 612,
                      'old_free_clock_checks': 180, 'old_free_weight_checks': 132,
                      'old_held_clock_checks': 96, 'old_held_weight_checks': 144,
                      'new_clock_checks': 30, 'new_weight_checks': 30,
                      'zero_new_weight_action_controls': 12, 'zero_new_weight_old_clock_controls': 24,
                      'zero_new_weight_new_ambient_weight_derivatives': 30}
    return {'status': 'PASS_EXACT_RATIONAL_CONTROLS', 'source_commit': PIN,
            'plan_sha256': PLAN, 'addendum_sha256': ADDENDUM,
            'source_manifest_sha256': digest(ROOT / 'Quellen.json'),
            'step_size': str(H), 'counts': counts,
            'full_action_corrections': corrections, 'cases': reports,
            'source_kernel_identity': 'FAIL_GEOMETRIC_KERNEL_IDENTIFICATION',
            'scope': 'Synthetic nonstationary rational fields; exact derivative identities and data linkage only. General sign theorems are supplied separately.',
            'physical_material_transfer': 'NOT_DERIVED', 'P3': 'HOLD',
            'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'}


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O: exact assertions are part of this audit.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    report = compute_report()
    content = json.dumps(report, sort_keys=True, ensure_ascii=False, indent=2) + '\n'
    target = ROOT / 'Differenzenregister.json'
    if args.check:
        assert target.read_text(encoding='utf-8') == content
    else:
        target.write_text(content, encoding='utf-8')
    print(json.dumps({'status': report['status'], 'counts': report['counts'],
                      'source_kernel_identity': report['source_kernel_identity'],
                      'P3': report['P3']}, indent=2, ensure_ascii=False))
