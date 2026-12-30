# SPDX-License-Identifier: Apache-2.0
"""N922. Independent comparison proof using monotonicity and dissipation."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import json


def show(x, lower=False):
    s = 10**18
    k = x*s//1 if lower else -(-x*s//1)
    return ('-' if k < 0 else '') + f'{abs(k)//s}.{abs(k)%s:018d}'


def enclosure(a, b):
    assert a <= b
    return [show(a, True), show(b)]


H, eps, eta = Q('0.010'), Q('1e-6'), Q('1e-5')
m = Q('1e-10')
null, start, top = Q('.00096'), Q('.0093'), Q('.025')
qbox = Q('3.40925e-6')


def contract(total, pieces):
    # On a slice with nonnegative monotonically decreasing magnitude y
    # and -y' >= rate*y, y_before >= (1 + dt*rate)*y_after.
    assert total > 0
    return (1 + total/pieces)**(-pieces)


def previous():
    # Entire N915 envelope, velocity branch boundaries from N916.
    assert 2*(eps+H*eta) + 8*Q('1e-9') + 4*Q('3e-7') + top*Q('5e-8') == qbox
    # Central damping. d|u|/ds = -lambda with s the accumulated distance.
    assert null/398 < 6*eps-qbox
    # Integrate the upper bound 1/(start-402*s) by a right sum.
    ds = (8*eps+qbox)/512
    centre = sum(ds/(start-402*j*ds) for j in range(1,513))
    assert start-402*512*ds > 0
    # Split first ramp up to speed 0.017 and coast over the full width.
    v = Q('.017')
    vmin, vmax = Q('.0199'), Q('.0201')
    ramp = v/(2*995*(1-(v/vmin)**2)) + 7*eps/v
    assert centre+ramp < Q('.0022')
    # Bound the exit error in speed directly. Along the ramp:
    # d|speed-V|/ds = -2F*(speed+V)/(speed*V^2)*|speed-V|.
    err = top * contract(2*995*3*eps/vmax**2,128)
    assert vmin-err > Q('.0198') and vmax+err < Q('.0202')
    rest = null*contract(398*Q('.0022'), 4096)
    assert rest < Q('.0004')
    assert eps+m*(top**2/4+1005*7*eps) < 1
    assert m*1005*(1+(top/vmin)**2) < Q('3e-7')
    assert m*402*top/2 < Q('3e-7')
    return dict(centre_max=show(centre), ramp_max=show(ramp),
                speed_error_at_exit=show(err), neutral_max=show(rest))


def matrices():
    # A 3-by-3 nonnegative integer array with sums 3 has four free entries.
    for a,b,c,d in product(range(4),repeat=4):
        table = (a,b,3-a-b, c,d,3-c-d, 3-a-c,3-b-d,a+b+c+d-3)
        if min(table) >= 0:
            yield table


def classify(active_min, active_max, neutral, end):
    # Initial u_A is supplied by the N916 bound. Compute the receiver
    # interval for each matching *before* comparing with the target.
    def receive(u, wiring):
        if wiring is None:
            return (-2*eta,2*eta)
        left,right = wiring
        signed = [(right-left)*edge/2 for edge in u]
        return (min(signed)-eta-end,max(signed)+eta+end)

    def check(val, wanted):
        a,b = val
        if wanted == 0:
            assert -null+eps < a <= b < null-eps
        else:
            lo,hi = sorted((wanted*a,wanted*b))
            assert start+eps < lo <= hi < top-eps
    source = {1:(active_min,active_max), -1:(-active_max,-active_min), 0:(-neutral,neutral)}
    orientations = {k:receive(u,(0,1)) for k,u in source.items()}
    cuts = receive(source[0],None)
    codes, degrees = {}, set()
    total, modes = Counter(), Counter()
    for table in matrices():
        edges = [divmod(j,3) for j,n in enumerate(table) for _ in range(n)]
        assert len(edges) == 9
        row = ''
        for triple in combinations(edges,3):
            left,right = tuple(zip(*triple))
            if 2 in left or 2 in right:
                row += '-'
                continue
            hist = tuple(side.count(k) for side in (left,right) for k in range(3))
            degrees.add(hist)
            c = hist.count(3)
            assert c == int(len(set(left))==1)+int(len(set(right))==1)
            row += str(c)
            total[c] += 1
            for mode,goal in [('free',1 if c else -1),('0',0),('-50',-1),('50',1),('100',1)]:
                for link,wires,expected in [('direct',(0,1),goal),('reverse',(1,0),-goal),('open',None,0)]:
                    check(receive(source[goal],wires), expected)
                    modes[mode+'_'+link] += 1
        codes[''.join(map(str,table))] = row
    assert len(codes)==55 and total=={0:232,1:48,2:16} and len(degrees)==16
    assert len(modes)==15 and set(modes.values())=={296}
    return dict(routes=codes, signatures=len(degrees), counts=dict(total),
                tests=dict(modes), signed_positive=enclosure(*orientations[1]),
                signed_negative=enclosure(*orientations[-1]), quiet=enclosure(*orientations[0]),
                open_branch=enclosure(*cuts))


def timing():
    # N915 interval assumptions can be used as long as every follower
    # stays inside its own box and both torque caps are respected.
    w0,w1 = Q('9.94'), Q('10.001')
    rate = Q('1e-6')
    v = eta + H*rate
    p = eps + H*v
    r = Q('.05')
    def torque(mark):
        return Q('.0001')*(eps+H*w1-mark+eps+r*p)
    old,new = torque(Q('.075')),torque(Q('.0978'))
    assert 0<new<old and old*r<rate and w0-r*v>0
    assert 4*old+5*new < Q('2e-5') and 2*old < Q('1e-5')
    lag = Q('5e-8')
    phase = eps+r*p+lag
    def event(mark):
        a = (mark+Q('1e-7')-eps-phase)/w1
        b = (mark+Q('1e-7')+eps+phase)/w0+lag
        assert 0<a<b<H
        return a,b
    def relative(gap):
        return (gap-2*phase)/(w1 if gap>=2*phase else w0)-lag,(gap+2*phase)/w0+lag
    at,bt = event(Q('.0978'))
    ao,bo = event(Q('.098'))
    af,bf = event(Q('.098012'))
    assert Q('.00755')+lag+Q('.0022') < at
    gap = relative(Q('.0002'))
    assert gap[0]>0
    skew = relative(0)[1]
    short,long = relative(12*eps)
    assert short>0 and skew<Q('3e-7') and bf+lag<H
    energy = v**2/2 + new**2/(2*Q('.0001'))
    sound = dict(detach=enclosure(at,bt), detach_to_on=enclosure(*gap), both_on_edges=enclosure(ao,bo),
                 both_off_edges=enclosure(af,bf), release=enclosure(af,bf+lag),
                 duration=enclosure(short,long), pair_skew_max=show(skew),
                 drive_1_torque_max=show(4*old+5*new), drive_2_torque_max=show(2*old),
                 added_follower_energy_max=show(5*energy))
    return sound,short,long,skew,lag


def transfer(short, long, skew, lag):
    speed = Q('4.02')
    lo, hi, neutral = Q('.0198'), Q('.0202'), Q('.0004')
    assert 4 + top/2 < speed
    D = speed + eta
    rate = 2*Q('.002')/m
    # Dissipation comparison along each coupling. No exponential evaluation.
    end = D*contract(rate*short,64)
    drift = 2*(eps+eta*H)
    common = D*skew/2
    difference = (hi/2+eta)*(long+lag)
    loss = D/rate + end*(skew+lag)
    position = drift + common + difference + loss
    assert position < qbox
    force = Q('.003')*D
    heat = m*D**2/4
    assert force < Q('.013') and eps+heat < 1
    assert eps+H*speed < Q('.041') and m*speed < eta
    return dict(end_slip_max=show(end), drift=show(drift), common=show(common),
                difference=show(difference), integral_error=show(loss),
                q2=enclosure(-position,position), force_max_each=show(force),
                impulse_max_each=show(m*D/2), heat_add_max_each=show(heat),
                heat_store_max_each=show(eps+heat), one_body_energy_max=show(m*speed**2/2),
                position_max_each=show(eps+H*speed), cases=classify(lo,hi,neutral,end))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run without -O")
    times, *args = timing()
    result = dict(rotor=times, sender=previous(), receiver=transfer(*args))
    print(json.dumps(result, sort_keys=True, indent=2))
