"""SW66–67. Conditional stress and bank calculations in model E."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path(__file__).resolve().parent))
import trio as t


def corners():
    counts=Counter()
    for p in product(*([(.225,.275)]*6+[(-.5,.5)]*2+
                      [(-.02,.02),(-.005,.005)]+[(-.05,.05)]*3)):
        def drive(times):
            return t.acquire(1,t.old.lines(1,[],times),p[:5],p[6:8],p[8],p[9],p[10:12],p[5],p[12])
        single=drive([5])
        t.seal(single)
        counts['single']+=1
        double=drive([5,8.2])
        assert len(tuple(t.above([5,8.2],.25)))==2
        why=t.old.block(t.seal,t.replace(double,single,'AB'))
        counts[why]+=1
    assert counts['single']==8192
    return counts


def drift():
    # Hypothetical coefficients. No structural changes to the fixed source or load.
    out=[]
    duration_ns=36000*80+60
    for temp,rail in product((-10,25,60),(950,1000,1050)):
        x,y=(temp-25)/35,(rail-1000)/50
        shift=round(15*x+10*y,6)
        phase_ps=round(20*x+15*y,6)
        q=(250+shift)/1000
        def sample(times):
            return t.acquire(1,t.old.lines(1,[],times),levels=(q,)*5,cq=q,delta=phase_ps/1000)
        one=sample([5])
        t.seal(one)
        why=t.old.block(t.seal,t.replace(sample([5,8.2]),one,'AB'))
        out.append([temp,rail,q,phase_ps,why])
    return dict(scenarios=out,ns=duration_ns,ppm_zero_initial=round(50e3/duration_ns,8),
                ppm_35ps_initial=round(15e3/duration_ns,8),
                drift_1ppm_ps=duration_ns/1000)


def capacity():
    span=36000*80
    banks=dict(A=5*(2*span+120)*6//8,local=5*(2*span+120)//4,
               C=5*math.ceil((span+60)/8),B=5*t.CAP*7,
               H=15*math.ceil((span+40)/8),W=15*math.ceil((span+40)/9))
    rate=60+20+5+5*56/3.25+5*24/8+5*24/9
    # 4 ns slots, independent banks, compact valid words on write.
    slot=5*(8*6+8*2+4+2*56+24+24)
    return dict(bytes=banks,total=sum(banks.values()),two_copies=2*sum(banks.values()),
                Gbit_s=round(rate,5),slot_bits=slot,slot_Gbit_s=slot/4)


def link(words,acks,capacity):
    t.demand(len(words)<=capacity,'overflow')
    i=0
    trace=[]
    for ready in acks:
        if i==len(words):
            break
        trace.append((i,words[i],ready))
        if ready:
            i+=1
    t.demand(i==len(words),'no_ack')
    return trace


def transport():
    data=(0,1,255,77)
    trace=link(data,[0,0,1,1,0,1,1],4)
    assert tuple(w for i,w,ready in trace if ready)==data
    assert all(r or (i,w)==trace[j+1][:2] for j,(i,w,r) in enumerate(trace))
    return dict(trace=trace,blocked=[t.old.block(link,data,[1]*3,4),t.old.block(link,data,[1]*4,3)])


if __name__=='__main__':
    print(json.dumps(dict(corners=corners(),drift=drift(),capacity=capacity(),link=transport()),indent=2))
