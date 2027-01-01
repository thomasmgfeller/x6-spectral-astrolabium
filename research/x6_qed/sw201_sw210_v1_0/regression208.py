"""Independent NEW observables with SW184 as prior-stage cache."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("enable assertions")
here = Path(sys.argv[1]) if len(sys.argv) == 2 else Path(__file__).resolve().parent
baseline = json.loads((here.parent/'sw181_sw190_v1_0/serien184.json').read_bytes())
profiles = dict(SW155=('0.75','0.09375',1), SW155_short=('0.75','0.0000015',1),
                smooth155=('0.75','0.1',3), small=('0.52','0.06',1),
                smooth=('0.52','0.06',3), narrow=('0.52','0.000001',3),
                central=('0.53','0.1',1), triple=('0.53','0.1',1))


def evaluate(name, b):
    h,d,p = profiles[name]
    parts = [(F(0),F(h),F(d),p)]
    if name == 'triple':
        parts += [(F(i,100), F('0.33125'), F('0.08'), 1) for i in (-37,37)]
    width = F('0.13')
    area = duration = F(0)
    for center, height, radius, power in parts:
        assert F(1,4) < height <= F(3,4)
        assert all(abs(center-c)>radius+r for c,_,r,_ in parts if c!=center)

        def pulse(dist):
            u = abs(dist)/radius
            return height*((1-u) if power == 1 else (1-u*u)**3)

        lo, hi = F(0), radius
        for _ in range(65):
            mid = (hi+lo)/2
            if pulse(mid)>=F(1,4):
                lo = mid
            else:
                hi = mid
        assert (2*lo>=F('0.05')) == (2*hi>=F('0.05'))
        assert round(2*lo,10) == round(2*hi,10)
        duration = max(duration, lo+hi)
        for a,z in ((center-radius, center), (center, center+radius)):
            a,z = max(-width,a), min(F(0),z)
            if a < z:
                area += (z-a)*sum(k*pulse(a+i*(z-a)/6-center)
                    for i,k in enumerate((41,216,27,272,27,216,41)))/840
    value = 100*(b+(1-2*b)*area/width)
    assert abs(value%1-F(1,2)) > F(1,10**6)
    return int(value+F(1,2)), float(round(duration,10)), duration>=F('0.05')


def time_check():
    # ln 2 as 2 atanh(1/3) with a geometric tail bound
    x = F(1,3)
    lo = 72*sum(x**i/i for i in range(1,24,2))
    hi = lo + 72*x**25/25/(1-x*x)
    assert 20 < lo < hi < 30 and 100 < 130+lo < 130+hi < 160
    assert F(160,130)*F(1,2**500) < F(1,200)
    assert hi/1000+64 < 190
    assert round(lo,8)==round(hi,8)
    return dict(delay_fs=float(round(lo,8)), start23_code=0,
                physical_end_ok=False, width_ok=True, replica_end_fs=0)


cases = []
checks = []
for row in baseline:
    xy = row['bounds']['XY']
    best = max(v for k,v in row['bounds'].items() if k!='XY')
    assert row['decision'] == (xy > max(4000,best))
    assert row['ids']==36000 and 'C' in row['clear']
    checks.append([row['run'],row['all5'],row['decision']])
    for item in row.get('cases',[]):
        assert row['run']==6901 and row['all5']
        idx,name = item['index'],item['name']
        b = {23:0,26:1}[idx]
        assert item['stored']==b and item['D']==1-b
        prior = item['results']['C']
        old = item['legacy_clear'] and prior['charge_clear'] and not prior['alarm']
        assert prior['released_ids'] == 36000*old
        code,t,veto = evaluate(name,b)
        new = not veto and abs(code-100*b)<=23
        accept = old and new
        cases.append(dict(index=idx, profile=name, code=code, dwell_ps=t,
            dwell_veto=veto, prior_clear=old, new_clear=new, ids=36000*accept,
            identical=prior['visible_equal'] and code==100*b and not veto,
            SW16=row['decision'] if accept else None, wrong_bit_released=accept))

assert len(cases)==16 and {(c['profile'],c['index']) for c in cases}=={
    (p,i) for p in profiles for i in (23,26)}
assert checks==[[6901,True,True],[6901,False,True],[6902,False,False],[6903,False,True]]
# Only now read the outputs under review.
reference = json.loads((here/'serien204.json').read_bytes())
assert cases == reference[0]['cases']
assert [[*a['epoch'],a['SW16']] for a in reference] == checks
print(json.dumps(dict(controls=checks, closing=time_check(), cases=cases),
                 indent=2,sort_keys=True))
