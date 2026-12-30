# SPDX-License-Identifier: Apache-2.0
"""N900/N902. Replay the fixed N893 witnesses on both observables."""
from pathlib import Path
import json
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from motor import k, I, N, dt, Q, solve, starts, zero, limits, ev
from fehler import eps, eta, profiles, increment


def trajectory(beta, sign, kind, profile):
    x = starts + [zero]*9 + [I(10), zero]
    x[12], x[16] = I(sign*eta), I(-sign*eta)
    if kind >= 1:
        x[15] = I(-sign*eta)
    if kind == 2:
        for j in range(3, 8):
            x[j] += I(sign*eps if j < 6 else -sign*eps)
    rows, tube, _ = solve(profile, beta, x)
    return increment(rows), tube


def run():
    # Each pair of comparison groups starts symmetrically with d=d'=0.
    # The exact comparison therefore solves the prescribed beta=0 problem.
    scenarios = [  # label, beta, signal sign, comparison sign, kind, profile, last endpoint
        ("ideal", 0, 0, 0, 0, 0, False),
        ("N885", 0, 1, 0, 0, 0, False),
        ("common", 0, 1, 1, 0, 0, False),
        ("null_end", 0, -1, 1, 0, 0, True),
        ("yes_begin", None, 0, 0, 0, 1, False),
        ("growth", None, 1, -1, 1, 1, False),
        ("100", 100, 1, -1, 2, 1, False),
        ("50", 50, -1, 1, 2, 1, False),
    ]
    H = N*dt
    g2 = [1-H+Q("1.001")*H**2/3, 1+Q("1.001")*(1600*H)**2/3]
    result, raw, read = {}, {}, {}
    for label, beta, sig, comp, kind, i, end in scenarios:
        a, _ = trajectory(beta, sig, kind, profiles[i])
        b, tube = trajectory(0, comp, kind, profiles[i])
        step, tau = (-1, I(dt)) if end else (N//2, zero)
        w, y, pw, py = raw[label] = [ev(a[step][j], tau) - ev(b[step][j], tau)
                                      for j in (4, 7, 12, 15)]
        # Full comparison acceleration, including motor. Derivative bound
        # over the entire interval also covers one-sided endpoint shifts.
        read[label] = []
        for j, (p, norm, load) in enumerate(zip((pw, py), g2, tube[25:27], strict=True)):
            delta = 2*eta + Q("3e-8") + Q("3e-7")*Q(load.mag(), k.D)
            r = p + k.band(0, delta)
            read[label].append(r)
            if beta == 0:
                assert (Q(r.mag(), k.D) + eps)**2 < (14*eta*Q("0.995"))**2*norm
            else:
                m = Q((r * (2*j - 1)).a, k.D) - eps
                assert m > 0 and m**2 > (14*eta*Q("1.005"))**2*norm
        result[label] = dict(t="0.010" if end else "0.005",
                             clock=[limits(q, 15) for q in (w, y)],
                             impulse=[limits(q, 15) for q in (pw, py)],
                             reading=[limits(q, 15) for q in read[label]])
    assert all(q.zero() for key in ("ideal", "common") for q in raw[key])
    assert raw["N885"][1].b < -Q("3.99e-7")*k.D
    assert 0 < raw["yes_begin"][1].a < raw["yes_begin"][1].b < raw["null_end"][1].a
    w, y, pw, py = raw["growth"]
    assert w.b < 0 < y.a and (w+y).b < 0
    for beta in ("50", "100"):
        assert (I("3.42e-6") - raw[beta][1]).mag() < Q("1.1e-7")*k.D
    result["gap_100_minus_50"] = [limits(u-v, 15) for u, v in zip(read["100"], read["50"])]
    assert read["100"][0].b < read["50"][0].a and read["50"][1].b < read["100"][1].a
    assert read["null_end"][1].b < read["yes_begin"][1].a
    a, b = read["growth"]
    assert a.b < 0 < b.a and (a+b).a > 0
    assert (b.b*201)**2*g2[0] < (a.b*199)**2*g2[1]
    return result


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    print(json.dumps(run(), sort_keys=True, indent=2))
