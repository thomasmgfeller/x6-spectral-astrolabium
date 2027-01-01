"""SW206/207. Exact fs grid, robust interval rules and current margins."""
from fractions import Fraction as Q
import json, math
values = [d for d in range(-30,31) if abs(d)>20]
assert len(values)==20 and min(map(abs,values))==21
checks=[]
for err in (0,1,2,5,8,10,11,15,20,21):
    limit = 20-err
    max_intact = 20-2*err
    for x in range(-65,66):
        for e in range(-err,err+1):
            ok=abs(x+e)<=limit
            assert not ok or abs(x)<=20
            assert ok or abs(x)>max_intact
    checks.append(dict(error_fs=err, accept_radius_fs=limit if limit>=0 else None,
                       intact_radius_fs=max_intact if max_intact>=0 else None))
assert Q(53)/Q('21.35') == Q(1060,427)
assert Q(53,1)*Q(18,100)==Q(477,50)
print(json.dumps(dict(late_early_fs_grid=values,monitor=checks,
    extra_R_at_1fF_ohm=[round(t/math.log(2),8) for t in (20,30)],
    slope_per_ps=str(Q(1060,427)), budget_headroom_mA_V=str(Q('21.35')*Q('2.5')-53),
    half_swing_min_fs=str(Q('21.35')*500/53)),indent=2,sort_keys=True))
