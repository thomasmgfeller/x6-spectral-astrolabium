"""SW104 independent local check. No imports from the reader or generators."""
from decimal import Decimal as D, ROUND_HALF_UP, getcontext
import json

getcontext().prec = 64
U = D(2_000_000)/4023
T = D(1_100_000)/4023
UP = 5000 + T*(U/(U-250)).ln()
DOWN = 8000 + T*(U*(1-(-3000/T).exp())/250).ln()
BASE = (UP, DOWN)
S = tuple(1000*(i-20)+750 for i in range(140))


def stamp(t):
    return 10*int((D(t)/10).to_integral_value(rounding=ROUND_HALF_UP))


def j_edges(transitions, phase):
    # Transitions alternate by construction. Start and end in the low state.
    state = 0
    output = []
    for i, (t, next_t) in enumerate(zip(transitions, transitions[1:]+(120000,))):
        value = 1-i%2
        if state != value and next_t-t >= 40:
            state = value
            output.append(stamp(t+40+phase-40))
    assert state == 0
    return output


def trace(transitions, skew):
    return ''.join(str(sum(t < s+skew for t in transitions)%2) for s in S)


def trial(address, a, b, phase=16, hold=True, shared=False):
    s = S[address]
    transitions = tuple(sorted((*BASE, s+a, s+b)))
    assert len(set(transitions)) == 4 and a < 0 < b and phase not in (a,b)
    clean = trace(BASE,0)
    p = trace(transitions,0)
    q = p if shared else clean

    def store(bits):
        if not hold:
            return bits
        return bits[:address]+bits[address-1]+bits[address+1:]
    assert [i for i in range(len(p)) if p[i]!=clean[i]] == [address]
    j = trace(transitions,phase)
    edges = j_edges(transitions,phase)
    reasons = []
    if store(p) != clean or store(q) != clean:
        reasons.append('register')
    if j != trace(BASE,phase):
        reasons.append('level')
    if edges != j_edges(BASE,phase):
        reasons.append('edges')
    distance = min(abs(mark-t) for mark in edges for t in S)
    if distance <= 120:
        reasons.append('window')
    return dict(index=address, D=int(p[address]), P=int(store(p)[address]),
                Q=int(store(q)[address]), J=int(j[address]), J_edges_ps=edges,
                min_distance_ps=distance, differences_or_veto=reasons)


def scan():
    # Exact integer grid in post-compensation D time. Omit sample ties.
    checked = ties = visible = hidden = 0
    per_phase = {}
    for j in range(-16,17):
        count = 0
        for width in range(2,81):
            for a in range(1-width,0):
                b = a+width
                if j in (a,b):
                    ties += 1
                    continue
                checked += 1
                # Background has settled on both sides for these two indices.
                if width >= 40 or a < j < b:
                    visible += 1
                else:
                    hidden += 1
                    count += 1
        m = min(abs(j),39)
        assert count == sum(max(0, w-1-max(0,w-m)) for w in range(2,40))
        per_phase[j] = count
    assert checked == visible+hidden and per_phase[0]==0
    return dict(checked_per_sign=checked, excluded_ties_per_sign=ties,
                visible_per_sign=visible, hidden_per_sign=hidden,
                hidden_per_sign_by_phase=per_phase)


def rc():
    # Stable background, normalized to one. Symmetric under voltage inversion.
    tau = 1/D(2).ln()
    c_old = 40*tau-15
    assert 0 < c_old < 100
    assert tau == 25*(c_old+15)/1000
    def width(driver):
        return tau*((driver/tau).exp()-1).ln()
    def needed(target):
        return tau*((target/tau).exp()+1).ln()
    assert 19 < width(D(20)) < 20 and 39 < width(D(40)) < 40 < width(D(41))
    assert abs(width(needed(20))-20)<D('1e-60')
    return {key:format(x,'.18f') for key,x in
            [('tau_ps',tau),('C_old_fF',c_old),('driver20_D_width_ps',width(D(20))),
             ('D20_driver_ps',needed(20)),('driver40_D_width_ps',width(D(40))),
             ('D40_driver_ps',needed(40))]}


def main():
    assert j_edges(BASE,16)==[5210,8200]
    assert trace(BASE,16) == trace(BASE,0) == trace(tuple(j_edges(BASE,16)),0)
    rows = {}
    for i in (23,26):
        examples = dict(short=trial(i,-10,10), common=trial(i,-10,10,shared=True),
                        no_hold=trial(i,-10,10,hold=False), synchronous=trial(i,-10,10,0),
                        below=trial(i,-30,9), exact=trial(i,-30,10),
                        above=trial(i,-30,11), long=trial(i,-100,100))
        assert [x['differences_or_veto'] for x in examples.values()]==[
            [],[],['register'],['level'],[],['edges','window'],
            ['edges','window'],['level','edges','window']]
        rows[i]=examples
    return dict(clean_ps=[format(t,'.12f') for t in BASE], examples=rows,
                scan=scan(), loaded_output=rc())


if __name__ == '__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
