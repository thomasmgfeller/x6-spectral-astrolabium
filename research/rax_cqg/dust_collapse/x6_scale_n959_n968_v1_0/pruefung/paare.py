# SPDX-License-Identifier: Apache-2.0
"""N962. Independent combinatorial replay and joint position/momentum box test."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json


def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_bytes())


def exp_upper(x):
    # 1/exp(x) <= reciprocal of its positive partial sum.
    term = total = F(1)
    for n in range(1, 71):
        term *= x/n
        total += term
    return 1/total


def ceil20(x):
    return str(F(-((-x*10**20)//1), 10**20))


def check():
    if not __debug__:
        raise SystemExit('Assertions required')
    pulse, paths, signals = read('elastik'), read('reihe'), read('kontakt')
    wires = (1,0,-1)
    assert pulse['wires'] == ['direct','open','crossed']
    assert pulse['modes'] == ['C','0','-50','50','100']
    # Independent construction from a 2 x 2 submatrix. Edges are distinguishable.
    matrices, answers, counts = set(), {}, Counter()
    for a,b,c,d in product(range(4), repeat=4):
        nums = (a,b,3-a-b,c,d,3-c-d,3-a-c,3-b-d,a+b+c+d-3)
        if min(nums)<0:
            continue
        m = ''.join(map(str,nums))
        matrices.add(m)
        edges = [divmod(j,3) for j,n in enumerate(nums) for _ in range(n)]
        for index, triple in enumerate(combinations(edges,3)):
            if any(2 in pair for pair in triple):
                continue
            label = f'{m}/{index}'
            profile = sum(len(set(x))==1 for x in zip(*triple))
            assert paths['cases']['routes'][m][index]==str(profile)
            row = ''
            for mode,source in zip(pulse['modes'],(1 if profile else -1,0,-1,1,1)):
                for left,right in product(wires,repeat=2):
                    assert signals['per_profile'][profile][mode][1-left] == source*left
                    result = source*left*right
                    lo,hi = map(F,paths['mechanics']['branches'][f'{source},{left},{right}'])
                    if result:
                        assert F('.0093') <= min(result*lo,result*hi) <= max(result*lo,result*hi) <= F('.025')
                    else:
                        assert max(abs(lo),abs(hi)) <= F('.00096')
                    row += '-0+'[1+result]
            assert len(row)==45
            answers[label] = row
            counts.update(row)
    assert len(matrices)==55 and len(answers)==296 and answers==pulse['cases']
    assert counts == {'+':2368,'-':2368,'0':8584}
    yes = [k for k,v in answers.items() if v[0]=='+']
    no = [k for k,v in answers.items() if v[0]=='-']
    pairs = sum(1 for i,j in product(yes,no) if answers[i][0]!=answers[j][0])
    assert '003120210/64' in yes and len(yes)==64 and len(no)==232 and pairs==14848
    # All trajectories. Bound the convolution by replacing both rates by
    # their separate minima *inside the integral*, then drop the fast term.
    base = read('ruecklauf')
    q,u,h = [max(F(base['B_connected'][key]),F(base['B_open'][alt]))
             for key,alt in [('q_peak_max','q_peak_max'), ('u_end_max','u_end_max'),
                             ('h_end_max','h_unchanged_max')]]
    eps,eta,mu = F('1e-6'),F('1e-5'),F('5e-11')
    X = q + eps + eta*F(base['clock']['end'][1])
    P = u + eta
    T = 5*eps/(1+eta)-F('5e-8')
    pos = vel = F(0)
    for a,b in ((3400000,3800000),(4400000,4800000)):
        A,B = a+200000,b+200000
        H = exp_upper(a*T)/(b-a)
        pos += (X*exp_upper(a*T)+(A*X+P)*H)/2
        vel += (P*exp_upper(b*T)+A*(B*X+P)*H)/2
    assert pos < eps and h <= eps and vel < eta
    # Strict signed q at t3 for centered, equal-arm synchronous direct trials.
    L = F(read('wiederlesen')['sign_times_final_q_B_lower_fraction'])
    assert L > F('1.22e-6') and 3400000*L > u
    # On displaced trials r2=0, compare exact W using a conservative
    # V-gap. exp(-lambda*T)>3^(-10), since e<3 and lambda*T < 10.
    assert 1100000*(9*eps/(1-eta)+F('5e-8')) < 10
    Qc = F(base['B_connected']['q_peak_max'])
    Jlo = 2*eps+L
    Nhi = max(abs(4*eps-Qc),abs(2*eps-L))
    assert 4*eps-Qc <= 2*eps-L and Jlo>Nhi
    gap = mu*(3400000*3800000+4400000*4800000)*(Jlo**2-Nhi**2)/4
    assert gap/3**10 > F('6.9e-14')
    return dict(tables=len(matrices), triples=len(answers), assignments=sum(counts.values()),
                directions=counts, modes=pulse['modes'], wiring=pulse['wires'],
                order='mode, first wire, second wire (fastest)', examples=['003120210/64',no[0]],
                pairs_per_preparation=pairs, identical_preparations=['centered','B+2eps'],
                universal_zero_reading_possible=['q','r','h','mu*u','mu*v','clamped stroke speed'],
                position_upper=ceil20(pos), speed_upper=ceil20(vel),
                momentum_upper=ceil20(mu*vel), momentum_resolution=str(mu*eta),
                exact_q_sign_centered_direct=True,
                displaced_W_no_minus_yes_strict_lower='6.9e-14',
                joint_state_independence=False, assignment_rows=answers)


if __name__=='__main__':
    print(json.dumps(check(),indent=2,sort_keys=True))
