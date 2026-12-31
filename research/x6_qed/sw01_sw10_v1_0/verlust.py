"""SW07 · Exact synthetic detection probabilities, no hardware input."""
from fractions import Fraction as R
from itertools import product
import json

H = R(1, 2)


def require(ok):
    if not ok:
        raise ArithmeticError("SW07 consistency")


def trial(eta, d, m, b, s, v):
    """eta genuine event, d accidental, m mismatch, b readout flip."""
    require(all(0 <= p <= 1 for p in (eta, d, m, s, v)) and 0 <= b <= H)
    f = H + s*(1 + 2*v)/6
    p = {k: R(0) for k in ("hit", "wrong", "none", "double")}
    # Enumerate independent Bernoulli variables, including irrelevant draws.
    for bits in product((0, 1), repeat=6):
        genuine, noise, mix, flip, target_hit, coin = bits
        w = R(1)
        for value, prob in zip(bits, (eta, d, m, b, f, H)):
            w *= prob if value else 1-prob
        if genuine == noise:
            outcome = "double" if genuine else "none"
        else:
            good = target_hit if genuine and not mix else coin
            outcome = "hit" if good ^ flip else "wrong"
        p[outcome] += w
    y = p["hit"] + p["wrong"]
    score = p["hit"] + H*(p["none"]+p["double"])
    excess = eta*(1-d)*(1-m)*(1-2*b)*(f-H)
    require(sum(p.values()) == 1)
    require(y == eta*(1-d)+(1-eta)*d)
    require(p["hit"] == y*H + excess and score == H + excess)
    return dict(eta=eta, d=d, m=m, b=b, s=s, v=v, F_input=f, **p,
                yield_single=y, conditional=p["hit"]/y if y else None,
                score_all=score, above_2_3=score>R(2, 3))


def check():
    base = (R(19, 20), R(9, 10))
    cases = {
        "ideal": (1, 0, 0, 0, 1, 1),
        "loss_only": (R(1, 4), 0, 0, 0, 1, 1),
        "boundary": (R(1, 3), 0, 0, 0, 1, 1),
        "clean_noisy_target": (1, 0, 0, 0, *base),
        "joint": (R(4, 5), R(1, 50), R(3, 100), R(1, 100), *base),
        "miss": (0, 0, 0, 0, 1, 1),
        "double": (1, 1, 0, 0, 1, 1),
        "only_false": (0, 1, 0, 0, 1, 1),
        "only_mismatch": (1, 0, 1, 0, 1, 1),
        "random_detector": (1, 0, 0, H, 1, 1),
    }
    rows = {k: trial(*map(R, args)) for k, args in cases.items()}
    require(rows["ideal"]["score_all"] == 1)
    require(rows["boundary"]["score_all"] == R(2, 3))
    require(rows["loss_only"]["conditional"] == 1)
    for key in ("miss", "double", "only_false", "only_mismatch", "random_detector"):
        require(rows[key]["score_all"] == H)
    require(rows["miss"]["conditional"] is rows["double"]["conditional"] is None)
    # Explicit invalid selection by truth data, underlying EB Z dephasing.
    baseline = (2 + 4*H)/6
    attack = baseline + H*(1-baseline)
    require(baseline == R(2, 3) and attack == R(5, 6))
    return {"synthetic": True, "cases": rows, "invalid_selection": {
        "F_before": baseline, "yield_single": baseline, "conditional": R(1),
        "score_all": attack}}


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True, default=str))
