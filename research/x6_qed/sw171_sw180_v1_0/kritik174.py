"""Independent piecewise-linear, rational integration of both R inputs. Units ps and hub U."""
from fractions import Fraction as F
import json

H, D = F('0.53'), F('0.10')
G, E = F('0.33125'), F('0.08')
L = F('0.37')
CENTER = ((F(0), D, H),)
TRIPLE = CENTER + ((-L, E, G), (L, E, G))
TOL, TH = F('0.005'), F('0.1')
AMIN, AMAX, SHIFT = F('0.24'), F('0.26'), F('0.02')
EPS = F(1, 2**500)


def tent(x, c, d):
    return max(0, 1 - abs(x-c)/d)


def level(x, pulses):
    return sum(h*tent(x, c, d) for c, d, h in pulses)


def integrate(pulses, center, width):
    # The slope of each voltage piece is constant. Trapezoids for the
    # weight on each such piece are exact once the weight knots are added.
    knots = {center-width, center, center+width}
    for c, d, _ in pulses:
        knots.update((c-d, c, c+d))
    xs = sorted(knots)
    value = F(0)
    for lft, rgt in zip(xs, xs[1:]):
        weight = (tent(lft, center, width) + tent(rgt, center, width))*F(1, 2)
        value += (level(rgt, pulses)-level(lft, pulses))*weight
    return value


def main():
    assert L-E > AMAX+SHIFT and L+E < 2*AMIN-SHIFT
    assert D < AMIN-SHIFT and D*H == 2*G*E
    area = D*H+2*E*G
    mw = max((D*H+E*G)/F('0.4'), area/(2*(L-E)))
    assert mw+EPS < F('0.2')
    assert area/8 + F('0.02') + EPS < F('0.25')
    assert area/32 + F('0.01') + EPS < F(1, 16)
    limit = H*SHIFT/AMIN
    assert limit+EPS+TOL < TH
    data = []
    for address, b in [(23, 0), (26, 1)]:
        sign = 1 - 2*b
        assert (b + sign*level(F(0), TRIPLE) > F(1, 2)) != bool(b)
        assert G+EPS < F(1, 2)
        # Fixed nominal centres. Central lobe alone must raise the alarm.
        def pair(pulses, a=F('0.25'), shift=F(0)):
            return [sign*integrate(pulses, shift+i*a, a) for i in (-1, 1)]
        one, full = pair(CENTER), pair(TRIPLE)
        assert all(abs(x)-EPS-TOL > TH for x in one)
        assert full == [0, 0]
        # Outside T, a unit weight interrupted exactly at zero gives
        # a different (left, right) pair of signed net integrals.
        def split(x):
            v = sign*level(x, TRIPLE)
            return [v, -v]
        assert split(F(0))[0] == sign*H and split(D) == [0, 0]
        peak, count = F(0), 0
        for j in range(240, 261):
            for k in range(-20, 21):
                a, shift = F(j, 1000), F(k, 1000)
                values = pair(TRIPLE, a, shift)
                exact = sign*H*shift*(1-abs(shift)/(2*D))/a
                assert values == [exact, exact]
                peak = max(peak, abs(exact))
                assert abs(exact) <= limit
                count += 1
        data.append(dict(start=address, stored=b, D=1-b,
                         central_only=list(map(str, one)), triple=list(map(str, full)),
                         ideal_split=list(map(str, split(F(0)))),
                         split_at_0_1_ps=list(map(str, split(D))),
                         grid_size=count, peak_abs=str(peak)))
    print(json.dumps(dict(area_ps=str(area), W_bound_without_tail=str(mw),
                          R_bound_without_tail_or_error=str(limit),
                          absolute_net_increment_variation=str(2*H+4*G),
                          shifts_from_healthy=data), sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
