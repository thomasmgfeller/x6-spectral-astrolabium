"""SW133. RC input, three independently retained observations and veto logic."""
from math import exp, expm1, log, log1p, floor
from typing import NamedTuple

TAU = 1 / log(2)
TIMES = (-100, 200, 350, 600)
NAMES = ('V', 'L', 'F', 'VLF')
# Code associated with a stable low or high plateau. Other codes always veto.
HIGH = dict(V=1, L=8, F=1)


def switches(edges, tau=TAU):
    """Find the driver changes yielding given alternating half-height crossings."""
    last = -float('inf')
    out = []
    for t in edges:
        if t <= last:
            raise ValueError('unordered')
        out.append(t + tau * (log1p(exp((last-t)/tau)) - log(2)))
        last = t
    return out


def integral(start, end, initial, drive, tau):
    # Contribution of each signed unit step over the portion inside the gate.
    result = (end-start)*initial
    sign = 1-2*initial
    for t in drive:
        if t >= end:
            break
        a = max(start, t)
        result += sign*((end-a) + tau*exp((t-a)/tau)*expm1((a-end)/tau))
        sign = -sign
    return result


def pending(initial, edges, delta, hold):
    state = level = initial
    onset = None
    for t in edges:
        if t > delta:
            break
        if onset is not None and t-onset >= 40:
            state = level
        level = 1-level
        onset = None if state == level else t
    if onset is not None and delta-onset >= 40:
        return level
    return state + 2*int(onset is not None and delta-onset >= hold)


def window(values):
    return 0 if max(values)<.25 else 1 if min(values)>.75 else 2


def charge(mean, upper=True):
    y = max(0, min(1, mean))*8
    return floor(y+.5) - int(not upper and y-floor(y)==.5)


def sense(initial, edges, offsets=(0,0,0), h=3, ev=0, el=0, tau=TAU):
    v,l,f = offsets
    drive = switches(edges,tau)
    samples = [integral(v+k-8,v+k,initial,drive,tau)/8+ev for k in range(-8,17)]
    avg = integral(l-16,l+16,initial,drive,tau)/32+el
    codes = (window(samples), charge(avg), pending(initial,edges,f,h))
    return codes, [round(x,10) for x in (min(samples),max(samples),avg)]


class Frame(NamedTuple):
    epoch: tuple
    sensor: str
    lane: int
    origin: int
    times: tuple
    codes: bytes
    alarm: bool = False


def seal(epoch, streams, times=TIMES):
    # Position k in a contiguous frame binds index origin+k. Fixed time profile.
    original = tuple(Frame(epoch,s,l,0,times,bytes(row)) for s in 'VLF'
                     for l,row in enumerate(streams[s]))
    def copy():
        return tuple(f._replace(codes=memoryview(f.codes).tobytes()) for f in original)
    return original, copy(), copy()


def verdict(epoch, packet, stored, n):
    """No generator state, mask, input waveform, labels or true bits."""
    original, one, two = packet
    failed = {}
    count = 80*n+60
    for s in 'VLF':
        triples = [tuple(f for f in bank if f.sensor==s) for bank in (original,one,two)]
        bank = triples[0]
        if len(bank)!=5 or not (bank==triples[1]==triples[2]):
            failed[s] = 'custody'
            continue
        for l, frame in enumerate(bank):
            if (frame.epoch!=epoch or frame.lane!=l or frame.origin!=0 or
                    len(frame.codes)!=count or frame.alarm or len(frame.times)!=4 or
                    any(abs(t-a)>10 for t,a in zip(frame.times,TIMES))):
                failed[s] = 'frame'
                break
            if frame.codes != stored[l].translate(bytes([0,HIGH[s]])+bytes([255])*254):
                failed[s] = 'code'
                break
    return {name: next((failed[s] for s in name if s in failed),'allow') for name in NAMES}


def streams_from_intervals(ranges,n):
    """Settled plateau shortcut at nominal RC and clocks, sparse edge evaluation."""
    count = 80*n+60
    streams = {s:[] for s in 'VLF'}
    for row in ranges:
        lane = bytearray(count)
        for a,b in row:
            # For these fixtures verify the clearance of EVERY normal edge.
            for x in (a,b):
                if abs(float(x-750)-1000*round(float(x-750)/1000))<100:
                    raise ValueError('use local analysis for close edges')
            i,j = int((a-750)//1000)+1,int((b-750)//1000)+1
            if b-a<200 or not (0<=i<=j<=count):
                raise ValueError('plateau')
            lane[i:j] = bytes([1])*(j-i)
        for s in 'VLF':
            streams[s].append(bytes(lane).translate(bytes([0,HIGH[s]])+bytes([255])*254))
    return streams
