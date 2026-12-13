"""Exact interval audit of the 32 held-terminal native boundary comparisons.

Only the Python standard library is used. Input boxes are never replaced by
their midpoints. The output proves a unique conditional new-block branch over
each whole old-clock box; overlap with archived new-coordinate boxes is only
a necessary compatibility check, not a proof of full old-block stationarity.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
import gzip
from hashlib import sha256
from math import isqrt
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT.parent / 'quellen/Stationaritaetsdaten.json.gz'
if not SOURCE.is_file():
    # Standalone work copy; integrated audit_archiv/ uses the parent source.
    SOURCE = ROOT / 'quellen/Stationaritaetsdaten.json.gz'
SOURCE_SHA = 'd81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f'
K = (3, 4, 5, 6, 15, 16, 17, 19, 20, 21, 22)
LAYER = (1, -9, 16, -8)
SQRT_BITS = 100


@dataclass(frozen=True)
class I:
    lo: Q
    hi: Q

    def __post_init__(self):
        assert self.lo <= self.hi

    @staticmethod
    def point(x):
        return I(Q(x), Q(x))

    @staticmethod
    def box(pair):
        assert len(pair) == 2 and all(isinstance(x, str) for x in pair)
        return I(*(Q(x) for x in pair))

    def __add__(self, other):
        other = other if isinstance(other, I) else I.point(other)
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + -(other if isinstance(other, I) else I.point(other))

    def __rsub__(self, other):
        return I.point(other) - self

    def __mul__(self, other):
        other = other if isinstance(other, I) else I.point(other)
        ends = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = other if isinstance(other, I) else I.point(other)
        assert not other.lo <= 0 <= other.hi, 'Division by interval containing zero'
        return self * I(1/other.hi, 1/other.lo)

    def square(self):
        lower = 0 if self.lo <= 0 <= self.hi else min(self.lo*self.lo, self.hi*self.hi)
        return I(Q(lower), max(self.lo*self.lo, self.hi*self.hi))

    def contains_zero(self):
        return self.lo <= 0 <= self.hi

    def overlap(self, other):
        return max(self.lo, other.lo) <= min(self.hi, other.hi)

    def encloses(self, other):
        return self.lo <= other.lo and other.hi <= self.hi

    def data(self):
        return [str(self.lo), str(self.hi)]


def sqrt_enclosure(interval):
    assert interval.lo >= 0
    scale = 1 << SQRT_BITS
    def endpoints(value):
        numerator = value.numerator * scale * scale
        floor = isqrt(numerator // value.denominator)
        lo = Q(floor, scale)
        hi = lo if floor*floor*value.denominator == numerator else Q(floor+1, scale)
        assert lo*lo <= value <= hi*hi
        return lo, hi
    return I(endpoints(interval.lo)[0], endpoints(interval.hi)[1])


def interval_coefficient(order, n, i, j):
    if (i, j) not in order:
        return 0
    count = sum((i, k) in order and (k, j) in order for k in range(n))
    return LAYER[count] if count < len(LAYER) else 0


def reproduce(source_path=SOURCE):
    data = Path(source_path).read_bytes()
    assert sha256(data).hexdigest() == SOURCE_SHA
    source = json.loads(gzip.decompress(data))
    old_order = set(map(tuple, source['old_orders']['23']))
    geometries = {}
    for n in (25, 26):
        order = set(map(tuple, source['old_orders'][str(n)]))
        assert all(i != j and 0 <= i < n and 0 <= j < n for i, j in order)
        assert all((i, k) in order for i, j in order for j2, k in order if j == j2)
        assert {(i, j) for i, j in order if i < 23 and j < 23} == old_order
        assert not any(i >= 23 > j for i, j in order)
        terminal = n-1
        inner = tuple(range(23, terminal))
        predecessors = sorted(i for i, j in order if j == 23 and i < 23)
        assert sorted(i for i, j in order if j == terminal and i < 23) == predecessors
        c = {i: interval_coefficient(order, n, i, 23) for i in predecessors}
        terminal_c = {i: interval_coefficient(order, n, i, terminal) for i in predecessors}
        archived_pairs = {(i, j): Q(value) for i, j, value in source['old_coefficients'][str(n)]}
        for i in range(n):
            for j in range(23, n):
                assert archived_pairs.get((i, j), Q(0)) == interval_coefficient(order, n, i, j)
        for z in inner:
            assert sorted(i for i, j in order if j == z and i < 23) == predecessors
            assert {i: interval_coefficient(order, n, i, z) for i in predecessors} == c
            assert (z, terminal) in order and interval_coefficient(order, n, z, terminal) == 1
        assert sum(c.values()) == 18
        assert tuple(i for i in predecessors if c[i] != 0) == K
        maximal = [i for i in predecessors if not any((i, j) in order for j in predecessors)]
        assert maximal == [4, 5, 6, 21]
        if n == 26:
            assert (23, 24) not in order and (24, 23) not in order
        geometries[n] = (order, predecessors, c, terminal_c, inner)

    cases = {}
    for name, state in source['states'].items():
        n = state['n']
        if n == 23:
            continue
        parts = name.split('_')
        assert len(parts) == 3 and parts[0] == f'N{n}' and parts[1] in ('light', 'heavy')
        m = int(parts[2])
        assert 20 <= m <= 27
        order, predecessors, c, terminal_c, inner = geometries[n]
        y = [I.box(v) for v in state['y']]
        archived_w = [I.box(v) for v in state['w']]
        tau = I.point(2)
        W = I.point(Q(1, 2**m))
        assert y[n-1] == y[7] == tau
        assert archived_w[n-1] == W
        B = sum(c[i]*y[i] for i in predecessors)
        C = sum(c[i]*y[i].square() for i in predecessors)
        discriminant = B.square() - 18*(C+19)
        assert discriminant.lo > 0
        rad = sqrt_enclosure(discriminant)
        root = (B+rad)/18
        weight = W*(tau-root)/rad
        predecessor_maximum = I(max(y[i].lo for i in (4, 5, 6, 21)),
                                max(y[i].hi for i in (4, 5, 6, 21)))
        assert rad.lo > 0 and weight.lo > 0
        old_gaps = [(y[j]-y[i]).lo for i, j in old_order]
        assert all(gap > 0 for gap in old_gaps)
        domain_gaps = {str(i): str((root-y[i]).lo) for i in predecessors}
        assert all(Q(gap) > 0 for gap in domain_gaps.values())
        terminal_gap = tau-root
        assert terminal_gap.lo > 0
        assert all((tau-y[i]).lo > 0 for i in predecessors)
        archive_full_order_gap = min((y[j]-y[i]).lo for i, j in order)
        assert archive_full_order_gap > 0
        assert all(archived_w[z].lo > 0 for z in range(23, n))
        new_checks = {}
        for z in inner:
            density_residual = 19+sum(c[i]*(y[z]-y[i]).square() for i in predecessors)
            clock_residual = archived_w[z]*(18*y[z]-B)-W*(tau-y[z])
            assert density_residual.contains_zero() and clock_residual.contains_zero()
            assert root.overlap(y[z]) and weight.overlap(archived_w[z])
            new_checks[str(z)] = {
                'archived_clock': y[z].data(),
                'archived_weight': archived_w[z].data(),
                'clock_enclosure_overlaps_archive': root.overlap(y[z]),
                'weight_enclosure_overlaps_archive': weight.overlap(archived_w[z]),
                'clock_enclosure_contains_archive': root.encloses(y[z]),
                'weight_enclosure_contains_archive': weight.encloses(archived_w[z]),
                'archive_clock_contains_derived_enclosure': y[z].encloses(root),
                'archive_weight_contains_derived_enclosure': archived_w[z].encloses(weight),
                'archived_density_residual_enclosure': density_residual.data(),
                'archived_clock_residual_enclosure': clock_residual.data(),
            }
        # pi = 19*s*p_T = 19*p_y, with T=s*y and a*s^2=2/19.
        # All new intermediate clocks and weights coincide on the unique branch.
        pi = {
            str(i): (len(inner)*weight*c[i]*(y[i]-root)
                     + W*terminal_c[i]*(y[i]-tau)).data()
            for i in K
        }
        assert Q(pi['3'][0]) > 0 and Q(pi['15'][0]) > 0
        cases[name] = {
            'n': n, 'preparation': parts[1], 'm': m,
            'source_state_sha256': state['source_state_sha256'],
            'terminal_clock': tau.data(), 'terminal_weight': W.data(),
            'B': B.data(), 'C': C.data(), 'D': discriminant.data(),
            'sqrt_D': rad.data(), 'unique_new_clock': root.data(),
            'unique_new_weight': weight.data(),
            'old_predecessor_maximum': predecessor_maximum.data(),
            'new_clock_minus_old_predecessor_maximum': (root-predecessor_maximum).data(),
            'all_old_order_gaps_lower_bound': str(min(old_gaps)),
            'new_clock_minus_each_old_predecessor_lower': domain_gaps,
            'terminal_minus_new_clock': terminal_gap.data(),
            'archive_full_order_gaps_lower_bound': str(archive_full_order_gap),
            'unique_admissible_conditional_branch_over_entire_old_clock_box': True,
            'archived_new_coordinate_compatibility_checks': new_checks,
            'scaled_covector_pi_19s_pT': pi,
            'all_other_old_clock_and_all_old_weight_covectors': '0',
            'scope': 'Uniform conditional new-block existence and uniqueness; archived overlap is necessary compatibility only. No new proof of full old-plus-new stationarity.',
        }
    assert len(cases) == 32
    geometric_record = {}
    for n, (order, predecessors, c, terminal_c, inner) in geometries.items():
        geometric_record[f'N{n}'] = {
            'old_predecessors_of_each_intermediate': predecessors,
            'maximal_old_predecessors': [4, 5, 6, 21],
            'coefficient_zero_old_predecessors_outside_K': [i for i in predecessors if i not in K],
            'intermediate_coefficients': {str(k): v for k, v in c.items()},
            'terminal_old_coefficients': {str(k): v for k, v in terminal_c.items()},
            'all_new_order_pairs': [list(pair) for pair in sorted(order) if pair[1] >= 23],
            'old_order_relation_count': len(old_order),
            'new_order_relation_count': sum(j >= 23 for i, j in order),
            'intermediates_incomparable': n == 26,
        }
    return {
        'schema_version': 'native_boundary_archive_v0_1',
        'status': 'PASS', 'input_sha256': SOURCE_SHA,
        'native_multi_birth_package_publication_commit': '30413d3801a31a9be891152e0d0930e408fb8317',
        'underlying_geometric_source_commit': 'e02a0df9b43ae70808d640923b0e4f65336d8b6c',
        'older_snapshot_internal_source_commit': source['source_commit'],
        'normalization': 'T=s*y, s=sqrt(2/(19*a)), a>0; 19*s*p_T = pi',
        'arithmetic': 'Exact fractions and outward dyadic sqrt enclosures; no floating arithmetic, midpoints or fitted terminals.',
        'sqrt_enclosure_bits': SQRT_BITS,
        'geometries': geometric_record,
        'cases': cases,
        'counts': {
            'archived_cases': len(cases),
            'uniform_unique_conditional_branches': len(cases),
            'new_clock_and_weight_pairs_checked': sum(len(c['archived_new_coordinate_compatibility_checks']) for c in cases.values()),
            'covector_components_enclosed': len(cases)*len(K),
            'full_archive_order_relation_checks': sum(len(geometries[c['n']][0]) for c in cases.values()),
            'old_order_box_relation_checks': len(cases)*len(old_order),
        },
        'new_exact_old_plus_new_stationary_solution': 'NOT_PROVED_BY_THIS_INTERVAL_AUDIT',
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
    }


def summary(result):
    """Exact global enclosures; short decimal-grid fractions are outer bounds."""
    def metric(case, field):
        if field == 'D_raw':
            return I.box(case['D'])
        if field == 'r_minus_L':
            return I.box(case['new_clock_minus_old_predecessor_maximum'])
        if field == 'tau_minus_r':
            return I.box(case['terminal_minus_new_clock'])
        if field == 'w_over_W':
            return I.box(case['unique_new_weight']) / I.box(case['terminal_weight'])
        if field == 'scaled_pi15_over_W':
            return I.box(case['scaled_covector_pi_19s_pT']['15']) / I.box(case['terminal_weight'])
        raise ValueError(field)
    groups = {'all': list(result['cases'].items())}
    for n in (25, 26):
        for prep in ('heavy', 'light'):
            groups[f'N{n}_{prep}'] = [(name, case) for name, case in result['cases'].items()
                                      if case['n'] == n and case['preparation'] == prep]
    output = {}
    grid = 10**8
    for group, cases in groups.items():
        values = {}
        for field in ('D_raw', 'r_minus_L', 'tau_minus_r', 'w_over_W', 'scaled_pi15_over_W'):
            pairs = [(name, metric(case, field)) for name, case in cases]
            min_name, min_value = min(pairs, key=lambda item: item[1].lo)
            max_name, max_value = max(pairs, key=lambda item: item[1].hi)
            interval = I(min_value.lo, max_value.hi)
            outer_lo = Q((interval.lo.numerator*grid)//interval.lo.denominator, grid)
            outer_hi = Q(-((-interval.hi.numerator*grid)//interval.hi.denominator), grid)
            assert outer_lo <= interval.lo <= interval.hi <= outer_hi
            values[field] = {
                'exact_enclosure': interval.data(),
                'rational_outer_enclosure': [str(outer_lo), str(outer_hi)],
                'lower_endpoint_case': min_name, 'upper_endpoint_case': max_name,
            }
        output[group] = {'case_count': len(cases), 'bounds': values}
    return {
        'schema_version': 'native_boundary_archive_summary_v0_1',
        'status': 'PASS',
        'normalization': 'Raw y=T/s; L=max(y4,y5,y6,y21); pi15=19*s*p_T15. No a has been fixed.',
        'meaning': 'Inclusive uniform outer enclosures of conditional branches over all full old-clock boxes in each group; no midpoint evaluation.',
        'outer_grid_denominator': grid,
        'counts': result['counts'], 'groups': output,
        'archive_comparison': 'All 48 separate clock/weight coordinate comparisons overlap. This is not a joint old-plus-new stationarity certificate.',
    }


def main():
    if not __debug__:
        raise RuntimeError('Assertions must remain enabled for this verifier.')
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true', help='Create the initial deterministic result registers.')
    mode.add_argument('--check', action='store_true', help='Read-only verification (also the default).')
    parser.add_argument('--source', type=Path, default=SOURCE, help='Pinned source snapshot, verified by SHA-256.')
    args = parser.parse_args()
    result = reproduce(args.source)
    text = json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True)+'\n'
    summary_text = json.dumps(summary(result), indent=2, ensure_ascii=False, sort_keys=True)+'\n'
    path = ROOT/'Archivregister.json'
    if args.write:
        path.write_text(text, encoding='utf-8')
        (ROOT/'SUMMARY.json').write_text(summary_text, encoding='utf-8')
    else:
        assert path.read_text(encoding='utf-8') == text, 'Stored archive register differs'
        assert (ROOT/'SUMMARY.json').read_text(encoding='utf-8') == summary_text, 'Stored archive summary differs'
    print(json.dumps({'status': 'PASS', 'counts': result['counts'],
                      'register_sha256': sha256(text.encode()).hexdigest(),
                      'summary_sha256': sha256(summary_text.encode()).hexdigest()}, indent=2))


if __name__ == '__main__':
    main()
