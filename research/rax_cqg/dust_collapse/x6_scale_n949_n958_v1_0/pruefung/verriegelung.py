# SPDX-License-Identifier: Apache-2.0
"""N924. A two-cam spring latch conditional on physical end shafts."""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
import json


def upper(x):
    assert x >= 0
    n = -(-x*10**18//1)
    return f'{n//10**18}.{n%10**18:018d}'


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    source = json.loads(Path(__file__).with_name('kontakt.json').read_bytes())
    timing = source['time']
    eps, eta, H = Q('1e-6'), Q('1e-5'), Q('.010')
    slow, fast = Q('9.94'), Q('10.001')
    budget = Q('5e-8')
    # X = readout travel, L = rest position of drive spring.
    L, X, seat = 20*eps, 7*eps, 2*eps
    m, k, b, K = map(Q, ('1e-22', '.0002', '3e-13', '.015'))
    c0, c1 = 109, 111
    brake = Q('4.3e-6')
    # Power taken from the slider by each moving stop is nonnegative.
    assert seat-eps >= eps
    E = (k*(L+2*eps)**2 + m*eta**2)/2
    radius, overlap, vmax = Q('22.1e-6'), Q('2.541e-6'), Q('32000')
    assert 2*E < min(k*radius**2, K*overlap**2, m*vmax**2)
    held = seat+eps+overlap
    assert held < X-eps
    reaction = c1*K*overlap
    load = Q(timing['rotor1_load_max']) + 2*brake
    assert reaction < brake and load < Q('2e-5')
    assert K*overlap < 1 and k*radius+b*vmax+2*K*overlap < 1
    assert E+eps < 1 and eps+H*fast*brake < 1
    # Extra assumption. Each cam starts 3e-8 +/- 2e-8 rad AFTER
    # its own physical end edge, with identical rotation rate.
    edge = Q('3e-8')
    error = Q('2e-8')
    assert edge > error
    alignment = (edge+error)/slow
    clear = (L+eps+radius-(seat-eps))/(c0*slow)
    # Once both cams have cleared, -r and -2r are the characteristic roots.
    r = 10**9
    assert 3*r*m == b and 2*r*r*m == k
    settle = Q(4, r)
    assert sum(Q(4**i, factorial(i)) for i in range(10)) > 50
    residual = (2*radius+vmax/r)/50 + (radius+vmax/r)/2500
    assert L-eps-residual > X+eps
    latency = alignment+clear+settle
    assert latency < budget
    end = Q(timing['off'][1])+latency
    assert end < H
    # Counterexample for an independently replicated end cam. Even
    # nominal primary thresholds and simultaneous end events are allowed.
    late = eps/fast
    assert late > budget
    return dict(initial_energy_max=upper(E), speed_max=upper(vmax),
                held_slider_max=upper(held), spring_compression_max=upper(overlap),
                cam_torque_max=upper(reaction), combined_load_max=upper(load),
                added_heat_max=upper(2*brake*H*fast+E),
                alignment_delay_max=upper(alignment), clearance_time_max=upper(clear),
                settling_time=upper(settle), settled_position_error_max=upper(residual),
                stable_high_delay_max=upper(latency), stable_high_by=upper(end),
                independent_duplicate_too_late=(late > budget),
                conditional_on_physical_end_shafts=True, output_load_included=False)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
