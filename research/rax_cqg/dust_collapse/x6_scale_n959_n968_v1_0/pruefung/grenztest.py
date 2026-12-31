# SPDX-License-Identifier: Apache-2.0
"""An adversarial edge of the reference box, using only inherited inequalities."""
import json
from fractions import Fraction as F
from pathlib import Path


def run():
    if not __debug__:
        raise SystemExit('Assertions required')
    old = json.loads(Path(__file__).with_name('ruecklauf.json').read_bytes())
    w = old['witness']
    assert w['key'] == '003120210/64' and w['wires'] == ['direct', 'direct']
    assert w['mode'] == 'free'
    eps, eta, lag, mu = map(F, ('1e-6','1e-5','5e-8','5e-11'))
    duration = (F('7e-6') + 2*eps) / (1-eta) + lag
    q, u, limit = F(w['q_end_min']), F(old['B_connected']['u_end_max']), F(w['q_limit'])
    assert q > F('3.428069e-6') and limit == F('3.40925e-6')
    assert 0 < duration < F('9.051e-6') and u < F('0.000022321')
    # r2 = eps and v2 = 0. The identical rho*eps term on both sides cancels.
    gap = q - u*duration - limit
    assert gap > F('1.8617e-8')
    # A modification with net generalized force G must supply at least this
    # much integrated |G| in the allotted interval (necessary only).
    impulse = mu*gap/duration
    assert impulse > F('1.028e-13')
    return dict(case=w['key'], initial_r=str(eps), initial_v='0',
                duration_upper=str(duration), weighted_gap_lower=str(gap),
                extra_generalized_absolute_impulse_lower=str(impulse),
                simultaneous_position_bands=False, requires_opposite_generalized_forces=True)


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
