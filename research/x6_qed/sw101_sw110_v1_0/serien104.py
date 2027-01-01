"""SW104. Public SW69 vectors plus an all-5 ns mandatory control and its twin."""
from hashlib import sha256
import sys
from pathlib import Path
import json

sys.path.insert(0,str(Path(__file__).resolve().parent))
import waechter103 as w
from waechter103 import e,g,h
import blind69 as b

N = b.N


def digest(lanes):
    return sha256(b''.join(lanes)).hexdigest()


def first_register(ranges):
    return tuple(w.sample(lane,N) for lane in ranges)


def capture(lines,raw,aborts,ranges,hp=None,hq=None,common=False):
    # P-only fault after fanout unless explicitly requesting common drive.
    p = first_register(ranges)
    q = p if common else raw[6]
    return p,(raw[:6]+raw[7:],g.capture(p,q,hp,hq),h.zero(N),
              h.seal(N,h.observe(lines,N)),w.observe(ranges,N),aborts)


def compare(run,lines,raw,aborts,ranges,base,values,labels,stats):
    cases = {}
    for index in (26,23):
        changed = w.insert(ranges,0,1000*index+750,20)
        p,observed = capture(lines,raw,aborts,changed,(0,index))
        # Equality includes every field passed to the terminal reader.
        assert observed==base and p[0][index]!=base[1][0][0][index]
        assert p[1:]==base[1][0][1:] and sum(x!=y for x,y in zip(p[0],base[1][0][0]))==1
        decoded = w.read(run,N,*observed)
        assert decoded==values and e.old.statistik.score(labels,decoded)==stats
        cases[index] = dict(actual=p[0][index],stored=base[1][0][0][index],
                            before_hold_sha256=digest(p),equal_records=True,
                            equal_outcomes=len(decoded),SW16=stats['pass'])
    return cases


def test(run,profile,required,control=False):
    key = b.deck.key_for(run)
    sealed = b.deck.pack(run,key)
    wave,truth = b.deck.fixture(run,profile,key)
    lines,aborts = b.drive(wave)
    if control:
        assert run==6901 and lines[0][b.J]==80*b.J+4.25
        lines = (tuple(80*i+5 for i in range(N)),*lines[1:])
        assert all(t%10==5 for lane in lines for t in lane)
        assert not any(aborts)
    gaps = [min(y-x-3 for x,y in zip(lane,lane[1:])) for lane in lines]
    if control:
        assert min(gaps)>=20
    raw = e.acquire(N,lines)
    ranges = w.nominal(lines)
    p,base = capture(lines,raw,aborts,ranges)
    values = w.read(run,N,*base)
    labels = b.deck.reveal(run,sealed,key)
    stats = e.old.statistik.score(labels,values)
    bounds,decision = b.bounds(labels,truth)
    assert p==raw[6] and len(values)==N and list(values)==list(truth)
    assert decision is required is stats['pass']
    assert bounds=={a:x['bound_numerator'] for a,x in stats['arms'].items()}
    tests = {}
    if control:
        tests = compare(run,lines,raw,aborts,ranges,base,values,labels,stats)
    elif run==6901:
        changed = w.insert(ranges,0,26750,200)
        p0,args = capture(lines,raw,aborts,changed,(0,26),(0,26),True)
        assert p0[0][26]==0 and args[1]==base[1]
        assert h.read(run,N,*args[:4],aborts)==values
        tests['SW95'] = h.outcome(w.read,run,N,*args)
        assert tests['SW95']=='J window'
        for tag,hq in [('P25',None),('both25',(0,25))]:
            banks = g.capture(p,p,(0,25),hq)
            tests[tag] = h.outcome(w.read,run,N,base[0],banks,*base[2:])
            assert tests[tag]=='J/P'
        j=b.J
        pair=((*lines[0][:j+1],80*j+7.45,*lines[0][j+1:]),*lines[1:])
        replaced=e.replace(e.acquire(N,pair),raw,'AB')
        _,args=capture(pair,replaced,aborts,w.nominal(pair))
        tests['AB_25824']=h.outcome(w.read,run,N,*args)
        assert isinstance(tests['AB_25824'],str)
    return dict(run=run,profile=profile,all_5ns_control=control,ids=len(values),
                quiet_ns=gaps,stored_sha256=digest(p),bits_per_bank=sum(map(len,p)),
                bounds=bounds,SW16=decision,controls=tests,
                J_edges=base[4]['counts'],J_phase_ps=16)


if __name__=='__main__':
    print(json.dumps([test(*r) for r in b.PLAN]+[test(*b.PLAN[0],control=True)],
                     sort_keys=True,indent=2))
