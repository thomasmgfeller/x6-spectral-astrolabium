"""SW53. Exact endpoint certificates, ps and mV. No simulation imports."""
from fractions import Fraction as F
import json

G = 2*F(1,50) + F(1,10000) + 2*F(1,20000) + 2*F(1,100000)
V, T, B = 20/G, 10/G, F(50)
assert G == F('0.04022') and T > B


def decay(x):
    """Lower and upper bounds for exp(-x), by alternating sums and squaring."""
    assert isinstance(x,F) and x >= 0
    if x > 1:
        a,b = decay(x/2)
        return a*a,b*b
    s = term = F(1)
    for n in range(1,13):
        term *= -x/n
        s += term
    return s-term*x/13,s


def tail(t):
    a,b = decay(t/T)
    c,d = decay(t/B)
    return V*(T*a-B*d)/(T-B),V*(T*b-B*c)/(T-B)


def prove():
    cert = {}

    def bound(key,value,op,target):
        assert isinstance(value,F)
        if op == '>':
            rounded = (value*1000)//1
            assert rounded > target*1000
        else:
            assert op == '<'
            rounded = -((-value*1000)//1)
            assert rounded < target*1000
        cert[key] = [op,rounded]

    edge,settle,period,jitter = 220,600,500,20
    bound('V_on_220',V*(1-decay(edge/T)[1]),'>',275)
    bound('V_off_220',V*decay(edge/T)[1],'<',225)
    bound('Y_on_600',V-tail(settle)[1],'>',400)
    bound('Y_off_200',tail(200)[1],'<',350)
    bound('Y_off_2000',tail(2000)[1],'<',1)
    bound('Y_on_300_plus_residual',V-tail(300)[0]+1,'<',350)
    assert 400-5 >= 395 and 350+5 < 395
    # A: nominal sample centres in a forced high interval.
    core = 3000-settle-2*jitter
    M = core//period
    limit_A = 8*period + settle + 2*jitter
    assert M >= 4 and 2*M > 7
    # B: compensated latched times, 50 ps measurement + 50 ps rounding.
    latch = 50+50
    assert 3000-edge > 300
    assert 2*3000-edge-2*latch > 3500
    limit_B = 3500+2*latch+edge
    # H or W counts every component in any accepted record.
    start_separation = 8000-edge
    gap = start_separation-max(limit_A,limit_B)
    assert gap > 2000 and gap-edge > 500
    stamp = 500+500
    truth_error = stamp+edge
    assert 4000-truth_error > 2000 and 6000+truth_error < 8000
    assert 2000-truth_error > 0 and 8000+truth_error < 10000
    # Availability: isolated 3000 ps sources centred at offset 5000 ps.
    assert max(600-300,200) < period-2*jitter
    assert 3000+200-300+2*jitter < 6*period
    widths = [3000-edge-2*latch,3000+edge+2*latch]
    assert 2500 < widths[0] < widths[1] < 3500
    assert 5000-500 >= 4500 and 5000+edge+500 < 6500
    assert settle+jitter+period+stamp < 2500
    assert edge+latch+stamp < 1500
    return dict(units='ps except voltages',G_S=str(G),T_ps=str(T),V_mV=str(V),
                bounds_uV=cert,core_min=core,core_forced_samples_min=M,
                component_length_lt_if_A=limit_A,component_length_lt_if_B=limit_B,
                source_start_separation_gt=start_separation,off_gap_gt=gap,
                stamp_to_250mV_error_lt=truth_error,isolated_B_width_bounds=widths)


if __name__=='__main__':
    print(json.dumps(prove(),sort_keys=True,indent=2))
