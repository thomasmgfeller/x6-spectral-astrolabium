"""SW183. Normalized charges in C_D U, time in ps."""
from math import floor, fsum
from pathlib import Path
from typing import NamedTuple
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'sw171_sw180_v1_0'))
from richtung173 import profile, NAMES, s

KINDS='ABC'
TIMES=(-100,200,350,600)


def pulses(name):
    p=profile(name)
    parts=[(0.,p['height'],p['d_ps'],p['shape'])]
    if name=='triple':
        parts.extend((c,.33125,.08,1) for c in (-.37,.37))
    return parts


def integrate(parts,tau=.2,delta=0.,steps=512):
    # Low plateau. Split at all original and delayed support boundaries.
    def v(t):
        y=0.
        for c,h,d,p in parts:
            r=abs((t-c)/d)
            if r<1:
                y+=h*(1-r if p==1 else (1-r*r)**3)
        return y
    L,H=delta-4,delta+4
    knots={L,H,delta}
    for c,h,d,p in parts:
        for x in (c-d,c,c+d):
            for y in (x,x+tau):
                if L<y<H:
                    knots.add(y)
    grid=sorted(knots)
    q=[[] for _ in range(4)]
    peak=0.
    for a,b in zip(grid,grid[1:]):
        if not any(abs((a+b)*.5-c-u)<d for c,h,d,p in parts for u in (0,tau)):
            continue
        dt=(b-a)/steps
        half=0 if b<=delta else 2
        for i in range(steps+1):
            x=a+i*dt
            j=(v(x)-v(x-tau))/tau
            peak=max(peak,abs(j))
            weight=.5 if i in (0,steps) else 1.
            q[half+int(j<0)].append(weight*dt*max(0,min(abs(j),5)-.001))
    return tuple(fsum(r) for r in q),peak


def digit(x):
    return floor(max(0,x)*100+.5)


def sample(kind,split,peak,refs,bias=0,offset=0):
    pos,neg,late_pos,late_neg=split
    raw=split if kind=='B' else (pos+late_pos,neg+late_neg)
    codes=tuple(digit(x+bias) for x in raw)
    if kind=='C':
        codes+=tuple(digit(min(1,x+offset)) for x in refs)
    return codes,peak>=5 or max(raw)>=2


def window(codes):
    p,n,l,h=codes
    return max(0,l-5-n,h-5-p),min(100,l+5+p,h+5+n)


def permits(kind,record,stored):
    codes,alarm=record
    if alarm or len(codes)!=(2 if kind=='A' else 4):
        return False
    if any(type(x)!=int or not 0<=x<=200 for x in codes):
        return False
    if kind in 'AB':
        return max(codes)<(5 if kind=='A' else 3)
    if kind!='C' or max(codes[2:])>100:
        return False
    lo,hi=window(codes)
    return lo<=hi and (hi<50 if stored==0 else lo>50)


class Frame(NamedTuple):
    epoch: tuple
    sensor: str
    times: tuple
    ready: bool
    tail_alarm: bool
    rows: tuple


def pack(epoch,kind,reference,edit=None):
    # Dictionary compression. Lane and sample addresses follow from position.
    defaults=(sample(kind,(0.,)*4,0.,(0.,0.)),)
    if kind=='C':
        defaults+=(sample(kind,(0.,)*4,0.,(1.,1.)),)
    rows=[]
    for lane,ref in enumerate(reference):
        idx=ref if kind=='C' else bytes(len(ref))
        book=defaults
        if edit is not None and lane==edit[0]:
            _,i,reading=edit
            if reading not in book:
                book+=(reading,)
            buf=bytearray(idx)
            buf[i]=book.index(reading)
            idx=bytes(buf)
        rows.append((lane,book,idx))
    frame=Frame(epoch,'charge-'+kind,TIMES,True,False,tuple(rows))
    def copy():
        return frame._replace(rows=tuple((j,b,memoryview(x).tobytes()) for j,b,x in rows))
    return frame,copy(),copy()


def reader(epoch,kind,n,packet,stored):
    if len(packet)!=3 or not packet[0]==packet[1]==packet[2]:
        return False
    f=packet[0]
    if (not f.ready or f.tail_alarm or f.epoch!=epoch or f.sensor!='charge-'+kind
            or len(f.times)!=4 or any(abs(x-y)>10 for x,y in zip(f.times,TIMES))
            or len(f.rows)!=5 or len(stored)!=5):
        return False
    for j,(lane,book,indices) in enumerate(f.rows):
        if (lane!=j or len(indices)!=80*n+60 or len(indices)!=len(stored[j])
                or not 1<=len(book)<=256):
            return False
        lut=[]
        for row in book:
            zero,one=(permits(kind,row,b) for b in (0,1))
            lut.append(2 if zero and one else 0 if zero else 1 if one else 255)
        allowed=indices.translate(bytes(lut).ljust(256,b'\xff'))
        if kind=='C':
            if allowed!=stored[j] or 255 in allowed:
                return False
        elif allowed.count(2)!=len(indices):
            return False
    return True
