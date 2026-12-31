# SPDX-License-Identifier: Apache-2.0
"""N939–N942: free receiver, passive reset and position witness. Exact rationals."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json


def read(name):
    return json.loads(Path(__file__).with_name(name + ".json").read_bytes())


def dec(x, lo=False):
    """Outward rounding, nonnegative bounds."""
    assert x >= 0
    p = 10**24
    n = (x*p)//1 if lo else -((-x*p)//1)
    return f"{n//p}.{n%p:024d}"


def bounds(lo, hi):
    assert 0 <= lo <= hi
    return [dec(lo, True), dec(hi)]


def exp_minus_up(x):
    # Every omitted term in the denominator is nonnegative.
    assert x >= 0
    term = s = F(1)
    for i in range(1, 41):
        term *= x/i
        s += term
    return 1/s


e, eta, lag, H, limit, m = map(F, ("1e-6", "1e-5", "5e-8", ".01", "3.40925e-6", "1e-10"))
mu, k = m/2, F(".00001225")
kmin, kmax = k*F(".995"), k*F("1.005")
gamma_min, gamma_max = F(1000000), F(1020000)
amin, amax = 995, 1005


def timing():
    v, V = 1-eta, 1+eta
    M, N = F(".010004"), F(".010028")
    def stamp(mark):
        return (mark-2*e)/V, (mark+2*e)/v+lag
    on, off = stamp(M), stamp(N)
    # The common start offset cancels. Only one lag can reduce the duration.
    span = (N-M-2*e)/V-lag, (N-M+2*e)/v+lag
    assert H < on[0] < on[1] < off[0] < off[1] < F(".010031")
    assert F(".00002194") < span[0] < span[1] < F(".00002606")
    xmax = e + V*off[1]
    assert xmax < F(".011") and V*V/2 < 1
    return on, off, span, dict(start=bounds(*on), end=bounds(*off),
        duration=bounds(*span), slider_position_max=dec(xmax), slider_energy_max=dec(V*V/2))


def receiver(a, b, t_end):
    # Compare both validated enclosures with the common relaxed envelope.
    term = b["mechanics"]
    q0 = max(F(a["qC_max"]), F(term["qC_max"]))
    t0 = min(F(a["clock"]["output"][0]), F(b["timing"]["release_C"][0]))
    assert max(F(a["clock"]["output"][1]), F(b["timing"]["release_C"][1])) < H
    vmin, vmax = map(F, a["active"])
    quiet = max(F(a["quiet_max"]), F(a["open_max"]))
    for entry, interval in term["branches"].items():
        d, l, r = map(int, entry.split(","))
        x, y = map(F, interval)
        assert x <= y
        sign = l*r*d
        if sign:
            assert min(sign*x, sign*y) > 0
            vmin, vmax = min(vmin, abs(x), abs(y)), max(vmax, abs(x), abs(y))
        else:
            quiet = max(quiet, abs(x), abs(y))
    assert quiet < F(".00096") < F(".0093") < vmin < vmax < F(".025")
    qmax = q0 + vmax*(t_end-t0)
    assert qmax < limit
    # Rebuild admissible triples directly from matrix multiplicities.
    routes = b["cases"]["routes"]
    assert read("graph")["cases"] == routes and len(routes) == 55
    assert a["modes"] == ["C", "0", "-50", "50", "100"]
    assert a["wires"] == ["direct", "open", "crossed"]
    counts, signs, paths = Counter(), Counter(), Counter()
    for key, line in routes.items():
        digits = list(map(int, key))
        assert len(digits) == 9 and len(line) == 84
        assert all(sum(digits[3*j:3*j+3]) == sum(digits[j::3]) == 3 for j in range(3))
        xs = [divmod(i, 3) for i, d in enumerate(digits) for _ in range(d)]
        for j, triple in enumerate(combinations(xs, 3)):
            if any(2 in edge for edge in triple):
                assert line[j] == "-"
                continue
            n = sum(len(set(side)) == 1 for side in zip(*triple))
            assert line[j] == str(n)
            counts[str(n)] += 1
            row = ""
            for d in (1 if n else -1, 0, -1, 1, 1):
                for l, r in product((1, 0, -1), repeat=2):
                    sign = d*l*r
                    assert f"{d},{l},{r}" in term["branches"]
                    row += "-0+"[sign+1]
                    signs[str(sign)] += 1
                    paths["connected" if r else "open"] += 1
            assert row == a["cases"][f"{key}/{j}"]
    assert counts == {"0":232, "1":48, "2":16}
    assert len(a["cases"]) == sum(counts.values()) == 296
    assert signs == read("schnitt")["outcomes"] and sum(signs.values()) == 13320
    return dict(inputs=dict(counts), directions=dict(signs), B_paths=dict(paths),
        checks=sum(signs.values()), handover_q_max=dec(q0), free_until_end_q_max=dec(qmax),
        active_speed=bounds(vmin, vmax), neutral_speed_max=dec(quiet),
        free_flight_time_max=dec(t_end-t0), inside=True)


def run():
    if not __debug__:
        raise SystemExit("Assertions required")
    a, b = read("elastik"), read("reihe")
    pre, use, rest = read("grenze"), read("nutzung"), read("rueckstand")
    on, off, dt, clock = timing()
    c = receiver(a, b, off[1])
    qH = max(F(a["qB_max"]), F(b["mechanics"]["qB_max"]))
    assert qH < 5*e
    u0 = F(use["B"]["connected_residual_max"])
    h0 = F(rest["held_stroke_max"])
    assert u0 < F(".000360219") and h0 < F("4.56834e-6")
    # Energy coordinates x=(sqrt(k/mu) h, u). The norm decreases.
    assert 493**2 < kmin/mu <= kmax/mu < 497**2
    R = F(".00231")
    assert u0**2 + kmax*h0**2/mu < R**2
    hall = R/493
    omega_lo, omega_hi = 491000, 499000
    assert omega_lo**2 < amin**2*kmin/mu <= amax**2*kmax/mu < omega_hi**2
    beta1, beta2 = gamma_min/2, gamma_max/2
    delta = 138000
    assert 0 < beta1**2-omega_hi**2 < beta2**2-omega_lo**2 < delta**2
    # (M+beta I)^2 = (beta^2-omega^2) I.
    contraction = (1+(beta2+omega_hi)*dt[1])*exp_minus_up((beta1-delta)*dt[0])
    uend = R*contraction
    hend = uend/493
    dq = (h0+hall)/amin
    qmax = qH + u0*(on[1]-H) + dq
    assert contraction < F(".010") and uend < F(".00096") and hend < e
    assert hall < F(".0001") and qmax < 10*e
    assert R < F(".01") and mu*R**2/2 < 1
    # Broken second branch: no motion of the spring, scalar viscous decay.
    U = F(".010110001")
    src = read("kontakt")
    assert max(map(F, src["active"]+[src["null_max"], src["cut_link_u_max"]])) < U
    open_speed = U*exp_minus_up(gamma_min*dt[0])
    qopen = qH + U*(on[1]-H) + U/gamma_min
    assert open_speed < F(".00096") and qopen < 10*e
    # Conservative scalar checks for the receiving unit, including the slider.
    single = F("2.02")+max(R,U,F(a["speed"]),F(b["mechanics"]["speed_norm_max"]))/2
    assert F(b["mechanics"]["B_centre_max"]) < F("2.02")
    assert F(pre["previous"]["individual_B_before_readout_max"]) < single
    travel = e + single*off[1]
    force = amax*kmax*hall + mu*gamma_max*max(R,U)
    heat = mu*max(R,U)**2/2
    assert travel < F(".041") and force < 25000 and e+heat < 2*e
    assert m*single**2/2 < 1 and kmax*hall**2/2 < 1
    # Admissible direct/direct C1 witness: reconstruct the N936 lower bound.
    w = pre["witness"]
    key = f'{w["matrix"]}/{w["triplet_index_zero_based"]}'
    assert key == "003120210/64" and a["cases"][key][0] == "+"
    assert w["zero_based"] == [3,4,5]
    assert list(combinations(range(9),3))[64] == (3,4,5)
    assert read("graph")["cases"]["003120210"][64] == "1"
    initial = read("wiederholung")["loss_of_both_bounds_at_H"]
    assert list(map(F, initial["initial_B"])) == [e,-e,eta,-eta]
    assert initial["matrix"] == w["matrix"] and initial["drive"] == "direct"
    assert F(w["q_at_T_min"]) <= 2*e+2*eta*F(src["time"]["handover"][0])
    assert F(src["active"][0]) >= F(".009889999")
    entry = F(w["q_at_T_min"]) + F(".009889999")*F(a["clock"]["storage"][0])
    base = entry - F(a["speed"])*F(a["clock"]["duration"][1]) - u0*(H-F(a["clock"]["output"][0]))
    assert base > limit
    base = min(base, F(use["B"]["q_min_entry_through_H"]))
    raw = base - u0*(off[1]-H)
    start = base - u0*(on[1]-H)
    throughout = start - dq
    # Endpoint incompatibility uses only |h_end| <= e, not the decay proof.
    necessary = start - (h0+e)/amin
    actual = start - (h0+hend)/amin
    required_h = amin*(start-limit)-h0
    assert raw > limit and actual > necessary > throughout > limit and required_h > e
    return dict(clock=clock, C=c,
        B_connected=dict(u_initial_max=dec(u0), h_initial_max=dec(h0),
            energy_norm_max=dec(R), h_peak_max=dec(hall),
            displacement_max=dec(dq), q_peak_max=dec(qmax),
            contraction_max=dec(contraction), u_end_max=dec(uend), h_end_max=dec(hend)),
        B_open=dict(u_initial_max=dec(U), u_end_max=dec(open_speed),
            h_unchanged_max=dec(e), q_peak_max=dec(qopen)),
        receiving_unit=dict(single_travel_max=dec(travel), reset_force_max=dec(force),
            new_heat_max=dec(heat), store_end_max=dec(e+heat)),
        witness=dict(key=key, mode="free", wires=["direct","direct"],
            q_at_H_min=dec(base, True), q_without_reset_end_min=dec(raw, True),
            q_start_min=dec(start, True), q_throughout_reset_min=dec(throughout, True),
            q_if_h_in_box_min=dec(necessary, True), q_end_min=dec(actual, True),
            q_end_excess_min=dec(actual-limit, True),
            abs_h_required_for_position_min=dec(required_h, True),
            q_limit=dec(limit), neutral_position=False))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
