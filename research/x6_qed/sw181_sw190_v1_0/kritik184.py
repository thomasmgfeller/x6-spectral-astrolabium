"""SW184. Independent exact, local calculations. All time coordinates in ps."""
from fractions import Fraction as F
from itertools import product
import json

P = F(4, 19)
H = F('0.53')
D = F('0.004')
DEAD = F('0.001')
ERR = F('0.002')
EPS = F(1, 2**500)
MIN = F('0.18')
MAX = F('0.22')
WINDOW = F('0.20')
A = F('0.005')
DELTA = -A
CENTRES = range(-20, 20)
KNOTS = tuple(k*P+t for k in CENTRES for t in (-D, 0, D))


def pulse(s):
    k = round(s/P)
    return H*max(0, 1-abs(s-k*P)/D) if k in CENTRES else F(0)


def integrate(tau, delta):
    """Exact signed prefilter range and directional variations, not sampled."""
    L, M, U = delta-4, delta, delta+4
    knots = set(KNOTS)
    knots.update(t+tau for t in KNOTS)
    knots.update([M, L, U, L-WINDOW, U-WINDOW])
    knots = sorted(knots)
    f = [pulse(s) for s in knots]
    z = [(x-pulse(s-tau))/tau for x, s in zip(f, knots)]
    extrema = max(abs(y) for y, s in zip(z, knots) if L <= s <= U)
    global_peak = max(map(abs, z))
    assert global_peak + EPS/MIN < 5
    assert extrema + EPS/MIN < DEAD
    plus, minus = [F(0), F(0)], [F(0), F(0)]
    refs = [F(0), F(0)]
    for x, y, v, w in zip(knots, knots[1:], f, f[1:]):
        for i, edge in enumerate((L,U)):
            if edge-WINDOW <= x < y <= edge:
                refs[i] += (v+w)*(y-x)/(2*WINDOW)
        if L <= x < y <= U:
            side = int(x >= M)
            plus[side] += max(w-v, 0)
            minus[side] += max(v-w, 0)
    assert refs == [0,0]
    assert plus == minus == [19*H, 19*H]
    return extrema, global_peak, plus, minus


def envelope(lo, hi, plus, minus):
    """SW181 C, from available integral and reference codes."""
    r=F('0.05')
    return max(0, lo-r-minus, hi-r-plus), min(1, lo+r+plus, hi+r+minus)


def main():
    profiles=[]
    # First analytic bound. Smooth, narrow SW174 shape under all tolerances.
    narrow_area = F(32,35)*F('0.52')*F('0.000001')
    assert narrow_area/MIN + EPS + ERR < A
    assert (F('0.52')+EPS)/MIN < 5
    # Second analytic bound. A periodic segment survives small timing errors.
    step=F('0.000001')
    low, high = F('-0.006'), F('-0.0045')
    assert -P+D < low-WINDOW and high < -D
    assert MIN <= P-step < P+step <= MAX
    assert (step*H/D+EPS)/(P-step) < DEAD
    assert high+4 < 20*P-D and low-4-(P+step) > -21*P+D
    peak=F(0)
    largest=F(0)
    for tau,delta in product((P-step, P, P+step), (low, DELTA, high)):
        e, full, up, down = integrate(tau,delta)
        assert tau != P or e == 0
        peak=max(peak,e)
        largest=max(largest,full)
    assert 19*H-EPS > 2 and ERR < A
    # Prior detectors. Uniform bounds at both signs, in nominal loaded RC cell.
    area=H*D
    assert 3*P > F('0.60') and 2*P > F('0.26')
    assert 3*area/F('0.4')+EPS < F('0.20')
    assert 2*area/F('0.24')+2*EPS+F('0.005') < F('0.1')
    assert 40*area/8+EPS+F('0.02') < F('0.25')
    assert 40*area/32+EPS+F('0.01') < F(1,16)
    for b in (0,1):
        assert (b+(1-2*b)*pulse(F(0))>F('0.5')) == (b==0)
        nominal = envelope(b,b,0,0)
        # Including nearest-code ties at either endpoint.
        edges=(F(b), F(b)+(1-2*b)*F('0.01'))
        for l,h in product(edges,repeat=2):
            a,z=envelope(l,h,0,0)
            assert a <= z
            assert (z<F('0.5') if b==0 else a>F('0.5'))
        profiles.append(dict(start=23+3*b, stored=b, requested_D=1-b,
                             nominal_C=[str(x) for x in nominal],
                             A=[0,0], B=[0,0,0,0], C_reference=[b,b]))
    print(json.dumps(dict(
        model="SW181 local comparisons, nominal matched load",
        smooth_area_ps=str(narrow_area), smooth_per_sign_upper_except_RC_tail=str(narrow_area/MIN),
        period_ps=str(P), width_ps=str(2*D), amplitude=str(H),
        peaks=len(CENTRES), centre_interval_ps=[str(low),str(high)],
        max_filter_over_grid_per_ps=str(peak), check_count=9,
        full_peak_per_ps_on_grid=str(largest),
        ideal_per_direction_per_half_without_tail=str(19*H),
        ideal_per_direction_total_without_tail=str(38*H), profiles=profiles),
        indent=2, sort_keys=True))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    main()
