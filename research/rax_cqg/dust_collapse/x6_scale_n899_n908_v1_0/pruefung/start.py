# SPDX-License-Identifier: Apache-2.0
"""N904. Local phase marks on the single existing signal rotor."""
import json
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paar as p
from probe import proof_box, OM, PW, PY, eta, a0, H


def run():
    if not __debug__:
        raise SystemExit("Run without -O")
    mark, initial, error, lag = map(F, (".075", "1e-6", "1e-6", "5e-8"))
    assert H == F(".010") == p.N * p.dt
    assert OM == 1 and mark > initial + error
    # Integral bound from the same continuous tube as in integral.py.
    proof_box()
    drift = eta + 160 * H * (a0**2 + a0*(PW+PY)*H/2 + PW*PY*H**2/3)
    assert drift < OM
    low, high = 10 - OM, 10 + OM
    # Independent Taylor enclosure of the actual rotor rate in every case.
    rows = {}
    for i, profile in enumerate(p.profiles):
        for mode in p.cases:
            steps = p.drive(profile, mode, "box")
            assert len(steps) == p.N
            tube = [p.ev(step[17]) for step in steps]
            lo, hi = F(min(v.a for v in tube), p.k.D), F(max(v.b for v in tube), p.k.D)
            assert low < lo <= hi < high
            rows[f"{i}/{'C' if mode is None else mode}"] = [str(lo), str(hi)]
    assert len(rows) == 15
    first = (mark - initial - error) / high
    last = (mark + initial + error) / low + lag
    skew = 2 * error / low + lag
    assert H/2 < first < last < H
    assert skew < F("3e-7")
    return dict(phase=str(mark), initial_error=str(initial), mark_error=str(error),
                latency=str(lag), integral_drift=str(drift), speed=[str(low), str(high)],
                t=[str(first), str(last)], skew=str(skew), taylor_speed=rows)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
