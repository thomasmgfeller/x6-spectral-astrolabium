"""SW104. Replay SW85, SW95 and earlier controls at the I terminal."""
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import waechter103 as w
from waechter103 import g,h,e
import pruefung94 as prior


def trial(raw,banks,r,j,n=1):
    return h.outcome(w.read,1,n,raw[:6]+raw[7:],banks,h.zero(n),r,j)


def sw95():
    data = json.loads((h.HERE/'kritik94.json').read_bytes())['sweep']
    rows = []
    for s,mv in data['local_matches_ps_mV']:
        old = prior.internal(s,mv)
        lines = e.old.lines(1,[],[s/1000])
        raw = e.acquire(1,lines)
        ranges = w.nominal(lines,mv/1000)
        p = (w.sample(ranges[0],1,local={27:4}),*raw[6][1:])
        q = (w.sample(ranges[0],1),*raw[6][1:])
        banks = g.capture(p,q,(0,27))
        assert p!=q==raw[6] and banks==(q,q)
        r = h.seal(1,h.observe(lines,error=lambda _:16),((0,16,0,1000,False),(1,16,0,1000,False)))
        assert h.attempt(raw,banks,r)==old['results']['hold']==['loss']
        v = trial(raw,banks,r,w.observe(ranges,1))
        clean = trial(raw,banks,r,w.observe(w.nominal(lines),1))
        assert v=='J window' and clean==['loss']
        rows.append([s,mv,v,clean[0]])
    return rows


def sw85():
    rows = []
    for s,i,d,*_ in prior.sw85():
        lines = e.old.lines(1,[],[s/1000])
        raw = e.acquire(1,lines)
        q = raw[6]
        a = w.nominal(lines)
        p = (w.sample(a[0],1,local={i:d}),*q[1:])
        banks = g.capture(p,q,(0,i))
        assert p!=q and banks==(q,q)
        j = w.observe(a,1)
        r = h.seal(1,h.observe(lines))
        v = trial(raw,banks,r,j)
        assert v==trial(raw,(q,q),r,j)=='J window'
        rows.append([s,i,d,v])
    return rows


def earlier():
    table = {}
    for name in prior.earlier():
        ts = json.loads(name)
        n = 2 if max(ts)>80 else 1
        def make(times):
            if ts[0]>30:
                return e.old.lines(n,[(t,0) for t in times])
            return e.old.lines(n,[],times)
        lines,lone = make(ts),make(ts[:1])
        raw,one = e.acquire(n,lines),e.acquire(n,lone)
        r = h.seal(n,h.observe(lines,n))
        table[name]={}
        for rep in ('','AB','ABC'):
            data = e.replace(raw,one,rep)
            j = w.observe(w.nominal(lone if 'C' in rep else lines),n)
            v = trial(data,g.capture(data[6],data[6]),r,j,n)
            assert isinstance(v,str)
            table[name][rep or 'none']=v
    return table


def controls():
    rows = []
    lines = e.old.lines(1,[(35,0)],[5])
    for c,level,sign,_ in prior.intact():
        raw = e.acquire(1,lines,cq=c,delta=sign*.027)
        phase = -sign*16
        reports = tuple((i,phase,0,1000,False) for i in range(2))
        r = h.seal(1,h.observe(lines,level=level,error=lambda _:phase-sign*5),reports)
        j = w.observe(w.nominal(lines,c),1,phase,-sign*5,-sign*5)
        other = (*raw[:6],raw[7],e.monitor(1,marks=(-phase,-phase)))
        cr = tuple((i,-phase,0,1000,False) for i in range(2))
        v = w.read(1,1,other,g.capture(raw[6],raw[6]),cr,r,j)
        assert v==['+']
        rows.append([c,level,sign,v[0]])
    return rows


def short():
    lines = e.old.lines(1,[],[5])
    raw = e.acquire(1,lines)
    r = h.seal(1,h.observe(lines))
    a = w.nominal(lines)
    j0 = w.observe(a,1)
    q = raw[6]
    result = {}
    for i in (23,26):
        d = w.insert(a,0,1000*i+750,20)
        p = (w.sample(d[0],1),*q[1:])
        j = w.observe(d,1)
        assert j==j0 and p!=q
        assert [t-20000 for _,t,_ in j['original'][0]]==[5210,8200]
        banks = g.capture(p,q,(0,i))
        assert banks==g.capture(p,p,(0,i),(0,i))==(q,q)
        veto = trial(raw,g.capture(p,q),r,j)
        centered = trial(raw,banks,r,w.observe(d,1,0))
        accepted = trial(raw,banks,r,j)
        assert (veto,centered,accepted)==('J/P','J disagreement',['loss'])
        # Independent failure of J on top of C is an external control.
        long = w.insert(a,0,1000*i+750,200)
        assert trial(raw,banks,r,w.observe(long,1))=='J window'
        assert trial(raw,banks,r,j0)==accepted
        result[i]=dict(D=p[0][i],P=q[0][i],no_hold=veto,aligned_J=centered,
                       held=accepted,common_hold=accepted,outside_CJ_200=accepted)
    return result


if __name__=='__main__':
    print(json.dumps(dict(sw85=sw85(),sw95=sw95(),earlier=earlier(),
                          intact=controls(),short=short()),sort_keys=True,indent=2))
