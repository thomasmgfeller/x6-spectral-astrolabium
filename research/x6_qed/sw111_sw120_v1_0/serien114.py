"""Whole-series tests for SW114. Observations enter the terminal before labels."""
from pathlib import Path
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import zelle113 as cell
from zelle113 import e,g,w,h
from serien104 import b,N,digest,first_register


def deliver(epoch,p,q,edits=()):
    record=cell.collect(epoch,p,edits)
    out=cell.handover(record)
    return cell.seal(N,record),g.capture(out,q)


def twins(epoch,ranges,p,q,packet,base,expected,labels,stats):
    results={}
    for i in (23,26):
        changed=w.insert(ranges,0,1000*i+750,20)
        d=first_register(changed)
        assert d[0][i]!=p[0][i]==p[0][i-1] and d[1:]==p[1:]
        assert sum(x!=y for x,y in zip(d[0],p[0]))==1
        veto={}
        for mode in ('held','skip'):
            # A missing write produces no decodable new bit. Inspect before transfer.
            stalled=cell.collect(epoch,d,[(0,i,mode,0)])
            veto[mode]=h.outcome(cell.inspect,epoch,N,cell.seal(N,stalled))
        assert veto==dict(held='E not empty',skip='E transition')
        j=w.observe(changed,N)
        assert j==base[5]
        bad,banks=deliver(epoch,d,q,[(0,i,'invert',0)])
        observed=(base[0],base[1],banks,base[3],base[4],j,base[6])
        # Compare records including E original, both exports, counters and alarms.
        assert bad==packet and observed==base
        outcomes=cell.read(epoch,bad,observed[0],N,*observed[1:])
        assert outcomes==expected and e.old.statistik.score(labels,outcomes)==stats
        results[i]=dict(actual=d[0][i],stored=banks[0][0][i],
                        code=bad['original'][0][p[0][i]].copied,
                        input_sha256=digest(d),equal_E=True,equal_all=True,
                        equal_SW16=True,ids=len(outcomes),B=veto)
    return results


def test(run,profile,expected,control=False):
    epoch=(run,'all5' if control else 'public')
    key=b.deck.key_for(run)
    sealed=b.deck.pack(run,key)
    wave,truth=b.deck.fixture(run,profile,key)
    lines,aborts=b.drive(wave)
    if control:
        assert run==6901 and lines[0][b.J]==80*b.J+4.25
        lines=(tuple(80*i+5 for i in range(N)),*lines[1:])
        assert all(t%10==5 for lane in lines for t in lane) and not any(aborts)
    quiet=[min(y-x-3 for x,y in zip(lane,lane[1:])) for lane in lines]
    if control:
        assert min(quiet)>=20
    raw=e.acquire(N,lines)
    ranges=w.nominal(lines)
    p=first_register(ranges)
    q=raw[6]
    packet,banks=deliver(epoch,p,q)
    r=h.seal(N,h.observe(lines,N))
    j=w.observe(ranges,N)
    base=(run,N,raw[:6]+raw[7:],banks,h.zero(N),r,j,aborts)
    values=cell.read(epoch,packet,*base)
    labels=b.deck.reveal(run,sealed,key)
    stats=e.old.statistik.score(labels,values)
    bounds,decision=b.bounds(labels,truth)
    assert p==q and len(values)==N and list(values)==list(truth)
    assert decision is expected is stats['pass']
    assert bounds=={a:x['bound_numerator'] for a,x in stats['arms'].items()}
    controls={}
    if control:
        # Pass N separately only to read(), not as a potentially mutable record.
        controls=twins(epoch,ranges,p,q,packet,(run,base[2],banks,*base[4:]),values,labels,stats)
    elif run==6901:
        for name,hq in [('P25',None),('both25',(0,25))]:
            wrong=g.capture(p,q,(0,25),hq)
            controls[name]=h.outcome(cell.read,epoch,packet,*base[:3],wrong,*base[4:])
            assert controls[name]=='E/P'
        changed=w.insert(ranges,0,26750,200)
        d=first_register(changed)
        # Old common hold in both paths. Imitate a fresh false rail word in P.
        bad=cell.seal(N,cell.collect(epoch,d,[(0,26,'invert',0)]))
        both=g.capture(cell.handover(bad['original']),d,None,(0,26))
        assert both==banks and packet==bad
        controls['SW95']=h.outcome(cell.read,epoch,bad,*base[:3],both,base[4],r,
                                    w.observe(changed,N),aborts)
        assert controls['SW95']=='J window'
        k=b.J
        pair=((*lines[0][:k+1],80*k+7.45,*lines[0][k+1:]),*lines[1:])
        other=e.replace(e.acquire(N,pair),raw,'AB')
        pair_d=w.nominal(pair)
        pair_e,pair_banks=deliver(epoch,first_register(pair_d),other[6])
        controls['AB_25824']=h.outcome(cell.read,epoch,pair_e,run,N,other[:6]+other[7:],
                                        pair_banks,base[4],h.seal(N,h.observe(pair,N)),
                                        w.observe(pair_d,N),aborts)
        assert isinstance(controls['AB_25824'],str)
    return dict(run=run,all5=control,ids=len(values),bits=sum(map(len,p)),
                E_counts=[len(row[3]) for row in packet['original'][1]],
                P_sha256=digest(p),quiet_ns=quiet,SW16=decision,bounds=bounds,
                controls=controls)


if __name__=='__main__':
    print(json.dumps([test(*r) for r in b.PLAN]+[test(*b.PLAN[0],control=True)],
                     sort_keys=True,indent=2))
