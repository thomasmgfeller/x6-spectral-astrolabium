"""Recompute independent checks and bind them to the archived SW184 series."""
from fractions import Fraction as Q
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'sw181_sw190_v1_0'
sys.path.insert(0, str(OLD))
from pruefung184 import check, replay as previous


def replay(quick=False):
    if not __debug__:
        raise RuntimeError('Assertions required')
    previous(quick)
    values = check(HERE, 'filter194')
    audit = check(HERE, 'kritik194')
    proof = check(HERE, 'gegen194')
    assert len(proof['unbounded']) == 6 and len(proof['signed_steps']) == 5
    assert proof['adaptive']['shared'] == ['0',1,'0']
    assert all(Q(r['point']) < Q(r['peak_upper']) for r in proof['continuous'])
    assert all(Q(r['singular_L1_squared']) < Q(r['singular_L1_bound'])**2
               for r in audit['filters'])
    p = values['profiles']['narrow']
    assert Q(p['box_sup']) == Q(13,5)
    assert Q(p['triangle_sup']) == Q(audit['base']['narrow_area']) == Q(p['rectified_L1'])/10
    forty = audit['forty']
    assert forty['count'] == 40
    assert forty['matched']['peak_abs'] == ['1007/400', '0', '0', '1007/400']
    assert forty['nominal']['C_codes_at_23_26'] == [1,99]
    assert Q(forty['near_matched_9_cases_max_inside']) < Q(1,1000)
    old = check(OLD, 'serien184', False)
    assert len(values['series']) == len(old) == 4
    for x, y in zip(values['series'],old):
        assert x['epoch']==[y['run'], y['all5']] and x['SW16']==y['decision']
        assert x['ids']==y['ids']==36000
        assert len(x['cases']) == len(y.get('cases',[]))
        for a,b in zip(x['cases'],y.get('cases',[])):
            assert (a['name'],a['index']) == (b['name'],b['index'])
            for k in 'ABC':
                r=a['results'][k]
                assert r['visible_equal'] == b['results'][k]['visible_equal']
                assert r['ids']==(36000 if r['visible_equal'] else 0)
                assert r['SW16'] is (True if r['visible_equal'] else None)
    print('SW194 OK | analytic controls and extended charge readers | 4 x 3 overlaps')


if __name__=='__main__':
    replay('--quick' in sys.argv)
