"""Exact audit of the archived joint action; no new physical coupling is chosen."""
from fractions import Fraction
from hashlib import sha1, sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from zipfile import ZipFile
import argparse
import gzip
import json
import sympy as sp

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT.parent / 'archiv_wirkung'
PIN = '6989647968c1ba7aa244e3f6a40b1adf58f6e8c6'
COEFFICIENTS = (1, -9, 16, -8)


def read(path):
    return json.loads(path.read_text())


def provenance():
    doc = read(ARCHIVE / 'Herkunft.json')
    assert doc['commit'] == PIN
    for item in doc['files']:
        raw = (ARCHIVE / item['path']).read_bytes()
        assert len(raw) == item['bytes']
        assert sha256(raw).hexdigest() == item['sha256'], item['path']
        assert sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == item['git_blob_sha']
    extracted = read(ARCHIVE / 'Extraktion.json')
    for item in extracted:
        raw = (ARCHIVE / item['path']).read_bytes()
        assert sha256(raw).hexdigest() == item['sha256']
        with ZipFile(ARCHIVE / item['archive']) as z:
            assert z.read(item['member']) == raw
    expected, name = (ROOT / 'PLAN.sha256').read_text().split()
    assert sha256((ROOT / name).read_bytes()).hexdigest() == expected
    return {'direct_original_files': len(doc['files']),
            'exact_extracted_members': len(extracted), 'plan_sha256': expected}


def native_model():
    path = ARCHIVE / 'gemeinsamer_kandidat/model.py'
    spec = spec_from_file_location('_archived_joint_scalar_candidate', path)
    model = module_from_spec(spec)
    spec.loader.exec_module(model)
    contract = read(path.parent / 'action_contract.json')
    assert contract['model_id'] == 'CST-DUST-KG-MIN-v0.1'
    assert contract['parameters']['direct_dust_scalar_coupling'] == 0
    assert contract['parameters']['scalar_self_interaction'] == 0
    return model, contract


def equal(a, b):
    assert sp.expand(a-b) == 0


def one_geometry(n, snapshot, model):
    rel = set(map(tuple, snapshot['old_orders'][str(n)]))
    states = {k: v for k, v in snapshot['states'].items() if len(v['w']) == n}
    material = {k for k in range(n)
                if all(Fraction(row['w'][k][0]) > 0 for row in states.values())}
    past = material | {a for a, b in rel if b in material}
    assert all(a in past for a, b in rel if b in past)
    assert past == set(range(n))  # Checked consequence of down(M), not its definition.
    assert 22 not in material and 21 in material and (22, 21) in rel
    free_T = set(snapshot['free_clock_sites_N23']) | set(range(23, n-1))
    free_w = set(snapshot['free_weight_sites_N23']) | set(range(23, n-1))
    if n > 23:
        assert n-1 not in free_T and n-1 not in free_w
    new_rel = rel | {(k, n) for k in past}
    oldB = model.bd_matrix(model.g.encode(rel, n), n)
    newB = model.bd_matrix(model.g.encode(new_rel, n+1), n+1)
    assert newB[:n, :n] == oldB
    coefficients = []
    intervals = []
    for k in range(n):
        inner = sorted(z for a, z in rel if a == k and z in past)
        c = COEFFICIENTS[len(inner)] if len(inner) < 4 else 0
        assert newB[n, k] == c
        coefficients.append(c)
        intervals.append(inner)
    nonzero_free = {k: coefficients[k] for k in sorted(free_T) if coefficients[k]}
    expected = {23: {21: 1}, 25: {21: 16, 23: -9},
                26: {21: -8, 23: -9, 24: -9}}[n]
    assert nonzero_free == expected

    clock = list(sp.symbols(f'T0:{n}', real=True))
    weights = list(sp.symbols(f'w0:{n}', nonnegative=True))
    terminal = sp.Symbol('T_r', real=True)
    terminal_weight = sp.Symbol('w_r', positive=True)
    phi = list(sp.symbols(f'phi0:{n+1}', real=True))
    mu2 = sp.Symbol('mu2', nonnegative=True)
    all_clock = clock+[terminal]
    all_weights = weights+[terminal_weight]
    old_dust = model.dust_action(oldB, clock, weights)
    new_dust = model.dust_action(newB, all_clock, all_weights)
    new_scalar = model.scalar_action(newB, phi, [1]*(n+1), mu2)
    total = sp.expand(new_dust+new_scalar)
    H = model.scalar_hessian(newB, [1]*(n+1), mu2)
    assert H == H.T
    assert sp.hessian(new_scalar, phi) == H
    equal(new_scalar.subs({p: -p for p in phi}, simultaneous=True), new_scalar)
    mixed_count = 0
    for p in phi:
        first = sp.diff(total, p)
        assert first.subs({q: 0 for q in phi}) == 0
        for dust_field in all_clock+all_weights:
            assert sp.diff(first, dust_field) == 0
            mixed_count += 1

    change = sp.expand(new_dust-old_dust)
    sum_square = sum(c*(terminal-clock[k])**2 for k, c in enumerate(coefficients))
    equal(change, -terminal_weight/2-terminal_weight*sum_square/4)
    step = sp.Rational(1, 37)
    old_gradient = []
    for k, T in enumerate(clock):
        predicted = terminal_weight*coefficients[k]*(terminal-T)/2
        exact_difference = sp.diff(new_dust, T)-sp.diff(old_dust, T)
        equal(exact_difference, predicted)
        finite_difference = (change.subs(T, T+step)-change.subs(T, T-step))/(2*step)
        equal(finite_difference, predicted)
        old_gradient.append(predicted)
    new_clock_equation = -terminal_weight*sum(c*(terminal-clock[k])
                         for k, c in enumerate(coefficients))/2
    equal(sp.diff(change, terminal), new_clock_equation)
    equal((change.subs(terminal, terminal+step)-change.subs(terminal, terminal-step))/(2*step),
          new_clock_equation)
    new_density_equation = -sp.Rational(1, 2)-sum_square/4
    equal(sp.diff(change, terminal_weight), new_density_equation)
    equal((change.subs(terminal_weight, terminal_weight+step)
           -change.subs(terminal_weight, terminal_weight-step))/(2*step), new_density_equation)
    assert change.subs(terminal_weight, 0) == 0
    assert new_clock_equation.subs(terminal_weight, 0) == 0
    assert all(z.subs(terminal_weight, 0) == 0 for z in old_gradient)

    # Nonzero density variation is NOT imposed as a tangent equation at the w=0 atom.
    delta = sp.Symbol('positive_clock_gap', positive=True)
    witness = 21 if n == 23 else 23
    nonzero = sp.factor(old_gradient[witness].subs(terminal, clock[witness]+delta))
    assert nonzero.is_zero is False
    assert sp.sign(nonzero) == sp.sign(coefficients[witness])
    assert H[witness, n] == sp.Rational(coefficients[witness], 2)
    assert H[witness, n] != 0
    H_old = model.scalar_hessian(oldB, [1]*n, mu2)
    assert H[:n, :n]-H_old == -sp.diag(*coefficients)/2

    # Keep the native raw density convention separate from physical normalization.
    a = sp.Symbol('a', positive=True)
    raw_clock = list(sp.symbols(f'y0:{n}', real=True))
    raw_terminal = sp.Symbol('y_r', real=True)
    scale = sp.sqrt(sp.Rational(2, 19)/a)
    physical_change = -terminal_weight/2-a*terminal_weight*sum_square/4
    substitutions = {T: scale*y for T, y in zip(clock, raw_clock)}
    substitutions[terminal] = scale*raw_terminal
    transformed = sp.expand(physical_change.subs(substitutions, simultaneous=True))
    raw_density = 19+sum(c*(raw_terminal-raw_clock[k])**2
                       for k, c in enumerate(coefficients))
    equal(transformed, -terminal_weight*raw_density/38)
    equal(sp.diff(transformed, terminal_weight), -raw_density/38)
    for k, y in enumerate(raw_clock):
        equal(sp.diff(transformed, y),
              terminal_weight*coefficients[k]*(raw_terminal-y)/19)

    return {
        'old_dust_size': n, 'new_dust_test_size': n+1,
        'archive_states': sorted(states),
        'material_M': sorted(material), 'precursor_down_M': sorted(past),
        'empty_v22_in_past_of_material_v21': True,
        'free_old_clock_sites': sorted(free_T), 'free_old_weight_sites': sorted(free_w),
        'held_old_clock_sites': sorted(set(range(n))-free_T),
        'receiver_coefficients': coefficients,
        'nonzero_receiver_coefficients_on_free_clocks': {str(k): v for k, v in nonzero_free.items()},
        'mixed_scalar_dust_derivatives_exact_zero': mixed_count,
        'scalar_hessian_symmetric': True, 'scalar_future_hessian_at_witness': str(H[witness, n]),
        'original_product_action_matches_birth_pair_action': True,
        'old_clock_gradient_identities_checked': n,
        'new_clock_and_density_derivatives_checked': True,
        'central_difference_checks': n+2,
        'positive_material_unmodified_history_witness': {
            'old_site': witness, 'old_clock_is_free': witness in free_T,
            'open_interval_members': intervals[witness],
            'coefficient_c': coefficients[witness],
            'physical_gradient_change': f'{coefficients[witness]}/2 * a * w_r * (T_r-T_{witness})',
            'at_normalized_a_1': str(nonzero),
            'native_coordinate_gradient_change': f'{coefficients[witness]}/19 * w_r * (y_r-y_{witness})',
            'strict_clock_gap_and_positive_weight_imply_nonzero': True,
            'status': 'UNMODIFIED_STATIONARY_HISTORY_EXCLUDED_UNDER_STATED_ASSUMPTIONS'},
        'empty_atom_has_no_new_dust_clock_load': True,
        'raw_density_constant': 19,
        'raw_coordinate_bridge': 'T=sqrt(2/(19*a))*y; Gamma[T]+1=D_native(y)/19',
        'raw_coordinate_bridge_exact': True,
        'new_density_equation_positive_solution': 'NOT_SOLVED',
        'jointly_readjusted_stationary_history': 'NOT_TESTED',
        'new_receiver_physical_status': 'GEOMETRIC_TEST_POINT_ONLY'
    }


def compute_report():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled; run Python without -O.')
    origin = provenance()
    model, contract = native_model()
    raw = (ARCHIVE / 'stationaer/Stationaritaetsdaten.json.gz').read_bytes()
    snapshot = json.loads(gzip.decompress(raw))
    assert snapshot['density_constant'] == 19
    assert snapshot['free_clock_sites_N23'] == [4,5,6,11,12,13,14,15,16,17,18,19,20,21,22]
    assert snapshot['free_weight_sites_N23'] == [4,5,6,11,12,13,14,16,18,19,21]
    cases = {f'N{n}': one_geometry(n, snapshot, model) for n in (23,25,26)}
    return {
        'execution_status': 'PASS', 'source_commit': PIN,
        'audit_code_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'source_snapshot_sha256': sha256(raw).hexdigest(), 'provenance': origin,
        'action_model_id': contract['model_id'], 'direct_dust_scalar_coupling': 0,
        'fixed_geometry_matter_drives_scalar_source': 'NO_DIRECT_TERM_IN_ARCHIVED_ACTION',
        'mixed_derivative_checks': sum(z['mixed_scalar_dust_derivatives_exact_zero'] for z in cases.values()),
        'old_clock_gradient_checks': sum(z['old_clock_gradient_identities_checked'] for z in cases.values()),
        'central_difference_checks': sum(z['central_difference_checks'] for z in cases.values()),
        'cases': cases,
        'limitations': ['fixed geometry and fixed boundary preparations in the mixed derivative test',
                        'geometry-mediated correlations in a history sum are not excluded',
                        'no general no-go for jointly readjusted stationary solutions',
                        'raw coordinate bridge is algebraic, not a physical units calibration',
                        'separate canonical device actions are not derived from the dust term'],
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN'
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    report = compute_report()
    target = ROOT / 'Wirkungsregister.json'
    if args.write:
        target.write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n')
    else:
        assert report == read(target)
    print(json.dumps({k: v for k, v in report.items() if k != 'cases'}, indent=2, ensure_ascii=False))
