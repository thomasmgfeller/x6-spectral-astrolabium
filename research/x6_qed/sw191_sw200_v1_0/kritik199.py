"""SW199. Independent local tests, exact integer or rational calculations only."""
from fractions import Fraction as Q
import json


def accepts(code, bit):
    if type(code) is not int or type(bit) is not int:
        return False
    if not (0 <= code <= 100 and bit in (0, 1)):
        return False
    # Fold the high side back onto the low side in thousandths of the hub.
    return (10*code if bit == 0 else 1000-10*code) + 265 < 500


def edges():
    valid = [[n for n in range(101) if accepts(n, b)] for b in (0, 1)]
    assert valid == [list(range(24)), list(range(77, 101))]
    for wrong in (-1, 2, None, True, False, "1", 1.0):
        assert not accepts(0, wrong) and not accepts(100, wrong)
    for wrong in (-1, 101, None, False, True, "0", 0.0):
        assert not any(accepts(wrong, b) for b in (0, 1))
    return [[min(row), max(row)] for row in valid]


def grid():
    # Envelope of the possible histories ending on the wrong side or at 1/2.
    # One tick is 1/2000 ps. Voltage unit 1/100000, slope 125 units/tick.
    # Integrate the affine pieces by exact trapezoids. The bend at 0 is a node.
    nodes = range(-360, 41)
    traces = [[50000+sign*125*abs(t) for t in nodes] for sign in (-1, 1)]
    assert all(0 <= y <= 100000 for tr in traces for y in tr)
    areas = []
    for tr in traces:
        acc = [0]
        for a, b in zip(tr, tr[1:]):
            acc.append(acc[-1]+a+b)
        areas.append(acc)
    count = 0
    first, last = 101, -1
    low, high = Q(1), Q(0)
    corners = []
    for w in range(200, 321):
        for delta in range(-40, 41):
            pos = 360+delta
            lo, hi = [Q(z[pos]-z[pos-w], 2*w*100000) for z in areas]
            assert lo+hi == 1
            if lo < low:
                corners = []
            if lo <= low:
                corners.append([Q(w, 2000), Q(delta, 2000)])
            low, high = min(lo, low), max(hi, high)
            # Adversary chooses any code consistent with total error 0.015.
            first_code = -((-100*(lo-Q("0.015")))//1)
            last_code = (100*(hi+Q("0.015")))//1
            assert first_code >= 24 and last_code <= 76
            assert not accepts(first_code, 0) and not accepts(last_code, 1)
            first, last = min(first, first_code), max(last, last_code)
            count += 1
    assert low == Q(1, 4) and high == Q(3, 4)
    assert corners == [[Q("0.16"), -Q("0.02")]]
    return dict(cases=count, worst_w_delta=corners, minimum_mean_if_high=low,
                maximum_mean_if_low=high, first_code_if_high=first, last_code_if_low=last)


def ramp(name, slope, w, delta, bias, allowed):
    # x=0.501. A ramp up to t=0 or its complement. All test windows end by t.
    x = Q("0.501")
    slope, w, delta, bias = map(Q, (slope, w, delta, bias))
    assert delta <= 0 and 0 < x+slope*(delta-w) <= x
    mean = ((x+slope*(delta-w))+(x+slope*delta))/2
    pair = []
    for b in (0, 1):
        value = mean if b == 0 else 1-mean
        y = value + (2*b-1)*bias
        code = (100*y+Q(1, 2))//1
        assert abs(Q(code, 100)-y) <= Q("0.005")
        assert accepts(code, b) == allowed
        pair.append(code)
    return dict(name=name, slope=slope, width=w, delta=delta,
                current_at_21_45=slope*Q("21.45"), mean_at_low_storage=mean,
                inward_bias=bias, codes=pair, false_local_acceptance=allowed)


def cases():
    rows = [
        ramp("total_current_only", "2.47", ".16", "-.02", ".01", False),
        ramp("port_only", "1", ".16", "-.02", ".01", False),
        ramp("early_end", "1", ".16", "-.20", ".01", True),
        ramp("long_window", "1", ".48", "-.02", ".01", True),
        ramp("common_reference_error", "1", ".16", "-.02", ".17", True),
        ramp("unbounded_path", "2.6", ".16", "-.02", ".01", True),
    ]
    assert rows[0]["codes"] == [24, 76] and rows[0]["current_at_21_45"] < 53
    assert rows[-1]["current_at_21_45"] > 53
    # For slope 1 only, an intact 20 ohm port can supply the tested ramps
    # with a bounded analogue input if such a drive is available.
    assert Q(".501") + Q("21.45")*20/1000 < 1
    assert Q("20.3")*Q("2.6") < 53
    return rows


def main():
    current, c = Q(53), Q("21.35")
    # Charge integrated over the final 0.18 ps. A round trip costs twice
    # the swing, whatever the temporal distribution within the interval.
    charge = Q(".18")*current
    assert charge < c/2
    assert current < Q("2.5")*c
    e = current/c/10+Q(".015")
    assert e < Q(".265")
    # A previously fixed total load must contain enough free capacitance.
    assert Q("140")+Q(".10") > 140
    assert Q("21.35")+Q(".10") == Q("21.45")
    # Conservative plateau example: exp(-23) < 2^(-23).
    assert 23*Q("4.2") < 100-Q(".18")
    assert Q(1, 2**23)+Q(".015") < Q(".235")
    # A jump violates absolute continuity even if the derivative is zero a.e.
    assert accepts(0, 0) and Q(".52") > Q(".5")
    results = dict(allowed_ranges=edges(), envelope=grid(), ramps=cases(),
                   charge_018_fC_per_V=charge, half_swing_charge_min=c/2,
                   error_from_current=e, max_slope=current/c,
                   coupling_time_for_one_hub=Q(".10")/Q(".30"))
    print(json.dumps(results, indent=2, sort_keys=True, default=str))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    main()
