"""SW94: constructive faults, controls and full interlock, no hidden inputs to reader."""
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import fenster93 as h
from fenster93 import e,g,D


def sw85():
    cases = []
    src = json.loads((h.HERE.parent/'sw81_sw90_v1_0/scan84.json').read_bytes())
    for s,i,d,old in src:
        lines = e.old.lines(1,[],[s/1000])
        raw = e.acquire(1,lines)
        q = raw[6]
        p = (g.sample(s/1000,i,d),*q[1:])
        banks = g.capture(p,q,(0,i))
        assert banks==(q,q) and p!=q and g.attempt(raw,banks,h.zero(1))==old==['loss']
        packet = h.seal(1,h.observe(lines))
        bad,clean = [h.attempt(raw,test,packet) for test in [banks,(q,q)]]
        assert bad==clean=='R window'
        cases.append([s,i,d,bad,clean])
    return cases


def internal(s=4735,mv=467):
    # A faulty C threshold is not an intact SW61 tolerance. Use the continuous
    # voltage solver directly for this one broken branch. All other banks intact.
    lines = e.old.lines(1,[],[s/1000])
    raw = e.acquire(1,lines)
    rise,fall = next(e.above(lines[0],mv/1000))

    def channel(skew):
        return (bytes(rise <= D((i-20)*1000+750+(skew if i==27 else 0))/1000 < fall
                      for i in range(140)), *raw[6][1:])
    p,q = channel(4),channel(0)
    assert g.bits(p)=='0110' and q==raw[6] and g.bits(q)=='0111'
    banks = g.capture(p,q,(0,27))
    clean = g.capture(raw[6],raw[6])
    assert banks==clean and banks[0]!=p
    rows = tuple((k,16,0,1000,False) for k in range(2))
    observed = h.observe(lines,error=lambda _:16)
    packet = h.seal(1,observed,rows)
    verdicts = {tag:h.attempt(raw,data,packet) for tag,data in
                [('clean',clean),('hold',banks),('no_hold',g.capture(p,q))]}
    assert verdicts==dict(clean=['loss'],hold=['loss'],no_hold='P/Q')
    return dict(start_ps=s,fault_C_mV=mv,C_edges_ps=[str(t*1000) for t in (rise,fall)],
                P_in=g.bits(p),P_out=g.bits(banks[0]),Q_in=g.bits(q),index=27,
                R_ps_from_start=[t-20000 for _,t,_ in observed[0]],
                equal_banks=banks==clean,results=verdicts)


def earlier():
    cases = {}
    for times in ([4.25,7.45],[4.5,7.75],[4.5,7.65],[4.25,10.25],[4,7.187],
                  [4,7.188],[4,6],[5,8],[4.2,4.56,7.802],[4.2,4.56,7.803],
                  [34.25,37.45],[34,37.2],[37,43],[77,83]):
        n = 2 if max(times)>80 else 1
        data = times[0]>30

        def drive(ts):
            return e.old.lines(n,[(s,0) for s in ts]) if data else e.old.lines(n,[],ts)
        lines,one = drive(times),drive(times[:1])
        raw,lone = e.acquire(n,lines),e.acquire(n,one)
        packet = h.seal(n,h.observe(lines,n))
        readings = {}
        for fault in ('','AB','ABC'):
            other = e.replace(raw,lone,fault)
            banks = g.capture(other[6],other[6])
            readings[fault or 'none'] = h.attempt(other,banks,packet,n)
        assert all(isinstance(readings[k],str) for k in ('none','AB')), (times,readings)
        assert isinstance(readings['ABC'],str)
        if times==[4.25,7.45]:
            readings['outside_ABCR'] = h.attempt(lone,g.capture(lone[6],lone[6]),
                                                  h.seal(n,h.observe(one,n)),n)
            assert e.replace(raw,lone,'ABC')==lone and readings['outside_ABCR']==['loss']
        excursions = list(e.above(times,.25))
        cases[str(times)] = dict(R_edges=len(packet['original'][int(data)]),
                                 low_ps=[str((b[0]-a[1])*1000)
                                         for a,b in zip(excursions,excursions[1:])],
                                 veto=readings)
    return cases


def intact():
    lines = e.old.lines(1,[(35,0)],[5])
    results = []
    for c in (.225,.25,.275):
        for level in (.225,.25,.275):
            for sign in (-1,1):
                raw = e.acquire(1,lines,cq=c,delta=sign*.027)
                phase = -16*sign
                rows = [(i,phase,0,1000,False) for i in range(2)]
                rec = h.observe(lines,level=level,error=lambda _:phase-sign*5)
                other = (*raw[:6],raw[7],e.monitor(1,marks=(-phase,-phase)))
                crows = [(i,-phase,0,1000,False) for i in range(2)]
                v = h.read(1,1,other,g.capture(raw[6],raw[6]),crows,h.seal(1,rec,rows))
                assert v==['+'],v
                results.append([c,level,sign,v])
    return results


def sweep():
    refs = json.loads((h.HERE/'kritik94.json').read_bytes())
    return [[s,q,internal(s,q)['results']['hold']]
            for s,q in refs['sweep']['local_matches_ps_mV']]


if __name__=='__main__':
    print(json.dumps(dict(sw85=sw85(),sweep=sweep(),internal=internal(),earlier=earlier(),
                          isolated=intact()),indent=2,sort_keys=True))
