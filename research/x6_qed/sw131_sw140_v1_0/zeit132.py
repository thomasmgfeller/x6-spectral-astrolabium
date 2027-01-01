"""Independent SW132 clock and loaded analogue checks. No project imports."""
from decimal import Decimal as D, getcontext
from itertools import product
import json

getcontext().prec = 60
PI = D("3.14159265358979323846264338327950288419716939937510582097494")
LN2 = D(2).ln()
U = 10**6  # attoseconds per ps and inverse fractional drift
LOCAL = 11_950_000


def fmt(x):
    return format(x, '.12f')


def grid(ids, period_us, local_as):
    length = ids*80_000 + 60_000
    dt = period_us*U
    over, peak, first = 0, -1, -1
    for i, s in enumerate(range(750, length, 1000)):
        # Exact integer cones. A hypothetical regular mark beyond the last
        # is dominated by the actual final mark, including a short last gap.
        r = s % dt
        phase = min(16*U+s, 22*U+min(r, dt-r, length-s))
        p = phase + local_as
        over += p > 50*U
        if p > peak:
            first, peak = i, p
    return dict(samples=length//1000, marks=1+(length+dt-1)//dt,
                peak_as=peak, first_index=first, over_50ps=over)


def recovery():
    # Check corners of two consecutive samples with a common drifting clock.
    tight = {}
    for drift, e0, e1 in product((-1000, 1000), (-LOCAL, LOCAL), (-LOCAL, LOCAL)):
        dt = 1000*U + drift + e1-e0
        margins = dict(request_spacing=dt, VLF_spacing=dt-8*U,
                       E_after_recovery=dt-(600+180+150)*U,
                       VLF_after_recovery=dt-(610+110+150)*U,
                       VLF_buffer_to_word=(190-64-20)*U,
                       VLF_word_to_ack=(340-210)*U, VLF_ack_to_clear=(590-360)*U)
        for k,v in margins.items():
            tight[k] = min(tight.get(k,v), v)
    assert min(tight.values())>0 and tight['VLF_spacing']>900*U
    return tight


def box_cutoff():
    # First half-power point, x = pi*f*T. On (0,pi) sinc is decreasing.
    a,b = D(1),D(2)
    for _ in range(120):
        x = (a+b)/2
        s = v = D(1)
        for k in range(1,30):
            v *= -x*x/((2*k)*(2*k+1))
            s += v
        if 2*s*s > 1:
            a=x
        else:
            b=x
    return (a+b)/(2*PI)


def load():
    endpoints = []
    for r,old,j,cell,v,l,f in product((20,30),(0,100),(10,20),(5,10),*[(2,3)]*3):
        tau = D(r*(old+j+cell+v+l+f))/1000
        endpoints.append((tau,D(r*(v+l+f))/1000))
    box = box_cutoff()
    times, extras = zip(*endpoints)
    extreme = min(times), max(times)
    added = max(extras)*LN2
    assert added < D('0.20')
    previous, current = D('3.9'),max(times)
    assert previous*LN2 < D('2.8') < current*LN2
    return dict(corners=len(times),tau_ps=list(map(fmt,extreme)),
                D_single_pole_GHz=[fmt(500/(PI*t)) for t in reversed(extreme)],
                half_step_ps=[fmt(t*LN2) for t in extreme],
                added_half_step_max_ps=fmt(added),
                compensated_alt_fF=fmt(40/LN2-30),
                V_L_box_GHz=[fmt(1000*box/t) for t in (8,32)],
                drive_40ps_required_ps=fmt(current*(1+(40/current).exp()).ln()),
                old_width_at_2_8ps=fmt(previous*((D('2.8')/previous).exp()-1).ln()))


def pulse(width):
    # RC counter-drive, initially settled, logical D excursion centred at P.
    tau = 1/LN2
    W = tau*(1+(width/tau).exp()).ln()
    def primitive(t):
        t = max(D(0),t)
        return t + tau*((-t/tau).exp()-1)
    def area(x):
        t = x+width/2+1
        return primitive(t)-primitive(t-W)
    def maximum(T):
        x = tau*((W/tau).exp()+(T/tau).exp()-1).ln()
        return (W+T-x)/T
    V,L,F = [],[],[]
    for tick in range(-16,17):
        delta = D(tick)/4
        pos = [delta+k for k in range(-8,17)]
        V.append(max((area(x)-area(x-8))/8 for x in pos))
        L.append((area(delta+16)-area(delta-16))/32)
        # F at h=3, no equality at either edge used as a verdict.
        if abs(delta)*2 == width:
            F.append('edge')
        else:
            F.append('veto' if -width/2+3<=delta<width/2 else 'quiet')
    eps=D('1e-48')
    assert max(V)<=maximum(8)+eps and max(L)<=maximum(32)+eps
    if width <= D('0.5'):
        assert maximum(8)+D('0.02')<D('0.25')
        assert maximum(32)+D('0.01')<D('0.0625')
    # All shifts cover at least one V endpoint within 0.5 ps of +4.
    vfloor = min((area(x)-area(x-8))/8 for x in map(D,('3.5','4.5')))
    lfloor = min((area(x)-area(x-32))/32 for x in (12,20))
    if width >= 2:
        assert vfloor-D('0.02')>D('0.25') and lfloor-D('0.01')>D(1)/16
    return dict(W_ps=fmt(W), V_L_continuous_lower=[fmt(vfloor),fmt(lfloor)],
                V_grid=[fmt(min(V)),fmt(max(V))],
                L_grid=[fmt(min(L)),fmt(max(L))],
                continuous_all_box_max=[fmt(maximum(t)) for t in (8,32)],
                F_h3={s:F.count(s) for s in ('edge','veto','quiet')})


def main():
    assert __debug__
    clocks = dict(old_SW75=grid(36000,40,9*U), one=grid(1,32,LOCAL),
                  full=grid(36000,32,LOCAL))
    assert clocks['old_SW75']['over_50ps']==142000
    assert clocks['full']['peak_as']==49_949_750 and clocks['full']['over_50ps']==0
    print(json.dumps(dict(grid=clocks, minimum_as=recovery(), bank=load(),
                          pulses={w:pulse(D(w)) for w in ('20','2','0.5','0.000001')}),
                     indent=2,sort_keys=True))


if __name__=='__main__':
    main()
