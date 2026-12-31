# SPDX-License-Identifier: Apache-2.0
"""N950–N952. Enclosures for the two pairs, retained output and indexed routes."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
import json
from pathlib import Path


def get(name):
    return json.loads(Path(__file__).with_name(name + ".json").read_bytes())


def out(x, lower=False):
    """Decimal enclosure endpoint. Use floor for a lower bound, ceil otherwise."""
    assert x >= 0
    scale = 10**27
    n = (x*scale)//1 if lower else -((-x*scale)//1)
    return f"{n//scale}.{n%scale:027d}"


def exp_cap(x):
    assert x >= 0
    a = s = F(1)
    for n in range(1, 61):
        a *= x/n
        s += a
    return 1/s


def receiver(stop):
    """Generate tables row by row. Compare two upstream sign and speed enclosures."""
    a, b, ac, ab = map(get, ("elastik", "reihe", "graph", "kontakt"))
    first = min(F(a["clock"]["output"][0]), F(b["timing"]["release_C"][0]))
    assert first > 0 and max(F(a["clock"]["output"][1]), F(b["timing"]["release_C"][1])) < F(".01")
    hand = max(F(a["qC_max"]), F(b["mechanics"]["qC_max"]))
    low, high = map(F, a["active"])
    quiet = max(F(a["open_max"]), F(a["quiet_max"]))
    modes = ["C", "0", "-50", "50", "100"]
    assert modes == a["modes"] and a["wires"] == ["direct", "open", "crossed"]
    tables = set()
    rows = [r for r in product(range(4), repeat=3) if sum(r) == 3]
    for x, y in product(rows, repeat=2):
        z = tuple(3-r-s for r, s in zip(x,y))
        if min(z) >= 0:
            tables.add("".join(map(str, x+y+z)))
    assert tables == set(ac["cases"]) and len(tables) == 55
    classes, counts, paths = Counter(), Counter(), Counter()
    for key in sorted(tables):
        edges = [frozenset((i//3, 3+i%3)) for i, n in enumerate(key) for _ in range(int(n))]
        route = ""
        for j, (x,y,z) in enumerate(combinations(edges, 3)):
            if {2,5} & (x|y|z):
                route += "-"
                continue
            d = len(x & y & z)
            classes[str(d)] += 1
            route += str(d)
            line = ""
            for mode, src in zip(modes, (1 if d else -1, 0, -1, 1, 1)):
                for left, right in product((1,0,-1), repeat=2):
                    assert src*left == ab["per_profile"][d][mode][1-left]
                    s = src*left*right
                    line += "-0+"[s+1]
                    counts[str(s)] += 1
                    paths["connected" if right else "open"] += 1
                    u,v = map(F, b["mechanics"]["branches"][f"{src},{left},{right}"])
                    assert u <= v
                    if s:
                        assert min(s*u,s*v) > 0
                        low, high = min(low, abs(u), abs(v)), max(high,abs(u),abs(v))
                    else:
                        quiet = max(quiet,abs(u),abs(v))
            assert len(line) == 45 and line == a["cases"][f"{key}/{j}"]
        assert len(route) == 84 and route == ac["cases"][key] == b["cases"]["routes"][key]
    assert classes == {"0":232, "1":48, "2":16} and sum(classes.values()) == len(a["cases"]) == 296
    assert counts == get("ruecklauf")["C"]["directions"] and sum(counts.values()) == 13320
    assert quiet < F(".00096") < F(".0093") < low < high < F(".025")
    q = hand + high*(stop-first)
    assert q < F("3.40925e-6")
    return dict(matrices=len(tables), triplets=classes, directions=counts, B_paths=paths,
                assignments=sum(counts.values()), q_abs_max=out(q), active=[out(low,True),out(high)],
                neutral_abs_max=out(quiet), margin_min=out(F("3.40925e-6")-q, True))


def run():
    if not __debug__:
        raise SystemExit("Assertions required")
    eps, eta, lag, limit = map(F, ("1e-6", "1e-5", "5e-8", "3.40925e-6"))
    old = get("ruecklauf")
    b, c = old["B_connected"], old["B_open"]
    witness = old["witness"]
    assert witness["key"] == "003120210/64"
    assert min(F(witness[k]) for k in ("q_end_min","q_without_reset_end_min")) > limit
    t2 = F(old["clock"]["end"][1])
    M, N = F(".010028"), F(".010035")
    t3lo, t3hi = (N-2*eps)/(1+eta), (N+2*eps)/(1-eta)+lag
    dt = (N-M-2*eps)/(1+eta)-lag
    dtmax = (N-M+2*eps)/(1-eta)+lag
    assert (M+2*eps)/(1-eta)+lag <= t2 < t3lo < t3hi < F(".010038")
    assert 0 < dt < dtmax and eps+(1+eta)*t3hi < F(".011")
    # Uniform data at t2, including the branch with the second link open.
    Q = max(F(b["q_peak_max"]), F(c["q_peak_max"]))
    U = max(F(b["u_end_max"]), F(c["u_end_max"]))
    H = max(F(b["h_end_max"]), F(c["h_unchanged_max"]))
    R = eps + eta*t2
    X, P = Q+R, U+eta
    amin, amax, bmin, bmax = map(F, (3400000,3600000,3800000,4000000))
    assert amin < amax < bmin < bmax and amin*dt > 1
    # J=(exp(-at)-exp(-bt))/(b-a) is bounded by t*exp(-amin*t).
    cap = exp_cap(amin*dt)
    Z = (X+dt*(amax*X+P))*cap
    V = (P+dt*(bmax*P+amax*bmax*X))*cap
    coord = (X+P*dtmax+Z)/2
    speed = (P+V)/2
    # The energy norm bounds relative displacement also inside the interval.
    z_peak = X+P/amin
    q_peak = (X+P*dtmax+z_peak)/2
    assert q_peak < 10*eps and H <= eps
    assert coord < limit and speed < F(".00096")
    # On the old counterexample with R at rest at zero.
    L = (F(witness["q_end_min"])-U*dtmax-Z)/2
    assert L > eps
    # Two histories starting from the same displaced B. A translated auxiliary
    # run bounds the size of a negative signal, without changing B velocities.
    info = get("wiederlesen")
    memory = F(info["sign_times_final_q_B_lower_fraction"])
    q_plus = 2*eps + memory
    q_minus = max(F(b["q_peak_max"])-4*eps,2*eps-memory)
    assert 0 < q_minus < q_plus
    K_min = F("2.5e-11")*amin*bmin
    work_gap = K_min*(q_plus**2 - q_minus**2)/2
    plus = (q_plus-U*dtmax-Z)/2
    minus = (q_minus+U*dtmax+Z)/2
    assert plus > eps and minus < eps and work_gap > 0
    return dict(clock=dict(end=[out(t3lo,True),out(t3hi)],duration=[out(dt,True),out(dtmax)]),
                C=receiver(t3hi), entry=dict(B_abs_q=out(Q),B_abs_u=out(U),R_abs_r=out(R)),
                common=dict(peak_abs_q_or_r=out(q_peak),end_abs_z=out(Z),end_abs_w=out(V),
                            end_abs_q_or_r=out(coord),end_abs_u_or_v=out(speed),held_abs_h=out(H)),
                control=dict(case=witness["key"],end_r_min=out(L,True),inside_R=False),
                displaced_B=dict(initial_q=out(2*eps), initial_u=0,initial_r=0,initial_v=0,
                    yes_q_t2_min=out(q_plus,True),no_abs_q_t2_max=out(q_minus),
                    yes_q_and_r_t3_min=out(plus,True),no_abs_q_and_r_t3_max=out(minus),
                    W_no_minus_W_yes_min=out(work_gap,True),
                    counts=info["free_direct_synchronous_counts"]))


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
