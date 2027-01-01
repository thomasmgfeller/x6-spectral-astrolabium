"""SW93: R front end and terminal interlock. Times in ps from start of guard."""
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from functools import lru_cache
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent/'sw81_sw90_v1_0')]
import register83 as g
from register83 import trio as e, zeit82 as z

LIMIT = 1 << 20
PROTOCOL = ('arm','capture','stop','quiet','freeze','read1','read2',
            'bind','ack','reset')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def qualify(ranges, end):
    """Debounce both polarities. A short low gap cancels a pending fall."""
    high = False
    last = None
    for up, down in ranges:
        require(0 <= up < down <= end and (last is None or up >= last), 'R ranges')
        if high and up-last >= 100:
            yield last, 0
            high = False
        if not high and down-up >= 100:
            yield up, 1
            high = True
        last = down
    if last is not None:
        require(end-last >= 100, 'R open')
        if high:
            yield last, 0


@lru_cache(maxsize=4096)
def local_edges(local, level):
    return tuple((a*1000,b*1000) for a,b in e.above(local,level))


def raw_ranges(line, level):
    for base, local in e.sw42.chunks(line):
        origin = (20+base)*1000
        for a,b in local_edges(local,level):
            yield origin+a, origin+b


def digitize(edge, error):
    # Fixed latency removed. The R clock is evaluated at confirmation.
    return 10*int(((edge+D(error(edge+100)))/10).to_integral_value(rounding=ROUND_HALF_UP))


def observe(lines, n=1, level=.25, error=lambda t: 0):
    require(len(lines)==5, 'R inputs')
    data = []
    for line in lines:
        stream = qualify(raw_ranges(line,level),z.duration(n))
        bank = tuple((i,digitize(t,error),pol) for i,(t,pol) in enumerate(stream))
        require(len(bank)<=LIMIT,'R overflow')
        data.append(bank)
    return tuple(data)


def zero(n):
    return tuple((i,0,0,1000,False) for i in range(len(z.marks(n))))


def seal(n, records, rows=None):
    # Immutable observations. Nominal ACK delay 3200 ps per transfer.
    return dict(original=records, first=e.snapshot(records), second=e.snapshot(records),
                counts=tuple(map(len,records)), log=PROTOCOL, alarm=False,
                rows=zero(n) if rows is None else rows,
                barrier=z.duration(n)+z.WAIT, max_ack=3200)


def level_bits(lane, n):
    count = 80*n+60
    bits = bytearray(count)
    last = -1
    require(type(lane) is tuple and len(lane)<=LIMIT, 'R capacity')
    for j, row in enumerate(lane):
        require(type(row) is tuple and len(row)==3 and all(type(x) is int for x in row),
                'R format')
        index, t, polarity = row
        require(index==j and polarity==1-j%2, 'R order')
        require(last<t<z.duration(n) and t%10==0, 'R time')
        # m is the first nominal sample strictly after t.
        m = (t-750)//1000 + 1
        require((m==0 or t-((m-1)*1000+750)>180) and
                (m==count or m*1000+750-t>180), 'R window')
        if polarity:
            start = m
        else:
            bits[start:m] = bytes([1])*(m-start)
        last = t
    require(len(lane)%2==0,'R open')
    return bytes(bits)


def inspect(n, packet):
    require(packet['log']==PROTOCOL and packet['alarm'] is False,'R interlock')
    require(z.accepted(n,packet['rows']), 'R reference')
    require(packet['barrier']>=z.duration(n)+z.WAIT and 0<=packet['max_ack']<=z.WAIT,
            'R deadline')
    rec = packet['original']
    require(type(rec) is tuple and len(rec)==5 and
            packet['first']==packet['second']==rec,'R custody')
    require(packet['counts']==tuple(map(len,rec)),'R count')
    return tuple(level_bits(lane,n) for lane in rec)


def read(run, n, other, banks, rows, packet, aborts=None):
    # No hidden waveform, generated labels or fault flags supplied here.
    witness = inspect(n,packet)
    require(banks[0]==banks[1], 'P/Q')
    require(banks[0]==witness,'R level')
    return g.read(run,n,other,banks,rows,aborts)


def outcome(fn, *args):
    try:
        return fn(*args)
    except ValueError as err:
        return str(err)


def attempt(raw, banks, packet, n=1):
    return outcome(read,1,n,raw[:6]+raw[7:],banks,zero(n),packet)


def controls():
    lines = e.old.lines(1,[],[5])
    raw = e.acquire(1,lines)
    rec = observe(lines)
    packet = seal(1,rec)
    banks = g.capture(raw[6],raw[6])
    assert attempt(raw,banks,packet)==['loss']
    veto = {}
    for key,change in dict(early={'barrier':z.duration(1)+z.WAIT-1},
                           late={'max_ack':z.WAIT+1}, missing={'rows':zero(1)[:-1]},
                           extra={'counts':(3,0,0,0,0)}, copy={'second':()},
                           alarm={'alarm':True}, reset={'log':PROTOCOL[:2]+('reset',)+PROTOCOL[2:]}).items():
        veto[key] = attempt(raw,banks,{**packet,**change})
    for j,lane in enumerate([((0,25190,1),),((1,25190,1),),((0,25190,0),),
                             ((0,25190,1),(1,25190,0)),((0,25191,1),)]):
        veto['malformed'+str(j)] = attempt(raw,banks,seal(1,(lane,*rec[1:])))
    assert all(isinstance(v,str) and v.startswith('R ') for v in veto.values())
    assert attempt(raw,banks,{**packet,'max_ack':z.WAIT})==['loss']
    grid = {}
    for shift in (-190,-180,-170,0,170,180,190):
        lane = ((0,25750+shift,1),(1,28190,0))
        result = outcome(level_bits,lane,1)
        assert (result=='R window')==(abs(shift)<=180)
        grid[str(shift)] = result if isinstance(result,str) else 'clear'
    assert [digitize(D(t),lambda _:0) for t in ('104.999','105','105.001')]==[100,110,110]
    pauses = {}
    for width in [1,99,100,101]:
        a = list(qualify([(10,1010),(1010+width,2100)],3000))
        b = list(qualify([(10,10+width)],3000))
        assert len(a)==(2 if width<100 else 4) and len(b)==(0 if width<100 else 2)
        pauses[str(width)] = dict(low=a, high=b)
    assert outcome(lambda:list(qualify([(0,999)],1000)))=='R open'
    return dict(records=rec,protocol_veto=veto,window_ps=grid,qualification_ps=pauses)


if __name__=='__main__':
    print(json.dumps(controls(),sort_keys=True,indent=2))
