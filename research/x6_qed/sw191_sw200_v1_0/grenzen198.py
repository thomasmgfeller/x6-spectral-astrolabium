"""SW198. Conditional specifications only. Time ps, C fF, I/U mA/V."""
from fractions import Fraction as Q
from itertools import product
import json


def area_delay(w, delta):
    left, right = delta-w, delta
    primitive = lambda t:t*abs(t)/2
    return (primitive(right)-primitive(left))/w


def permit(code, stored):
    if type(stored) is not int or stored not in (0,1):
        return False
    if type(code) is not int or not 0 <= code <= 100:
        return False
    return 2*code+53 < 100 if stored == 0 else 2*code-53 > 100


def calculate():
    budgets = dict(port=Q(50), local=Q('1.2'), sensor=Q('.4'), supply=Q('.5'),
                   ground_substrate=Q('.4'), coupling=Q('.3'), variable_C=Q('.2'))
    current=sum(budgets.values())
    c_min=Q('21.35')
    slope=Q('2.5')
    assert current == 53 and current/c_min < slope
    corners=[]
    for cap,signs in product((c_min,Q(140)),product((-1,1),repeat=len(budgets))):
        net=sum(s*x for s,x in zip(signs,budgets.values()))
        assert abs(net)<=current
        corners.append(abs(net)/cap)
    assert max(corners)==current/c_min
    points=[(Q(i,1000),Q(j,1000)) for i in range(100,161) for j in range(-20,21)]
    delays=[area_delay(w,dt) for w,dt in points]
    worst=max(delays)
    err=Q('.015')+slope*worst
    assert worst==Q('.10') and err==Q('.265')
    assert points[delays.index(worst)]==(Q('.16'),-Q('.02'))
    counts=[]
    for b in (0,1):
        good=[m for m in range(101) if permit(m,b)]
        assert good==list(range(24) if b==0 else range(77,101))
        for m in good:
            lo,hi=max(0,Q(m,100)-err), min(1,Q(m,100)+err)
            assert hi<Q(1,2) if b==0 else lo>Q(1,2)
        assert all(permit(m,b) for m in ([0,1] if b==0 else [99,100]))
        assert not permit(-1,b) and not permit(101,b)
        counts.append([min(good),max(good)])
    for bad in (-1,2,True,None,'1'):
        assert not permit(100,bad) and not permit(0,bad)
    # An instantaneous change cannot be inferred from a per-cycle quota.
    pulse=[dict(halfwidth_ps=d,variation=Q('1.04'),peak_slope=Q('.52')/d)
           for d in (Q(1),Q(1,10),Q(1,10**6))]
    assert pulse[0]['peak_slope'] < slope < pulse[1]['peak_slope']
    return dict(limits=budgets,net_bound=current,corners=len(corners),
                max_slope=max(corners),slope_margin=slope-max(corners),
                budget_margin=c_min*slope-current,min_C=current/slope,
                window_grid=len(points),worst_delay=worst,error=err,
                codes=counts,quota_test=pulse,charge_per_volt_fC=[
                    dict(duration_ps=w,bound=current*w) for w in
                    (Q('.02'),Q('.16'),Q('.18'),Q(8),Q('8.2'))])


if __name__=='__main__':
    assert __debug__
    print(json.dumps(calculate(),sort_keys=True,indent=2,default=str))
