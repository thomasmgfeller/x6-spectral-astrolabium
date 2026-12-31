"""SW43. Rational enclosures for a continuum of two-drive collisions. ps and mV."""
from fractions import Fraction as F
from functools import lru_cache
import json

G = 2*F(1,50) + F(1,10000) + 2*F(1,20000) + F(1,100000)
A, T, B = 20/G, 9/G, F(50)  # mV, ps, ps
assert T > B > 0


@lru_cache(None)
def expminus(x):
    """Outward rational bounds. Reduce argument by repeated halving."""
    assert isinstance(x,F) and x >= 0
    if x > 1:
        lo,hi = expminus(x/2)
        return lo*lo, hi*hi
    term = s = F(1)
    for k in range(1,13):
        term *= -x/k
        s += term
    return s-term*x/13, s   # alternating series S13 <= exp(-x) <= S12


@lru_cache(None)
def tail(t):
    """Buffer response to a negative step from equilibrium, decreasing."""
    v,w = expminus(t/T)
    y,z = expminus(t/B)
    return A*(T*v-B*z)/(T-B), A*(T*w-B*y)/(T-B)


def certify():
    bounds = {}

    def check(label, value, side, limit):
        assert isinstance(value,F)
        # Round lower bounds down, upper bounds up to integer microvolts.
        if side == '>':
            n = (1000*value)//1
            assert n > 1000*limit, label
        else:
            assert side == '<'
            n = -((-1000*value)//1)
            assert n < 1000*limit, label
        bounds[label] = [side,n]

    # Endpoint guarantees for any fixed comparator threshold in [225,275].
    check('node_rise_190',A*(1-expminus(190/T)[1]),'>',275)
    check('node_peak',A*(1-expminus(3000/T)[1]),'>',490)
    check('node_fall_120',490*expminus(120/T)[0],'>',275)
    check('node_fall_190',A*expminus(190/T)[1],'<',225)
    check('node_fall_210',490*expminus(210/T)[0],'>',190)
    check('node_rebound_100',A-(A-190)*expminus(100/T)[1],'>',275)
    assert 210+100-120 < 250
    assert 2000 < 3190-190 < 3210+100 < 8000
    assert 3500 < 4240 and 4260+190 < 4500 and 4260+3210+100 < 8000

    # First drive at S + delta with |delta| <= 10 ps, sample jitter <= 20 ps.
    # S=4250 for START or 34250 for data. g in [190,210] ps.
    check('buffer_at_S', A-tail(30)[0],'<',350)
    check('buffer_S_plus_500_to_2500', A-tail(470)[1],'>',400)
    check('buffer_S_plus_3000', tail(30)[0]-tail(2970)[1],'>',400)
    for a,b in [(470,500),(500,530)]:
        # d = elapsed time since falling source transition, a <= d <= b.
        lower = tail(b)[0]-tail(3000+a)[1]+A-tail(a-210)[1]
        check('buffer_pair_S_plus_3500_d_from_'+str(a),lower,'>',360)
    check('buffer_pair_S_plus_4000_to_6000',A-tail(970-210)[1],'>',400)
    check('buffer_pair_S_plus_6500_on',tail(470-210)[1],'<',350)
    check('buffer_single_S_plus_3500_on',tail(470)[1],'<',350)
    assert 360-5 >= 355 and 400-5 >= 395 and 350+5 < 395
    return dict(node_mV=str(A), tau_ps=str(T), buffer_tau_ps=str(B),
                offset_ps=[-10,10], gap_ps=[190,210], jitter_ps=[-20,20],
                error_mV=[-5,5], threshold_mV=[225,275], timestamp_error_ps=0,
                bounds_uV=bounds, low_time_ps=['<',190],
                shared=dict(START_ns=[4,4], data_ns=[34,34],
                            Z_counts=[1,1], analog_conflict=False),
                true_crossings=dict(single=1,pair=2))


if __name__=='__main__':
    print(json.dumps(certify(),sort_keys=True,indent=2))
