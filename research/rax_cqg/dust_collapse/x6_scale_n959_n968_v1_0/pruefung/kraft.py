# SPDX-License-Identifier: Apache-2.0
"""N960 / N962. Rational enclosures for the entire two-mode reset."""
from fractions import Fraction as F
import json
from pathlib import Path


def get(stem):
    return json.loads(Path(__file__).with_name(stem + ".json").read_bytes())


def out(x, lower=False):
    assert x >= 0
    m = 10**27
    k = x*m//1 if lower else -((-x*m)//1)
    return f"{k//m}.{k%m:027d}"


def cap(x):
    assert x > 0
    total = term = F(1)
    for i in range(1, 81):
        term *= x/i
        total += term
    return 1/total


def solve(lo, hi, B, R, U):
    a, b = lo
    A, L = hi
    assert 0 < a < A < b < L
    X, P = B+R, U+eta
    # The convolution is decreasing in either rate for fixed positive time.
    e = cap(a*Tmin)
    H = e/(b-a)
    y = e*X + H*(A*X+P)
    speed = cap(b*Tmin)*P + A*H*(L*X+P)
    # The modal energy norm never grows.
    xp, vp = X+P/a, L*X+P
    force = (mu/2)*(A*L*xp+(A+L)*vp)
    return dict(end_abs_position=out(y), end_abs_speed=out(speed),
                peak_abs_position=out(xp), peak_abs_speed=out(vp),
                force_abs_max=out(force), kernel_max_end=out(H))


def edge(U, terminal):
    # The same t2, t3, velocities and rates throughout this test.
    x, slider = -eps, 1+eta
    t2 = (F('.010028')+eps-x)/slider+lag
    t3 = (F('.010035')-eps-x)/slider
    assert t3-t2 == Tmin
    q = F(get("probe949")["direct_003120210_64_R_plus_eps_v_zero"]["q_t2_min"])
    S = q+eps+eta*t2
    P = U+eta
    d = F('2e-7')
    a, b, A, L = 4400000, 4800000, 4600000, 5000000
    assert 0 < d < Tmin and L*d == 1
    # S'(d) = exp(-bd) S'(0) - a H(d) [b S(0) + S'(0)].
    # b S(0) + S'(0) positive, H(d) >= d exp(-1) > d/3.
    assert b*S > P
    mag = a*d/3*(b*S-P)-P
    minus = mu*(mag-P)
    plus = mu*(mag-terminal)
    entry = mu*(a*b*S-(A+L)*P)
    assert entry > 0 and mag > 6 and min(plus, minus) > F('3e-10')
    return dict(case="003120210/64", t2_lower=out(t2,True), t3_upper=out(t3),
                sum_entry_min=out(S,True), negative_G_entry_magnitude_min=out(entry,True),
                elapsed=out(d), negative_S_speed_magnitude_min=out(mag,True),
                negative_impulse_before_min=out(minus,True),
                positive_impulse_after_min=out(plus,True),
                total_absolute_impulse_min=out(minus+plus,True))


eps, eta, lag, mu = map(F, ('1e-6','1e-5','5e-8','5e-11'))
Tmin, Tmax = 5*eps/(1+eta)-lag, 9*eps/(1-eta)+lag


def run():
    if not __debug__:
        raise SystemExit("Assertions required")
    old = get("ruecklauf")
    t2 = F(old["clock"]["end"][1])
    earliest, latest = F('.010033')/(1+eta), F('.010037')/(1-eta)+lag
    assert F('.010030')/(1-eta)+lag <= t2 < F('.010031') < earliest < latest < F('.010038')
    assert eps+(1+eta)*latest < F('.011')
    conn, cut = old['B_connected'], old['B_open']
    B = max(F(i['q_peak_max']) for i in (conn,cut))
    U = max(F(i['u_end_max']) for i in (conn,cut))
    h = max(F(conn["h_end_max"]), F(cut["h_unchanged_max"]))
    R = eps+eta*t2
    z = solve((3400000,3800000),(3600000,4000000),B,R,U)
    S = solve((4400000,4800000),(4600000,5000000),B,R,U)
    def pair(key):
        return F(z[key])+F(S[key])
    end = pair('end_abs_position')/2
    speed = pair('end_abs_speed')/2
    peak = pair('peak_abs_position')/2
    force = pair('force_abs_max')
    assert end < eps and speed < eta and h <= eps and peak < 10*eps and force < 25000
    # C is free after release and has no coupling to either new port.
    data = get('modell')
    assert latest <= F(data["clock"]["end"][1])
    c = data["C"]
    assert c['assignments']==13320 and c['directions']==old["C"]["directions"]
    assert F(c['q_abs_max']) < F('3.40925e-6') and F(c['neutral_abs_max']) <= F('.00096')
    assert F('.0093') <= F(c['active'][0]) <= F(c['active'][1]) <= F('.025')
    return dict(duration=[out(Tmin,True),out(Tmax)], t3=[out(earliest,True),out(latest)],
                B_entry=[out(B),out(U)], R_entry=[out(R),out(eta)], z=z,S=S,
                common=dict(end_abs_q_r=out(end), end_abs_u_v=out(speed),
                            end_abs_p_relative=out(mu*speed), peak_abs_q_r=out(peak),
                            held_abs_h=out(h), body_force_max=out(force),
                            G_abs_max=out(2*F(S["force_abs_max"]))),
                C=c, edge=edge(U,F(S["end_abs_speed"])))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
