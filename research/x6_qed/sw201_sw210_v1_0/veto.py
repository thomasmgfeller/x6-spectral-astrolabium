"""SW204. Exact local time and code checks. SW184 supplies the baseline runs."""
from fractions import Fraction as F
import json


def rounded(x):
    return int(100*x + F(1, 2))


def clocks(spacing_us, local_ps):
    # Between reference marks the phase envelope is a tent in 10^-6 ps.
    # Count integer grid samples strictly above the limit without a sweep.
    length = 80000 * 36000 + 60000
    period = spacing_us * 1000000
    peak = bad = 0
    for left in range(0, length, period):
        right = min(length, left+period)
        a = ((16 if left == 0 else 22)+local_ps)*1000000
        b = (22+local_ps)*1000000
        # At t = left + 750 + 1000*k, min(a+t-left,b+right-t).
        count = (right-left)//1000
        k = (b+right-left-a-1500)//2000
        for j in (max(0,min(count-1,k)), max(0,min(count-1,k+1))):
            x = 750+1000*j
            peak = max(peak, min(a+x, b+right-left-x))
        lo = max(0, (50000000-a-750)//1000+1)
        hi = min(count-1, (b+right-left-750-50000000-1)//1000)
        bad += max(0, hi-lo+1)
    return dict(peak_millionths_ps=peak, violations=bad, samples=length//1000)


def check():
    # All times in fs. ln(2) = 2 atanh(1/3), bound remaining geometric tail.
    n = 6
    lo = sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(n))
    hi = lo + F(2, (2*n+1)*3**(2*n+1))*F(9, 8)
    delay = [36*lo, 36*hi]  # 36 ohm * 1 fF
    assert 24 < delay[0] <= delay[1] < 26
    assert 100 <= 130 + delay[0] < 130 + delay[1] <= 160
    assert delay[0] > 20
    # RC residual below 2^-95 on the full nominal series (SW184).
    e = F(1, 2**95)
    assert e < F(1, 4) and 1-e > F(3, 4)
    assert rounded(e) == 0 and rounded(1-e) == 100
    assert rounded(F(156, 130*2**500)) == 0  # single low, fixed gain
    assert F(1000, 25) <= 50
    gaps = {
        'window_to_earliest_output_after_transport': 190000 - 4020 - 64000,
        'output_to_ack': 340000 - 210000,
        'ack_to_reset': 590000 - 360000,
        'recovered_to_next_empty': 900000 - 110000 - 610000 - 150000,
    }
    assert all(x > 0 for x in gaps.values())
    # Pointwise derivative bound 1 ppm, perfect endpoint references.
    half_span = 32000000000//2
    assert half_span//1000000 == 16000
    now, old = clocks(32,12), clocks(40,9)
    assert (now['peak_millionths_ps'], now['violations']) == (49999750, 0)
    assert (old['peak_millionths_ps'], old['violations']) == (50999750, 142000)
    assert 4170*hi < 2891 < 4200*lo
    # Re-evaluate strict SW16 using published bounds, no event generation.
    rows = []
    for name, xy, other in [('6901_5ns',5856,4174), ('6901',5856,4174),
                            ('6902',3885,4153), ('6903',5540,4266)]:
        rows.append(dict(series=name, SW16=xy>max(4000,other),
                         ids=36000, samples=5*2880060, code_changes=0,
                         aperture_compliant=False, wrong_bits=0))
    return dict(clock32=now, clock40=old, delay_fs_open_interval=[24,26], width_fs_open_interval=[154,156],
                replica_width_fs=130, replica_end_fs=0, margins_fs=gaps,
                drift_midpoint_fs=16000, normalized_mean_extension=rows,
                fixed_gain_single_low_code=0, new_full_replay=False)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    print(json.dumps(check(), indent=2, sort_keys=True))
