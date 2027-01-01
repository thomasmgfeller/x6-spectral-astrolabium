"""SW202. Deterministic circuit checks. Run with python3 -IBS pfade202.py."""
from decimal import Decimal as D, localcontext
from itertools import product
import json


def load_corners():
    # Units 0.01 fF. SW184 gegen184.loads including coupling, plus Z201.
    limits = [(0, 10000), (1000, 2000), (500, 1000), (200, 300),
              (200, 300), (200, 300), (10, 25), (20, 60), (5, 15)]
    ln2 = D(2).ln()
    rows = []
    for parts in product(*limits):
        for tap, r, coupling, skew in product((8, 12), (20, 30), (5, 10), (-1, 1)):
            old = sum(parts)
            free = parts[0]
            raw = old + tap
            trimmed = raw - min(free, tap)
            rows.append((old, raw, trimmed, trimmed * r, free < tap,
                         raw > 14000, D(coupling) / trimmed,
                         D(tap * r) * ln2 / 100000,
                         D((sum(parts[-3:]) + tap) * r) * ln2 / 100000
                         + D(skew) / 100))

    def limits_of(i, scale=1):
        x = [D(row[i]) / scale for row in rows]
        return [min(x), max(x)]

    assert limits_of(0) == [2135, 14000]
    assert limits_of(1) == [2143, 14012]
    assert limits_of(2) == [2143, 14000]
    return dict(corners=len(rows), old_fF=limits_of(0, 100),
                untrimmed_fF=limits_of(1, 100), trim_available_fF=limits_of(2, 100),
                trim_available_rc_ps=limits_of(3, 100000),
                insufficient_for_exact_trim=sum(x[4] for x in rows),
                untrimmed_over_140=sum(x[5] for x in rows),
                coupling_fraction=limits_of(6), added_half_time_ps=limits_of(7),
                conditional_untrimmed_step_bound_ps=D('49.95') + limits_of(8)[1])


def study():
    cap = 40 / D(2).ln()
    assert 40 + D('.12') <= cap <= 121  # all fixed corners allow a free load
    width = D('0.000001')
    height = D('.52')
    # At |s|=d/sqrt(5) on either flank of the compact polynomial.
    slope = 6 * height * (1 - D(1)/5)**2 / (width * D(5).sqrt())
    at_peak_slope = height * (1 - D(1)/5)**3
    assert height * 40 < 50 and 2 * width < D('.04')
    assert slope > D('2.5') and cap * slope - 40 * height > 53
    assert 53 * width < cap * height
    # Finite auxiliary shunt. The second exponent describes the recovery.
    duration = D('.10')
    y = D(100) / 140 * (1 - (-140 * duration / cap).exp())
    assert y < D('.16') and 100 - 60 * y > 53 and 100 / cap < D('2.5')
    assert 40 * y < 50 and y + D('.015') < D('.23')
    rows = {}
    for bit, sign, start in [(0, 1, 23), (1, -1, 26)]:
        port = -sign * 40 * at_peak_slope
        rising = sign * cap * slope - port
        falling = -sign * cap * slope - port
        assert abs(port + rising - sign * cap * slope) < D('1e-30')
        assert abs(port + falling + sign * cap * slope) < D('1e-30')
        assert (bit + sign * height > D('.5')) != bool(bit)
        assert (bit + sign * y > D('.5')) == bool(bit)
        rows[str(start)] = dict(
            plateau=bit, narrow_v_at_request=bit + sign * height,
            narrow_port_at_max_abs_slope_mA_per_V=port,
            narrow_local_at_negative_time_mA_per_V=rising,
            narrow_local_at_positive_time_mA_per_V=falling,
            narrow_signed_first_charge_net_fC_per_V=sign * cap * height,
            shunt_v_at_opening=bit + sign * y,
            shunt_initial_local_mA_per_V=sign * 100,
            shunt_port_before_opening_mA_per_V=-sign * 40 * y)
    return dict(loads=load_corners(), reference_fF=cap,
                g200_slope_from_budget_per_ps=53 / D('21.35'),
                g200_charge_half_narrow_fC_per_V=53 * width,
                narrow_max_abs_slope_per_ps=slope, narrow_port_max_mA_per_V=40 * height,
                shunt_min_abs_sum_during_on_mA_per_V=100 - 60 * y,
                shunt_max_abs_slope_per_ps=100 / cap, ideal_plateau=rows)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("assertions required")
    with localcontext() as context:
        context.prec = 50
        print(json.dumps(study(), default=lambda x: format(x, '.14g'),
                         sort_keys=True, indent=2))
