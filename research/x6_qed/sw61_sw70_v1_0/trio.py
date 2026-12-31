"""SW62. SW52 solver adapted to 11 pF including C.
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
G=D('.04023')
TOP=20/40.23
TAU=11/40.23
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
        a,tau=D('.02')/G,D('.011')/G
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


def first_six(n,lines,levels=Q,errors=(0,0),skew=0,bias=0,be=(0,0)):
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


sys.path.insert(0,str(HERE))
import klassen
sys.path.insert(0,str(ROOT/'research/x6_qed/sw51_sw60_v1_0'))
import duo
from math import ceil

HIGH=re.compile(rb'\x01+')

@lru_cache(4096)
def clock_c(times,q,delta):
    # Fixed phase for these vectors. Evaluate t >= rise, t < fall.
    assert .225<=q<=.275 and abs(delta)<=.05
    phase=D('.75')+D(str(delta))
    return tuple((ceil(up-phase),ceil(down-phase)) for up,down in above(times,q))


def monitor(n, addresses=None, marks=(0,0), supplies=(1000,1000), overflow=False):
    # Sticky alarm plus expected address in each of five independent banks.
    size=80*n+60
    if addresses is None:
        addresses=[range(size)]*5
    def stream(seq):
        if type(seq) is range and seq==range(size):
            return size,False
        next_addr=0
        for addr in seq:
            if addr!=next_addr or next_addr>=size:
                return next_addr,True
            next_addr+=1
        return next_addr,next_addr!=size
    return (tuple(map(stream,addresses)),marks,supplies,overflow)


def acquire(n,lines,levels=Q,errors=(0,0),skew=0,bias=0,be=(0,0),cq=.25,delta=0):
    six=first_six(n,lines,levels,errors,skew,bias,be)
    c=[]
    for line in lines:
        mem=bytearray(80*n+60)
        for base,local in sw42.chunks(line):
            for lo,hi in clock_c(local,cq,delta):
                i=20+base+lo
                assert 0<=i<=i+hi-lo<=len(mem)
                mem[i:i+hi-lo]=bytes([1])*(hi-lo)
        c.append(bytes(mem))
    return (*six,tuple(c),tuple(map(klassen.pack,six[4])),monitor(n))


def gate(n,raw):
    demand(type(n) is int and 1<=n<=36000,'plan')
    demand(type(raw) is tuple and len(raw)==9,'paths')
    demand(all(type(row) is tuple and len(row)==5 for row in raw[:8]),'bank')
    m=raw[8]
    demand(type(m) is tuple and len(m)==4 and m[0]==monitor(n)[0] and m[3] is False,'writes')
    for values,lo,hi,why in [(m[1],-50,50,'epoch'),(m[2],950,1050,'supply')]:
        demand(type(values) is tuple and len(values)==2 and
               all(type(x) is int and lo<=x<=hi for x in values),'monitor '+why)
    duo.gate(n,raw[:6])
    for h,w,buf,c,wire in zip(*raw[:2],raw[4],raw[6],raw[7]):
        blocks=klassen.check(buf,wire)
        demand(blocks==duo.runs(buf),'classes')
        demand(type(c) is bytes and len(c)==80*n+60 and not re.search(rb'[^\x00\x01]',c),'C format')
        demand(not any(c[:20]+c[-20:]),'C quiet')
        k=0
        for run in HIGH.finditer(c):
            demand(2<=run.end()-run.start()<=3,'C length')
            demand(k<len(h),'C extra')
            t=run.start()-20+.75
            demand(abs(t-h[k])<=2.5 and abs(t-w[k])<=2.5,'C time')
            k+=1
        demand(k==len(h),'C missing')


def snapshot(x):
    if type(x) is tuple:
        return tuple(map(snapshot,x))
    return memoryview(x).tobytes() if type(x) is bytes else x


def seal(raw,n=1,run=1,copy=None,log=PROTOCOL,aborts=None):
    if copy is None:
        copy=snapshot(raw)
    demand(log==PROTOCOL and raw==copy,'interlock')
    gate(n,raw)
    if aborts is None:
        aborts=(0,)*n
    return (*z.bind(run,n,raw[:4],copy[:4],aborts,log),*raw[4:])


def audit(run,n,held,offered):
    demand(held==offered,'custody')
    gate(n,(*held[0][:2],*held[1:3],*held[4:]))
    return z.verify(run,n,held[:4],offered[:4])


def replace(raw,single,kind):
    # A includes its compressed projection.
    return tuple(b if p in kind else a for p,a,b in zip('HWUVABCAM',raw,single))


def example(times):
    s=old.lines(1,[],times)
    lone=old.lines(1,[],times[:1])
    raw,one=acquire(1,s),acquire(1,lone)
    def judgement(fn,r):
        try:
            fn(r)
            return 'accepted'
        except ValueError as err:
            return str(err)
    prior=duo.acquire(1,s)
    original=duo.acquire(1,lone)
    return dict(times=times,C=[[i.start()-20,len(i[0])] for i in HIGH.finditer(raw[6][0])],
                old_AB=judgement(duo.seal,prior[:4]+original[4:]),
                before=[list(map(float,p)) for p in duo.above(times,.25)],
                after=[list(map(float,p)) for p in above(times,.25)],
                B=raw[5][0],A=list(raw[4][0][40:68]),
                decisions={k or 'clean':judgement(seal,replace(raw,one,k))
                           for k in ('','A','B','C','AB','ABC')})


if __name__=='__main__':
    assert clock_c((5,),.25,0)==((5,8),)
    print(json.dumps(dict(load=z.balance(G,D(11)),cases=[example(t) for t in
        [[4.25],[4.25,7.45],[4.5,7.75],[4.5,7.65],[4.25,10.25],[4,6],[5,8]]]),indent=2))
