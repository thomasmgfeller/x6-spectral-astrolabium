# SPDX-License-Identifier: Apache-2.0
"""N951. Rational one-stroke bounds and an independent work-register witness."""
from fractions import Fraction as F
from pathlib import Path
import json


def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_bytes())


def out(x, lower=False):
    assert x >= 0
    scale = 10**30
    n = x*scale
    a = n//1 if lower else -(-n//1)
    return f'{a//scale}.{a%scale:030d}'


def run():
    if not __debug__:
        raise SystemExit("Assertions required")
    old, first, pair = map(read, ('senke', 'ruecklauf', 'wiederlesen'))
    assert first['C']['checks'] == 13320
    assert pair['free_direct_synchronous_counts'] == {'+':64, '-':232}
    eps, eta, lag, m = map(F, ('1e-6','1e-5','5e-8','1e-10'))
    mu, nu = m/2, m/4
    t2 = F(first['clock']['end'][1])
    t3 = (F('.010035')+2*eps)/(1-eta)+lag
    dt = 9*eps/(1-eta)+lag
    assert t2 < (F('.010035')-2*eps)/(1+eta) and t3 < F('.010038')
    x = eps+(1+eta)*t3
    assert x < F('.011')
    # B and freely drifting R at engagement, both wiring branches.
    q = max(F(first[k]['q_peak_max']) for k in ('B_connected','B_open'))
    u = max(F(first[k]['u_end_max']) for k in ('B_connected','B_open'))
    h = max(F(first['B_connected']['h_end_max']),F(first['B_open']['h_unchanged_max']))
    assert h <= eps
    r = eps + eta*t2
    z, w = q+r, u+eta
    Klo, K, D = nu*3400000*3800000, nu*3600000*4000000, nu*7600000
    debit = K*z*z/2
    diffE = debit + nu*w*w/2
    # Energy and convexity over the same fixed K along each trajectory.
    Z, V = F('6.1e-6'), F(24)
    assert z*z+nu*w*w/Klo < Z*Z and 2*diffE < nu*V*V
    centre_speed = w/2
    centre = z/2 + dt*centre_speed
    positions = centre + Z/2
    speed = centre_speed + V/2
    assert positions < F('1e-5')
    force = K*Z + D*V
    net, absolute = mu*(speed+max(u,eta)), force*dt
    assert force < 25000
    # C remains free. Extend the certified bound by the duration of the new stage.
    c = first['C']
    Uc = max(F(c['active_speed'][1]),F(c['neutral_speed_max']))
    qc = F(c['free_until_end_q_max'])+Uc*dt
    assert qc < F('3.40925e-6')
    prev = old['bounds']
    xb = F(prev['B_abs_position_max_each'])+(F('2.02')+speed/2)*dt
    xc = F(prev['C_abs_position_max_each'])+(eta+Uc/2)*dt
    xr = r/2 + speed*dt/2
    assert max(xb,xc,xr) < F('.041')
    load = F('.00001225')*F('1.005')*h
    support = F(old['loads']['support_abs_impulse_after_H_per_end_max'])+load*dt
    # Q gets dissipated energy plus all residual switched potential, both
    # paid from a single common bound. W supplies the initial potential.
    energy = old['isolated_energy']
    store = F(energy['new_store_final_max'])+diffE
    total = F(energy['including_slider_and_new_store_max']) + mu*eta**2/2 + eps
    assert debit < eps and store < 2*eps and total < 1
    # No readout model for W: exact independence required. Compare two
    # identical-preparation opposite-answer trials at each of two r values.
    signed = F(pair['sign_times_final_q_B_lower_fraction'])
    assert signed > F('1.22e-6')
    work_gap = 2*Klo*eps*signed
    assert work_gap > F('7.88e-10')
    return {
        'stage':{'last_open_max':out(t3),'duration_max':out(dt),'slider_x_abs_max':out(x),
                 'K_min':out(Klo,True),'K_max':out(K),'D_max':out(D)},
        'motion':{'initial_z_abs_max':out(z),'initial_w_abs_max':out(w),
                  'z_abs_max':out(Z),'w_abs_max':out(V),'q_and_r_abs_max':out(positions),
                  'u_and_v_abs_max':out(speed),'C_q_abs_max':out(qc),'held_h_abs_max':out(h),
                  'individual_x_abs_max_BCR':list(map(out,(xb,xc,xr)))},
        'forces':{'elastic_abs_max':out(K*Z),'viscous_abs_max':out(D*V),
                  'combined_abs_max_each':out(force),'integral_abs_force_max_each':out(absolute),
                  'net_impulse_abs_max_each':out(net),'relative_momentum_abs_max_each':out(mu*speed),
                  'centre_impulse_change_BCR':[0,0,0],'C_impulse':0,
                  'clamp_force_abs_max_each':out(load),'clamp_impulse_abs_max_each_since_H':out(support)},
        'accounts':{'W_debit_max':out(debit),'W_remaining_min':out(eps-debit,True),
                    'Q_addition_including_opening_max':out(diffE),'Q_final_max':out(store),
                    'continuous_heating_rate_max':out(D*V**2),
                    'isolated_energy_including_W_R_max':out(total),
                    'previous_comparator_heat_through_H':energy['old_comparator_heat_through_H']},
        'W_information':{'at_least_one_of_two_pairwise_abs_differences_min':out(work_gap,True),
                         'reference_offsets':['-0.000001','0.000001'],
                         'exact_independence':False}}


if __name__ == '__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
