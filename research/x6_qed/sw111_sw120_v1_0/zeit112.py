"""SW112. Independent grid and RC checks. All clocks use integer arithmetic."""
from decimal import Decimal as D, getcontext
import json

U = 10**6  # attoseconds per picosecond and inverse drift bound
STEP = 32*U
END = 36_000*80_000+60_000
LOCAL = dict(P=11_750_000,Q=11*U,J=5*U)
EVENTS = ((-180,-160),(110,140),(260,290),(410,440),(570,600))


def grid(period, costs, end=END):
    # Evaluate the drift cone by two independent marches from either marker.
    # All complete interior segments have identical grid positions modulo period.
    marks = [*range(0,end,period),end]
    profiles = {}
    peak = -1
    over = dict.fromkeys(costs,0)
    total = 0
    section = []
    for a,b in zip(marks,marks[1:]):
        key = (a==0,b-a)
        if key not in profiles:
            left = (16 if a==0 else 22)*U + 750
            right = 22*U+b-a-750
            samples = []
            for t in range(a+750,b,1000):
                samples.append(min(left,right))
                left += 1000
                right -= 1000
            profiles[key] = max(samples),samples.index(max(samples)),{
                k:sum(p+local>50*U for p in samples) for k,local in costs.items()}
        maximum,j,failures = profiles[key]
        section.append(maximum)
        if maximum>peak:
            peak,index = maximum,total+j
        for k in over:
            over[k] += failures[k]
        total += (b-a)//1000
    assert 1000*total==end
    return dict(marks=len(marks),samples=total,phase_first_as=section[0],
                phase_last_as=section[-1],first_peak_index=index,
                registers={k:dict(peak_as=peak+v,over_50ps=over[k]) for k,v in costs.items()})


def cone(x,end):
    # x in as. Output is phase in millionths of an attosecond.
    if x>=end*U:
        return min(22*U,16*U+end)*U+x-end*U
    section = x//(STEP*U)
    left = section*STEP
    right = min(end,left+STEP)
    base = (16 if not section else 22)*U
    return min((base-left)*U+x,(22*U+right)*U-x)


def windows(end):
    # Include the last sample in each type of segment. Several tags from
    # that sample occur in the next interval or after the final marker.
    starts = list(range(0,end,STEP))
    sections = {}
    for a in starts:
        key = (a==0,min(STEP,end-a),min(STEP,max(0,end-a-STEP)))
        sections.setdefault(key,a)
    scale = U*U
    lo,hi = [10000]*5,[-10000]*5
    for a in sections.values():
        for s in range(a+750,min(a+STEP,end),1000):
            c,rem = divmod(cone(s*U,end),U)
            assert not rem
            for k,(early,late) in enumerate(EVENTS):
                for sign,offset in ((-1,early),(1,late)):
                    event = (s+offset)*U + sign*(c+LOCAL['P'])
                    tag = event*U + sign*(cone(event,end)+4*scale)
                    relative = (tag+scale//2)//scale-s
                    assert early-93 <= relative <= late+93
                    lo[k] = min(lo[k],relative)
                    hi[k] = max(hi[k],relative)
    return list(zip(lo,hi))


def recovery():
    interval = {k:1000*U-1000-2*cost for k,cost in LOCAL.items()}
    gaps = [(a-b)*U for (_,b),(a,_) in zip(EVENTS,EVENTS[1:])]
    gaps.append(interval['P']+(EVENTS[0][0]-EVENTS[4][1])*U)
    # Worst-case interstamp error at given gap = 1 ppm drift, two
    # independent 4 ps local errors and two rounding errors of 0.5 ps.
    tagged = [-(-(gap*(U-1)-9*U*U)//(U*U)) for gap in gaps]
    assert min(interval.values())>=900*U and gaps[-1]>=150*U and min(tagged)>0
    return dict(request_gaps_as=interval,physical_event_gaps_as=gaps,
                reported_event_gaps_ps=tagged,reset_margin_as=gaps[-1]-150*U,
                first_empty_no_earlier_as=(750-180-38)*U-LOCAL['P'],
                last_clear_past_end_upper_as=(600-250+38)*U+LOCAL['P'],
                earliest_full_release_ps=END+2*U)


def load():
    getcontext().prec = 80
    ln2 = D(2).ln()
    fmt = lambda x:format(x,'.15f')
    # tau in ps, initially settled source. Same half-level width for
    # either polarity. Use the inverse equation as a separate check.
    def width(w,tau):
        return max(D(0),tau*((w/tau).exp()-1).ln())
    def required(w,tau):
        return w+tau*((-w/tau).exp()+1).ln()
    result = {}
    for node,cmin,cmax,threshold in [('D',15,130,40),('E',10,20,20)]:
        small = D(20)*cmin/1000
        big = D(30)*cmax/1000
        delay = required(D(threshold),big)
        assert abs(width(delay,big)-threshold)<D('1e-70')
        pulses = {str(t):fmt(width(t,big)) for t in map(D,('0.4','2.6','20','40','41'))}
        result[node] = dict(tau_ps=[str(small),str(big)],
                            half_step_ps=[fmt(x*ln2) for x in (small,big)],
                            drive_to_width_ps_at_max_tau=pulses,
                            drive_required_ps_at_max_tau=fmt(delay))
    old = D('3.6')
    new = D('3.9')
    assert old*ln2 < D('2.6') < new*ln2
    assert (new-old)*ln2<D('0.25')
    result.update(max_added_step_ps=fmt((new-old)*ln2),
                  previous_width_ps_at_2_6ps=fmt(width(D('2.6'),old)),
                  original_fF_for_zero_residual_at_25_ohm=fmt(40/ln2-D('22.5')))
    return result


def main():
    previous = grid(40*U,dict(P=9*U))
    full = grid(STEP,LOCAL)
    assert previous['registers']['P']==dict(peak_as=50_999_750,over_50ps=142000)
    assert full['registers']['P']==dict(peak_as=49_749_750,over_50ps=0)
    print(json.dumps(dict(F=previous,dual=full,one_ID=grid(STEP,LOCAL,140_000),
                          reader_windows_ps=[(a-93,b+93) for a,b in EVENTS],
                          full_extrema_ps=windows(END),one_ID_extrema_ps=windows(140_000),
                          recovery=recovery(),load=load()),sort_keys=True,indent=2))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    main()
