# SPDX-License-Identifier: Apache-2.0
"""Independent N960/N962 audit with rational inequalities. Only pre-N949 inputs."""
from fractions import Fraction as F
from pathlib import Path
import json


def prior(stem):
    return json.loads(Path(__file__).with_name(stem + '.json').read_bytes())


def decay(x):
    """Enclose exp(-x) using a positive sum and a geometric tail majorant."""
    assert 0 <= x < 32
    t = total = F(1)
    for k in range(1, 81):
        t *= x / k
        total += t
    return 1 / (total + t*x/(81-x)), 1 / total


def ceil24(x):
    return F(-(-x * 10**24 // 1), 10**24)


def audit():
    if not __debug__:
        raise SystemExit("Assertions required")
    e, n, lag, mu, L = map(F, ('1e-6','1e-5','5e-8','5e-11','3.40925e-6'))
    M = 10**6
    pre, contact, pulse = map(prior, ('ruecklauf','kontakt','elastik'))
    witness = pre['witness']
    case = '003120210/64'
    assert witness['key'] == case and witness['wires'] == ['direct']*2
    assert witness['mode'] == 'free' and F(witness['q_limit']) == L
    assert contact['cases']['003120210'][64] == pulse['cases'][case][0] == '+'
    conn = pre['B_connected']
    u = F(conn['u_end_max'])
    tmax = 9*e/(1-n) + lag
    gap = F(witness['q_end_min']) - L - u*tmax
    Jold = mu * gap/tmax
    assert gap > F('1.8617e-8') and Jold > F('1.028e-13')
    # One free slider, three crossings with their own delays.
    x, speed = -e, 1+n
    t1, t2, t3 = [(pos*e + err - x)/speed + delay for pos, err, delay in
                  [(10004,0,0), (10028,e,lag), (10035,-e,0)]]
    T = t3-t2
    assert 10000*e < t1 < t2 < 10031*e and t2 < t3 < 10038*e
    assert T == 5*e/(1+n)-lag and x+speed*t3 < F('0.011')
    # Synchronised equal arms, initial B=(+e,-e) moving at (+n,-n).
    lo = F(contact['active'][0])*F(pulse['clock']['storage'][0])-F(conn['h_end_max'])/1000
    q2min = 2*e+2*n*F(contact['time']['handover'][0])+lo
    s2min = q2min + e + t2*n
    D = s2min - (L+e)
    U2lo, U3lo = n-u, -(F('0.00096')+n)
    minus, plus = mu*(D/T+U2lo), mu*(D/T+U3lo)
    weighted = mu*(2*D/T + U2lo + U3lo)
    assert q2min > F('3.506041e-6') and D/T > F('0.0398166')
    assert minus > F('1.9902e-12') and plus > F('1.9423e-12')
    assert weighted == minus+plus and weighted > F('3.9325e-12')
    assert 2*weighted/T > F('1.5889e-6')

    # Independent end bands from the two exponentials, split lower rate in half.
    branches = [conn,pre['B_open']]
    P = max(F(v['u_end_max']) for v in branches)+n
    X = max(F(v['q_peak_max']) for v in branches)+e+n*F(pre['clock']['end'][1])
    assert X < F('6.063e-6') and P < F('0.000032321')
    boxes = {}
    for mode, amin, bmin in [('z',3400000,3800000),('S',4400000,4800000)]:
        hi, vh = F(0), F(0)
        for a0 in (amin,amin+100000):
            a1, b1 = a0+100000, bmin+200000
            fa = decay(a0*T)[1]
            fb = decay(bmin*T)[1]
            hi = max(hi, (fa*(b1*X+P)+fb*(a1*X+P))/(bmin-a1))
            vh = max(vh, (fa*a1*b1*X+(fa*a1+fb*b1)*P)/(bmin-a1))
        boxes[mode] = dict(y=ceil24(hi), dy=ceil24(vh))
    end_x, end_v = (sum(row[k] for row in boxes.values())/2 for k in ('y','dy'))
    assert end_x < F('3e-12') and end_v < F('7.1e-6')
    # Actual force change on the same edge. H(d) >= d exp(-b*d).
    d = e/5
    assert d < T
    fast = 4400000*4800000*d*decay(5000000*d)[0]*s2min - (1+5000000*d)*P
    g0 = mu*(4400000*4800000*s2min-(4600000+5000000)*P)
    Jreal = mu*(2*fast + U2lo - boxes['S']['dy'])
    assert fast > F('7.15') and Jreal > F('7.14e-10') and g0 > F('0.00486')

    # Separate centred B start with R at either signed edge. No force output used.
    upper = F(prior('regeneration')['relay']['active_speed'][1])/2*(F(contact['time']['duration'][1])+lag)
    upper += F(contact['active'][1])*F(pulse['clock']['storage'][1])
    upper += F(pulse['speed'])*F(pulse['clock']['duration'][1])
    upper += F(conn['u_initial_max'])*(F(pre['clock']['start'][1])-F(pulse['clock']['output'][0]))
    upper += F(conn['displacement_max'])
    l, h = F('1.309e-6'),F('1.46e-6')
    assert l < lo < upper < h
    pair_labels = [k for k,v in pulse['cases'].items() if v[0] in '+-']
    count = [sum(pulse['cases'][k][0]==sign for k in pair_labels) for sign in '+-']
    assert count == [64,232] and pulse['cases']['012111210/13'][0] == '-'
    g = mu/2*(4400000*4800000 - 3600000*4000000)
    ksum = mu/2*(4600000*5000000 + 3600000*4000000)
    assert (g,ksum)==(168,935)
    # V(yes,r) - V(no,r), r=e. Reverse the difference at r=-e.
    diff = 2*l*g*e - ksum*(h*h-l*l)/2
    attenuation = decay(1100000*tmax)[0]
    assert diff > F('2.44e-10') and attenuation > F('4.74e-5')
    assert diff*attenuation > F('1.16e-14')
    assert 2*l*g*e*attenuation > F('2.08e-14')
    assert ksum*X*X/2 < F('5e-8')
    return dict(edge=case, old_gap_min=gap, old_J_min=Jold,
                slider=[t1,t2,t3], duration=T, q2_min=q2min, D_min=D,
                required=dict(J_minus_min=minus,J_plus_min=plus,J_min=weighted,
                              peak_min=2*weighted/T),
                achieved=dict(tau=d, U_upper='-7.15', G_start_upper='-0.00486',
                              J_lower='7.14e-10', both_signs=True),
                end_upper=dict(modes=boxes,abs_q_r=end_x,abs_u_v=end_v),
                work=dict(initial_q_u_v=0,initial_abs_r=e,pairs_per_r=count[0]*count[1],
                          sample=[case,'012111210/13'],signed_q2_bounds=[l,h],
                          abs_V_difference_min=diff,abs_W_difference_lower='1.16e-14',
                          max_over_two_abs_W_differences_lower='2.08e-14',
                          sign_W_no_minus_W_yes='sign(r)', exact_independence=False))


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2, sort_keys=True, default=str))
