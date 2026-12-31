"""SW44. Independent local check, times in ps, voltages in mV."""
from decimal import Decimal as D, localcontext
from functools import lru_cache
import json

NOM = (250,250,250,250)
SPLIT = (225,275,225,275)


@lru_cache(None)
def kernel(x):
    """Response to a unit step at the node and after the additional pole."""
    if x <= 0:
        return D(0), D(0)
    a, tau, p = D(2000000)/4021, D(900000)/4021, D(50)
    u, w = (-x/tau).exp(), (-x/p).exp()
    return a*(1-u), a*(1-(tau*u-p*w)/(tau-p))


def voltage(t,starts,stage):
    # Disjoint 3 ns source pulses only, before any filtering.
    return sum(kernel(t-s)[stage]-kernel(t-s-3000)[stage] for s in starts)


@lru_cache(None)
def edges(starts,q):
    a,tau = D(2000000)/4021,D(900000)/4021
    out=[]
    last=None
    for s in starts:
        base=voltage(s,starts,0)
        top=voltage(s+3000,starts,0)
        if base < q < top:
            t=s+tau*((a-base)/(a-q)).ln()
            out.append((t,None if last is None else t-last))
        last=s+3000+tau*(top/q).ln()
    return out


def sticky(codes):
    i=0
    while i<len(codes):
        if codes[i]<40:
            i+=1
            continue
        k=i+1
        for j in range(i+1,min(i+19,len(codes))):
            if codes[j]<codes[k]:
                k=j
            if codes[k]<=35 and codes[j]>=40:
                return (i,k,j,codes[k])
        i+=19
    return None


def local(starts, levels=NOM, clocks=(0,0), aperture=0, bias=0):
    assert all(y-x>=3000 for x,y in zip(starts,starts[1:]))
    # Only one affected START line in one 80 ns ID. Remaining lines fixed.
    raw=[]
    for q,dead,clock in zip(levels[:2],(8000,9000),clocks):
        ready=0
        times=[]
        for t,_ in edges(starts,q):
            if t>=ready:
                times.append(int((t+clock+500)//1000))
                ready=t+dead
        raw.append(times)
    for q in levels[2:]:
        ready=n=0
        for t,width in edges(starts,q):
            if t>=ready and (width is None or width>=250):
                n+=1
                ready=t+2000
        raw.append(n)
    grid=[250+i*500+aperture for i in range(160)]
    # After the last drive ends, the two-pole response has no later minimum.
    # Last drive ends before 14 ns. Beyond 26 ns we still evaluate all codes.
    volts=[voltage(t,starts,1) for t in grid]
    codes=[max(0,min(63,int((v+bias+5)//10))) for v in volts]
    raw.append(sticky(codes))
    return raw,volts,codes


def release(raw):
    h,w,z1,z2,alarm=raw
    return (len(h)==len(w)==z1==z2==1 and 4<=h[0]<=6 and 4<=w[0]<=6
            and abs(h[0]-w[0])<=2 and alarm is None)


def detail(starts,*params):
    seq=tuple(starts)
    raw,volts,codes=local(seq,*params)
    same=raw==local(seq[:1],*params)[0]
    return dict(drive_ps=seq,ref_ps=[round(float(t),4) for t,_ in edges(seq,250)],
                low_ps={q:[round(float(d),4) for _,d in edges(seq,q) if d is not None]
                        for q in (225,250,275)}, HWZZ_A=raw,accepted=release(raw),
                same_as_single=same,buffer_mV_14_to_22=[round(float(v),4) for v in volts[14:23]],
                codes_14_to_22=codes[14:23])


def main():
    with localcontext() as context:
        context.prec=42
        results={}
        for gap in (3150,3180,3200,3250):
            hidden=[]
            for s in range(4000,4500,5):
                starts=(s,s+gap)
                raw=local(starts)[0]
                if len(edges(starts,250))==2 and release(raw):
                    assert raw==local((s,))[0]
                    hidden.append(s)
            results[gap]=hidden
        assert not results[3150] and 4170 in results[3180]
        pair=(4170,7350)
        triple=pair+(10515,)
        corners={}
        for a in (-20,0,20):
            for b in (-5,0,5):
                params=(SPLIT,(-500,500),a,b)
                for case in (pair,triple):
                    row=detail(case,*params)
                    assert row['same_as_single'] and row['accepted']
                    assert len(row['ref_ps'])==len(case)
                    corners[f'{len(case)} pulses, {a} ps, {b} mV']=row['codes_14_to_22']
        nominal=detail(pair)
        swapped=detail(pair,SPLIT,(-500,500))
        extra=detail(triple,SPLIT,(-500,500))
        old=detail((4500,7750))
        dead=old['HWZZ_A'][:4]+[None]
        assert nominal['accepted'] and not old['accepted'] and release(dead)
        borderline=(4125,7305)
        e0,e1=detail(borderline),detail(borderline,NOM,(0,0),0,5)
        assert not e0['accepted'] and e1['accepted'] and e1['same_as_single']
        print(json.dumps(dict(nominal=nominal,split=swapped,third=extra,
               phase_grid_hidden_ps=results,split_codes=corners,old=old,
               old_silent_A=dead,border_zero=e0,border_plus5mV=e1),
               indent=2,sort_keys=True))


if __name__=='__main__':
    main()
