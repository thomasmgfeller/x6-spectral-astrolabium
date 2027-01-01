"""SW94 full-series regressions. Public stimuli (not a new blind trial)."""
from hashlib import sha256
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import fenster93 as h
from fenster93 import e, z, g
import system84 as prev
import blind69 as b

N = b.N


def phase(t):
    """Negative of SW82 phase in ps at the actual R confirmation, local -5 ps."""
    j, x = divmod(t, z.STEP)
    width = min(z.STEP,z.duration(N)-int(j)*z.STEP)
    return -min((16 if j==0 else 22)+x/z.U,22+(width-x)/z.U)-5


def test(run,profile,expected):
    key = b.deck.key_for(run)
    packed = b.deck.pack(run,key)
    wave,truth = b.deck.fixture(run,profile,key)
    lines,aborts = b.drive(wave)
    raw = e.acquire(N,lines)
    p,q = prev.simulate(lines,1), prev.simulate(lines,-1)
    banks = g.capture(p,q)
    reports = z.reports(N)
    marks = tuple(int(reports[k][1]) for k in [0,-1])
    other = (*raw[:6],raw[7],e.monitor(N,marks=marks))
    rrows = tuple((i,-x,d,v,r) for i,x,d,v,r in reports)
    rbank = h.observe(lines,N,error=phase)
    packet = h.seal(N,rbank,rrows)
    values = h.read(run,N,other,banks,reports,packet,aborts)
    # Only the test harness below reads the label map and simulated truth.
    labels = b.deck.reveal(run,packed,key)
    stats = e.old.statistik.score(labels,values)
    bounds, verdict = b.bounds(labels,truth)
    assert bounds == {k:v['bound_numerator'] for k,v in stats['arms'].items()}
    assert verdict is stats['pass'] is expected
    assert len(values)==N and list(values)==list(truth)
    assert banks[0]==p==q==raw[6]==b.predict_c(wave)
    tests = {}
    if run==6901:
        other0 = raw[:6]+raw[7:]
        zero = h.zero(N)
        rp = h.seal(N,h.observe(lines,N))
        for tag,hp,hq in [('P25',(0,25),None),('both25',(0,25),(0,25))]:
            wrong = g.capture(p,q,hp,hq)
            tests[tag] = h.outcome(h.read,run,N,other0,wrong,zero,rp,aborts)
        assert tests=={'P25':'P/Q','both25':'R level'}
        # Same C branch briefly drives its comparator output low during a
        # missed capture at both first registers. R senses the unchanged node.
        assert p[0][25:28]==bytes([1,1,1])
        dip = (p[0][:26]+bytes([0])+p[0][27:],*p[1:])
        hidden = g.capture(dip,dip,(0,26),(0,26))
        assert hidden==banks and hidden[0][0][26]!=dip[0][26]
        baseline = h.read(run,N,other0,banks,zero,rp,aborts)
        fault = h.read(run,N,other0,hidden,zero,rp,aborts)
        assert baseline==fault==values
        assert e.old.statistik.score(labels,fault)==stats
        tests['C_internal_26'] = dict(actual_P=0, stored_P=1, equal_ids=len(fault),
                                      SW16=stats['pass'],equal_records=True)
        # G's SW84 variant: first pulse starts at 4.56 ns, skew only at 24.
        alt = ((4.56,*lines[0][1:]),*lines[1:])
        changed = e.acquire(N,alt)
        cq = changed[6]
        cp = (g.sample(4.56,24,4)[:80]+cq[0][80:],*cq[1:])
        assert cp[0][24]==1 and cq[0][24]==0
        held = g.capture(cp,cq,(0,24))
        assert held==(cq,cq)
        new = h.seal(N,h.observe(alt,N))
        for name,data in [('P24',held),('intact24',(cq,cq))]:
            tests[name] = h.outcome(h.read,run,N,changed[:6]+changed[7:],data,zero,new,aborts)
            assert tests[name]=='R window'
        # Historical double START in ID 25824 with common A/B replacement.
        j = b.J
        starts = (*lines[0][:j+1],80*j+7.45,*lines[0][j+1:])
        pair = (starts,*lines[1:])
        replaced = e.replace(e.acquire(N,pair),raw,'AB')
        both = g.capture(replaced[6],replaced[6])
        tests['AB_25824'] = h.outcome(h.read,run,N,replaced[:6]+replaced[7:],
                                       both,zero,h.seal(N,h.observe(pair,N)),aborts)
        assert isinstance(tests['AB_25824'],str)
    return dict(run=run,profile=profile,ids=len(values),SW16=verdict,bounds=bounds,
                markers_per_clock=len(reports),bits_per_bank=sum(map(len,p)),
                P_sha256=sha256(b''.join(p)).hexdigest(),controls=tests,
                edge_count=list(map(len,rbank)),
                min_report_distance_ps=min(500-abs((t-750)%1000-500)
                                           for lane in rbank for _,t,_ in lane))


if __name__=='__main__':
    print(json.dumps([test(*args) for args in b.PLAN],indent=2,sort_keys=True))
