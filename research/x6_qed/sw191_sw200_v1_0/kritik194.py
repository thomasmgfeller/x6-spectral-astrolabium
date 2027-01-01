"""SW194. Exact local counterchecks. Time in ps. No study imports or samples."""
from fractions import Fraction as Q
import json


ZERO = Q(0)
EPS = Q(1, 2**500)
T = Q(4, 19)
D = Q("0.004")
A = Q("0.53")
REF = Q("0.20")
DEAD = Q("0.001")
CENTRES = [k*T for k in range(-20, 20)]


def ramp_mean(a, b):
    """Mean of the positive part of the affine segment with endpoint values a,b."""
    lo, hi = sorted((a, b))
    if hi <= 0:
        return ZERO
    if lo >= 0:
        return (lo+hi)/2
    return hi**2/(2*(hi-lo))


def train(s):
    k = (s+T/2)//T
    if -20 <= k < 20:
        return A*max(ZERO, 1-abs(s-k*T)/D)
    return ZERO


def code(value):
    return (100*value + Q(1, 2))//1


def sections(tau, delta):
    # Every affine segment is integrated including exact cuts of the dead zone.
    l, m, h = delta-4, delta, delta+4
    cuts = {l, m, h, l-REF, h-REF}
    cuts.update(c+x+u for c in CENTRES for x in (-D, ZERO, D) for u in (ZERO, tau))
    nodes = [(s, train(s), (train(s)-train(s-tau))/tau) for s in sorted(cuts)]
    # Index 0 before L, 1 L..M, 2 M..H, 3 after H. Sign + then -.
    raw = [[ZERO, ZERO] for _ in range(4)]
    rect = [[ZERO, ZERO] for _ in range(4)]
    tv = [[ZERO, ZERO] for _ in range(4)]
    peak = [ZERO]*4
    refs = [ZERO]*2
    for (s, x, j), (t, y, k) in zip(nodes, nodes[1:]):
        i = sum(s >= edge for edge in (l, m, h))
        peak[i] = max(peak[i], abs(j), abs(k))
        for a, sign in enumerate((1, -1)):
            tv[i][a] += max(ZERO, sign*(y-x))
            raw[i][a] += (t-s)*ramp_mean(sign*j, sign*k)
            rect[i][a] += (t-s)*ramp_mean(sign*j-DEAD, sign*k-DEAD)
        for a, edge in enumerate((l, h)):
            if edge-REF <= s < t <= edge:
                refs[a] += (t-s)*(x+y)/(2*REF)
    assert max(peak)+EPS/tau < 5
    assert sum(p-n for p, n in raw) == 0
    assert [sum(row[i] for row in tv) for i in (0, 1)] == [40*A]*2
    assert tv[1] == tv[2] == [19*A]*2
    assert refs[0] == refs[1]
    if tau == T:
        assert peak == [A/T, 0, 0, A/T]
        area = A*D/T
        assert raw == [[area, 0], [0, 0], [0, 0], [0, area]]
        clipped = area*(1-DEAD*T/A)**2
        assert rect == [[clipped, 0], [0, 0], [0, 0], [0, clipped]]
        assert code(clipped - Q("0.002")) == code(clipped + Q("0.002")) == 1
    return dict(peak_abs=peak, variation=tv, before_dead_zone=raw,
                after_dead_zone=rect, refs=refs,
                C_codes_at_23_26=[code(refs[0]), code(1-refs[0])])


def forty():
    cases = {}
    for delta in map(Q, ("-0.020", "-0.005", "-0.004", "0", "0.004", "0.020")):
        r = sections(T, delta)
        mean = (ZERO if delta in (-D, -Q("0.005")) else
                A*D/(2*REF) if delta == 0 else A*D/REF)
        assert r["refs"] == [mean]*2
        cases[str(delta)] = dict(ref=mean, C_codes_at_23_26=r["C_codes_at_23_26"],
                                 g_at_L_M_H=[train(delta+x) for x in (-4, 0, 4)])
    step = Q(1, 10**6)
    assert (A*step/D + EPS)/(T-step) < DEAD
    peaks = []
    for tau in (T-step, T, T+step):
        for delta in map(Q, ("-0.006", "-0.005", "-0.0045")):
            row = sections(tau, delta)
            assert row["refs"] == [0, 0]
            assert row["after_dead_zone"][1:3] == [[0, 0], [0, 0]]
            peaks.extend(row["peak_abs"][1:3])
    # Negative control, the period remains 4/19 but the averaging time changes.
    nominal = sections(Q("0.2"), ZERO)
    p, q = nominal["after_dead_zone"][1:3]
    for a, b in zip(p, q):
        assert a == b and a+b < 2
        for e in (-Q("0.002"), ZERO, Q("0.002")):
            assert code(a+e) == 20 and code(a+b+e) == 40
    assert nominal["C_codes_at_23_26"] == [1, 99]
    return dict(period=T, half_width=D, height=A, count=len(CENTRES),
                order=["before_L", "L_M", "M_H", "after_H"],
                signs=["plus", "minus"], matched=sections(T, -Q("0.005")),
                matched_edges=cases, near_matched_9_cases_max_inside=max(peaks),
                nominal=nominal)


def check_base():
    # SW185 narrow, plus a family of triangles with the same height.
    height, d = Q("0.52"), Q(1, 10**6)
    smooth = height*d*sum(Q(c, k+1) for k, c in enumerate((1, 0, -3, 0, 3, 0, -1)))*2
    assert smooth == Q(32, 35)*height*d
    assert (height+EPS)/Q("0.18") < 5
    bound = height*d/Q("0.18")
    assert bound + EPS + Q("0.002") < Q("0.005")
    assert height*d < A*D and 2*d < 2*D < 2
    # Bounds on previous observers for both constructions.
    area = 40*A*D
    assert area/8 + EPS + Q("0.02") < Q("0.25")
    assert area/32 + EPS + Q("0.01") < Q(1, 16)
    assert 3*T > Q("0.60") and 3*A*D/Q("0.4")+EPS < Q("0.20")
    assert 2*T > Q("0.26") and 2*A*D/Q("0.24")+2*EPS+Q("0.005") < Q("0.10")
    return dict(narrow_area=smooth, narrow_per_sign_bound_without_RC=smooth/Q("0.18"),
                triangle_per_sign_bound_without_RC=bound,
                narrow_with_added_gain_1e6_at_23=10**6*smooth)


def limits():
    # Normalised times. A triangle p of height a lies on [-d,d].
    rows = []
    a = Q("0.52")
    for k in (3, 5, 7, 10):
        root = Q(1, 10**k)
        d = root**2
        area = a*d
        # h(t)=t^(-1/2) on (0,1]. At zero only the rising ramp contributes.
        singular = (a/d)*2*root
        modulus = 4*root
        jump_L1 = 2*area
        assert jump_L1 <= 2*a*2*d
        # Square the exact L1 norm to keep sqrt(3) out of rational arithmetic.
        # The sign changes at d/3; integrate the second difference up to that cut.
        positive_sq = ((a/d)*Q(4, 3)*6)**2*(d/3)**3
        exact_sq = 4*positive_sq
        assert singular*root == 2*a
        assert exact_sq == Q(256, 27)*a*a*d < (2*a*modulus)**2
        rows.append(dict(d=d, jump_peak=a, jump_L1=jump_L1,
                         triangular_filter_peak=area, singular_at_zero=singular,
                         singular_L1_bound=2*a*modulus, singular_L1_squared=exact_sq))
    return rows


def feedback(d):
    """At START 23, choose an admissible correction if possible, else zero."""
    y = Q("0.52")*d
    obs = []
    for n in range(2):
        gain = 1 if n == 0 else (10**9 if obs[0][1] == 0 else 10**12)
        z = gain*y
        err = -z if z < Q("0.001") else ZERO
        obs.append([10+n+int(n == 1 and obs[0][1] != 0), z+err, err])
    return obs


def main():
    baseline, large, small = (feedback(Q(0)), feedback(Q(1, 10**6)), feedback(Q(1, 10**14)))
    assert [r[:2] for r in baseline] == [r[:2] for r in small]
    assert large[0][:2] == baseline[0][:2] and large[1][1] > Q("0.002")
    assert small[0][2] != small[1][2]
    print(json.dumps(dict(base=check_base(), forty=forty(), filters=limits(),
                          feedback=dict(fields=["time", "observed", "error"],
                                        healthy=baseline, d_1e_6=large, d_1e_14=small)),
                     default=str, sort_keys=True, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    main()
