# SPDX-License-Identifier: Apache-2.0
"""Independent moving-reference audit. Only #698 inputs, no new solver imports."""
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path


def read(file):
    return json.loads(Path(__file__).with_name(file+'.json').read_bytes())


def check():
    if not __debug__:
        raise SystemExit('Assertions required')
    old, pulse, contact = map(read, ('ruecklauf','elastik','kontakt'))
    glob = read('graph')['cases']
    # Enumerate rows first, test column sums and each triple independently.
    rows = [r for r in product(range(4),repeat=3) if sum(r)==3]
    signatures, signs = {}, Counter()
    assert pulse['modes']==['C','0','-50','50','100']
    assert pulse['wires']==['direct','open','crossed']
    tables = 0
    for mat in product(rows,repeat=3):
        if any(sum(col)!=3 for col in zip(*mat)):
            continue
        tables += 1
        key = ''.join(str(n) for row in mat for n in row)
        cells = [(i,j) for i,row in enumerate(mat) for j,n in enumerate(row) for _ in range(n)]
        for k,tr in enumerate(combinations(cells,3)):
            code = glob[key][k]
            if any(2 in edge for edge in tr):
                assert code=='-'
                continue
            matches = sum(max(axis)==min(axis) for axis in zip(*tr))
            assert str(matches)==code
            label = key+'/'+str(k)
            s = 1 if matches else -1
            signatures[label] = s
            line = ''.join('-0+'[1+f*x*y] for f in (s,0,-1,1,1)
                           for x,y in product((1,0,-1),repeat=2))
            assert line==pulse['cases'][label]
            signs.update(line)
    assert tables==len(glob)==55 and signatures['003120210/64']==1
    assert signs=={'-':2368,'0':8584,'+':2368}
    assert Counter(signatures.values())=={1:64,-1:232}
    # Special case: initial C at rest, h0=0, equal old arms 1000,
    # both direct. Signed q-h/1000 never decreases through t2.
    eps,eta,lag,limit = map(F, ('1e-6','1e-5','5e-8','3.40925e-6'))
    st = F(pulse['clock']['storage'][0])
    L = F(contact['active'][0])
    T = F(contact['time']['handover'][0])
    info = old['B_connected']
    assert F(info['h_end_max']) <= eps
    U = F(info['u_end_max'])
    assert U < F('0.000023')
    dt_hi = (F('7e-6')+2*eps)/(1-eta)+lag
    dt_lo = (F('7e-6')-2*eps)/(1+eta)-lag
    assert F('4.94e-6') < dt_lo < dt_hi < F('1e-5')
    low = L*st-F(info['h_end_max'])/1000
    witness = 2*eps + 2*eta*T + low
    S = witness + eps - U*dt_hi
    assert S > F('4.5048e-6') > limit+eps
    assert witness > F('3.50508e-6') > limit
    # z' + b z decays at rate a. Use a,b >= alpha, positive Taylor bound.
    alpha = F('3.4e6')
    t = F('4.94e-6')*alpha
    term = den = F(1)
    for k in range(1,42):
        term *= t/k
        den += term
    z0 = F(info['q_peak_max']) + eps
    z = (z0+dt_hi*(U+4000000*z0))/den
    assert z < F('1.1e-10')
    z = F('1.1e-10')
    assert (S-z)/2 > F('2.2523e-6')
    # Zero B and R preparation, direct and synchronous. Include all old
    # profiles. Bound the two positions jointly, not the complete W or p data.
    uA = F(read('regeneration')['relay']['active_speed'][1])
    upper = uA/2*(F(contact['time']['duration'][1])+lag)
    upper += F(contact['active'][1])*F(pulse['clock']['storage'][1])
    upper += F(pulse['speed'])*F(pulse['clock']['duration'][1])
    upper += F(info['u_initial_max'])*(F(old['clock']['start'][1])-F(pulse['clock']['output'][0]))
    upper += F(info['displacement_max'])
    smin, smax = low-U*dt_hi, upper+U*dt_hi
    assert smin > F('1.309e-6') and smax < F('1.46e-6')
    assert (smax+z)/2 < eps and (smin-z)/2>0
    pos = [k for k,x in signatures.items() if x==1]
    neg = [k for k,x in signatures.items() if x==-1]
    pairs = sum((smax+z)/2 < eps for _ in product(pos,neg))
    assert pairs==64*232
    return dict(tables=tables,signs=signs,assignments=sum(signs.values()),
        direct_003120210_64_R_plus_eps_v_zero=dict(
            q_t2_min=str(witness),sum_t3_min=str(S),allowed_sum_max=str(limit+eps),
            z_abs_max=str(z),r_t3_min=str((S-z)/2),joint_target_impossible=True),
        zero_start_direct_equal_arms=dict(
            triples=len(signatures),opposite_pairs=pairs,
            signed_sum_min=str(smin),signed_sum_max=str(smax),
            sum_impulse_abs_max=str(F('5e-11')*U),
            q_r_h_zero_display_admissible=True,
            exact_sign_in_each_position=True,
            scope='positions only, no claim of full-state indistinguishability'))


if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
