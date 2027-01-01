"""SW114: terminal controls, admissible C faults and out-of-contract checks."""
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import zelle113 as cell
from zelle113 import w,h,g,e
from decimal import Decimal as D
import vergleich104 as previous

EPOCH=(1,'bench')


def trial(raw,p,q,r,j,edits=(),n=1,hold_q=None,override=None):
    record=cell.collect(EPOCH,p,edits)
    packet=cell.seal(n,record if override is None else override)
    observed=cell.handover(record)
    if any(255 in row for row in observed):
        return h.outcome(cell.inspect,EPOCH,n,packet)
    banks=g.capture(observed,q,None,hold_q)
    return h.outcome(cell.read,EPOCH,packet,1,n,raw[:6]+raw[7:],banks,h.zero(n),r,j)


def old_edges():
    source=json.loads((w.HERE/'vergleich104.json').read_bytes())
    result={}
    for name in ('sw85','sw95'):
        rows=[]
        for row in source[name]:
            if name=='sw85':
                s,i,skew,_=row
                mv=250
            else:
                s,mv,_,_=row
                i,skew=27,4
            lines=e.old.lines(1,[],[s/1000])
            raw=e.acquire(1,lines)
            ranges=w.nominal(lines,mv/1000)
            p=(w.sample(ranges[0],1,local={i:skew}),*raw[6][1:])
            q=(w.sample(ranges[0],1),*raw[6][1:])
            assert p!=q==raw[6] and p[0][i]!=q[0][i]
            r=h.seal(1,h.observe(lines,error=lambda _:16),((0,16,0,1000,False),(1,16,0,1000,False)))
            j=w.observe(ranges,1)
            miss=trial(raw,p,q,r,j,[(0,i,'skip',skew)])
            wrong=trial(raw,p,q,r,j,[(0,i,'invert',skew)])
            good=trial(raw,q,q,r,w.observe(w.nominal(lines),1))
            assert miss=='E transition' and wrong=='J window'
            assert good==('J window' if name=='sw85' else ['loss'])
            rows.append([s,mv,i,skew,miss,wrong])
        result[name]=rows
    return result


def earlier():
    tests={}
    for item in previous.earlier():
        ts=json.loads(item)
        n=2 if max(ts)>80 else 1
        def drive(times):
            if ts[0]>30:
                return e.old.lines(n,[(t,0) for t in times])
            return e.old.lines(n,[],times)
        lines,lone=drive(ts),drive(ts[:1])
        raw,one=e.acquire(n,lines),e.acquire(n,lone)
        r=h.seal(n,h.observe(lines,n))
        tests[item]={}
        for kind in ('','AB','ABC'):
            v=e.replace(raw,one,kind)
            j=w.observe(w.nominal(lone if 'C' in kind else lines),n)
            answer=trial(v,v[6],v[6],r,j,n=n)
            assert isinstance(answer,str)
            tests[item][kind or 'none']=answer
    return tests


def tiny():
    lines=e.old.lines(1,[],[5])
    raw=e.acquire(1,lines)
    q=raw[6]
    ranges=w.nominal(lines)
    j0=w.observe(ranges,1)
    r=h.seal(1,h.observe(lines))
    original=cell.collect(EPOCH,q)
    assert trial(raw,q,q,r,j0)==['loss']
    cases={}
    for i in (23,26):
        mid=1000*i+750
        entries={}
        for width in ('0.000001','0.001','0.5','1','10','20','31.999','32.001','39','40','200'):
            d=w.insert(ranges,0,mid,D(width))
            p=(w.sample(d[0],1),*q[1:])
            j=w.observe(d,1)
            assert p[0][i]!=q[0][i]
            edit=[(0,i,'invert',0)]
            assert cell.collect(EPOCH,p,edit)==original
            hold=trial(raw,p,q,r,j,[(0,i,'held',0)])
            skip=trial(raw,p,q,r,j,[(0,i,'skip',0)])
            wrong=trial(raw,p,q,r,j,edit)
            assert hold=='E not empty' and skip=='E transition'
            assert (wrong==['loss'])==(j==j0)==(D(width)<32)
            entries[width]=wrong
            if width=='20':
                assert trial(raw,p,q,r,j)=='J/P'
                assert trial(raw,p,p,r,j,edit,hold_q=(0,i))==wrong
                assert trial(raw,p,q,r,w.observe(d,1,0),edit)=='J disagreement'
                # C plus external substitution of E cannot mask an E/P mismatch.
                assert trial(raw,p,q,r,j,override=original)=='E/P'
            if width=='200':
                assert trial(raw,p,q,r,j0,edit)==['loss']  # outside: C + J
        cases[i]=entries
    return cases


def honest():
    lines=e.old.lines(1,[(35,0)],[5])
    results=[]
    for c,level,sign,_ in previous.controls():
        raw=e.acquire(1,lines,cq=c,delta=sign*.027)
        phase=-sign*16
        rows=tuple((i,phase,0,1000,False) for i in range(2))
        r=h.seal(1,h.observe(lines,level=level,error=lambda _:phase-sign*5),rows)
        j=w.observe(w.nominal(lines,c),1,phase,-sign*5,-sign*5)
        other=(*raw[:6],raw[7],e.monitor(1,marks=(-phase,-phase)))
        crows=tuple((i,-phase,0,1000,False) for i in range(2))
        # Same P shift for every slot of this single-ID control.
        edits=[(l,i,'write',sign*27) for i in range(140) for l in range(5)]
        rec=cell.collect(EPOCH,raw[6],edits)
        packet=cell.seal(1,rec)
        banks=g.capture(cell.handover(rec),raw[6])
        assert cell.read(EPOCH,packet,1,1,other,banks,crows,r,j)==['+']
        results.append([c,level,sign,'+'])
    return results


if __name__=='__main__':
    print(json.dumps(dict(**old_edges(),earlier=earlier(),short=tiny(),intact=honest()),
                     sort_keys=True,indent=2))
