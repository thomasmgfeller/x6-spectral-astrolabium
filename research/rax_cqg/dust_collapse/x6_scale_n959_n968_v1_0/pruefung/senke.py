# SPDX-License-Identifier: Apache-2.0
"""N941/N942. Passive return: independent energy and support bounds."""
from fractions import Fraction as F
import json
from pathlib import Path


def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_bytes())


def bound(x, lower=False):
    """Nonnegative rational, rounded outwards at 30 decimal places."""
    assert x >= 0
    s = 10**30
    n = x*s
    z = n//1 if lower else -(-n//1)
    return f'{z//s}.{z%s:030d}'


def run():
    if not __debug__:
        raise SystemExit('Assertions required')
    H, end, eps, eta, lag = map(F, ('.01', '.010031', '1e-6', '1e-5', '5e-8'))
    m = F('1e-10')
    mu = m/2
    low_k, high_k = (F('.00001225')*F(r) for r in ('.995', '1.005'))
    gamma = F(1020000)
    box = F('3.40925e-6')
    first, last = F('.010004'), F('.010028')
    earliest = (first-2*eps)/(1+eta)
    latest = (first+2*eps)/(1-eta)+lag
    stop = (last+2*eps)/(1-eta)+lag
    duration = (last-first+2*eps)/(1-eta)+lag
    assert H < earliest <= latest < (last-2*eps)/(1+eta) < stop < end
    slider = eps+(1+eta)*end
    drive = (1+eta)**2/2
    assert slider < F('.011') and drive < 1

    # The two old enclosures enter only up to H. No extrapolation of
    # rotor laws. C is isolated and the slider has unit mass.
    a, b = read('elastik'), read('reihe')
    mech, time = b['mechanics'], b['timing']
    g, h = read('grenze'), read('rueckstand')
    old = read('nutzung')['B']
    assert a['checks'] == b['cases']['checks'] == 13320
    assert max(F(a['clock']['output'][1]), F(time['release_C'][1])) < H
    assert max(F(a['clock']['torque']), F(time['total_torque_max'])) < 20*eps
    assert F(g['load']['second_torque']) < 10*eps
    assert F(h['reference_heat'][0]) > F('62.7729e-6')
    assert h['reference_heat'] == read('speicher')['reference_heat']
    # Full relative-energy bound covers disconnected edges too. No transfer
    # of common kinetic energy is permitted by the ideal differential.
    U = F('.010110001')
    port = read('kontakt')
    assert max(abs(F(x)) for x in [*port['active'], port['null_max'], port['cut_link_u_max']]) < U
    E = max(mu*(U**2+(2*eta)**2)/2+high_k*eps**2/2,
            F(a['energy']), F(mech['relative_energy_max']))
    vmax, hmax = F('.01013'), F('20.6e-6')
    assert 2*E < min(mu*vmax**2, low_k*hmax**2)
    heat = eps+E
    rate = mu*gamma*vmax**2
    assert heat < 2*eps and E < 1
    spring = high_k*hmax
    viscous = mu*gamma*vmax
    force = 1005*spring+viscous
    assert max(force, spring, viscous) < 25000
    impulse = m*vmax  # m |delta u| / 2, per body
    abs_impulse = force*duration
    support = spring*(end-H)
    # The support for the B gear balances the fixed C end when B moves.
    open_u = U
    assert F(old['connected_residual_max']) < open_u
    centre = max(F(mech['B_centre_max']), F(g['previous']['individual_B_before_readout_max']), (F('4.02')+eta)/2)
    assert centre < F('2.02')
    Vb, Vc = centre+vmax/2, eta+vmax/2
    assert max(Vb,Vc) < 4
    xB, xC = eps+end*Vb, eps+end*Vc
    assert max(xB,xC) < F('.041')
    total = m*(centre**2+eta**2)+E+eps+drive
    assert total < 1
    pre = F(g['previous']['q_before_T_max'])
    qb = max(F(a['qB_max']), F(mech['qB_max']))+vmax*(end-H)
    assert max(qb, pre) < F('1e-5')
    qa = max(F(a['qC_max']), F(mech['qC_max']))
    start = min(F(a['clock']['output'][0]), F(time['release_C'][0]))
    qc = qa+vmax*(end-start)
    assert qc < box
    # An independent obstruction without solving the damped oscillator.
    # Witness: initial q_B, u_B as in N929, direct on both links.
    w = g['witness']
    assert w['matrix'] == old['witness'] == '003120210'
    assert w['triplet_index_zero_based'] == 64
    assert a['cases']['003120210/64'][0] == '+'
    qH = F(old['q_min_entry_through_H'])
    u0 = F(old['connected_residual_max'])
    h0 = F(h['held_stroke_max'])
    assert u0 < F('.000360219') and h0 < F('4.569e-6')
    h_return = F('4.65e-6')
    remaining = (mu*u0**2+high_k*h0**2)/2
    assert 2*remaining < low_k*h_return**2
    drift = (latest-H)*u0
    travel = (h0+h_return)/995
    minimum = qH-drift-travel
    assert minimum > F('3.423e-6') > box
    assert qH-u0*(end-H) > box
    return {
        'time': {'latest_start': bound(latest), 'latest_stop': bound(stop),
                 'duration_max': bound(duration), 'slider_position_abs_max': bound(slider)},
        'isolated_energy': {'slider_max': bound(drive), 'BC_internal_max': bound(E),
                'B_centre_max': bound(m*centre**2), 'C_centre_max': bound(m*eta**2),
                'including_slider_and_new_store_max': bound(total),
                'added_heat_max': bound(E), 'new_store_final_max': bound(heat),
                'heating_power_max': bound(rate), 'old_comparator_heat_through_H': h['reference_heat']},
        'loads': {'spring_end_force_max': bound(spring), 'damper_force_max_each': bound(viscous),
                  'B_total_force_max_each': bound(force),
                  'B_abs_net_impulse_max_each': bound(impulse),
                  'B_force_abs_integral_max_each': bound(abs_impulse),
                  'support_abs_impulse_after_H_per_end_max': bound(support),
                  'C_impulse_after_H': 0, 'both_centre_impulse_changes_after_H': 0,
                  'B_abs_centre_momentum_max': bound(2*m*centre),
                  'C_abs_centre_momentum_max': bound(2*m*eta)},
        'bounds': {'B_abs_position_max_each': bound(xB), 'C_abs_position_max_each': bound(xC),
                   'B_abs_q_from_T_max': bound(qb), 'B_abs_q_before_T_max': bound(pre),
                   'C_abs_q_from_handover_max': bound(qc),
                   'C_position_margin_min': bound(box-qc,True), 'stroke_abs_max': bound(hmax)},
        'witness_003120210_64_direct': {
            'q_min_at_H': bound(qH, True), 'free_drift_max': bound(drift),
            'B_spring_energy_including_relative_motion_max': bound(remaining),
            'stroke_abs_max': bound(h_return), 'displacement_during_return_max': bound(travel),
            'q_min_from_H_through_stop': bound(minimum, True), 'excess_min': bound(minimum-box,True),
            'without_return_q_min': bound(qH-u0*(end-H),True),
            'neutral_position_reached': False}}


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, indent=2))
