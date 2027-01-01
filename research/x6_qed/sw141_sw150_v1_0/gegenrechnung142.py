"""SW142 independent local checks. Python 3.12 standard library only."""
from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
from itertools import product
import json


getcontext().prec = 115
ln2 = D(2).ln()
tau = 1 / ln2  # ps, SW134 witness


def show(x):
    return format(x, '.15E')


def edges():
    # SW92 connector. 3 ns pulse from rest. D driver adjusted by -1 ps.
    U, T = D(2000000)/4023, D(1100000)/4023
    up = T*(U/(U-250)).ln()
    down = D(3000) + T*(U*(1-(-3000/T).exp())/250).ln()
    span = down-up
    # Time to decay from actual end-of-pulse amplitude to 1/2
    fall = tau*(2*(1-(-span/tau).exp())).ln()
    details = []
    for n in [1, 5, 20, 50, 100, 150]:
        h = D(2)**(-n)
        for rising in (True, False):
            sample = D(4750 if rising else 7750)
            start = sample-h-(up if rising else down-1+fall)
            assert 2000 < start+up < 8000
            def at_probe(delay):
                a = start+up-1+(delay if rising else 0)
                b = start+down-1+(0 if rising else delay)
                assert a < sample
                peak = 1-((a-min(sample,b))/tau).exp()
                return peak*((min(sample,b)-sample)/tau).exp()
            ref, changed = at_probe(0), at_probe(2*h)
            assert (ref-D('.5'))*(changed-D('.5')) < 0
            assert (ref > changed) == rising
            # Integrate |difference| by separately adding rise and tail.
            area = rectangular_area(2*h)
            assert abs(area/(2*h)-1) < D('1e-36')
            details.append(dict(n=n, rising=rising, start_ps=show(start),
                                signed_gap=show(changed-ref), area_ps=show(area)))
    return dict(up_ps=show(up), down_ps=show(down), rows=details)


def rectangular_area(width):
    peak = 1-(-width/tau).exp()
    charge = width-tau*peak
    tail = tau*peak
    assert charge >= 0 and tail > 0
    return charge+tail


def restricted():
    out = []
    for w in map(D,['20','2','1','0.5','0.000001','1e-48']):
        width = tau*(1+(w/tau).exp()).ln()
        # Independent inversion by bisection of the loaded threshold duration.
        lo, hi = D(1), D(22)
        for _ in range(245):
            mid = (lo+hi)/2
            high = mid - 1 + tau*(2*(1-(-mid/tau).exp())).ln()
            if high < w:
                lo = mid
            else:
                hi = mid
        assert abs(width-mid) < D('1e-70')
        assert width > 1
        out.append(dict(logic_ps=str(w), area_ps=show(rectangular_area(width)),
                        excess_above_one_ps=show(width-1)))
    return out


def pulse(x):
    return Q(3,4)*(1-x*x)**2 if abs(x) < 1 else Q(0)


def quadrature(h, polarity):
    # Boole rule on [-h,h] integrates degree <=5 exactly.
    x = [Q(j,2) for j in range(-2,3)]
    weights = [7,32,12,32,7]
    point = [polarity*pulse(z) for z in x]
    return h * sum(c*v for c,v in zip(weights,point))/45


def compact():
    out = []
    for n in (1, 2, 4, 8, 16, 32, 64, 128):
        h = Q(1,2**n)
        for b in (0,1):
            sig = 1-2*b
            assert (b+sig*pulse(0) > Q(1,2)) != bool(b)
            area = quadrature(h,sig)
            assert area == sig*4*h/5
            assert abs(area)/8+Q(2,100) < Q(1,4)
            assert abs(area)/32+Q(1,100) < Q(1,16)
        hd = D(h.numerator)/h.denominator
        # Per volt, 25 ohms, C = 40/ln(2) fF
        i = D('0.75')/25 + D('0.040')/ln2 * 2/D(3).sqrt()/hd
        out.append(dict(n=n,h_ps=str(h),abs_area_ps=str(abs(area)),
                        current_bound_A_per_V=show(i)))
    return out


def load():
    corners = []
    for r,a,j,p,v,l,f in product((20,30),(0,100),(10,20),(5,10),*[(2,3)]*3):
        corners.append((r*(a+j+p+v+l+f),r*(v+l+f)))
    times, delta = zip(*corners)
    assert (min(times),max(times)) == (420,4170)
    assert max(delta)*ln2/1000 < D('0.20')
    return dict(corners=len(corners),half_step_ps=[show(t*ln2/1000)
                for t in (min(times),max(times))],
                extra_step_max_ps=show(max(delta)*ln2/1000),
                witness_load_fF=show(40/ln2))


if __name__ == '__main__':
    print(json.dumps(dict(corners=load(), isolated_rc=restricted(),
                          crossing=edges(), compact=compact()),
                     sort_keys=True, indent=2))
