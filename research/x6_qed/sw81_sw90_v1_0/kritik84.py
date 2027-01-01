"""SW84: independent rational bounds. No imports from the reader or simulators."""
from fractions import Fraction as F
from math import ceil, floor
import json

A = 10**6  # attoseconds per ps
V, T = F(2000, 4023), F(1100000, 4023)  # volt, ps


def log_bounds(x):
    """Positive series for log(x), x >= 1. Bound tail by a geometric sum."""
    z = (x-1)/(x+1)
    assert isinstance(z, F) and 0 <= z < 1
    n = 16
    s = 2*sum(z**k/k for k in range(1, 2*n, 2))
    return s, s+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def negexp(x):
    """exp(-x) via reciprocal of the positive series with a geometric tail."""
    assert isinstance(x, F) and 0 <= x < 66
    s = term = F(1)
    for i in range(1, 65):
        term *= x/i
        s += term
    rest = term*(x/65)/(1-x/66)
    scale = 10**18
    return F(floor(scale/(s+rest)), scale), F(ceil(scale/s), scale)


def outward(lo, hi):
    assert lo <= hi
    return [floor(A*lo), ceil(A*hi)]


def edges():
    # Absolute edge delays from the beginning of the 3 ns pulse.
    lo, hi = negexp(3000/T)
    up = outward(*(T*x for x in log_bounds(V/(V-F(1, 4)))))
    down = outward(3000+T*log_bounds(4*V*(1-hi))[0],
                   3000+T*log_bounds(4*V*(1-lo))[1])
    assert up[1]-up[0] <= 1 and down[1]-down[0] <= 1
    return up, down


def load(up, down):
    l, h = log_bounds(F(2))
    # Output fanout time constant R*C, in ps. Example 25 ohm and 58 fF.
    tau = F(25*58, 1000)
    assert down[0]-up[1] > 2000*tau*A
    # exp(-2000) < 2**(-2000) < 10**(-18).
    min_peak = 1-F(1, 10**18)
    residual = outward(tau*log_bounds(2*min_peak)[0]-1, tau*h-1)
    assert 0 < residual[0] <= residual[1] < 6000
    assert 3*h-1 < 2
    return dict(step_delay_as=outward(0, 3*h),
                step_minus_1ps_as=outward(-1, 3*h-1),
                example_25ohm_58fF_residual_as=residual)


def word(start, shift, up, down, tol=0):
    """Enclose C[24:28] over start interval in ps, extra uncertainty tol in as."""
    bits = ''
    for j in range(4):
        t = 4750+1000*j+shift.get(j+24, 0)
        left, right = (t-start[1])*A-tol, (t-start[0])*A+tol
        if up[1] < left and right < down[0]:
            bits += '1'
        elif right < up[0] or left > down[1]:
            bits += '0'
        else:
            raise AssertionError(('unresolved', start, shift, j))
    return bits


def held(bits, address):
    j = address-24
    return bits[:j]+('0' if j == 0 else bits[j-1])+bits[j+1:]


def main():
    up, down = edges()
    info = dict(up_as=up, down_as=down, load=load(up, down))
    # Remaining samples are low even at the extremes of the full search.
    assert (3750+50-4500)*A < up[0] and (8750-50-4600)*A > down[1]
    found = []
    for t in range(4500, 4601):
        q = word([t, t], {}, up, down)
        for i in range(24, 28):
            for d in range(-4, 5):
                p = word([t, t], {i: d}, up, down)
                if p != q and held(p, i) == q:
                    found.append([t, i, d, p, q])
    info['single_P_local_matches_start_ps_address_shift_ps_P_Q'] = found
    examples = []
    for start, i in [([4559, 4562], 24), ([4563, 4566], 27)]:
        q = word(start, {}, up, down, 20000)
        p = word(start, {i: 4}, up, down, 20000)
        assert p != q and held(p, i) == q and held(q, i) == q
        assert (q, p) == (('0110', '1110') if i == 24 else ('0111', '0110'))
        # With zero skew and a single hold, equality is broken.
        assert held(p, i) != p
        examples.append(dict(start_ps=start, address=i, P=p, Q=q,
                             P_held=held(p, i), intact=q, tolerance_as=20000))
    info['certified_intervals'] = examples
    high = word([5000, 5000], {}, up, down)
    assert high == '0111' and held(high, 25) == '0011'
    info['both_held_at_25'] = dict(P=high, Q=high, P_held=held(high, 25),
                                   Q_held=held(high, 25))
    print(json.dumps(info, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
