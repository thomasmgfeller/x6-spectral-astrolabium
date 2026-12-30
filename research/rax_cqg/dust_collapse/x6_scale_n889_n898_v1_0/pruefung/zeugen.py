# SPDX-License-Identifier: Apache-2.0
"""Exploratory B witness within the fixed N892 domain, at the left endpoint."""
from pathlib import Path
import sys
import json
sys.path.insert(0, str(Path(__file__).resolve().parent))
from motor import starts, I, solve, zero, N, limits, k, Q
from fehler import eta, eps, increment, profiles


def arm(sign, drive):
    x = starts + [zero]*9 + [I(10), zero]
    x[12], x[16], x[15] = I(eta)*sign, I(-eta)*sign, I(-eta)*sign
    for j in (3, 4, 5, 6, 7):
        x[j] = x[j] + I(eps)*sign*(1 if j in (3, 4, 5) else -1)
    row = increment(solve(profiles[1], drive, x)[0])[N//2]
    return row[4][0], row[7][0]


def run():
    signals = {}
    target = I('0.00000342')
    for beta, sign in ((100, 1), (50, -1)):
        signal = arm(sign, beta)
        # Both comparison groups have equal local starts, so d(t) = 0 exactly.
        plus = arm(-sign, 0)
        w, y = (u-v for u, v in zip(signal, plus))
        signals[str(beta)] = (w, y)
        assert w.b < 0 < y.a
        error = target - y
        # Independent sensor errors alone suffice for the two-reading case.
        assert error.mag() < Q('2e-7')*k.D
        # Direct sensor with zero memory error and one bounded arithmetic error.
        arithmetic = I('-1e-8' if beta == 100 else '1e-8')
        assert (error-arithmetic).mag() < Q('1e-7')*k.D
    gaps = [a-b for a, b in zip(signals['100'], signals['50'])]
    assert gaps[0].b < 0 < gaps[1].a <= gaps[1].b < Q('2.2e-7')*k.D
    return dict(W_Y={b: [limits(x, 15) for x in t] for b, t in signals.items()},
                gap_100_minus_50=[limits(x, 15) for x in gaps],
                common_Y_reading='0.00000342', time='0.005')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    print(json.dumps(run(), sort_keys=True, indent=2))
