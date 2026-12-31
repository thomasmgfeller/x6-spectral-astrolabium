# SPDX-License-Identifier: Apache-2.0
"""Joint error boxes for signed positions and momenta on the zero-start family."""
from fractions import Fraction as F
from pathlib import Path
import json


def cap(x):
    t = s = F(1)
    for j in range(1, 71):
        t *= x / j
        s += t
    return 1 / s


def run():
    if not __debug__:
        raise SystemExit('Assertions required')
    root = Path(__file__).resolve().parent
    p = json.loads((root/'probe949.json').read_bytes())['zero_start_direct_equal_arms']
    old = json.loads((root/'ruecklauf.json').read_bytes())['B_connected']
    assert p['q_r_h_zero_display_admissible'] and p['opposite_pairs'] == 14848
    # Nominal slider, no offsets or delays -> 24 and 7 micro-units.
    T, d = F('24e-6'), F('7e-6')
    assert F(old['energy_norm_max']) <= F('.00231')
    U = F('.00231')*(1+1009000*T)*cap(362000*T)
    assert U < F('1e-5')
    X = F(old['q_peak_max'])
    V = (U+d*(4000000*U+3600000*4000000*X))*cap(3400000*d)
    speed = (U+V)/2
    assert speed < F('5.1e-6')
    mu = F('5e-11')
    return dict(opposite_pairs=p['opposite_pairs'], abs_u_v_upper=str(speed),
                abs_relative_momenta_upper=str(mu*speed),
                allowed_momentum_error=str(mu*F('1e-5')),
                zero_joint_reading=['q','r','h','mu*u','mu*v'],
                scope='zero start of B and R, direct equal arms, nominal slider; excludes W and supports')


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
