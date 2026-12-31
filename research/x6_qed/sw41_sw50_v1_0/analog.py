"""SW42. Synthetic electrical model. ns, volts, pF. No truth input to bind."""
from decimal import Decimal as D, localcontext
from functools import lru_cache
from pathlib import Path
import json
import math
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE/'reference' if (HERE/'reference').is_dir() else HERE.parents[2]
PREV=ROOT/'research/x6_qed/sw31_sw40_v1_0'
sys.path.insert(0,str(PREV))
import zaehler as z
from zaehler import old, intervals, delay, decay, record, discharge, PROTOCOL

G=D('.04021')
TAU=9/40.21
TOP=20/40.21
B=.05
Q=(.25,)*4


def trace(times, threshold=.25):
    # As SW32, with the new admittance and capacitance. This is the node,
    # upstream of the extra buffer pole.
    with localcontext() as ctx:
        ctx.prec=48
        th=D(str(threshold))
        a,tau=D('.02')/G,D('.009')/G
        v,end,fall=D(0),None,None
        for start,stop in intervals(times):
            if end is not None:
                v*=decay(start-end,tau)
            peak=a-(a-v)*decay(stop-start,tau)
            if v<th<peak:
                up=start+delay(a,v,tau,th)
                yield up,None if fall is None else up-fall
            fall=stop+discharge(peak,th,tau)
            end,v=stop,peak


def step(v,y,target,t):
    """Exact segment solution, floating point evaluation."""
    a,b=math.exp(-t/TAU),math.exp(-t/B)
    return (target+(v-target)*a,
            target+(y-target)*b+(v-target)*TAU/(TAU-B)*(a-b))


def samples(times,skew=0,bias=0):
    """Capture until 20 ns after excitation. Zero samples in idle gaps omitted."""
    seq=[(float(t),s) for pair in intervals(times)
         for t,s in zip(pair,(TOP,0.))]
    if not seq:
        return
    v=y=target=t=0.
    j=0
    i=max(0,math.floor(2*seq[0][0])-1)
    while i*.5<seq[-1][0]+20:
        dt=skew(i) if callable(skew) else skew
        dv=bias(i) if callable(bias) else bias
        assert abs(dt)<=.02 and abs(dv)<=.005
        at=.25+.5*i+dt
        while j<len(seq) and seq[j][0]<=at:
            end,new=seq[j]
            v,y=step(v,y,target,end-t)
            t,target=end,new
            j+=1
        node,buf=step(v,y,target,at-t)
        code=min(63,max(0,math.floor((buf+dv)*100+.5)))
        yield i,at,node,buf,code
        i+=1


def memory(codes):
    start=None
    for i,c in codes:
        if start is not None and i>start+18:
            start=None
        if start is None:
            if c>=40:
                start,low,index=i,64,None
            continue
        if c<low:
            low,index=c,i
        if low<=35 and c>=40:
            return (start,index,i,low)
    return None


@lru_cache(2048)
def packet(times,levels,errors,skew,bias):
    curves={q:list(trace(times,q)) for q in set(levels)}
    h,w=(tuple(record([t for t,_ in curves[levels[j]]],8+j,errors[j]))
         for j in range(2))
    counts=tuple(z.count(curves[q])[0] for q in levels[2:])
    flag=memory((i,c) for i,_,_,_,c in samples(times,skew,bias))
    return h,w,*counts,flag


def chunks(line):
    # The ≥40 ns off-time between groups exceeds every finite memory
    # except sticky flags and totals. Preserve the exact sampling phase.
    group=[]
    for t in line:
        if group and t-last>=43:
            yield base,tuple(group)
            group=[]
        if not group:
            base=int(t//10)*10
        group.append(round(t-base,9))
        last=t
    if group:
        yield base,tuple(group)


def acquire(lines,levels=Q,errors=(0,0),skew=0,bias=0):
    paths=[[] for _ in range(5)]
    for line in lines:
        left,right=[],[]
        u=v=0
        sticky=None
        for base,local in chunks(line):
            h,w,a,b,flag=packet(local,levels,errors,skew,bias)
            left.extend(t+base for t in h)
            right.extend(t+base for t in w)
            u+=a
            v+=b
            if flag is not None and sticky is None:
                sticky=tuple(k+2*base for k in flag[:3])+(flag[3],)
        for row,value in zip(paths,(tuple(left),tuple(right),
                            (min(u,z.MAX),u>z.MAX),(min(v,z.MAX),v>z.MAX),sticky)):
            row.append(value)
    return tuple(map(tuple,paths))


def bind(run,n,raw,copy,aborts,log=PROTOCOL):
    old.demand(log==PROTOCOL,'interlock')
    old.demand(raw==copy,'unstable')
    old.demand(type(raw) is tuple and len(raw)==5,'missing path')
    old.demand(raw[4]==(None,)*5,'analogue veto or missing A')
    for path in raw[:2]:
        old.demand(type(path) is tuple and len(path)==5,'missing time path')
        old.demand(all(4<=t%80<=6 for t in path[0]),'START guard')
        old.demand(all(2<=t%10<=8 for row in path[1:] for t in row),'tick guard')
    return (*z.bind(run,n,raw[:4],copy[:4],aborts,log),raw[4])


def verify(run,n,held,export):
    old.demand(held==export,'custody')
    hw,u,v,log,flags=held
    raw=(*hw[:2],u,v,flags)
    old.demand(bind(run,n,raw,raw,hw[2],log)==held,'replay')
    return old.audit(run,n,hw,export[0])


def example(pair):
    h,w,u,v,flag=packet(tuple(pair),Q,(0,0),0,0)
    return dict(drive=pair,edges_ns=[[float(t),float(d) if d is not None else None]
                   for t,d in trace(pair)],marks=[h,w],Z=[u,v],alarm=flag,
                Z_old_node_rises_ns=[float(t) for t,_ in z.trace(pair)],
                time_node_buffer_code=[[t,round(node,8),round(buf,8),c]
                    for i,t,node,buf,c in samples(pair) if 6.75<=t<=8.75])


def main():
    assert memory([(0,40),(17,35),(18,40)])==(0,17,18,35)
    assert memory([(0,40),(17,35),(19,40)]) is None
    assert memory([(0,40),(1,35),(2,35),(3,40)])==(0,1,3,35)
    assert memory([(0,40),(1,36),(3,40)]) is None
    return dict(P=z.balance(D('.0401'),D(6)),Z=z.balance(z.G,D(8)),A=z.balance(G,D(9)),
                buffer_GHz=1/(2*math.pi*B),node_GHz=1/(2*math.pi*TAU),
                cases=[example(p) for p in [[4.5,7.75],[4.25,7.45],[4.5,7.65],
                                            [4.25],[4.5,7.7],[4.5,10.5],[4.5,6.5]]])


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
