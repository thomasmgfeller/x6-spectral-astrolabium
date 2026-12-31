"""SW22. Independent exact interval certificate, no waveform or scoring imports."""
from collections import Counter
from fractions import Fraction as F
import json


def check(ok):
    if not ok:
        raise ValueError("SW22 certificate invalid")


def bounds():
    # e^(-x) <= 1/(1+x) for x >= 0. Worst residual and slowest rise.
    g = F(2, 50) + F(1, 10000)
    voltage = F(1, 50) / g
    tau = F(6, 1000) / g  # pF to ns
    delay = F(1, 5)
    residual = voltage / (1 + 1/tau)
    risen = voltage * delay / (delay + tau)
    check(residual < F(225, 1000) and risen > F(275, 1000))
    return dict(V_inf=str(voltage), tau_ns=str(tau), low_max_V=str(residual),
                high_min_V=str(risen), delay_upper_ns=str(delay))


def collision(first, second, start=False):
    # Integral command times. Crossing occurs strictly between t and t + 1/5.
    # Corrected timestamps range from t to t+1 for the full error interval.
    check(second - first >= 4)
    for t in (first, second):
        if start:
            check(2 <= t and t+1 < 8)
        else:
            check(2 <= t%10 and t%10+1 <= 8 and 2 <= t//10 <= 5)
    check(start or first//10 != second//10)
    upper = second - first + F(1, 5)
    for recovery in (8, 9):
        check(upper < recovery)
    return dict(commands_ns=[first, second], gap_upper_ns=str(upper),
                first_record_range_ns=[first, first+1], physical=2, H=1, W=1)


def series():
    # Same fixed key and all IDs in both histories. First ID alone differs.
    labels = [(a, s) for a in ("XY", "AB", "BA", "mix", "dephase", "IZ")
              for s in ("X+", "X-", "Y+", "Y-", "Z+", "Z-") for _ in range(1000)]
    check(len(Counter(labels)) == 36 and set(Counter(labels).values()) == {1000})
    # One port per trial, ++ or +-. A second crossing on that port, if any,
    # changes multiplicity only. No mixing between ports or between IDs.
    rows = []
    for i, (arm, state) in enumerate(labels):
        correct = (i % 6000) < (4289 if arm == "XY" else 4000)
        port = int((state[1] == "+") != correct)
        rows.append((i+1, arm, state, port, (37, 43) if i == 0 else (37,)))
    check([r[0] for r in rows] == list(range(1, 36001)))
    check(80 + 37 - 43 - F(1, 5) > 9)  # Recovery even across trials
    check(80 + 37 - 43 - 3 >= 1)  # At least 1 ns low

    def assess(observed):
        counts = {a: Counter() for a, _ in labels}
        for _, arm, state, port, pulses in rows:
            # Projection follows from the interval proof, not from a decoder.
            available = pulses[:1] if observed else pulses
            code = ("double" if len(available) > 1 else
                    "hit" if "+-"[port] == state[1] else "wrong")
            counts[arm][code] += 1
        check(all(sum(c.values()) == 6000 for c in counts.values()))
        hits = counts["XY"]["hit"]
        ref_errors = min(c["wrong"] for a,c in counts.items() if a != "XY")
        # Use complementary counts to include all uncertain reference outcomes.
        low = max(0, hits - 144)
        high = min(6000, 6000 - ref_errors + 144)
        return dict(counts=counts, lower_num=low, max_upper_num=high,
                    denominator=6000, positive=low > max(high,4000))

    physical, registered = assess(False), assess(True)
    check(physical["lower_num"] == physical["max_upper_num"] == 4144)
    check(registered["lower_num"] == 4145 and registered["max_upper_num"] == 4144)
    check(not physical["positive"] and registered["positive"])
    return dict(physical=physical, registered=registered, changed_id=1)


def main():
    certificate = bounds()
    event = collision(37, 43)
    start = collision(2, 6, start=True)
    result = series()
    print(json.dumps(dict(RC=certificate, event=event, duplicate_start=start,
                          SW16=result), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
