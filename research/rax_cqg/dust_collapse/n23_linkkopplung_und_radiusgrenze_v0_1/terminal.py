"""Rationaler Ausschluss auf der N23-Erweiterung beider Linksonden."""
from collections import Counter
from fractions import Fraction as Q
from intervall import Empty, I, S, box, point

PAST = (0, 1, 17, 20)
FUTURE = (7, 8, 9, 10, 21)
DEVICE = {(15, 16), (16, 18), (17, 18), (18, 7)}
EPS = Q(1, 10**11)
WINDOW = (Q(15, 32), Q(17, 32))
EXPECTED = {
    16: {0: -8, 1: 16, 2: -9, 15: 1 - EPS},
    19: {1: -8, 2: 16, 15: -9, 16: 1},
    21: {2: -8, 15: 16, 16: -9, 17: -9, 19: 1, 20: -9, 22: 1},
}

def check_rows(pair):
    old = set(map(tuple, pair["relation"]))
    rel = old | {(i, 22) for i in PAST} | {(22, j) for j in FUTURE}
    assert len(old) == 152 and all(i != j for i, j in rel)
    assert all((i, k) in rel for i, j in rel for h, k in rel if h == j)
    for j, expected in EXPECTED.items():
        row = {}
        for i, end in rel:
            if end == j:
                size = sum((i, n) in rel and (n, j) in rel for n in range(23))
                k = (1, -9, 16, -8, 0)[min(size, 4)] - EPS * ((i, j) in DEVICE)
                if k:
                    row[i] = k
        assert row == expected
    assert not any(i == 21 for i, _ in rel)
    required = {(0, 16), (16, 7), (15, 16), (2, 15), (16, 19), (19, 7),
                (17, 22), (20, 22), (22, 21)}
    assert required <= rel

def linear_moments(values, coefficients):
    first = sum(k * v for k, v in zip(coefficients, values, strict=True))
    second = sum(k * v.sq() for k, v in zip(coefficients, values, strict=True))
    return first, 19 + second

def inspect(a, collar, probe, bound):
    c0, c1, c2, c7 = collar
    # The positive root is Y16-Y15, as required by the order.
    rad = -(19 - 8*(a-c0).sq() + 16*(a-c1).sq() - 9*(a-c2).sq())
    u = (a - (rad/point(1-EPS)).sqrt()).cut(I(c2.l, a.h))
    h, d = linear_moments((c1, c2, u, a), (-8, 16, -9, 1))
    b = I(a.l, c7.h)
    if h.l <= 0 <= h.h:
        residual = d - 2*h*b
        if residual.l > 0 or residual.h < 0:
            return "D19", None
    else:
        b = b.cut(d/(2*h))
    H, K = linear_moments((c2, u, a, b), (-8, 16, -9, 1))
    if H.l <= -9*S//4:
        return None, None
    budget = point(bound) - H
    if budget.h <= 0:
        return "Uhr21", None
    # If L=G21/w21 <= bound, x=Y21-Y22 <= (bound-H)/17 and
    # each gap Y21-Y17, Y21-Y20 <= (bound-H)/9.
    xmax = I(0, budget.h)/17
    y21 = probe + xmax
    d_lower = K - 2*H*y21 - 2*I(0, budget.h).sq()/9
    if d_lower.l > S//2:
        return "D21", Q(d_lower.l, S)
    return None, None

def certify(field):
    bound = 1
    y = [box(*v) for v in field["clock_box"]]
    collar = y[0], y[1], y[2], y[7]
    probe = y[3] + box(*WINDOW)*(y[7]-y[3])
    left, right = y[0].l, y[7].h
    stack = [I(left,right)]
    counts, margins = Counter(), []
    length = 0
    while stack:
        a = stack.pop()
        try:
            reason, margin = inspect(a, collar, probe, bound)
        except Empty:
            reason, margin = "D16_D19_oder_Ordnung", None
        if reason is None:
            if a.h-a.l <= S//(1 << 22):
                raise ArithmeticError("Nicht entschiedene Teilbox", a.l, a.h)
            stack.extend(a.halves())
        else:
            counts[reason] += 1
            length += a.h-a.l
            if margin is not None:
                margins.append(margin)
    assert length == right-left and margins
    return {"Schranke_G21_pro_Gewicht": bound, "Teilintervalle": dict(sorted(counts.items())),
            "D21_untere_Schranke_auf_D21_Blaettern": str(min(margins)),
            "abgedeckte_Uhr16": [str(Q(left,S)), str(Q(right,S))]}
