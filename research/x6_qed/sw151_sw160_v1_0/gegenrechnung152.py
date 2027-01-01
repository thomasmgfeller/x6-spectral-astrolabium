"""Independent SW152 checks. Times in ps, R in ohms, loads in fF."""
from decimal import Decimal as D, getcontext
from itertools import product
from math import exp, log, factorial
from fractions import Fraction as Q
import json

getcontext().prec = 48
LN2 = D(2).ln()
BASE = ((20, 30), (0, 100), (10, 20), (5, 10), (2, 3), (2, 3), (2, 3))
RS, CS, W = ('.10', '.20'), ('.50', '1.00'), ('.10', '.25')
CANDIDATES = {'Rs': (RS, (0,), (0,)), 'Cs': ((0,), CS, (0,)),
              'W': ((0,), (0,), W), 'RCW': (RS, CS, W)}


def num(x):
    return format(x, '.12f')


def load(extra):
    rows = []
    for data in product(*BASE, *extra):
        r, old, j, cell, v, l, f, rs, cs, w = map(D, data)
        c = old+j+cell+v+l+f
        q = c+cs+w
        tau = (r+rs)*q/1000
        delay = tau*LN2
        delta = delay-r*c*LN2/1000
        assert 0 < delta < D('.05')
        rows.append(dict(C_fF=q, tau_ps=tau, I_mA_per_V=1000/(r+rs),
                         half_charge_fC_per_V=q/2, three_quarter_charge_fC_per_V=q*D('.75'),
                         S_per_ps=1/tau, K_bound_per_ps=2/tau, delay_ps=delay,
                         extra_delay_ps=delta, P_conditional_ps=D('49.95')+delta))
    result = {k: [num(min(vals)), num(max(vals))] for k in rows[0]
              for vals in [[row[k] for row in rows]]}
    result['corners'] = len(rows)
    return result


def sequence():
    # Invert the delay between a falling and a following rising crossing.
    u, t, q, gap = D(2000000)/4023, D(1100000)/4023, D(250), D('2.891')
    peak = u*(1-(-3000/t).exp())
    pause = t*((peak/u)*(1+(u/q-1)*(gap/t).exp())).ln()
    down = t*(peak/q).ln()
    up = t*((u-peak*(-pause/t).exp())/(u-q)).ln()
    assert 0 < pause-down and 0 < up
    assert abs(pause+up-down-gap) < D('1e-40')
    first_high = 3000+down-t*(u/(u-q)).ln()
    out = {}
    for name, extra in {'old': ((0,), (0,), (0,)), **CANDIDATES}.items():
        r, c, w = (D(z[-1]) for z in extra)
        tau = (30+r)*(139+c+w)/1000
        high = 1-(-first_high/tau).exp()
        trough = high*(-gap/tau).exp()
        assert (trough < D('.5')) == (name == 'old')
        width = max(D(0), gap-tau*(2*high).ln()+tau*(2*(1-trough)).ln())
        out[name] = dict(low_ps=num(width), minimum=num(trough))
    return dict(pause_ps=num(pause), driver_low_ps=num(gap), responses=out)


def timing():
    marks = [i*32000000 for i in range(91)]+[2880060000]
    counts, peaks = [], []
    # 1e-6 ps units. Use the two cones in each segment, including the last.
    for j, (left, right) in enumerate(zip(marks, marks[1:])):
        l = (16 if j == 0 else 22)*1000000
        grid = range(left+750, right, 1000)
        counts.append(len(grid))
        peaks.append(max(min(l+(s-left), 22000000+(right-s)) for s in grid))
    assert max(peaks) == 37999750
    assert sum(counts) == 2880060
    return dict(samples=sum(counts), marks=len(marks),
                phase_grid_ps=[num(D(x)/1000000) for x in [peaks[0], max(peaks), peaks[-1]]],
                P_grid_with_full_allocation_ps=num(12+D(max(peaks))/1000000))


def w_certificate(lam, width):
    # Lower ln((1+lam)/(1/2+lam)) from 2 artanh, positive terms.
    # Upper exp(-x) by even alternating partial sum on [0,1].
    t = Q(211, 500)
    m, h = 1+lam, Q(1, 2)+lam
    r = (m-h)/(m+h)
    cut_lower = t*2*sum(r**i/i for i in range(1, 16, 2))
    assert cut_lower + t*2*r**17/(17*(1-r*r)) < Q(3, 10)
    b = width/2-Q(1,10)
    x = b/t
    assert 0 < x < 1
    upper = sum((-x)**i/factorial(i) for i in range(11))
    lower = (m*cut_lower+t*lam-b*lam-h*t*upper)/width
    assert lower > Q(25521, 100000)
    return lower


def w_bound(offset):
    # Time-of-violation proof, for all allowed W intervals. Supplement by
    # a grid check integrating the two branches separately in floating point.
    tau, lam = D('.422'), D(offset)
    half = D('.5')+lam
    cut = tau*((1+lam)/half).ln()
    assert cut < D('.3') and lam < half*(-D('.4')/tau).exp()
    def endpoint(a):
        b = a/2-D('.1')
        area = (1+lam)*cut+tau*lam-lam*b-half*tau*(-b/tau).exp()
        return area/a
    ends = [endpoint(D(a)) for a in ('.4', '.6')]
    assert min(ends) > D('.25')
    for a, endpoint_value in zip(['.4','.6'],ends):
        assert Q(endpoint_value) >= w_certificate(Q(lam),Q(a))
    t, z = float(tau), float(lam)
    h = z+.5
    samples = []
    for k in range(201):
        a = .4+k/1000
        for j in range(-100, 101):
            left = max(j/1000-a/2, t*log(h/(1+z)))
            right = j/1000+a/2
            pre = -(1+z)*left-t*h*(exp(-left/t)-1)
            post = h*t*(1-exp(-right/t))-z*right
            samples.append((pre+post)/a)
    assert abs(min(samples)-float(min(ends))) < 1e-13
    return dict(offset=offset, endpoints=list(map(num, ends)), grid=len(samples),
                minimum_grid=num(min(samples)), current_limit_mA_per_V=num(lam*1000/D('30.2')))


def shunt():
    tau = D('.10')*D('21.6')/1000
    length = D('.01')
    high = 1-(-length/tau).exp()
    span = length + tau*high.ln()
    peak = 1000/D('.10')
    assert high > D('.99') and 0 < span < length
    assert length/D('.4') < D('.20')
    return dict(tau_ps=num(tau), driver_ps=num(length), high=num(high),
                logic_ps=num(span), W_mean_upper=num(length/D('.4')),
                peak_mA_per_V=num(peak))


def checks():
    loads = {k: load(v) for k, v in CANDIDATES.items()}
    limits = []
    for added in (D(0), D('1.25')):
        limits.append(num((D(50)/LN2-30*added)/(139+added)))
    assert 32*(D(1)/16-D('.01')) == D('1.68')
    assert 32*(D(1)/16+D('.01')) == D('2.32')
    for s in (D('.01'), D(1)/24, D('.10'), D('.11'), D('.50')):
        floor = 12-144*s if 12*s <= D('.5') else 1/(4*s)
        assert (floor > D('2.32')) == (s < D(1)/D('9.28'))
    return dict(loads=loads, short=shunt(), sequence=sequence(), timing=timing(),
                W=[w_bound(x) for x in ['0', '0.05']],
                M=dict(allow_below_ps='1.68', veto_above_ps='2.32',
                       sufficient_slope_below=num(D(1)/D('9.28'))),
                max_Rs_ohm=limits, settling_upper=format((-D(330)/D('4.23555')).exp(), '.9E'))


if __name__ == '__main__':
    print(json.dumps(checks(), sort_keys=True, indent=2))
