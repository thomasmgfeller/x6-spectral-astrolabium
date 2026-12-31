# SPDX-License-Identifier: Apache-2.0
"""N925/N926. The same converter at B from its local release to H only."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from vorstufe import solve, D, profiles


def show(x, lower=False):
    base = 10**22
    assert x >= 0
    n = x*base//1 if lower else -(-x*base//1)
    return f'{n//base}.{n%base:022d}'


def box(lo, hi):
    assert lo <= hi
    return [show(lo,True),show(hi)]


def run():
    if not __debug__:
        raise SystemExit('Run without -O')
    eps,eta,m,H = map(Q,('1e-6','1e-5','1e-10','.010'))
    # Outward-rounded joint N923 bounds; applies to every allowed release.
    t0,t1 = Q('.0098000194'),Q('.0098606841')
    d0,d1 = H-t1,H-t0
    q = Q('2.866113e-6')
    low,high,quiet = Q('.009889999'),Q('.010110001'),Q('.000210001')
    qbox = Q('3.40925e-6')
    assert q<qbox and quiet<Q('.00096') and Q('.0093')<low<high<Q('.025')
    assert 0<d0<d1<Q('.0022')
    # Before a possible first entry, w=abs(u) can only decrease.
    route = high*d1
    gap = 6*eps-q
    assert route<gap and high<Q('.0198')
    assert q+quiet*d1<qbox and quiet<Q('.0004')
    # 1-lambda*t <= exp(-lambda*t) <= 1/(1+lambda*t)
    wmin,wmax = low*(1-402*d1),high/(1+398*d0)
    assert 0<wmin<wmax<high
    # Starting on a precharged plateau. Only the central damper acts.
    force = m*402*high/2
    heat = m*(high**2-wmin**2)/4
    assert m*quiet**2/4 < heat
    assert force<Q('3e-7') and eps+heat < 1
    assert eps+4*H<Q('.041')
    budget = dict(individual_force_max=show(force), impulse_max=show(force*d1),
                  heat_gain_max=show(heat), store_max=show(eps+heat),
                  potential_used='0', relative_energy_at_release_max=show(m*high**2/4))
    # C1 free, loaded rotor. Choose matching follower data for the two
    # on-edges and for the two off-edges. Both couplings have gamma=.002.
    assert profiles[1]==(1,2,3,0,0)
    matrix = '003120210'
    edges = [divmod(k,3) for k,n in enumerate(matrix) for _ in range(int(n))]
    triple = [3,4,5]
    assert [edges[k] for k in triple]==[(1,0),(1,1),(1,1)]
    _,tube = solve(profiles[1],None)
    omega = Q(tube[23].a,D)
    assert omega>Q('9.999')
    event = (Q('.098012')+2*eps+Q('.05')*Q('1.11e-6')+Q('1.5e-7'))/omega
    deadline = Q('.009805')
    assert event+2*Q('5e-8') < deadline < t1
    # V_A=.0199, N916 exit error from rational path comparison.
    err = Q('.025')/(1+2*995*3*eps/(128*Q('.0201')**2))**128
    amax = Q('.0199')+err
    # With equal couplings, positive relative B speed interpolates
    # between 2*eta and (u_A+2*eta)/2. Then lambda_B=402.
    bmax = (amax+2*eta)/2
    at_H = bmax/(1+402*(H-deadline))
    q_at_H = 2*eps+2*eta*t0+wmin*(H-deadline)
    assert low>2*eta and 0<at_H<Q('.0093') and q_at_H>qbox
    witness = dict(profile='C1', matrix=matrix, zero_based=triple, mode='free', drive='direct', sender_V='.0199',
                   receiver_lambda=402, initial_B=['+1e-6','-1e-6','+1e-5','-1e-5'],
                   rotor_speed_min=show(omega,True), T_max=show(deadline),
                   sender_speed_max=show(amax), speed_at_T_max=show(bmax),
                   q_at_H_min=show(q_at_H,True), speed_at_H_max=show(at_H))
    return dict(remaining=box(d0,d1), distance_to_ramp_min=show(gap,True),
                active_displacement_max=show(route), ramp_reached=False,
                active_abs_q_max=show(q+route), active_abs_u_at_H=box(wmin,wmax),
                neutral_abs_q_max=show(q+quiet*d1), neutral_abs_u_max=show(quiet),
                budget=budget, loss_of_both_bounds_at_H=witness)


if __name__=='__main__':
    print(json.dumps(run(), sort_keys=True, indent=2))
