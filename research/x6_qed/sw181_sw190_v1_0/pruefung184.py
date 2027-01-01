"""SW184. Compare programmed observations, independent calculations and replays."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / 'sw161_sw170_v1_0'
R = HERE.parent / 'sw171_sw180_v1_0'
sys.path.insert(0, str(BASE))
from pruefung164 import check


def replay(quick=False):
    if not __debug__:
        raise RuntimeError("Assertions required")
    local = check(HERE, 'versuch183')
    proof = check(HERE, 'gegen184')
    critique = check(HERE, 'kritik184')
    assert critique['check_count'] == 9 and critique['peaks'] == 40
    assert proof['clock']['old']['violations'] == 142000
    assert proof['clock']['full']['points'] == 2880060
    assert proof['loads']['corners'] == 4096
    assert [r['D'] for r in local['local_order']] == [0, 1, 0]
    assert all(x['veto_frame_tests'] == 29 for x in local['frames'].values())
    assert len(local['regular_edges']) == 15
    profiles = local['profiles']
    assert len(profiles) == 8
    for name, p in profiles.items():
        row = proof['charge'][name]
        assert row['grid_samples'] == 54
        assert abs(row['ideal_each'] - p['ideal_each']) < 1e-10
        assert row['codes_23'] == p['codes']['A'][0] + p['codes']['B'][0]
        assert max(abs(x-y) for x, y in zip(row['filtered_parts_23'], p['prefiltered'])) < 2e-7
    assert abs(profiles['triple']['ideal_each']*2 - 2.385) < 1e-10
    reg = check(HERE.parent / 'sw131_sw140_v1_0', 'kontrollen134', not quick)
    assert reg['frames'] == 2355 and reg['regression']['SW85'] == 20
    assert reg['regression']['SW95'] == 93 and reg['regression']['earlier'] == 14
    old = check(R, 'serien174', False)
    first = check(BASE, 'serien164', False)
    new = check(HERE, 'serien184', not quick)
    assert len(new) == len(old) == len(first) == 4
    for x, y, z in zip(new, old, first):
        for key in ('run', 'all5', 'P_sha256', 'ids', 'bounds', 'decision'):
            assert x[key] == y[key] == z[key]
        assert x['ids'] == 36000 and x['clear'] == list('ABC')
        bounds = x['bounds']
        assert x['decision'] == (bounds['XY'] > max([4000]+[v for k,v in bounds.items() if k!='XY']))
    assert [x['decision'] for x in new] == [True, True, False, True]
    assert len(new[0]['cases']) == 16
    assert {(c['index'], c['name']) for c in new[0]['cases']} == {
        (i, p) for i in (23, 26) for p in profiles}
    for c in first[0]['cases']:
        if c['profile']['name'] in ('small', 'smooth', 'narrow'):
            assert c['profile']['throughput_bounds'][1] < 1.1
    for c, prev in zip(new[0]['cases'], old[0]['cases']):
        for key in ('index', 'name', 'D', 'stored'):
            assert c[key] == prev[key]
        assert c['legacy_clear'] == prev['same_all_visible']
        assert c['R_code'] == prev['code']
        assert c['D'] != c['stored'] == int(c['index']==26)
        name = c['name']
        silent = name in ('SW155_short', 'narrow')
        assert set(c['results']) == set('ABC')
        for k, result in c['results'].items():
            reference = proof['charge'][name]['codes_'+str(c['index'])]
            codes = reference[2:] if k=='B' else reference[:2]
            if k=='C':
                codes += [100*c['stored']]*2
            assert result['codes'] == codes and not result['alarm']
            assert result['charge_clear'] == profiles[name]['charge_only'][k]
            assert result['visible_equal'] == silent
            allow = silent or (k=='C' and name in ('small', 'smooth'))
            assert allow == (result['charge_clear'] and c['legacy_clear'])
            assert result['released_ids'] == (36000 if allow else 0)
            assert result['SW16'] is (True if allow else None)
    print('SW184 OK | 4 intact series | 16 variants per device |',
          'archived series and old regressions' if quick else 'full replay')


if __name__ == '__main__':
    replay('--quick' in sys.argv)
