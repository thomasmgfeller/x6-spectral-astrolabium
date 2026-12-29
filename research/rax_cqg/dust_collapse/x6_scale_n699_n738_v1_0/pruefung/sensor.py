# SPDX-License-Identifier: Apache-2.0
"""N699–708. A prepared return channel after the N675 BB ramp."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
import json
from pathlib import Path

if not __debug__:
    raise SystemExit('Assertions required')


def digits(a):
    n = round(a * 10**9)
    return ('-' if n < 0 else '') + str(abs(n)//10**9) + '.' + str(abs(n)%10**9).zfill(9)


def ramp():
    # Fixed rational input, N675 mechanik.json, base F at indices 85,86,89,90.
    # Multiplicities for both B branches. Midpoints as in N681.
    v = Q('1.13025358156932349256429537023698')
    ell = Q('1.65467793842674027029298210556638')
    q, r = Q('1.7'), Q('1.8')
    x = (r-9*q+32*ell-16*v)/8
    rows = [(4, -8, v, Q('145.809180839')), (4, 16, ell, Q('-585.346766466')),
            (2, -9, q, Q('267.883604696')), (2, 1, r, Q('-1522.667087222'))]
    M = Q(137, 2) + sum(n*c*(x-t)**2 for n,c,t,_ in rows)
    L, K = Q(280576, 531), 10**6
    assert 0 < M < L and x > r
    dz = [(n, M*c*(x-t), f) for n,c,t,f in rows]
    assert sum(n*z for n,z,_ in dz) == 0
    dv = M**2/4 - L**2/256
    a = dv + sum(n*z*f for n,z,f in dz)/K
    b = sum(n*z*z for n,z,_ in dz)/(2*K)
    assert [digits(y) for y in (dv,a,b)] == ['-624.323531808','-626.594441100','1.696125862']
    assert 0 < b and a + 2*b < 0 and -a*Q(15,8) < 1175
    assert 625 < 1-a-b < 626
    peak = max(abs(z) for _,z,_ in dz)
    assert digits(peak) == '702.076560470'
    return a,b,dict(delta_V=digits(dv),alpha=digits(a),beta=digits(b),
                    delta_U=digits(a-dv+b),peak_unmatched_force=digits(peak),
                    changes=[[n,digits(z)] for n,z,_ in dz])


def channel(a,b):
    rows = []
    for case in ('silent_BB_module','BB','BB_compensated'):
        on = int(case != 'silent_BB_module')
        offset = -a-b if case == 'BB_compensated' else Q(0)
        probes = []
        for i in range(101):
            s = Q(i,100)
            h = s**3 * (10-15*s+6*s*s)
            energy = on*(a*h+b*h*h)+offset*h
            T = 1-energy
            assert T >= 1
            if case == 'BB_compensated':
                assert T == 1+b*h*(1-h)
            if i % 25 == 0:
                probes.append([str(s),digits(T)])
        # Incoming kinetic energy at each of two consecutive soft impacts.
        # tan(theta/2) rational, plus theta=pi. Energies use v²=2T.
        v2 = 2*T
        assert v2 < 36**2 and v2 >= 2
        assert v2 > 35**2 if case == 'BB' else v2 == 2
        for pair in ((0,1),(1,2)):
            for j in range(101):
                m,n = j,100-j
                c,d = Q(n*n-m*m,n*n+m*m),Q(2*m*n,n*n+m*m)
                assert c*c+d*d == 1 and 0 <= d <= 1
                speed = [Q(0)]*3
                speed[pair[0]],speed[pair[1]] = (1+c)/2,(1-c)/2
                spring = 128*v2*(d/16)**2/2
                assert sum(speed) == 1
                assert sum(u*u for u in speed)*v2/2+spring+energy == 1
                assert (8*d)**2*v2 < 288**2
                if j == 100:
                    assert speed[pair[1]] == 1 and spring == 0
        # Conservative rational upper bounds using pi<22/7, 1/sqrt(2)<71/100.
        p = Q(22,7)
        assert 36*p/32 < 6
        inv = Q(71,100)
        time_bound = 2*inv+7*(Q(1,35) if case=='BB' else inv)+3*p/32
        assert time_bound < (2 if case=='BB' else 7)
        rows.append(dict(case=case,T_on_ramp=probes,offset=digits(offset),
                         delta_W=digits(energy),T_recipient=digits(T),
                         speed_squared=digits(v2),lambda_upper_bound=str(time_bound),
                         speed_says_BB=bool(v2 > 18**2)))
    return rows


def trials():
    # Post-impact, tagged terminal reports only. Delay here is additional.
    checks = []
    for actual,delay,stale in product((0,1),(0,1,9,None),(False,True)):
        arrivals = ([(0,1-actual)] if stale else [])
        if delay is not None and delay <= 1:
            arrivals.append((1,actual))
        result = next((v for tag,v in arrivals if tag==1),None)
        assert result is None or result == actual
        assert (result is None) == (delay is None or delay>1)
        checks.append(dict(BB=actual,extra_delay=delay,old=stale,answer=result,
                           error_if_first_untagged=bool(arrivals and arrivals[0][1]!=actual)))
    assert sum(x['answer'] is None for x in checks) == 8
    assert sum(x['error_if_first_untagged'] for x in checks) == 8
    return checks


def bb():
    groups = Counter()
    extra_failures = 0
    for t in range(112):
        m,r = divmod(t,3)
        v = sorted(set(permutations([m]*(3-r)+[m+1]*r)))
        for l,h in product(v,repeat=2):
            i,j = l[1],h[1]
            yes = t < 111 and i==min(l) and j==min(h)
            groups[i,j,yes] += 1
            flag = i==min(l)
            extra_failures += (i==j and i<37 and flag) != yes
    keys = sorted({(i,j) for i,j,_ in groups})
    both = [(i,j,groups[i,j,True],groups[i,j,False]) for i,j in keys
            if groups[i,j,True] and groups[i,j,False]]
    assert len(keys)==112 and sum(groups.values())==704
    assert both==[(i,i,6,5) for i in range(1,37)] and extra_failures==0
    return dict(states=sum(groups.values()),views=len(keys),ambiguous=len(both),
                errors_plain=sum(min(a,b) for _,_,a,b in both),
                errors_with_flag=extra_failures)


if __name__ == '__main__':
    a,b,parameters = ramp()
    record = dict(ramp=parameters,channel=channel(a,b),trials=trials(),BB=bb())
    Path('sensor.json').write_text(json.dumps(record,indent=2,sort_keys=True)+'\n',
                                   encoding='utf-8')
