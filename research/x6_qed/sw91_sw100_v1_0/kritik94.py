"""SW94. Independent enclosures for a C-branch fault and R qualification.
Times in ps unless suffixed _as. Voltages in mV. Standard library only.
"""
from fractions import Fraction as F
from math import ceil, floor
import json

U = F(2_000_000, 4023)
T = F(1_100_000, 4023)
A = 10**6
SCALE = 10**18


def narrow(lo, hi):
    assert lo <= hi
    return F(floor(lo*SCALE), SCALE), F(ceil(hi*SCALE), SCALE)


def decay(t):
    x = t / T
    assert 0 <= x < 66
    term = total = F(1)
    for i in range(1,65):
        term *= x/i
        total += term
    tail = term*x/65/(1-x/66)
    return narrow(1/(total+tail), 1/total)


def log12(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lower = 2*sum(z**j/j for j in range(1,42,2))
    return narrow(lower, lower + 2*z**43/43/(1-z*z))


LOG2 = log12(F(2))


def log(x):
    assert isinstance(x,F) and x >= 1
    k = 0
    while x > 2:
        x /= 2
        k += 1
    return tuple(a+k*b for a,b in zip(log12(x), LOG2))


def out(lo, hi):
    assert lo <= hi
    return [floor(lo*A),ceil(hi*A)]


def peak(width):
    a,b = decay(width)
    return U*(1-b), U*(1-a)


def edges(q, width=3000):
    lo,hi = peak(width)
    return (out(*(T*z for z in log(U/(U-q)))),
            out(width+T*log(lo/q)[0],width+T*log(hi/q)[1]))


def short_low(gap):
    # Two overlapping 3 ns rectangles starting at 4200 and 4560 ps.
    # The second high component starts gap ps after 7560 ps.
    p,q = peak(3360)
    x,y = decay(gap)
    a,b = p*x,q*y
    assert b < 250
    fall = out(7560+T*log(p/250)[0],7560+T*log(q/250)[1])
    rise = out(7560+gap+T*log((U-b)/(U-250))[0],
               7560+gap+T*log((U-a)/(U-250))[1])
    width = [rise[0]-fall[1],rise[1]-fall[0]]
    assert fall[1] < 7750*A < rise[0]
    assert width[1] < 100*A or width[0] > 100*A
    return dict(gap_ps=gap,down_as=fall,up_as=rise,low_as=width,
                R_records_low=width[0] > 100*A)


def r_pair(start, phase=16):
    pair = []
    for lo,hi in E250:
        a,b = [((start+phase+5)*A+t)//(10*A)*10 for t in [lo,hi]]
        assert a == b
        pair.append(a)
    return pair


def pattern(start, edge, delta):
    # Addresses 24–27. Only P's last sample is late.
    (x,y),(u,v) = edge
    word = ''
    for j in range(4):
        t = (4750+1000*j+(delta if j==3 else 0)-start)*A
        if y < t < u:
            word += '1'
        elif t < x or t > v:
            word += '0'
        else:
            raise AssertionError('Unresolved threshold')
    return word


E250 = edges(250)


def witness():
    # Entire interval of starts. Include a 20 fs perturbation on each sample.
    u,d = edges(467)
    x,y = 4734,4736
    assert x*A+u[0] > 4750*A+20000 and y*A+u[1] < 5750*A-20000
    assert x*A+d[0] > 7750*A+20000 and y*A+d[1] < 7754*A-20000
    intact_u,intact_d = E250
    assert x*A+intact_u[0] > 4750*A+20000 and y*A+intact_u[1] < 5750*A-20000
    assert x*A+intact_d[0] > 7754*A+20000 and y*A+intact_d[1] < 8750*A-20000
    assert r_pair(x) == r_pair(y) == [4940,7940]
    p,q = [pattern(4735,(u,d),dt) for dt in [4,0]]
    assert p == '0110' and q == p[:3]+p[2] == '0111'
    assert pattern(4735,E250,4) == pattern(4735,E250,0) == q
    return dict(start_interval_ps=[x,y], start_ps=4735, bad_C_mV=467,
                C_up_as=[4735*A+t for t in u], C_down_as=[4735*A+t for t in d],
                Q=q, P_input=p, P_held=p[:3]+p[2], intact=q,
                R_phase_ps=16, R_stamps_ps=r_pair(4735), distance_ps=[190,190])


def search():
    # R at 250 mV with +16 ps. Search one P hold, index 27, +4 ps.
    # Limit to starts whose entire nominal word and reconstruction are 0111.
    starts = []
    for s in range(4500,5001):
        a,b = r_pair(s)
        if not (4750+180 < a < 5750-180 and 7750+180 < b < 8750-180):
            continue
        assert pattern(s,E250,4) == pattern(s,E250,0) == '0111'
        starts.append(s)
    found = []
    for q in range(225,491):
        edge = edges(q)
        for s in starts:
            if pattern(s,edge,0)=='0111' and pattern(s,edge,4)=='0110':
                found.append([s,q])
    assert [4735,467] in found and all(q>275 for s,q in found)
    return dict(starts_grid_ps=[4500,5000], allowed_starts=len(starts),
                threshold_grid_mV=[225,490], local_matches_ps_mV=found)


def main():
    low = [short_low(g) for g in [242,243]]
    assert [z['R_records_low'] for z in low] == [False,True]
    # Intact C and R thresholds for the same well separated component.
    skew = [out(*(T*z for z in log(x))) for x in
            ((U-225)/(U-275),F(275,225))]
    assert max(hi for _,hi in skew) < 56*A
    # 25 ohm, 80 fF. At the isolated falling edge, the previous high
    # lasted > 2 ns, so its attained level differs from 1 by < 10^-18.
    rc = out(2*log(2*(1-F(1,10**18)))[0]-1, 2*LOG2[1]-1)
    print(json.dumps(dict(witness=witness(), sweep=search(), low_tests=low,
                          threshold_skew_as=skew, R_load_residual_as=rc),
                     indent=2,sort_keys=True))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()
