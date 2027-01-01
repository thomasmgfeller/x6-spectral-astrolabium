"""SW203/204. Independent rational audit, no project imports, no file access."""
from fractions import Fraction as F
import json


def require(ok):
    if not ok:
        raise ValueError("countercheck failed")


def dec(x):
    return format(float(x), ".12g")


def inclusion():
    # 1 unit = 0.0005 ps. Exactly integrate |s| via the primitive s|s|/2.
    worst = F(-1)
    cases = 0
    for w in range(200, 321):
        for end in range(-40, 41):
            start = end - w
            distance = F(end*abs(end) - start*abs(start), 4000*w)
            if distance > worst:
                worst, loc = distance, (w, end)
            bound = F(3, 200) + F(5, 2)*distance
            require(bound <= F(53, 200))
            cases += 1
    require(cases == 9801 and worst == F(1, 10))
    worst_error = F(3, 200) + F(5, 2)*worst
    allowed = [[], []]
    for k in range(101):
        for bit in (0, 1):
            if abs(bit-F(k, 100)) + worst_error < F(1, 2):
                allowed[bit].append(k)
    require(allowed == [list(range(24)), list(range(77, 101))])
    return dict(grid_cases=cases, worst_w_end_ps=[dec(F(i, 2000)) for i in loc],
                distance_ps=dec(worst), error=dec(worst_error),
                nearest_codes=[max(allowed[0]), min(allowed[1])])


def pulse(d):
    # The polynomial is integrated by the closed 7-node Newton-Cotes rule,
    # exact through degree 7. Independently compare to its analytic area.
    amp = F(13, 25)
    weights = [41, 216, 27, 272, 27, 216, 41]

    def integrate(a, b):
        a, b = max(-d, a), min(d, b)
        if b <= a:
            return F(0)
        return (b-a)*amp*sum(
            k*(1-((a + i*(b-a)/6)/d)**2)**3
            for i, k in enumerate(weights))/840

    area = integrate(-d, d)
    require(area == F(32, 35)*amp*d)
    nominal = integrate(-F(13, 100), F(0))/F(13, 100)
    require(2*nominal*F(13, 100) == area)
    residual = F(1, 2**500)
    # Bounds for the reference port, dwell comparator and ideal integrator.
    port = 40*(amp + residual)
    span = 2*d
    mean_max = area/F(1, 10) + residual
    require(port < F(2081, 100) < 50 and span < F(4, 100) and mean_max < F(1, 200))
    # Common nominal sensor errors zero. Residual included on both ends.
    require(amp + residual < 1 and amp - residual > F(1, 2))
    readings = []
    for address, bit in ((23, 0), (26, 1)):
        peak = bit + (1-2*bit)*amp
        measured = bit + (1-2*bit)*nominal
        for e in (-residual, residual):
            code = int(100*(measured+e) + F(1, 2))
            require(code == bit*100)
            require(int(peak+e > F(1, 2)) == 1-bit)
        readings.append(dict(start=address, stored=bit, D_bit=1-bit,
                             mean_on_ideal_plateau=dec(measured), code=code))
    # The old C and R guards, W and older area averages.
    direction = (area + 16*residual)/F(18, 100)
    require(direction + F(2, 1000) < F(1, 200))
    require((amp+2*residual)/F(18, 100) < 5)
    require(area/F(24, 100) + 2*residual + F(1, 200) < F(1, 10))
    require(area/F(2, 5) + residual < F(1, 5))
    require(area/8 + residual + F(2, 100) < F(1, 4))
    require(area/32 + residual + F(1, 100) < F(1, 16))
    # A necessary condition, obtained without differentiating the profile.
    slope = (amp - 2*residual)/d
    # C_D > 57 fF as ln(2) < 0.70.
    require(slope > F(5, 2) and 57*slope > 53)
    return dict(d_ps=dec(d), area_ps=dec(area), support_ps=dec(span),
                nominal_port_limit_mA_per_V="20.81",
                direction_upper_rounded=dec(direction),
                max_mean_offset_rounded=dec(mean_max),
                min_slope_sup_per_ps_floor=int(slope),
                min_net_peak_mA_per_V_floor=int(57*slope),
                readings=readings)


if __name__ == "__main__":
    print(json.dumps(dict(G200=inclusion(), narrow=pulse(F(1, 10**6)),
                          wider=pulse(F(9, 10000))), indent=2, sort_keys=True))
