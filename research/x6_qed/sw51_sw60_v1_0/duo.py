"""SW52. Five loaded nodes, four legacy paths, sampled A and paired edges B.
Time in ns except B records (100 ps units). Voltages in V.
"""
from decimal import Decimal as D, localcontext, ROUND_FLOOR
from functools import lru_cache
from pathlib import Path
import json
import math
import re
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE/'reference' if (HERE/'reference').is_dir() else HERE.parents[2]
PREV=ROOT/'research/x6_qed/sw41_sw50_v1_0'
sys.path.insert(0,str(PREV))
import analog as sw42
from analog import z,old,PROTOCOL,decay,delay,discharge,intervals,record
demand=old.demand
G=D('.04022')
TOP=20/40.22
TAU=10/40.22
B=.05  # historical symbol for A buffer pole
CAP=2**20
Q=(.25,)*5
RUN=re.compile(rb'[\x28-\x3f]+')  # codes 40..63
INVALID=re.compile(rb'[\x40-\xff]')


def above(times,q):
    """Continuous high excursions at comparator q, including last discharge."""
    with localcontext() as ctx:
        ctx.prec=48
        th=D(str(q))
        a,tau=D('.02')/G,D('.010')/G
        v,end,fall,up=D(0),None,None,None
        for start,stop in intervals(times):
            if end is not None:
                v*=decay(start-end,tau)
            peak=a-(a-v)*decay(stop-start,tau)
            if v<th:
                if up is not None:
                    yield up,fall
                up=start+delay(a,v,tau,th)
            fall=stop+discharge(peak,th,tau)
            end,v=stop,peak
        if up is not None:
            yield up,fall


def qualify(ranges):
    """B. Short low excursions cancel the pending fall."""
    opening=last=None
    for up,down in ranges:
        if opening is not None and up-last>=D('.5'):
            yield opening,last
            opening=None
        if opening is None and down-up>=D('.3'):
            opening=up
        last=down
    if opening is not None:
        yield opening,last


def stamp(t,error):
    e=D(str(error))
    assert abs(e)<=D('.05')
    return int(((t+e)*10+D('.5')).to_integral_value(rounding=ROUND_FLOOR))


# SW42 segment solver under the new load, separate from comparator logic.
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


@lru_cache(4096)
def capture(times,levels,errors,skew,bias,be):
    curves={q:tuple(above(times,q)) for q in set(levels)}
    h,w=(tuple(record([t for t,_ in curves[levels[i]]],8+i,errors[i]))
         for i in range(2))
    def zb(ranges):
        return z.count([(t,None if i==0 else t-ranges[i-1][1])
                        for i,(t,_) in enumerate(ranges)])[0]
    u,v=map(lambda q:zb(curves[q]),levels[2:4])
    b=tuple((stamp(t,be[0]),stamp(e,be[1])) for t,e in qualify(curves[levels[4]]))
    seq=list(samples(times,skew,bias))
    return h,w,u,v,seq[0][0],bytes(r[-1] for r in seq),b


def acquire(n,lines,levels=Q,errors=(0,0),skew=0,bias=0,be=(0,0)):
    """Fixed-band generator for deterministic test vectors. One byte per ADC code."""
    assert 1<=n<=36000 and len(lines)==5 and abs(skew)<=.02 and abs(bias)<=.005
    paths=[[] for _ in range(6)]
    for line in lines:
        assert all(0<=t<80*n for t in line) and tuple(sorted(line))==tuple(line)
        left,right,pairs=[],[],[]
        u=v=0
        buf=bytearray([int(bias==.005)])*(160*n+120) # 20 ns pre, 40 ns post
        for base,local in sw42.chunks(line):
            h,w,a,b,i,codes,edge=capture(local,levels,errors,skew,bias,be)
            left.extend(t+base for t in h)
            right.extend(t+base for t in w)
            pairs.extend((x+10*base,y+10*base) for x,y in edge)
            u+=a
            v+=b
            k=i+40+2*base
            assert k+len(codes)<=len(buf)
            buf[k:k+len(codes)]=codes
        for row,value in zip(paths,(tuple(left),tuple(right),
                            (min(u,z.MAX),u>z.MAX),(min(v,z.MAX),v>z.MAX),
                            bytes(buf),tuple(pairs))):
            row.append(value)
    return tuple(map(tuple,paths))


def runs(buf):
    # Regex skips low spans. Reconstruct SW41 from exactly the stored codes.
    blocks=[]
    deadline=-1
    for m in RUN.finditer(buf):
        i,j=m.span()
        demand(4<=j-i<=7,'A length')
        if i<=deadline:
            demand(min(buf[prev:i])>35,'A recovery')
        if i>deadline:
            deadline=i+18
        elif j-1>deadline:
            deadline+=19
        prev=j
        blocks.append((i-40,j-i))
    return blocks


def gate(n,raw):
    demand(type(raw) is tuple and len(raw)==6,'paths')
    demand(all(type(row) is tuple and len(row)==5 for row in raw),'bank')
    h,w,_,_,samples_a,pairs_b=raw
    for clock in (h,w):
        demand(all(type(row) is tuple and all(type(t) is int for t in row)
                   for row in clock),'timestamps')
        demand(all(4<=t%80<=6 for t in clock[0]),'START guard')
        demand(all(2<=t%10<=8 for line in clock[1:] for t in line),'tick guard')
    for j,(buf,pairs) in enumerate(zip(samples_a,pairs_b)):
        demand(type(buf) is bytes and len(buf)==160*n+120 and
               not INVALID.search(buf),'A storage')
        demand(max(buf[:40]+buf[-40:])<=1,'A quiet')
        blocks=runs(buf)
        demand(type(pairs) is tuple and len(pairs)<=CAP,'B overflow')
        demand(len(h[j])==len(w[j])==len(blocks)==len(pairs),'multiplicity')
        end=-201
        for (i,_),pair,x,y in zip(blocks,pairs,h[j],w[j]):
            demand(type(pair) is tuple and len(pair)==2 and
                   all(type(t) is int for t in pair),'B format')
            r,f=pair
            demand(end<r and 25<=f-r<=35 and 0<=r<f<800*n+200,'B width')
            end=f
            for mark in (x,y):
                demand(abs(2*i+1-4*mark)<=10,'A match')
                demand(abs(r-10*mark)<=15,'B match')


def seal(raw,n=1,run=1,copy=None,log=PROTOCOL,aborts=None):
    if copy is None:
        copy=raw
    demand(log==PROTOCOL and raw==copy,'interlock')
    gate(n,raw)
    if aborts is None:
        aborts=(0,)*n
    return (*z.bind(run,n,raw[:4],copy[:4],aborts,log),*raw[4:])


def audit(run,n,held,offered):
    demand(held==offered,'custody')
    hw,u,v,log,buf,pairs=held
    raw=(*hw[:2],u,v,buf,pairs)
    gate(n,raw)
    return z.verify(run,n,held[:4],offered[:4])


def span(codes):
    """Outer span bounds at 400 mV on A buffer for one isolated excursion.
    For multiple excursions the lower bound is on the hull, not time above.
    Both ends of the diagnostic record must be confirmed low.
    """
    certain=[i for i,c in enumerate(codes) if c>=41]
    possible=[i for i,c in enumerate(codes) if c>=39]
    if not possible or not possible[0] or possible[-1]==len(codes)-1:
        return None
    return [max(0,(certain[-1]-certain[0])*500-40) if certain else 0,
            (possible[-1]-possible[0]+2)*500+40]


def inspect(times):
    hi=tuple(above(times,.25))
    h,w,u,v,i,codes,b=capture(tuple(times),Q,(0,0),0,0,(0,0))
    return dict(source=times,prior_rises=[float(t) for t,_ in sw42.trace(times)],
                node=[list(map(float,p)) for p in hi],marks=[h,w],Z=[u,v],
                first_index=i,codes=list(codes),B=b,
                A_sample_hull_ps=span(codes),B_qualified_ps=[[100*(f-r)+k for k in (-200,200)] for r,f in b],
                A_lengths=[m.end()-m.start() for m in RUN.finditer(codes)])


def main():
    assert list(qualify([(D('1'),D('1.3')),(D('1.8'),D('2.1'))]))==[(1,D('1.3')),(D('1.8'),D('2.1'))]
    assert len(list(qualify([(1,4),(D('4.499'),8)])))==1
    assert stamp(D('4.25'),0)==43
    return dict(before=z.balance(sw42.G,D(9)),after=z.balance(G,D(10)),
                node_GHz=1/(2*math.pi*TAU),buffer_GHz=1/(2*math.pi*B),
                cases=[inspect(t) for t in [[4.25],[4.25,7.45],[4.5,7.75],
                       [4.5,7.65],[37,43],[34,37.2],[34.25,37.45],[34,36]]])


if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
