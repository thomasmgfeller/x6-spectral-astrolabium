"""SW02. Exact Pauli paths. Run with python3 -I -S modell.py."""
from fractions import Fraction as Q
from itertools import product
import json

BASIS = "IXYZ"
INPUTS = {p + label: tuple(int(x == "I") + sign * int(x == p) for x in BASIS)
          for p in BASIS[1:] for sign, label in ((1, "+"), (-1, "-"))}


def multiply(a, b):
    """a b = i**phase * p."""
    if a == b:
        return 0, "I"
    if "I" in (a, b):
        return 0, b if a == "I" else a
    return (1 if a + b in "XYZX" else 3), next(p for p in BASIS[1:] if p not in (a, b))


def diagonal(p):
    """Diagonal of the unweighted conjugation map in Pauli coordinates."""
    return [1 if multiply(p, x) == multiply(x, p) else -1 for x in BASIS]


def states(d):
    rows = {}
    for name, v in INPUTS.items():
        w = [x * y for x, y in zip(v, d)]
        rows[name] = {"unnormalized": w, "normalized": [x / w[0] for x in w] if w[0] else None}
    return rows


def summary(d):
    return {"pauli_diagonal": d, "weight": d[0], "outputs": states(d)}


def total(rows, key):
    return [sum(xs) for xs in zip(*(row[key] for row in rows))]


def calculate():
    paths = []
    marg = [[Q(0) for _ in range(2)] for _ in range(2)]
    for a, b in product("XY", repeat=2):
        phase_ab, p = multiply(b, a)
        phase_ba, other = multiply(a, b)
        assert p == other
        relative = (phase_ba - phase_ab) % 4
        assert relative in (0, 2)
        h = 1 if relative == 0 else -1
        # Partial trace over the target, also valid on a reference:
        # common Pauli cancels, leaving each control entry times rho_R.
        for j, k in product(range(2), repeat=2):
            marg[j][k] += Q(h ** (j + k), 8)
        for sign, label, recovery in ((1, "+", "I"), (-1, "-", "Z")):
            amp = Q(1 + sign * h, 4)
            mass = amp**2
            phase_rec, rec = multiply(recovery, p)
            raw = [mass * x for x in diagonal(p)]
            corrected = [mass * x for x in diagonal(rec)]
            paths.append(dict(pair=a+b, order_AB=[phase_ab,p], order_BA=[phase_ba,p],
                              control=label, recovery=recovery, probability=mass,
                              kraus_raw=[amp,phase_ab,p],
                              kraus_corrected=[amp,(phase_ab+phase_rec)%4,rec],
                              raw=raw, corrected=corrected,
                              raw_states=states(raw), corrected_states=states(corrected)))
    assert marg == [[Q(1,2),0],[0,Q(1,2)]]
    branches = {}
    for label in ("+", "-"):
        rows = [row for row in paths if row["control"] == label]
        raw, corrected = (total(rows, key) for key in ("raw", "corrected"))
        assert corrected == [Q(1,2)] * 4
        assert sorted(row["probability"] for row in rows) == [0,0,Q(1,4),Q(1,4)]
        branches[label] = {"raw":summary(raw), "corrected":summary(corrected)}
    out = total(paths, "corrected")
    assert out == [1,1,1,1] and total(paths,"raw") == [1,0,0,1]
    fidelities = {name: sum(a*b for a,b in zip(v,states(out)[name]["unnormalized"]))/2
                  for name,v in INPUTS.items()}
    assert set(fidelities.values()) == {1}
    return dict(step="SW02", basis=BASIS, inputs=INPUTS, paths=paths,
                control_marginal_coefficients_of_rho_R=marg, branches=branches,
                raw=summary(total(paths,"raw")), corrected=summary(out),
                fidelities=fidelities, mean_fidelity=sum(fidelities.values())/len(fidelities))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O")
    print(json.dumps(calculate(), default=str, sort_keys=True, indent=2))
