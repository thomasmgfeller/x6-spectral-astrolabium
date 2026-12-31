# SPDX-License-Identifier: Apache-2.0
"""N961. One-stroke conservation, dissipation and an answer-dependent energy residue."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json


def data(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_bytes())


def out(x, lower=False):
    assert x >= 0
    scale = 10**30
    a = x*scale
    n = a//1 if lower else -(-a//1)
    return f'{n//scale}.{n%scale:030d}'


def decay(x):
    """Enclose exp(-x) by reciprocals of bounds on the positive Taylor series."""
    assert 0 < x < 10
    term = total = F(1)
    for k in range(1, 61):
        term *= x/k
        total += term
    return 1/(total+term*x/61/(1-x/62)), 1/total


def run():
    if not __debug__:
        raise SystemExit('Assertions required')
    pre, old, memory = map(data, ('senke', 'ruecklauf', 'wiederlesen'))
    eps, eta, lag, m = map(F, ('1e-6','1e-5','5e-8','1e-10'))
    mu, nu = m/2, m/4
    t2 = F(old['clock']['end'][1])
    t3 = (F('.010035')+2*eps)/(1-eta)+lag
    lo, hi = 5*eps/(1+eta)-lag, 9*eps/(1-eta)+lag
    assert t2 < (F('.010035')-2*eps)/(1+eta) and t3 < F('.010038')
    x = eps+(1+eta)*t3
    assert x < F('.011')
    q = max(F(old[k]['q_peak_max']) for k in ('B_connected','B_open'))
    u = max(F(old[k]['u_end_max']) for k in ('B_connected','B_open'))
    h = max(F(old['B_connected']['h_end_max']),F(old['B_open']['h_unchanged_max']))
    assert h <= eps
    r = eps+eta*t2
    Y, P = q+r, u+eta
    modes = {}
    debit = force = power = lowK = F(0)
    peak = F('6.1e-6')
    for name, a, b, speed in [('z',3400000,3800000,24), ('S',4400000,4800000,30)]:
        k0, k1, d = nu*a*b, nu*(a+200000)*(b+200000), nu*(a+b+400000)
        lowK += k0
        pot = k1*Y*Y/2
        debit += pot
        # Dissipation of each modal energy, with its own fixed stiffness.
        assert Y*Y+nu*P*P/k0 < peak*peak and 2*pot+nu*P*P < nu*speed**2
        f = k1*peak+d*speed
        force += f
        power += d*speed**2
        modes[name] = dict(K_min=out(k0,True), K_max=out(k1), D_max=out(d),
                           y_abs_max=out(peak), speed_abs_max=speed,
                           work_max=out(pot), force_abs_max=out(f))
    speed = F(sum(v['speed_abs_max'] for v in modes.values()),2)
    c = old['C']
    assert c['checks'] == 13320
    uc = max(F(c['active_speed'][1]), F(c['neutral_speed_max']))
    qc = F(c['free_until_end_q_max'])+uc*hi
    assert qc < F('3.40925e-6')
    prev = pre['bounds']
    xb = F(prev['B_abs_position_max_each'])+(F('2.02')+speed/2)*hi
    xc = F(prev['C_abs_position_max_each'])+(eta+uc/2)*hi
    xr = r/2+speed*hi/2
    assert max(xb,xc,xr) < F('.041') and force < 25000
    clamp = F('.00001225')*F('1.005')*h
    support = F(pre['loads']['support_abs_impulse_after_H_per_end_max'])+clamp*hi
    # Switching debit is internal. At release all potential goes to Q.
    # Delta Q = E0 - E3 + relative kinetic energy lost by B and R.
    initial, passive = F('5e-8'), F('9.5e-7')
    assert initial+passive == eps and 0 < debit < initial
    survival = decay(1100000*hi)[0], decay(1000000*lo)[1]
    remaining = (initial-debit)*survival[0], initial*survival[1]
    assert 0 < remaining[0] <= remaining[1] < initial
    kin = mu*(u*u+eta*eta)/2
    opening = debit+kin
    heat = initial-remaining[0]+kin
    energy = pre['isolated_energy']
    store = F(energy['new_store_final_max'])+heat
    total = F(energy['including_slider_and_new_store_max'])+mu*eta**2/2+eps
    assert 0 < store < 2*eps and total < 1
    # Identical non-signal preparation in each direct synchronous pair.
    # q(0)=+2 eps. Translation from -2 eps bounds the negative tail.
    L = F(memory['sign_times_final_q_B_lower_fraction'])
    plus = 2*eps+L
    minus = max(2*eps-L, F(old['B_connected']['q_peak_max'])-4*eps)
    assert 0 < minus < plus
    gap = lowK*(plus**2-minus**2)/2
    residual = gap*survival[0]
    assert residual > F('1e-13')
    cases = data('elastik')['cases']
    yes, no = ([k for k, row in cases.items() if row[0]==s] for s in '+-')
    assert len(yes)==64 and len(no)==232 and '003120210/64' in yes
    assert memory['free_direct_synchronous_counts']=={'+':len(yes),'-':len(no)}
    count = sum(cases[i][0]=='+' and cases[j][0]=='-' for i,j in product(yes,no))
    assert count == 14848
    return dict(modes=modes, assignments=c['checks'],
        geometry=dict(t3_max=out(t3), duration_max=out(hi), slider_abs_max=out(x),
                      individual_abs_max_B_C_R=list(map(out,(xb,xc,xr))),
                      C_relative_position_abs_max=out(qc), old_stroke_abs_max=out(h)),
        dynamics=dict(force_abs_max_each=out(force), impulse_abs_integral_max_each=out(force*hi),
                      net_impulse_abs_max_each=out(mu*(speed+max(u,eta))),
                      centre_impulse_changes_BCR=[0,0,0], C_impulse_after_H=0,
                      clamp_force_abs_max_each=out(clamp),
                      clamp_abs_impulse_max_each_since_H=out(support)),
        energy=dict(engagement_debit_max=out(debit), opening_deposit_max=out(opening),
                    E_after_engagement_min=out(initial-debit,True),
                    E_final_min=out(remaining[0],True), E_final_max=out(remaining[1]),
                    W_final_min=out(passive+remaining[0],True), W_final_max=out(passive+remaining[1]),
                    Q_extra_max=out(heat), Q_final_max=out(store),
                    Q_continuous_rate_max=out(power+1100000*initial),
                    isolated_total_max=out(total), previous_heat=energy['old_comparator_heat_through_H']),
        displaced_B=dict(pair_count=count, example=['003120210/64',sorted(no)[0]],
                         q_initial=out(2*eps), u_initial=0, r_initial=0, v_initial=0,
                         q_yes_min_t2=out(plus,True), abs_q_no_max_t2=out(minus),
                         V_yes_minus_V_no_min=out(gap,True),
                         survival_min=out(survival[0],True), survival_max=out(survival[1]),
                         W_no_minus_W_yes_min=out(residual,True), exact_independence=False))


if __name__ == '__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
