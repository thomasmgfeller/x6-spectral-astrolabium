"""SW33. Exact rational certificates for two 3 ns drives. Python 3.11+."""
from fractions import Fraction as Q
from math import factorial
import json

# Units V, ns. Bound exp(-x) by reciprocal partial sums of exp(x).
def decay(x):
    n = 6
    assert 0 < x < n + 2 and isinstance(x, Q)
    p = sum(x**i / factorial(i) for i in range(n + 1))
    tail = x**(n+1) / factorial(n+1) / (1 - x / (n+2))
    return 1 / (p + tail), 1 / p

def load(z):
    g = 2*Q(1,50) + Q(1,10000) + z*Q(1,20000)
    return Q(1,50)/g, Q(6+z,1000)/g

def certificate():
    v, tau = load(2)
    old, told = load(0)
    qlo, qhi = Q('.225'), Q('.275')
    peak = Q('.49')
    # exp(x) > 1 + x + x^2/2, no assumption of full settling
    x = 3/tau
    assert v*(1-1/(1+x+x*x/2)) > peak
    bounds = {}

    def check(key, volts, op, ref):
        # Round outwards to a whole microvolt only for presentation.
        uv = volts*1000000
        if op == '>':
            outward = uv // 1
            assert outward > ref*1000000
        else:
            assert op == '<'
            outward = -((-uv) // 1)
            assert outward < ref*1000000
        bounds[key] = [op, outward]

    rise = Q('.17')
    check('rising_170ps_from_zero', v*(1-decay(rise/tau)[1]), '>', qhi)
    check('falling_170ps_from_maximum', v*decay(rise/tau)[1], '<', qlo)
    a, b = Q('.18'), Q('.24')
    residual = Q('.14')
    fall, recovery = Q('.11'), Q('.10')
    check('falling_110ps', peak*decay(fall/tau)[0], '>', qhi)
    check('falling_180ps', v*decay(a/tau)[1], '<', qlo)
    check('falling_240ps', peak*decay(b/tau)[0], '>', residual)
    check('second_rising_100ps', v-(v-residual)*decay(recovery/tau)[1], '>', qhi)
    check('old_falling_120ps', old*decay(Q('.12')/told)[1], '<', Q('.25'))
    check('new_falling_120ps', peak*decay(Q('.12')/tau)[0], '>', Q('.25'))

    # Open flank separation and low-time bounds on closed drive intervals.
    def family(left, right, low_bound, direction):
        assert 2 < left-rise and right+rise < 8 < 9
        if direction == '<':
            assert low_bound < Q('.25')
            n = 1
        else:
            assert direction == '>' and low_bound > Q('.25')
            n = 2
        return dict(drive_spacing_ps=[int(t*1000) for t in (left,right)],
                    low_ps=[direction,int(1000*low_bound)],
                    crossings=2, H=1, W=1, Z1=n, Z2=n,
                    count_mismatch=(n != 1))

    wide = family(Q(4), Q('7.8'), 1-rise, '>')
    close = family(3+a, 3+b, b+recovery-fall, '<')
    assert 3+a <= Q('3.2') <= 3+b and 4 <= 6 <= Q('7.8')
    assert Q('4.5')+3+b+recovery < 8  # START
    assert 34+3+b+recovery < 38        # data, tick 3
    return dict(volts=str(v), tau_ns=str(tau), bounds_uV=bounds,
                close=close, wide=wide)

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O')
    print(json.dumps(certificate(), indent=2, sort_keys=True))
