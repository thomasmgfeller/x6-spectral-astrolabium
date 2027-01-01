"""SW114 independent logic and RC checks. No code from the campaign reader."""
from decimal import Decimal as D, localcontext, ROUND_HALF_UP
import json


def mark(t):
    return 10*int((t/10).to_integral_value(rounding=ROUND_HALF_UP))


def receive(index, initial, sets):
    """Isolated E model. Its only state inputs are the observed rails."""
    s = (index-20)*1000+750
    # Raw transitions are 20 ps earlier than their confirmations.
    rails = [(s-220, initial), *((s+t, code) for t, code in sets), (s+565, 0)]
    assert all(t-u >= 20 for (u,_), (t,_) in zip(rails,rails[1:]))
    if initial:
        return 'reset'
    changes = [(t+20-s,v) for (_,u),(t,v) in zip(rails,rails[1:]) if u!=v]
    if len(changes)!=2:
        return 'count'
    (up,value), (down,clear) = changes
    if value not in (1,2) or clear!=0:
        return 'code'
    copied = [code for t,code in rails if t<=s+275][-1]
    if copied!=value or not 110<=up<=140 or not 570<=down<=600:
        return 'readback or timing'
    ticket = (6901,0,index,copied)
    return dict(times_from_ID_ps=[s+x for x in (-170,up,275,425,down)],
                states=[0,value,copied,copied,clear],confirmed_changes=len(changes),
                set_count=1,ack=ticket,export=copied-1)


def trace(index,width,phase,base):
    s = D((index-20)*1000+750)
    times = sorted([*base,s-D(width)/2,s+D(width)/2]) if width else list(base)
    # A sorted list of alternating input edges. Count strict crossings.
    def bit(t):
        assert t not in times
        return sum(edge<t for edge in times)%2
    state, confirmed = 0,[]
    for i,(a,b) in enumerate(zip(times,times[1:]+[D(120000)])):
        if state==i%2 and b-a>=40:
            state=1-state
            confirmed.append((mark(a+40+phase-40),state))
    assert not state
    samples = [bit(D(k*1000+750)+phase) for k in range(-20,120)]
    return bit(s), (samples,confirmed)


def cases(index,base):
    old, background = trace(index,0,16,base)
    d, event = trace(index,20,16,base)
    assert d!=old and background==event and background[0][index-1]==old
    assert background[1]==[(5210,1),(8200,0)]
    # Two C effects. Force a set choice independent of D. E stays healthy.
    previous = old+1
    a = receive(index,0,[(105,previous)])
    b = receive(index,previous,[])
    empty = receive(index,0,[])
    possible = [receive(index,0,[(105,v)]) for v in range(4)]
    matches = [code for code,row in enumerate(possible) if row==a]
    assert matches==[previous] and possible[1+d]!=a
    c = possible[matches[0]]
    assert b=='reset' and empty=='count' and c['export']!=d
    assert possible[3]=='code' and receive(index,0,[(105,previous),(175,1+d)])=='count'
    assert a==c and receive(index,0,[(105,1+d)])['export']==d
    assert trace(index,20,0,base)[1]!=trace(index,0,0,base)[1]
    assert trace(index,40,16,base)[1]!=background
    for w in ('0.000001','0.125','1','10','20','31.999'):
        assert trace(index,D(w),16,base)==(d,background)
    return dict(A_D=old,C_D=d,A_E=a,C_E=c,E_equal=a==c,J_equal=background==event,
                J_stamps=event[1],B_old=b,B_skip=empty,matching_codes=matches)


def scan():
    # Strict integer placements with onset -a < 0 and recovery b > 0.
    # Probes on an edge are kept out of the count.
    same = excluded = total = 0
    for a in range(1,80):
        for b in range(1,81-a):
            for j in range(-16,17):
                if j in (-a,b):
                    excluded+=1
                    continue
                total+=1
                same+=int(a+b<40 and not -a<j<b)
    formula = 2*sum((16-k)*(39-k) for k in range(1,16))
    assert total+excluded==33*80*79//2 and same==formula
    return dict(strict_per_sign=total,edge_ties_per_sign=excluded,
                hidden_per_sign=same,closed_count=formula)


def model():
    with localcontext() as ctx:
        ctx.prec=60
        tau = D(1)/D(2).ln()
        cold = 40*tau-D('22.5')
        assert 0<cold<100
        def needed(w):
            return tau*(1+(D(w)/tau).exp()).ln()
        def width(p):
            return tau*((p/tau).exp()-1).ln()
        def number(x):
            return format(x,'.16f')
        assert 19<width(D(20))<20 and abs(width(needed(20))-20)<D('1e-50')
        top,rc = D(2000000)/4023,D(1100000)/4023
        base = (5000-rc*(1-250/top).ln(),8000+rc*(top*(1-(-3000/rc).exp())/250).ln())
        return dict(C_old_fF=number(cold),C_J_fF=15,C_added_fF=7.5,R_ohm=25,
                    nominal_crossings_ps=[number(t) for t in base],
                    D_ps_for_20ps=number(width(D(20))),drive_ps_for_D20=number(needed(20)),
                    rail_half_ps=number(D('0.375')*D(2).ln()),
                    examples={i:cases(i,base) for i in (23,26)},scan=scan())


if __name__=='__main__':
    print(json.dumps(model(),sort_keys=True,indent=2))
