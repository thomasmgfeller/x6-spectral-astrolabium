# SPDX-License-Identifier: Apache-2.0
"""N939–N943. Independent replay of the sign assignments and an invariant obstruction."""
import hashlib
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
# SHA256SUMS at 1c688b2e7c9945d2aca068b52a35a3c5ea3efc73, plus the frozen plan.
DIGEST = {
    "Pruefplan.md": "fff6d8916b470abe7471e2e712562aaeecd669bcd0b39fc023273b2694657a8f",
    "graph.json": "177bc99cc0cb93434b9906eff45f0743ca70dad1b8c702c0365678ded6b6d292",
    "kontakt.json": "b8dbf65e5041f81761de0f2eb1d9d4cfdf7d0b12170ed209f40c8269b8b41dfd",
    "vergleich.json": "86caabdf4e5314b4b2715c6de69f9bf32432e71e5ab5772cb43e3c190ba8c546",
    "elastik.json": "a2185d7c7672934f9c845af724597f914e9f8b6f772996a420ccc5410833c581",
    "reihe.json": "d6cd3e6e62a7f5b4bacb7e5115d1cdd2005d94fe18f468b7b6044336af34a9f0",
    "grenze.json": "a313a78d0a602968695d6cf3170ec78cf6640119793f93f83b3bb33e06a1ec2f",
    "wiederholung.json": "91e88da85574c969a5519461963ba3462e4b0fea2b8ab599e85be8fdff55ded5",
}


def inputs():
    data = {}
    for name, sha in DIGEST.items():
        raw = (HERE / name).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == sha, name
        if name.endswith(".json"):
            data[name[:-5]] = json.loads(raw)
    return data


def replay(data):
    # A 3 by 3 table of line sums 3 is fixed by its northwest 2 by 2 block.
    graph, left, right = data["graph"], data["kontakt"], data["vergleich"]["receiver"]["cases"]
    one, two = data["elastik"], data["reihe"]
    assert one["modes"] == ["C", "0", "-50", "50", "100"]
    assert one["wires"] == ["direct", "open", "crossed"]
    matrices, profiles, signs = set(), Counter(), Counter()
    for a, b, c, d in product(range(4), repeat=4):
        mat = (a, b, 3-a-b, c, d, 3-c-d, 3-a-c, 3-b-d, a+b+c+d-3)
        if min(mat) < 0:
            continue
        key = "".join(map(str, mat))
        matrices.add(key)
        edges = [divmod(cell, 3) for cell, n in enumerate(mat) for _ in range(n)]
        route = ""
        for idx, triple in enumerate(combinations(edges, 3)):
            if any(2 in edge for edge in triple):
                route += "-"
                continue
            # Row and column labels belong to disjoint sets.
            common = sum(len(set(axis)) == 1 for axis in zip(*triple))
            route += str(common)
            profiles[str(common)] += 1
            free = 1 if common else -1
            assert left["cases"][key][idx] == ("+" if free > 0 else "-")
            row = one["cases"][f"{key}/{idx}"]
            assert len(row) == 45
            for pos, (mode, x, y) in enumerate(product(one["modes"], (1, 0, -1), (1, 0, -1))):
                source = {"C": free, "0": 0, "-50": -1, "50": 1, "100": 1}[mode]
                assert left["per_profile"][common][mode][1-x] == source*x
                sign = source*x*y
                lo, hi = map(F, two["mechanics"]["branches"][f"{source},{x},{y}"])
                assert lo <= hi and row[pos] == "-0+"[sign+1]
                if sign:
                    low, high = sorted((sign*lo, sign*hi))
                    al, ah = map(F, one["active"])
                    assert F(".0093") <= min(al, low) <= max(al, low) <= min(ah, high)
                    assert max(ah, high) <= F(".025")
                else:
                    cap = F(one["quiet_max"] if y else one["open_max"])
                    assert lo <= 0 <= hi and max(cap, abs(lo), abs(hi)) <= F(".00096")
                signs[str(sign)] += 1
        assert len(route) == 84
        assert route == graph["cases"][key] == right["routes"][key] == two["cases"]["routes"][key]
    assert len(matrices) == len(graph["cases"]) == 55
    assert profiles == {"0": 232, "1": 48, "2": 16} and len(one["cases"]) == 296
    assert signs == {"-1": 2368, "0": 8584, "1": 2368} == two["cases"]["outcomes"]
    assert sum(signs.values()) == 13320
    return dict(tables=len(matrices), profiles=profiles, signs=signs, assignments=sum(signs.values()))


def obstruction(data):
    eps, eta, lag, H = map(F, ("1e-6", "1e-5", "5e-8", ".01"))
    box, mu = F("3.40925e-6"), F("5e-11")
    K = F(".00001225")
    k_min, k_max = K*F(".995"), K*F("1.005")
    ratio = F(1005, 995)
    key, label = "003120210", 64
    ref = data["wiederholung"]["loss_of_both_bounds_at_H"]
    assert (ref["matrix"], ref["mode"], ref["profile"], ref["drive"]) == (key, "free", "C1", "direct")
    assert list(map(F, ref["initial_B"])) == [eps, -eps, eta, -eta]
    assert ref["zero_based"] == [3, 4, 5] and F(ref["sender_V"]) == F(".0199")
    assert list(combinations(range(9), 3))[label] == (3, 4, 5)
    assert data["graph"]["cases"][key][label] == "1"
    p, r = data["elastik"], data["reihe"]
    assert p["cases"][f"{key}/{label}"][0] == "+"
    T = F(".0098000194")
    U, V = F(".009889999"), F(".010110001")
    for bounds in (data["kontakt"]["time"]["handover"], data["vergleich"]["rotor"]["release"]):
        assert T <= F(bounds[0])
    for bounds in (data["kontakt"]["active"], data["vergleich"]["receiver"]["cases"]["signed_positive"]):
        assert U <= F(bounds[0]) <= F(bounds[1]) <= V
    # The synchronous direct pair starts at u_B=2 eta. Each slip decays
    # with the same time constant, so u_B >= 2 eta until T on this witness.
    assert F(".0199") - F(data["vergleich"]["sender"]["speed_error_at_exit"]) >= F(".0198") > 2*eta
    qT = 2*eps + 2*eta*T
    assert qT == F(data["grenze"]["witness"]["q_at_T_min"])
    store, duration, first = map(F, (".0001324657", ".00000479950", ".0099373057"))
    for times, pulse, out in ((p["clock"], "duration", "output"), (r["timing"], "pulse", "release_C")):
        assert store <= F(times["storage"][0]) and F(times[pulse][1]) <= duration
        assert first <= F(times[out][0]) <= F(times[out][1]) < H
    q_in = qT + U*store
    # Independent outer envelopes. Keeping the initial-position error
    # twice in the separation only weakens the strict order check.
    def mark(pos):
        return ((F(pos)-2*eps)/(1+eta), (F(pos)+2*eps)/(1-eta)+lag)
    begin, end = mark(".010004"), mark(".010028")
    assert H < begin[0] <= begin[1] < end[0] <= end[1] < F(".010031")
    assert eps+(1+eta)*end[1] < F(".011")
    # The conserved energy during the direct readout is E. With the damper
    # active the sum of internal mechanical energies can only decrease.
    energy = mu*(V**2+(2*eta)**2)/2 + k_max*eps**2/2
    speed, stroke = F(".010123"), F(".00002054")
    assert 2*energy < mu*speed**2 and 2*energy < k_min*stroke**2
    # Direct pulse: b*u_B+a*u_C = b*U_actual+a*c. No phase estimate.
    # Thus u_C >= -negative_C and u_B(exit) >= -negative_B.
    negative_C = 2*eta + ratio*(speed-U)
    negative_B = ratio*(speed+2*eta)-U
    assert min(negative_C, negative_B) > 0
    # I = q_B - h/a. Its slope is (b/a)*u_C during the pulse, u_B
    # during the hold, and exactly zero throughout the local return.
    loss_pulse = ratio*negative_C*duration
    loss_hold = negative_B*(begin[1]-first)
    invariant = q_in - eps/995 - loss_pulse - loss_hold
    q_all = invariant - stroke/995
    q_if_reset = invariant - eps/995
    # Control: if the return is omitted, the old B velocity persists.
    q_free = q_in - speed*duration - negative_B*(end[1]-first)
    assert q_if_reset > q_all > box and q_free > box
    # Special allowed path a=b=1000, c=h0=0. Equal masses and positive
    # incoming motion give nonnegative velocities for the entire pulse.
    symmetric = q_in - eps/1000
    assert symmetric > box
    c_max = max(F(p["qC_max"]), F(r["mechanics"]["qC_max"])) + speed*(end[1]-first)
    assert c_max < box
    return dict(case=f"{key}/{label}", mode="C", links=["direct", "direct"],
                begin=begin, end=end, q_B_at_T_min=qT, q_B_on_min=q_in,
                energy_max=energy, speed_max=speed, stroke_max=stroke,
                loss_pulse_max=loss_pulse, loss_hold_max=loss_hold,
                invariant_min=invariant, q_B_min_during_return=q_all,
                q_B_min_if_stroke_reset=q_if_reset, excess_min_during_return=q_all-box,
                q_B_min_symmetric_if_stroke_reset=symmetric,
                q_B_min_without_return=q_free, q_C_abs_max_on_witness=c_max,
                simultaneous_reset_possible_on_witness=False)


def run():
    if not __debug__:
        raise SystemExit("Assertions required")
    data = inputs()
    exact = json.loads(json.dumps(obstruction(data), default=str))
    return {"plan_sha256": DIGEST["Pruefplan.md"], "baseline": "1c688b2e7c9945d2aca068b52a35a3c5ea3efc73",
            "replay": replay(data), "exact_fractions": exact, "candidate": "STOP"}


if __name__ == "__main__":
    print(json.dumps(run(), default=str, sort_keys=True, indent=2))
