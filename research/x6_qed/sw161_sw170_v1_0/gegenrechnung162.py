"""Independent SW162 audit. ps, fF, ohm, mA/V. Python 3.12, no study imports."""
from fractions import Fraction as F
from itertools import product
from math import exp, expm1, log, sqrt, factorial
import json


def f(x):
    return round(float(x), 10)


def loads():
    # Original, J, cell, V, L, F, W and apparatus. Ck is part of apparatus.
    terms = [(0,100),(10,20),(5,10),(2,3),(2,3),(2,3),(.10,.25),(.2,.6)]
    stats = []
    for c in product(*terms):
        cd = sum(c)
        for r,k,err in product((20,30),(.05,.10),(-.01,.01)):
            tau = cd*r/1000
            shift = (cd-sum(c[:6]))*r*log(2)/1000
            assert 1000/r <= 50 and k < c[-1]
            assert abs(shift+err) < .05
            stats.append(dict(total_fF=cd,coupling=k/cd,tau_ps=tau,
                              half_ps=tau*log(2),unlimited_slope=1/tau,
                              half_charge=cd/2,additional_AC_ps=shift,
                              additional_B_ps=shift+err))
    bounds = {}
    for key in stats[0]:
        vals = [s[key] for s in stats]
        bounds[key] = list(map(f, [min(vals),max(vals)]))
    bounds['corners']=len(stats)
    for mark in ('AC','B'):
        delta = max(map(abs,bounds['additional_'+mark+'_ps']))
        bounds['P_conditional_'+mark+'_ps'] = f(49.95+delta)
    return bounds


def clock(n,spacing=32000000,local=12):
    # Sample centres, integer 10^-6 ps ticks for the phase upper bound.
    total = 80000*n+60000
    peak = count = 0
    first_peak = None
    sections = []
    for j,x in enumerate(range(0,total,spacing)):
        y = min(x+spacing,total)
        largest = 0
        for s in range(x+750,y,1000):
            phase = min(16000000+s,22000000+s-x,22000000+y-s)
            largest = max(largest,phase)
            if phase > peak:
                first_peak = s//1000
                peak = phase
            count += phase+local*1000000 > 50000000
        sections.append(largest)
    return dict(marks=len(sections)+1, points=total//1000,
                first_last_phase=[sections[k]/1e6 for k in (0,-1)],
                max_phase=peak/1e6, first_peak_index=first_peak,
                P_peak_ps=f(peak/1e6+local), over_50=count)


def sequence():
    # External pulse pair from SW152. Reconstruct the driver gap independently.
    t = 1100000/4023
    q = 250*4023/2000000
    peak = -expm1(-3000/t)
    def gap(p):
        return p+t*log((1-peak*exp(-p/t))/(1-q))-t*log(peak/q)
    l,r = 180.,200.
    for _ in range(60):
        mid = (l+r)/2
        if gap(mid) > 2.891:
            r = mid
        else:
            l = mid
    assert abs(gap(r)-2.891) < 1e-10
    low = [exp(-gap(r)/tau) for tau in (4.17,4.1955)]
    assert low[0] < .5 < low[1]
    return dict(pause_ps=f(r), gap_ps=f(gap(r)), trough=list(map(f,low)),
                charge_ratio_new=f(2*(1-low[1])))


def exp_upper(x):
    # Positive tail bounded by geometric series or alternating upper sum.
    assert -2 < x < 1
    s = sum(x**k/factorial(k) for k in range(13))
    if x > 0:
        s += x**13/factorial(13)/(1-x/14)
    return s


def rc_certificate(lam):
    # Conservative left branch discards all samples earlier than -0.24 ps.
    t = F(213,500)
    h = F(1,2)+lam
    vertices = []
    for w,r in product((F(2,5),F(3,5)),(F(0),F(1,5))):
        a,b = min(w/2-r,F(6,25)), w/2+r
        lower = ((1+lam)*a-lam*b+h*t*(2-exp_upper(a/t)-exp_upper(-b/t)))/w
        vertices.append(f(lower))
        assert lower > F(26335,100000)
    # Midpoint rule on the untruncated lower envelope via a prefix sum.
    dt = .0005
    L = float(lam)
    pref = [0.]
    for k in range(-600,1000):
        s = (k+.5)*dt
        y = (1+L if s<0 else -L) + (-1 if s<0 else 1)*float(h)*exp(-s/float(t))
        pref.append(pref[-1]+dt*max(0,y))
    grid = [(pref[600+center+half]-pref[600+center-half])/(2*half*dt)
            for center in range(0,401,2) for half in range(400,601)]
    assert min(grid) > .26335
    return dict(lam=f(lam),certificate_corners=vertices,
                grid=len(grid),grid_min=f(min(grid)),limit_mA_per_V=f(lam*1000/30))



def tight(current, height):
    # Independent numeric grid of the worst envelope. No closed-form antiderivative.
    t=.426
    lam=current*.020
    dt=1/40000
    prefix=[0.]
    for k in range(-14000,22000):
        s=(k+.5)*dt
        z=((1-height if s<0 else height)+lam)*exp(-s/t)
        y=1+lam-z if s<0 else z-lam
        prefix.append(prefix[-1]+max(0,y)*dt)
    def mean(k,h):
        return (prefix[14000+k+h]-prefix[14000+k-h])/(2*h*dt)
    corners=[mean(k,h) for h in (8000,12000) for k in (-610,7390)]
    assert (min(corners)>.25)==(current<10.316)
    # Interpolate both crossings between adjacent centres in the widest case.
    roots=[]
    for k in range(-2000,10000):
        left,right=mean(k,12000)-.25,mean(k+1,12000)-.25
        if left*right<0:
            roots.append((k+left/(left-right))*dt)
    assert len(roots)==2
    span=roots[1]-roots[0]
    assert (span>.20)==(current<10.316)
    return dict(J_mA_per_V=current,peak=height,mean_corners=list(map(f,corners)),
                centre_crossings_ps=list(map(f,roots)),dwell_ps=f(span),step_ps=dt)

def slope():
    # Independently integrate the tent lower envelope by linear segments.
    def area(y,s):
        return (1/4-max(0,.5-s*y)**2)/(2*s)
    def worst(s):
        return min((area(a/2-.1,s)+area(a/2+.1,s))/a
                   for a in (i/10000 for i in range(4000,6001)))
    lo,hi=1.,2.
    for _ in range(42):
        mid=(lo+hi)/2
        if worst(mid)>.25:
            lo=mid
        else:
            hi=mid
    root=5*(sqrt(5)-1)/4
    assert lo <= root <= hi
    m,s,C=.501,2.30,21.3
    assert C*s<50 and m*m/s/.6<.20
    return dict(star=f(root),widths=2001,net_limit_mA_per_V=f(C*root),
                min_C_for_55_fF=f(55/root),
                short_half_rise_lower_ps=f(C/(2*55)),
                ideal_50=dict(peak=m,net_peak=f(C*s),W_max=f(m*m/s/.6),
                              logic_width=f(2*(m-.5)/s)),
                regular_limit_delay_ps=f(2.797*(50/(C*root)-1+log(C*root/50))))


if __name__=='__main__':
    full=clock(36000)
    old=clock(36000,40000000,9)
    assert full['points']==2880060 and full['first_peak_index']==47999
    assert full['over_50']==0 and old['over_50']==142000
    assert .030*1.6556 < .05
    out=dict(loads=loads(),clock=dict(full=full,first=clock(1),SW75=old),
             sequence=sequence(),slope=slope(),
             coupled=[tight(10.315,.5),tight(10.316,.5000001)],
             W=[rc_certificate(x) for x in (F(1,20),F(3,20))])
    print(json.dumps(out,sort_keys=True,indent=2))
