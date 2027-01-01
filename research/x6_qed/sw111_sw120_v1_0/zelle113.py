"""SW113. Dual-rail cell, observer and terminal. All intervals in ps."""
from pathlib import Path
import sys
import json
from array import array
from functools import lru_cache
from typing import NamedTuple

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'sw101_sw110_v1_0'))
import waechter103 as w
from waechter103 import g,h,e,require,z

NOM=(-170,125,275,425,585)
BOUNDS=((-180,-160),(110,140),(260,290),(410,440),(570,600))


class Record(NamedTuple):
    times: tuple
    empty: int
    transitions: tuple
    copied: int
    ack: tuple
    final: int
    alarm: bool


def qualify(changes, end):
    """Stable code changes at the isolated outputs, confirmed after 20 ps."""
    state = 0
    start = None
    out = []
    for t,code in changes:
        require(start is None or t>start,'trace order')
        if code==state:
            continue
        if start is not None and t-start>=20 and state!=(out[-1][1] if out else 0):
            out.append((start+20,state))
        state,start=code,t
    if start is not None and end-start>=20 and state!=(out[-1][1] if out else 0):
        out.append((start+20,state))
    return tuple(out)


def observe(empty, changes, copied, times, shift, request):
    # E has no D value or expected data. ACK is generated from readback.
    edges=qualify(changes,720)
    ready=(request and empty==0 and len(edges)==1 and
           edges[0][1]==copied and copied in (1,2) and edges[0][0]<times[2])
    ack=(copied,) if ready else ()
    if ready:
        changes=changes+((times[4]-20,0),)
    trace=qualify(changes,720)
    last=changes[-1][1] if changes else empty
    # Local protocol timeout in the nominal simulation, not inferred from D.
    alarm=not request or any(t<lo or t>hi for t,(lo,hi) in zip(times,BOUNDS))
    measured=list(times)
    if trace:
        measured[1]=trace[0][0]
        measured[4]=trace[-1][0]
    return Record(tuple(t+shift for t in measured),empty,tuple(v for _,v in trace),
                  copied,ack,last,alarm)


def cycle(bit,mode='write',previous=0,shift=0,times=NOM):
    # The branch controls rail selection. An unset cell has no usable readout.
    empty=previous+1 if mode=='held' else 0
    code={'invert':2-bit,'both':3,'skip':0,'held':empty,'no_request':0,
          'write':1+bit,'copy_error':1+bit,'multiple':1+bit}[mode]
    changes=() if code==empty else ((times[1]-20,code),)
    if mode=='multiple':
        changes+=((165,0),(205,code))
    copied=3-code if mode=='copy_error' else code
    return observe(empty,changes,copied,times,shift,mode!='no_request')


# Nominal confirmed reset makes consecutive legal cycles independent.
# Symbol 0/1 references a complete OBSERVED template, not a D sample.
DEFAULT=(cycle(0),cycle(1))


@lru_cache(maxsize=8)
def indices(size):
    buf=array('I',range(size))
    assert buf.itemsize==4
    if sys.byteorder!='little':
        buf.byteswap()
    return buf.tobytes()


def collect(epoch,p,edits=()):
    """Generate and intern observed records. Each edit is (lane,index,mode,shift)."""
    library=list(DEFAULT)
    # Exact vectorization of the two normal responses.
    lut=bytes(DEFAULT.index(cycle(b)) for b in (0,1)).ljust(256,bytes([255]))
    streams=[bytearray(lane.translate(lut)) for lane in p]
    for lane,i,mode,shift in edits:
        item=cycle(p[lane][i],mode,p[lane][i-1] if i else 0,shift)
        if item not in library:
            library.append(item)
        streams[lane][i]=library.index(item)
    rows=tuple((epoch,lane,indices(len(row)),bytes(row)) for lane,row in enumerate(streams))
    return tuple(library),rows


def seal(n,record):
    # Same structure as SW93. Series, lane and uint32 index are shared header
    # fields of the five observations, including the local acknowledgement.
    return dict(original=record,first=e.snapshot(record),second=e.snapshot(record),
                log=h.PROTOCOL,alarm=False,refs=h.zero(n),max_ack=3200,
                barrier=z.duration(n)+z.WAIT)


def decode(rec):
    require(isinstance(rec,tuple) and len(rec)==7,'E format')
    times,empty,trace,copy,ack,last,alarm=rec
    require(alarm is False,'E alarm')
    require(type(empty) is int and empty==0,'E not empty')
    require(type(trace) is tuple and len(trace)==2 and
            all(type(x) is int for x in trace) and trace[0] in (1,2)
            and trace[1]==0 and type(last) is int and last==0,'E transition')
    require(type(copy) is int and copy==trace[0],'E handover')
    require(type(ack) is tuple and len(ack)==1 and type(ack[0]) is int and ack==(copy,),'E ACK')
    require(type(times) is tuple and len(times)==5 and
            all(type(t) is int and lo-93<=t<=hi+93 for t,(lo,hi) in zip(times,BOUNDS)),
            'E deadline')
    require(all(a<b for a,b in zip(times,times[1:])),'E order')
    return copy-1


def inspect(epoch,n,packet):
    require(packet['log']==h.PROTOCOL and packet['alarm'] is False,'E protocol')
    require(z.accepted(n,packet['refs']),'E reference')
    require(packet['barrier']>=z.duration(n)+z.WAIT and 0<=packet['max_ack']<=z.WAIT,
            'E terminal')
    record=packet['original']
    require(packet['first']==packet['second']==record,'E custody')
    library,rows=record
    require(type(library) is tuple and 1<=len(library)<=256 and
            type(rows) is tuple and len(rows)==5,'E banks')
    lut=bytes(map(decode,library)).ljust(256,b'\xff')
    out=[]
    size=n*80+60
    for k,(token,lane,ids,symbols) in enumerate(rows):
        require(token==epoch and type(lane) is int and lane==k,'E epoch/lane')
        require(type(ids) is bytes and ids==indices(size),'E index')
        require(type(symbols) is bytes and len(symbols)==size,'E count')
        bits=symbols.translate(lut)
        require(255 not in bits,'E symbol')
        out.append(bits)
    return tuple(out)


def handover(record):
    # Actual local handover latch is separate from the later audit.
    library,rows=record
    lut=bytes(r.copied-1 if r.copied in (1,2) else 255 for r in library).ljust(256,b'\xff')
    return tuple(row[3].translate(lut) for row in rows)


def read(epoch,packet,run,n,other,banks,rows,r,j,aborts=None):
    require(epoch[0]==run,'run')
    levels=inspect(epoch,n,packet)
    require(levels==banks[0],'E/P')
    return w.read(run,n,other,banks,rows,r,j,aborts)


def tests():
    clean=DEFAULT[1]
    assert all(decode(cycle(bit,previous=prev))==bit for bit in (0,1) for prev in (0,1))
    assert qualify(((0,1),(19,0)),80)==()
    assert qualify(((0,1),(20,0)),80)==((20,1),(40,0))
    matrix={}
    for before in range(4):
        for code in range(4):
            result=h.outcome(decode,Record(NOM,before,(code,0),code,(code,),0,False))
            assert (type(result) is int)==(before==0 and code in (1,2))
            matrix[f'{before:02b}->{code:02b}']=result
    errors={}
    for mode in ('both','skip','held','no_request','copy_error','multiple'):
        errors[mode]=h.outcome(decode,cycle(0,mode,1))
    for tag,mod in dict(duplicate=dict(ack=(2,2)),missing=dict(ack=()),wrong=dict(ack=(1,)),
                        late=dict(times=(-170,125,275,534,585)),order=dict(times=(-170,210,190,425,585)),
                        reset=dict(final=2),early=dict(times=(-274,*NOM[1:]))).items():
        errors[tag]=h.outcome(decode,clean._replace(**mod))
    for i,(lo,hi) in enumerate(BOUNDS):
        for t in (lo-94,lo-93,hi+93,hi+94):
            ts=list(NOM)
            ts[i]=t
            result=h.outcome(decode,clean._replace(times=tuple(ts)))
            assert (result==1)==(lo-93<=t<=hi+93)
    errors['local_late']=h.outcome(decode,cycle(1,times=(-170,125,275,441,585)))
    epoch=(1,'arm-1')
    p=(bytes(140),)*5
    good=collect(epoch,p)
    table,rows=good
    assert inspect(epoch,1,seal(1,good))==p
    for name,fields in dict(stale={0:(1,'old')},line={1:2},replay={2:indices(139)+bytes(4)},
                            absent={3:bytes(139)},extra={3:bytes(141)},unknown={3:bytes([3])*140}).items():
        row=list(rows[0])
        for k,v in fields.items():
            row[k]=v
        packet=seal(1,(table,(tuple(row),*rows[1:])))
        errors[name]=h.outcome(inspect,epoch,1,packet)
    for name,value in dict(first=(),second=(),refs=(),alarm=True,max_ack=z.WAIT+1,
                           barrier=z.duration(1)+z.WAIT-1,log=()).items():
        errors[name]=h.outcome(inspect,epoch,1,{**seal(1,good),name:value})
    assert all(type(v) is str for v in errors.values()),errors
    assert cycle(0,'invert')==clean and cycle(1,'invert')==DEFAULT[0]
    return dict(templates=DEFAULT,matrix=matrix,errors=errors)


if __name__=='__main__':
    print(json.dumps(tests(),indent=2,sort_keys=True))
