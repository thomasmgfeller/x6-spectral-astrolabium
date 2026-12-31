"""SW32. Decimal RC traces, independent branch memories and series protocol."""
from decimal import Decimal as D, localcontext
from functools import lru_cache
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE/'reference' if (HERE/'reference').is_dir() else HERE.parents[2]
OLD = ROOT/'research/x6_qed/sw21_sw30_v1_0'
sys.path.insert(0,str(OLD))
import abgleich as old
from physik import decay, delay, intervals, record

MAX = 2**24-1
G = D('.0402')
TH = D('.25')


@lru_cache(1024)
def discharge(peak,th,tau):
    return tau*(peak/th).ln()


def trace(times, threshold=TH):
    """Yield (rise, duration below threshold or None for first). Units ns."""
    with localcontext() as c:
        c.prec = 48
        th = D(str(threshold))
        a,tau = D('.02')/G,D('.008')/G
        v, end, fall = D(0),None,None
        for start,stop in intervals(times):
            if end is not None:
                v *= decay(start-end,tau)
            peak = a-(a-v)*decay(stop-start,tau)
            if v < th < peak:
                up = start+delay(a,v,tau,th)
                yield up, None if fall is None else up-fall
            fall = stop+discharge(peak,th,tau)
            end,v = stop,peak


def count(seq, initial=0):
    last,k = None,initial
    for t,low in seq:
        if (last is None or t-last>=2) and (low is None or low>=TH):
            if k==MAX:
                return (MAX,True)
            last,k = t,k+1
    return (k,False)


def acquire(lines,levels=(TH,)*4,errors=(0,0)):
    # Four electrical devices per lead. Cache shared waveforms, never states.
    out = [[],[],[],[]]
    for line in lines:
        curves = {q:list(trace(line,q)) for q in set(levels)}
        for j,q in enumerate(levels):
            seq = curves[q]
            out[j].append(tuple(record([t for t,_ in seq],8+j,errors[j]))
                          if j<2 else count(seq))
    return tuple(tuple(row) for row in out)


# These tokens are observable acknowledgements. No access to hidden voltages.
PROTOCOL = ('zero','quiet20','arm','disable_ack','quiet20','freeze',
            'read1','read2','external_ack','reset','zero')


def bind(run,n,raw,copy,aborts,log=PROTOCOL):
    old.demand(log==PROTOCOL,'interlock')
    old.demand(raw==copy,'unstable')
    h,w,u,v = raw
    old.check(n,h,w,aborts)
    for bank in (u,v):
        old.demand(type(bank) is tuple and len(bank)==5,'missing Z')
        for cell,left,right in zip(bank,h,w):
            old.demand(type(cell) is tuple and len(cell)==2 and
                       type(cell[0]) is int and 0<=cell[0]<=MAX and
                       cell[1] is False,'invalid Z')
            old.demand(cell[0]==len(left)==len(right),'count conflict')
    return old.close(run,n,h,w,aborts),u,v,log


def verify(run,n,held,export):
    old.demand(held==export,'custody')
    hw,u,v,log = held
    raw = (*hw[:2],u,v)
    old.demand(bind(run,n,raw,raw,hw[2],log)==held,'replay')
    return old.audit(run,n,hw,hw)


def balance(g,cap):
    with localcontext() as ctx:
        ctx.prec = 48
        a,tau = D('.02')/g,cap/g/1000
        rise = delay(a,D(0),tau,TH)
        energy = 20*((1-a)*3+a*tau*(1-decay(D(3),tau)))
        return dict(high_mV=float(1000*a),tau_ps=float(1000*tau),
                    rise_ps=float(1000*rise),source_pJ=float(energy),
                    dc_mW=float(20*(1-a)))


def samples():
    def sample(times):
        src = old.lines(1,[],times)
        raw = acquire(src)
        return dict(rises_low_ns=[[float(t),float(d) if d is not None else None]
                                  for t,d in trace(times)],
                    records=[r[0] for r in raw])
    cases = {str(t):sample([4.5,t]) for t in (7,7.62,7.7,7.75,10.5)}
    assert cases['7.7']['records']==sample([4.5])['records']
    assert len(cases['7.62']['rises_low_ns'])==1
    assert len(old.physik.edges([4.5,7.62]))==2
    assert count([(D(1),None),(D(3),TH)])==(2,False)
    assert count([(D(1),None),(D('2.99'),TH)])==(1,False)
    return dict(P=balance(D('.0401'),D(6)),Z=balance(G,D(8)),samples=cases)


if __name__=='__main__':
    print(json.dumps(samples(),indent=2,sort_keys=True))
