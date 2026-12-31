"""SW24. No source labels or latent pulses in check() or close(). Times in ns."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

D = Path(__file__).resolve().parent
ROOT = D/"reference" if (D/"reference").is_dir() else D.parents[2]
OLD = ROOT/"research/x6_qed/sw11_sw20_v1_0"
BASE = ROOT/"research/x6_qed/sw01_sw10_v1_0"
sys.path[:0] = [str(D),str(OLD),str(BASE)]
import physik
import bindung
import statistik
import systemtest
import blindtest
import blind


def demand(ok, why):
    if not ok:
        raise ValueError(why)


def block(f,*args):
    try:
        f(*args)
    except ValueError as e:
        return str(e)
    raise AssertionError("expected rejection")


def read(lines,dead,error=0,threshold=.25):
    # Each front-end sees the loaded node, including its own threshold.
    return tuple(tuple(physik.record(physik.edges(list(t),threshold=threshold),
                                     dead,error)) for t in lines)


def lines(n,events,starts=None):
    signals=[list(range(5,80*n,80)) if starts is None else list(starts),[],[],[],[]]
    for time,port in events:
        signals[port+1].append(time)
    return tuple(tuple(sorted(x)) for x in signals)


def check(n,h,w,aborts):
    demand(type(n) is int and 1<=n<=36000,"size")
    demand(type(aborts) is tuple and len(aborts)==n and
           all(type(a) is int and a in (0,1) for a in aborts),"abort ledger")
    ticks=[[0]*8 for _ in range(n)]
    for branch in (h,w):
        demand(type(branch) is tuple and len(branch)==5,"path absent")
        for seq in branch:
            demand(type(seq) is tuple and all(type(t) is int and 0<=t<80*n for t in seq)
                   and all(a<b for a,b in zip(seq,seq[1:])),"timestamps")
        demand(len(branch[0])==n and all(2<=t-80*i<8 for i,t in enumerate(branch[0])),
               "START mismatch")
    for k,(left,right) in enumerate(zip(h,w)):
        demand(len(left)==len(right),"multiplicity")
        for a,b in zip(left,right):
            demand(abs(a-b)<=2 and a//10==b//10,"time conflict")
            if k:
                i,t=divmod(a//10,8)
                bit=1<<(k-1)
                demand(not ticks[i][t]&bit,"unrepresentable repeat")
                ticks[i][t]|=bit
    return tuple((abort,tuple(row)) for abort,row in zip(aborts,ticks))


def close(run,n,h,w,aborts):
    # Inputs are immutable. External custody and its ordering are model premises.
    wave=check(n,h,w,aborts)
    streams,table=bindung.seal(run,wave)
    return (h,w,aborts,streams,table)


def audit(run,n,held,export):
    demand(held==export,"custody")
    h,w,aborts,streams,table=held
    demand(held==close(run,n,h,w,aborts),"reconstruction")
    return [r[-1] for r in bindung.read(run,n,streams,streams,table)]


def local():
    def trial(starts,events):
        src=lines(1,events,starts)
        return read(src,8),read(src,9)
    h,w=trial([5],[(37,0)])
    empty=trial([5],[])
    pair=trial([5],[(37,0),(43,0)])
    duplicate=trial([4.5,7.75],[(37,0)])
    assert pair==duplicate==(h,w)
    assert len(physik.edges([4.5,7.75]))==2
    assert all(2<=t<8 for t in physik.edges([4.5,7.75]))
    assert len(physik.edges([37,39]))==1
    assert check(1,*empty,(0,))[0][1]==(0,)*8
    assert check(1,h,w,(1,))[0][0]==1
    assert trial([5],[(37,0),(39,0)])==(h,w)  # continuous high
    assert trial([5],[(37,0),(47,0)])[0][1]==(37,47)
    assert trial([5],[(77,0),(83,0)])[0][1]==(77,)
    altered={
        "missing_start":trial([],[(37,0)]),
        "out_of_window":trial([12],[(37,0)]),
        "extra_start":trial([5,20],[(37,0)]),
        "missing_W":(h,None),
        "missing_H":(None,w),
        "wrong_control":(trial([5],[(37,2)])[0],w),
        "wrong_target":(trial([5],[(37,1)])[0],w),
        "post_tap_deletion":(empty[0],w),
        "new_pulse_W":(h,trial([5],[(37,0),(45,2)])[1]),
        "shift_time":(trial([5],[(47,0)])[0],w),
        "independent_drift_3ns":(h,((5,),(34,),(),(),())),
        "dead_time_gap":trial([5],[(35,0),(43.5,0)]),
        "collision_same_bin":(((5,),(30,39),(),(),()),)*2
    }
    denied={k:block(check,1,*v,(0,)) for k,v in altered.items()}
    two=lines(2,[(37,0)])
    denied["wrong_ID"]=block(check,2,read(two,8),read(lines(2,[(117,0)]),9),(0,0))
    # Allowed opposite clock and threshold endpoints, including ticks 3/4.
    guarded=lines(1,[(32,0),(48,1)])
    check(1,read(guarded,8,-.5,.225),read(guarded,9,.5,.275),(0,))
    held=close(1,1,h,w,(0,))
    denied["both_exports"]=block(audit,1,1,held,close(1,1,*empty,(0,)))
    return dict(blocked=denied, pulse_pair=pair, start_pair=duplicate,
                single=(h,w), common_loss_before_node=empty)


def full(run,labels,events):
    n=len(labels)
    key=blindtest.pack(run,labels)
    src=lines(n,events)
    h,w=read(src,8),read(src,9)
    held=close(run,n,h,w,(0,)*n)
    values=audit(run,n,held,held)
    revealed=blindtest.reveal(run,key,labels)
    result=statistik.score(revealed,values)
    return values,result,held,block(blindtest.reveal,run,key,labels[::-1])


def summary(stats):
    xy=stats["arms"]["XY"]
    return dict(H=xy["hits"],U=xy["unknown"],L=xy["bound_numerator"],
                max_upper=stats["max_upper_numerator"],positive=stats["pass"])


def boundary():
    labels=blindtest.key_for(2401)
    counts=Counter()
    values=[]
    events=[]
    chosen=None
    for i,(arm,state) in enumerate(labels):
        counts[arm]+=1
        hit=counts[arm]<=(4289 if arm=="XY" else 4000)
        sign=state[1] if hit else ("-" if state[1]=="+" else "+")
        port=int(sign=="-")
        events.append((80*i+37,port))
        values.append(sign)
        if arm=="XY" and counts[arm]==4289:
            chosen=i
            events.append((80*i+43,port))
            values[-1]="double"
    observed,result,held,rejected=full(2401,labels,events)
    # Independent of observed marks, evaluate the source at the loaded node.
    electrical=[[] for _ in labels]
    for port,drive in enumerate(lines(len(labels),events)[1:]):
        for t in physik.edges(list(drive)):
            i,tick=divmod(int(t//10),8)
            assert 2<=tick<6
            electrical[i].append("+-"[port%2])
    assert all(electrical)
    truth=[ports[0] if len(ports)==1 else "double" for ports in electrical]
    assert truth==values
    oracle=statistik.score(list(labels),truth)
    assert not oracle["pass"] and result["pass"]
    assert [i for i in range(len(labels)) if values[i]!=observed[i]]==[chosen]
    # Remove just the second drive and compare every timestamp and bound byte.
    single=lines(36000,[(t,p) for t,p in events if t!=80*chosen+43])
    assert close(2401,36000,read(single,8),read(single,9),(0,)*36000)==held
    return dict(id=chosen+1,arm_state=labels[chosen],oracle=summary(oracle),
                reconstructed=summary(result),same_records=True,
                records_sha256=hashlib.sha256(held[-1]).hexdigest(),wrong_key=rejected)


def previous():
    labels=systemtest.key(191)
    src=systemtest.source_and_detector(labels,systemtest.PROFILES["ideal"],191)
    # Same old suppressed pulse, including port and tick, with electrical lift.
    old=systemtest.simulate(191,"ideal")
    assert old==json.loads((OLD/"systemtest.json").read_bytes())["ideal"]
    events=[(80*i+35,row[3].bit_length()-1) for i,(_,row) in enumerate(src)]
    values,good,held,_=full(191,labels,events)
    assert good==old["stats"] and good["pass"]
    assert hashlib.sha256(held[-1]).hexdigest()==old["table_sha256"]
    h,w,aborts=held[:3]
    missing=read(lines(36000,events[1:]),8)
    behind=block(check,36000,missing,w,aborts)
    ahead=check(36000,missing,read(lines(36000,events[1:]),9),aborts)
    assert ahead[0]==(0,(0,)*8) and ahead[1:]==src[1:]
    return dict(run=191,original=old["outside_M"],positive=summary(good),
                behind_tap=behind,before_tap="loss",first_event=events[0],
                identical_table_sha256=old["table_sha256"])


def select():
    ref=json.loads((BASE/"blind.json").read_bytes())["scenarios"]
    labels=tuple(row for _,row in sorted(enumerate(blind.schedule()),
                 key=lambda z:blind.digest(str(z[0]).encode())))
    key=blind.encode(["id","arm","state"],labels)
    truth=[s[1] if s[0]=="Z" else "+-"[hashlib.sha256(f"test{i}".encode()).digest()[0]%2]
           for i,(arm,s) in enumerate(labels,1)]
    events=[(80*i+35,int(v=="-")) for i,v in enumerate(truth)]
    values,normal,held,_=full(2402,labels,events)
    assert values==truth and not normal["pass"]
    def legacy(v):
        csv=blind.encode(["id","outcome"],[(x,) for x in v])
        return blind.score(key,csv,blind.digest(key),blind.digest(csv))
    clean=legacy(values)
    assert clean["arms"]==ref["dephased"]["arms"]
    edits=[]
    forged=values.copy()
    for i,(arm,state) in enumerate(labels,1):
        if arm=="XY" and values[i-1]!=state[1]:
            edits.append(i)
            forged[i-1]=("loss","double","invalid")[i%3]
    modified=legacy(forged)
    assert modified["arms"]==ref["selection"]["arms"] and modified["numerical_criterion"]
    assert len(edits)==2013
    # Try to feed the very same false statuses to H, even with fresh bytes.
    impulses=[]
    for j,v in enumerate(forged):
        if v=="double":
            impulses.extend([(80*j+35,0),(80*j+35,1)])
        elif v!="loss":
            impulses.append((80*j+(5 if v=="invalid" else 35),int(v=="-")))
    h=read(lines(36000,impulses),8)
    denied=block(check,36000,h,held[1],held[2])
    after=statistik.score(list(labels),forged)
    assert not after["pass"]
    return dict(edits=len(edits),legacy_numerators=[case["arms"]["XY"]["twice_score"]
                for case in (clean,modified)],denominator=12000,blocked=denied,
                honest=summary(normal),hypothetical_SW16=summary(after))


if __name__=="__main__":
    print(json.dumps(dict(local=local(),boundary=boundary(),sw19=previous(),sw09=select()),
                     sort_keys=True,indent=2))
