"""Extra normal and single-fault controls, in ps, fF, mA/V."""
import sys
from pathlib import Path
import json
import math
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schutz163 import NAMES,CAP,pack,reader
from waechter153 import response


def check_errors():
    # one ideal opposing drive phase, output when an entire regular request is lost
    tests=[]
    for k,initial,mode in product(NAMES,(0,1),('healthy','open','bypass','flag','silent')):
        old=initial
        u=1-initial
        if mode=='open':
            v=old
        else:
            # A and C do not clip one nominal isolated transition.
            # B restores a valid symbol with the same nominal reference delay.
            v=u+(old-u)*math.exp(-330/(30*139.85/1000))
        bit=int(v>.5)
        flag=mode in ('open','flag')
        if mode=='open' and k=='A':
            flag=False  # silent open, no over-current
        data=pack(5,k,1,(0,23,1+2*flag))
        status=reader(5,k,1,data)
        assert status==(not flag)
        # Missing a complete high run violates the old count control.
        if mode=='open':
            assert bit==initial
        else:
            assert bit==u
        tests.append([k,initial,mode,bit,status])
    return tests


def restored():
    # Independent pulse response after the optical link, on the receiver side.
    rows=[]
    for b,skew,cap,r,w in product((0,1),(-.01,0,.01),(21.3,139.85),(20,30),(.01,3,20)):
        tau=cap*r/1000
        on=25+skew-w/2
        off=on+w
        peak=-math.expm1((on-off)/tau)
        v=0. if on>=25 else peak*math.exp((off-25)/tau) if off<=25 else -math.expm1((on-25)/tau)
        assert 0<=v<=peak
        crosses=peak>.5
        if crosses:
            start=on+tau*math.log(2)
            end=off+tau*math.log(2*peak)
            flags,_=response(b,'RC',end-start,(end+start)/2-25,tau=tau)
            assert flags & (1<<b)
        rows.append((b,skew,cap,r,w,round(v,9),crosses))
    return dict(count=len(rows),crossings=sum(x[-1] for x in rows),rows=rows)


def near():
    # Linear ramp superposed through a coupling capacitor near an ordinary edge.
    hits=0
    for sign,r,c,k,d in product((-1,1),(20,30),(21.3,139.85),(.05,.10),(.01,.1)):
        tau=r*c/1000
        dx=k/c*tau/d*(-math.expm1(-d/tau))
        # pick the position so that the undisturbed bit misses by dx/2
        delay=-tau*math.log(.5+dx/2)
        assert delay>d
        v=1-math.exp(-delay/tau)
        assert v<.5<v+dx and dx<.005
        if sign<0:
            assert 1-v>.5>1-v-dx
        hits+=1
    return hits


if __name__=='__main__':
    print(json.dumps(dict(single=check_errors(),optical=restored(),near=near()),
                     sort_keys=True,indent=2))
