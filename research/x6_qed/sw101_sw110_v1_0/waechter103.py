"""Design I. The signal generator and the terminal reader have separate inputs."""
import sys
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'sw91_sw100_v1_0'))
import fenster93 as h
from fenster93 import e, z, g, require


def qualify(ranges, end):
    # A pending change is confirmed at equality, before the next transition.
    state, last = 0, None
    for up, down in ranges:
        require(0 <= up < down <= end and (last is None or up > last), 'D intervals')
        if state and up-last >= 40:
            yield last, 0
            state = 0
        if not state and down-up >= 40:
            yield up, 1
            state = 1
        last = down
    if last is not None:
        require(end-last >= 40, 'J open')
        if state:
            yield last, 0


def sample(ranges,n,shift=0,local=None):
    """Constant clock offset, optional local errors by index. Equality chooses right."""
    lane = bytearray(80*n+60)
    for a,b in ranges:
        for i in range(max(0,int(a//1000)-1),min(len(lane),int(b//1000)+2)):
            t = 1000*i+750+shift+(local.get(i,0) if local else 0)
            if a <= t < b:
                lane[i] = 1
    return bytes(lane)


def nominal(lines, level=.25):
    return tuple(tuple(h.raw_ranges(line,level)) for line in lines)


def insert(ranges,lane,mid,width):
    """Invert one constant segment of the delivered D waveform."""
    a,b = D(mid)-D(width)/2,D(mid)+D(width)/2
    edited = []
    for up,down in ranges[lane]:
        if up<a<b<down:
            edited.extend(((up,a),(b,down)))
            break
        require(down<a or up>b, 'injection overlap')
        edited.append((up,down))
    else:
        edited.append((a,b))
        return (*ranges[:lane],tuple(sorted(edited)),*ranges[lane+1:])
    edited.extend(ranges[lane][len(edited)-1:])
    return (*ranges[:lane],tuple(edited),*ranges[lane+1:])


def observe(ranges,n,phase=16,offset=0,stamp_error=0):
    """J sees only D. Both measurements use the same constant phase."""
    require(abs(phase)<=16 and abs(offset)<=5 and abs(stamp_error)<=5,'J profile')
    rows = tuple((i,phase,0,1000,False) for i in range(len(z.marks(n))))
    edges, levels = [], []
    for lane in ranges:
        levels.append(sample(lane,n,phase+offset))
        bank = []
        for k,(t,pol) in enumerate(qualify(lane,z.duration(n))):
            stamp = D(t)+40+phase+stamp_error-40
            bank.append((k,10*int((stamp/10).to_integral_value(rounding=ROUND_HALF_UP)),pol))
        edges.append(tuple(bank))
    packet = h.seal(n,tuple(edges),rows)
    # SW73 supplies two indexed FIFO readbacks and comparison against original.
    packet['level'] = tuple(g.transport.transfer(levels))
    return packet


def reconstruct(lane,n):
    require(type(lane) is tuple and len(lane)<=h.LIMIT and len(lane)%2==0,'J capacity')
    bits = bytearray(80*n+60)
    last = -1
    for k,row in enumerate(lane):
        require(type(row) is tuple and len(row)==3 and
                all(type(x) is int for x in row),'J format')
        index,t,pol = row
        require(index==k and pol==1-k%2 and last<t<z.duration(n) and t%10==0,'J order')
        cut = (t-750)//1000+1
        for i in (cut-1,cut):
            if 0<=i<len(bits):
                require(abs(t-(1000*i+750))>120,'J window')
        if pol:
            start = cut
        else:
            bits[start:cut] = bytes([1])*(cut-start)
        last = t
    return bytes(bits)


def audit(n,j):
    require(j['log']==h.PROTOCOL and j['alarm'] is False,'J interlock')
    require(z.accepted(n,j['rows']),'J reference')
    require(j['barrier']>=z.duration(n)+z.WAIT and 0<=j['max_ack']<=z.WAIT,'J deadline')
    edges = j['original']
    require(type(edges) is tuple and len(edges)==5 and j['first']==j['second']==edges,
            'J custody')
    require(tuple(map(len,edges))==j['counts'],'J counts')
    levels = tuple(reconstruct(lane,n) for lane in edges)
    require(levels==j['level'],'J disagreement')
    return levels


def read(run,n,other,banks,rows,r,j,aborts=None):
    # Whole-series interlock before the unchanged H and SW16 path.
    levels = audit(n,j)
    require(levels==banks[0],'J/P')
    return h.read(run,n,other,banks,rows,r,aborts)


def controls():
    lines = e.old.lines(1,[],[5])
    raw = e.acquire(1,lines)
    ranges = nominal(lines)
    j = observe(ranges,1)
    args = (1,1,raw[:6]+raw[7:],g.capture(raw[6],raw[6]),h.zero(1),h.seal(1,h.observe(lines)))
    assert read(*args,j)==['loss']
    veto = {}
    for name,value in dict(alarm=True,log=h.PROTOCOL[:2]+('reset',),rows=j['rows'][:-1],
                           max_ack=z.WAIT+1,barrier=j['barrier']-1,counts=(),first=(),level=()).items():
        result = h.outcome(read,*args,{**j,name:value})
        assert isinstance(result,str) and result.startswith('J ')
        veto[name]=result
    assert read(*args,{**j,'max_ack':z.WAIT})==['loss']
    for fault in ('swap','loss','repeat','flip','export'):
        v = h.outcome(lambda:g.transport.run(j['level'],fault=(fault,4)))
        assert isinstance(v,str)
        veto[fault]=v
    grid = {}
    for delta in (-130,-120,-110,0,110,120,130):
        r = h.outcome(reconstruct,((0,25750+delta,1),(1,28100,0)),1)
        assert (r=='J window')==(abs(delta)<=120)
        grid[delta]=r if isinstance(r,str) else 'clear'
    for lane in [((0,400,1),),((0,400,0),(1,500,1)),((0,400,1),(1,400,0)),
                 ((0,400,1),(2,500,0)),((0,401,1),(1,500,0))]:
        assert isinstance(h.outcome(reconstruct,lane,1),str)
    widths = {}
    for width in (1,20,31,33,39,40,41,200):
        checks = []
        for i in (23,26):
            changed = insert(ranges,0,750+1000*i,width)
            packet = observe(changed,1)
            checks.append(h.outcome(read,*args,packet))
        expected = ['loss'] if width<32 else 'J disagreement' if width<40 else 'J window'
        assert checks==[expected]*2
        widths[width]=checks
    bursts = list(qualify([(100,300),(320,600),(640,680),(719,750),(800,810)],900))
    assert bursts==[(100,1),(600,0),(640,1),(750,0)]
    assert h.outcome(lambda:list(qualify([(100,200)],239)))=='J open'
    return dict(windows=grid,protocol=veto,burst=bursts,high_low=widths)


if __name__=='__main__':
    print(json.dumps(controls(),sort_keys=True,indent=2))
