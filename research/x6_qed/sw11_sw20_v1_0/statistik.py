"""SW16 fixed-sample decision after integrity checks and key release."""
from collections import Counter
import json

ARMS = ("XY", "AB", "BA", "mix", "dephase", "IZ")
STATES = ("X+", "X-", "Y+", "Y-", "Z+", "Z-")
UNKNOWN = ("loss", "invalid", "double", "abort")
N = 6000
MARGIN = 144


def score(labels, values):
    """Receiver data must already be bound to STARTs in order, then unblinded."""
    if (type(labels) is not list or type(values) is not list or
            len(labels) != 6*N or len(values) != 6*N):
        raise ValueError("incomplete or extra STARTs or wrong containers")
    table = Counter()
    counts = {a: Counter() for a in ARMS}
    for tag, v in zip(labels, values):
        if (type(tag) is not tuple or len(tag) != 2 or
                type(tag[0]) is not str or type(tag[1]) is not str or
                tag[0] not in ARMS or tag[1] not in STATES):
            raise ValueError("arm or state")
        arm, state = tag
        table[tag] += 1
        if type(v) is not str:
            raise ValueError("outcome type")
        if v in ("+", "-"):
            counts[arm]["hits" if v == state[1] else "wrong"] += 1
        elif v in UNKNOWN:
            counts[arm][v] += 1
        else:
            raise ValueError("unknown code")
    if any(table[a,s] != 1000 for a in ARMS for s in STATES):
        raise ValueError("unbalanced trial plan")

    arms = {}
    for arm, c in counts.items():
        hits = c["hits"]
        missing = sum(c[v] for v in UNKNOWN)
        accepted = N - missing
        switch = arm == "XY"
        extreme = hits if switch else hits + missing
        bound = max(0, extreme-MARGIN) if switch else min(N, extreme+MARGIN)
        arms[arm] = {
            "hits": hits, "unknown": missing, "wrong": c["wrong"], "trials": N,
            "reasons": {v:c[v] for v in UNKNOWN},
            "conditional": [hits,accepted] if accepted else None,
            "yield": [accepted,N], "replacement_score": [2*hits+missing,2*N],
            "worst_case": [extreme,N], "bound_numerator": bound,
            "bound_denominator": N, "bound_side": "lower" if switch else "upper"
        }
    lower = arms["XY"]["bound_numerator"]
    upper = max(arms[a]["bound_numerator"] for a in ARMS if a != "XY")
    return {
        "pass": 3*lower > 2*N and lower > upper,
        "arms": arms, "max_upper_numerator": upper, "margin": [MARGIN,N],
        "joint_coverage_min_per_series": [99,100],
    }


def selftest():
    labels = [(a,s) for a in ARMS for s in STATES for _ in range(1000)]

    def trial(h, u, k, w):
        values = []
        for i, (a,s) in enumerate(labels):
            hits, missing = (h,u) if a == "XY" else (k,w)
            j = i % N
            if j < hits:
                v = s[1]
            elif j < hits+missing:
                v = UNKNOWN[(j-hits) % 4]
            else:
                v = "-" if s[1]=="+" else "+"
            values.append(v)
        return score(labels,values)

    # Boundary patterns exercise arithmetic only. No physical or random claims.
    tests = {
        "threshold_equal": (4144,0,3000,0,False),
        "threshold_plus_one": (4145,0,3000,0,True),
        "gap_equal": (5000,0,4600,112,False),
        "gap_plus_one": (5000,0,4600,111,True),
        "ideal": (6000,0,4000,0,True),
        "tie": (6000,0,6000,0,False),
        "sw09_counts": (3987,2013,4000,0,False),
        "empty_reference": (6000,0,0,6000,False),
        "empty_all": (0,6000,0,6000,False),
    }
    reports = {}
    for name, (h,u,k,w,expected) in tests.items():
        result = trial(h,u,k,w)
        if result["pass"] is not expected:
            raise AssertionError(name)
        for arm, rec in result["arms"].items():
            a,b = (h,u) if arm=="XY" else (k,w)
            if (rec["hits"] != a or rec["unknown"] != b or
                    rec["conditional"] != ([a,N-b] if b<N else None) or
                    rec["replacement_score"] != [2*a+b,2*N] or
                    rec["yield"] != [N-b,N]):
                raise AssertionError((name,arm))
        reports[name] = {
            "inputs_xy_hits_unknown_ref_hits_unknown": [h,u,k,w],
            "L": result["arms"]["XY"]["bound_numerator"],
            "U_max": result["max_upper_numerator"], "pass":result["pass"]
        }

    clean = ["+"] * len(labels)
    malformed = {
        "missing": (labels,clean[:-1]),
        "surplus": (labels + [labels[0]],clean+["+"]),
        "non_tuple": ([list(labels[0])] + labels[1:],clean),
        "arm": ([("yx","X+")] + labels[1:],clean),
        "state": ([("XY","x")] + labels[1:],clean),
        "imbalance": ([("XY","Y+")] + labels[1:],clean),
        "bad_code": (labels,[""] + clean[1:]),
        "boolean": (labels,[True] + clean[1:]),
    }
    for name, args in malformed.items():
        try:
            score(*args)
        except ValueError:
            continue
        raise AssertionError(name)
    return {"denominator": N,"cases":reports,"rejected":sorted(malformed)}


if __name__ == "__main__":
    print(json.dumps(selftest(), sort_keys=True, indent=2))
