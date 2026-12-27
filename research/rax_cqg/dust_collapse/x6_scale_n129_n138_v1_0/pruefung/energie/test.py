# SPDX-License-Identifier: Apache-2.0
"""N129–132 A. Paired kick port and the delayed controller, rational arithmetic."""
from fractions import Fraction as Q
from math import isqrt
from itertools import product

N = 32
HALF = Q(1, 2)
a, b = Q(3, 5), Q(4, 5)
initial = tuple(map(Q, (0, 0, 0, 0, 0, 1, 0, 0)))
inputs = (Q(1), Q(1, 1024), Q(1, 4096), Q(1, 16384), Q(0))


def energy(s):
    return HALF*sum(x*x for x in s)


def contact(s, taps):
    # z_A, z_B, three slots A->B, three slots B->A. Heads first.
    z, y, credit = [], [], []
    for i, wave in enumerate((s[5], s[2])):
        raw = a*s[i] + b*wave
        z.append(raw*a if taps[i] else raw)
        y.append(a*wave - b*s[i])
        credit.append(HALF*(raw**2-z[i]**2))
        assert credit[i] >= 0
        assert energy((s[i], wave)) == energy((z[i], y[i])) + credit[i]
    out = (*z, s[3], s[4], y[0], s[6], s[7], y[1])
    assert energy(s) == energy(out) + sum(credit)
    return out, credit


def response(first):
    # N124. In sector coordinates, x[j+4] comes from one row of D.
    d = first + first[-2::-1]

    def advance(history, load):
        return (128*load - sum(d[i]*history[-i] for i in range(1, 9)))/Q(d[0])

    x, commands = [Q(0)]*14, [Q(0)]*6
    for j in range(N):
        forecast = x[-14:-6]  # x[j-10] ... x[j-3]
        for old in commands[-6:]:
            forecast.append(advance(forecast, old))
        cmd = -advance(forecast, 0)*d[0]/128
        commands.append(cmd)
        x.append(advance(x, cmd + int(j == 0)))
    assert [j for j, v in enumerate(x[14:]) if v] == list(range(7))
    assert [j for j, v in enumerate(commands[6:]) if v] == list(range(7, 15))
    return commands[6:]


def bounds(commands):
    s = initial
    credit, paid, limits = [Q(0)]*2, Q(0), []
    for j, cmd in enumerate(commands):
        s, delta = contact(s, [bool(cmd)]*2)
        paid += cmd**2
        for i in range(2):
            credit[i] += delta[i]
            if cmd:
                limits.append((credit[i]/paid, "AB"[i], j))
        assert energy(s)+sum(credit) == HALF
    force = 1/max(map(abs, commands))
    cap = min(limits)
    global_sq = HALF/(2*paid)
    tight = min(force**2, cap[0])
    assert cap[0] < global_sq < force**2
    if commands[7]**2 > 1:
        assert cap[0] < Q(1, 4096)**2 < global_sq
    print("cost_per_arm", paid, "peak_index", max(range(N), key=lambda j: abs(commands[j])))
    print("force_limit", force, "global_limit_sq", global_sq)
    print("local_limit_sq", *cap)
    # floor of 10^12 times each amplitude bound
    print("floors_1e12 force global local joint",
          *(isqrt(int(10**24*w)) for w in (force**2, global_sq, cap[0], tight)))
    print("credits_total", *credit, "residual_network", energy(s))
    return tight


def run(commands, amplitude, sign, enable):
    s, ref = initial, initial
    tanks, paid = [Q(0)]*2, [Q(0)]*2
    divergence = [None]*3
    for j, cmd in enumerate(commands):
        u = (amplitude*cmd, sign*amplitude*cmd)
        old = s
        incoming_changed = s[2::3] != ref[2::3]
        s, delta = contact(s, [enable and bool(v) for v in u])
        ref, _ = contact(ref, [False, False])
        for k, changed in enumerate((s[:2] != ref[:2], s[4::3] != ref[4::3],
                                     incoming_changed)):
            if changed and divergence[k] is None:
                divergence[k] = j
        errors = []
        for i, v in enumerate(u):
            tanks[i] += delta[i]
            if abs(v) > 1:
                errors.append("force"+"AB"[i])
            if v*v > tanks[i]:
                errors.append("tank"+"AB"[i])
        if not errors:
            for i, v in enumerate(u):
                # Dimensionless force, travel, work for each of the two masses.
                pair_work = sum(w*(w/2) for w in (v, -v))
                assert pair_work == v*v
                tanks[i] -= pair_work
                paid[i] += pair_work
        assert min(tanks) >= 0 and energy(s)+sum(tanks)+sum(paid) == HALF
        assert energy(s)+sum(delta) == energy(old)
        if errors:
            if enable:
                print("stop_1e12 network tankA tankB prior_work next_per_arm",
                      *(int(w*10**12) for w in (energy(s), *tanks, sum(paid), u[0]**2)))
            return (j, *errors)
    if amplitude:
        assert divergence == [7, 8, 11]
        assert paid == [amplitude**2*sum(c*c for c in commands)]*2
    else:
        assert s == ref and sum(tanks) == sum(paid) == 0
    print("final_1e12 network tankA tankB work_both",
          *(int(w*10**12) for w in (energy(s), *tanks, sum(paid))))
    return (N, "covered")


def pure_plus_bound(first):
    # Exploratory strengthening for all sector-preserving commands.
    s = initial
    for _ in range(7):
        s, _ = contact(s, [False]*2)
    maxima = [Q(0)]*4
    for word in product([False, True], repeat=4):
        w, gains = s, [Q(0)]*2
        for i, flag in enumerate(word):
            w, delta = contact(w, [flag]*2)
            gains = [x+y for x, y in zip(gains, delta)]
            maxima[i] = max(maxima[i], min(gains))
    t = Q(364424, 10**6)
    d = first + first[-2::-1]
    assert d[0] < 0 < sum(c*(-t)**k for k, c in enumerate(d))
    assert maxima[2] < Q(61, 1000) and maxima[3] < Q(94, 1000)
    assert Q(15*61+94, 16000)*(1+t**2+t**4+16*t**6) < Q(274, 1000)**2
    assert t**8/(4*(1-t*t)) < Q(10, 1000)**2
    assert Q(284, 1000)*t**7 < Q(1, 4096)
    print("pure_plus 16 masks max_min_credit_at_9_10", *maxima[2:])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for sign, row in [(1, [-73240, -154481, 80682, -8261, 310600]),
                      (-1, [219720, -136431, 82980, -14105, 318216])]:
        print("sector", sign)
        if sign == 1:
            pure_plus_bound(row)
        commands = response(row)
        threshold_sq = bounds(commands)
        for amplitude in inputs:
            result = run(commands, amplitude, sign, True)
            print("amplitude", amplitude, "result", *result)
            assert (result[0] == N) == (amplitude**2 <= threshold_sq)
            baseline = run(commands, amplitude, sign, False)
            assert baseline[0] == (7 if amplitude else N)
    print("PASS N129-132 A | paired mechanical port only | time equation work open")
