"""SW64. Rational bounds independent of simulation. ps, mV, S, pF."""
from fractions import Fraction as F
from math import ceil, floor
import json


def decay(x):
    """Two rational bounds on exp(-x) by positive series for exp(x/m)."""
    assert x >= 0
    m = max(1, ceil(x / 2))
    y = x / m
    total = term = F(1)
    for j in range(1, 15):
        term *= y / j
        total += term
    tail = term * y / 15 / (1 - y / 16)
    return ((total + tail)**(-m), total**(-m))


G = F(4023, 100000)
U, T, P = 20/G, 11/G, F(50)


def down(t):
    a, b = decay(t / T)
    c, d = decay(t / P)
    return ((U*a, U*b),
            (U*(T*a-P*d)/(T-P), U*(T*b-P*c)/(T-P)))


def main():
    node, _ = down(250)
    _, buf600 = down(600)
    _, buf300 = down(300)
    _, buf200 = down(200)
    rest = max(high for _, high in down(2000))
    bounds = dict(node_high_min=U-node[1], node_low_max=node[1],
                  rest_max=rest, A_high_min=U-buf600[1],
                  A_early_max=U-buf300[0]+rest, A_late_max=buf200[1])
    assert bounds['node_high_min'] > 275 and bounds['node_low_max'] < 225
    assert rest < 1 and bounds['A_high_min'] > 400
    assert max(bounds['A_early_max'], bounds['A_late_max']) < 350
    guaranteed_c = (3000 - 250 - 2*50)//1000
    assert guaranteed_c == 2 and guaranteed_c * 2 > 3
    cap_c = (3 + 1)*1000 + 250 + 2*50
    cap_b = 3500 + 250 + 2*(50+50)
    assert cap_b < 6000
    pause = 8000 - 250 - max(cap_c, cap_b)
    assert pause > 250
    return dict(uV={k: (floor if k.endswith('min') else ceil)(v*1000)
                    for k, v in bounds.items()},
                ps=dict(C_length_lt=cap_c, B_length_lt=cap_b,
                        pause_gt=pause, mark_error_lt=250+500+500),
                C_guaranteed=guaranteed_c)


if __name__ == '__main__':
    print(json.dumps(main(), sort_keys=True, indent=2))
