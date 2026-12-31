# SPDX-License-Identifier: Apache-2.0
"""N941–N942. Position retains the answer on an admissible synchronous subfamily."""
import json
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

def get(name):
    return json.loads(Path(__file__).with_name(name + ".json").read_bytes())

def run():
    if not __debug__:
        raise SystemExit("Assertions required")
    gate = get("ruecklauf")
    audit = get("probe")
    thermal = get("senke")
    src, pulse = get("kontakt"), get("elastik")
    assert get("regeneration")["relay"]["active_speed"] == ["0.0198", "0.0202"]
    # Choose B at rest at zero, direct equal simultaneous A->B contact pairs.
    # Relative velocity starts from zero and keeps the sign of the active A.
    # q(T) projected onto that sign is therefore >= 0.
    store = F(src["active"][0]) * F(pulse["clock"]["storage"][0])
    loss_contact = F(pulse["speed"]) * F(pulse["clock"]["duration"][1])
    hold = F(gate["clock"]["start"][1]) - F(pulse["clock"]["output"][0])
    assert 0 < hold < F("0.000070")
    loss_free = F(get("nutzung")["B"]["connected_residual_max"]) * hold
    loss_return = F(gate["B_connected"]["displacement_max"])
    memory = store - loss_contact - loss_free - loss_return
    assert memory > F("1.22e-6")
    counts = Counter()
    get_graph = get("graph")["cases"]
    for name, row in pulse["cases"].items():
        matrix, j = name.split("/")
        code = get_graph[matrix][int(j)]
        assert code in "012" and row[0] == ("-" if code == "0" else "+")
        assert row[9] == "0" and row[18] == "-" and row[27] == row[36] == "+"
        counts[row[0]] += 1
    assert counts == {"-":232, "+":64}
    assert gate["C"]["directions"] == audit["replay"]["signs"]
    assert gate["C"]["inputs"] == audit["replay"]["profiles"]
    assert gate["C"]["checks"] == audit["replay"]["assignments"] == 13320
    w = gate["witness"]
    z = audit["exact_fractions"]
    assert w["key"] == z["case"] == "003120210/64"
    limit = F(w["q_limit"])
    assert limit == F("3.40925e-6")
    other = thermal["witness_003120210_64_direct"]
    assert all(F(x)>limit for x in (w["q_end_min"], w["q_without_reset_end_min"],
        z["q_B_min_during_return"], z["q_B_min_without_return"], other["q_min_from_H_through_stop"]))
    assert max(F(gate["C"]["free_until_end_q_max"]), F(thermal["bounds"]["C_abs_q_from_handover_max"])) < limit
    assert F(gate["B_connected"]["h_end_max"]) < F("1e-6")
    assert F(gate["B_connected"]["u_end_max"]) < F("0.00096")
    return dict(free_direct_synchronous_counts=dict(counts),
                sign_times_final_q_B_lower_fraction=str(memory),
                sign_times_final_q_B_strictly_above="0.00000122",
                all_three_position_obstructions=True,
                old_signal_readable_in_B_position_on_subfamily=True)

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
