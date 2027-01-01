"""Reproduce local traces and verify complete release decisions."""
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys

HERE=Path(__file__).resolve().parent
PREV=HERE.parent/'sw161_sw170_v1_0'
sys.path.insert(0,str(PREV))
from pruefung164 import check


def replay(quick=False):
    if not __debug__:
        raise RuntimeError("Assertions required")
    primary=check(HERE,'richtung173')
    independent=check(HERE,'gegen174')['profiles']
    triple=check(HERE,'kritik174')['shifts_from_healthy']
    assert len(primary)==16 and len(independent)==6
    for test in primary:
        assert test['grid']==861
        label='nominal_23' if test['sign']==1 else 'nominal_26'
        if test['name'] in ('central','triple'):
            row=next(row for row in triple if row['start']==int(label[-2:]))
            exact=row['central_only' if test['name']=='central' else 'triple']
            if test['name']=='triple':
                assert test['max_peak']==float(Fraction(row['peak_abs']))<.095
        else:
            row=next(row for row in independent if row['name']==test['name'])
            exact=row[label]
            assert row['grid_count']==810
            for raw,v in zip(row['max_abs_interval_no_noise'],('min_peak','max_peak')):
                assert abs(float(Fraction(raw))-test[v])<1e-11
        assert all(abs(float(Fraction(x))-v)<1e-11 for x,v in zip(exact,test['nominal']))
    reg=check(HERE.parent/'sw131_sw140_v1_0','kontrollen134',not quick)
    assert reg['frames']==2355 and reg['regression']['SW85']==20
    assert reg['regression']['SW95']==93 and reg['regression']['earlier']==14
    clock=check(PREV,'gegenrechnung162')['clock']
    assert clock['SW75']['over_50']==142000
    base=check(PREV,'serien164',False)
    new=check(HERE,'serien174',not quick)
    assert len(new)==len(base)==4
    for x,y in zip(new,base):
        assert all(x[k]==y[k] for k in ('run','all5','P_sha256','ids','bounds','decision'))
        assert x['ids']==36000 and x['clear']==['B','R']
        bounds=x['bounds']
        assert x['decision']==(bounds['XY']>max([4000]+[v for k,v in bounds.items() if k!='XY']))
    cases=new[0]['cases']
    assert len(cases)==16
    assert {(c['name'],c['index']) for c in cases}=={
        (p['name'],23 if p['sign']==1 else 26) for p in primary}
    for c in cases:
        assert c['same_prior_record'] and c['D']!=c['stored']==int(c['index']==26)
        ref=next(p for p in primary if p['name']==c['name'] and p['sign']==1-2*c['stored'])
        assert ref['nominal']==c['nominal_pair']
        blocked=c['name'] in ('SW155','smooth155','central')
        assert c['same_all_visible']==(not blocked)==(c['code']==1)
        assert c['released_ids']==(0 if blocked else 36000)
        assert c['SW16'] is (None if blocked else True)
    for case in base[0]['cases']:
        assert case['released_ids']['B']==36000
        assert any(x['name']==case['profile']['name'] and x['index']==case['index']
                   and x['D']==case['D'] for x in cases)
    print('SW174 OK | 4 intact series | 6 vetoes, 10 false releases |',
          'archived series and old regressions' if quick else 'full replay')


if __name__=='__main__':
    replay('--quick' in sys.argv)
