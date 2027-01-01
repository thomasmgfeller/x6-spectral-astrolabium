"""H211. Replay the full inherited voltage reader and add endpoint reports.
Uniform intervals are run-length encoded. No truth labels in endpoint().
"""
import json
import sys
from pathlib import Path
from typing import NamedTuple

OLD=Path(__file__).resolve().parent.parent/'sw201_sw210_v1_0'
sys.path.insert(0,str(OLD))
import serien204 as v

class Segment(NamedTuple):
    count:int
    edges:tuple=((-500,500),)
    continuous:bool=True
    sticky:bool=False
    bound:bool=True

def endpoint(epoch, records):
    if len(records)!=3 or records[0]!=records[1] or records[0]!=records[2]:
        return False
    if len(records[0])!=5:
        return False
    for lane,(label,index,runs) in enumerate(records[0]):
        if label!=epoch or index!=lane or sum(r.count for r in runs)!=80*v.N+60:
            return False
        for r in runs:
            if (r.count<=0 or len(r.edges)!=1 or not r.continuous or r.sticky
                    or not r.bound or len(r.edges[0])!=2):
                return False
            a,b=r.edges[0]
            if not (-560<=a<=-440 and 440<=b<=560):
                return False
    return True

def capture(epoch,change=None,i=23):
    n=80*v.N+60
    lanes=[(epoch,k,(Segment(n),)) for k in range(5)]
    if change is not None:
        lanes[0]=(epoch,0,(Segment(i),Segment(1,**change),Segment(n-i-1)))
    return (tuple(lanes),)*3

def main():
    rows=json.loads((v.BASE/'serien184.json').read_bytes())
    out=[]
    for row,plan in zip(rows,[v.b.PLAN[0],*v.b.PLAN],strict=True):
        # Full nominal comparisons first. Same D plateaus at code resolution.
        intact=v.run({k:t for k,t in row.items() if k!='cases'},plan)
        e=intact['epoch']
        rec=capture(e)
        assert row['ids']==36000 and 'C' in row['clear'] and endpoint(e,rec)
        assert not endpoint(e,rec[:2]) and not endpoint(e,rec[:2]+((),))
        tests=[dict(edges=()),dict(edges=((-560,),)),dict(edges=((-500,561),)),
               dict(edges=((-561,500),)),dict(edges=((-500,0),(1,500))),
               dict(continuous=False),dict(sticky=True),dict(bound=False)]
        assert not any(endpoint(e,capture(e,t)) for t in tests)
        for edges in [((-560,440),),((-440,560),)]:
            assert endpoint(e,capture(e,dict(edges=edges)))
        out.append(dict(**intact,endpoint_clear=True,negative_tests=len(tests)+2))
    if '--controls' not in sys.argv:
        full=v.run(rows[0],v.b.PLAN[0])
        assert full['code_sha256']==out[0]['code_sha256']
        for case in full['cases']:
            # Local source at D, no connection to the independent switch probe.
            # At the nominal times all injected supports fit in the open interval.
            bound=max(abs(c)+d for c,h,d,p in v.u.pulses(case['profile']))
            assert bound<.5
            e=full['epoch']
            ok=endpoint(e,capture(e))
            assert ok and case['ids'] in (0,36000)
            assert case['wrong_bit_released']==(case['ids']==36000 and case['SW16'] is True)
            out[0]['cases'].append(dict(**case,support_radius_ps=bound,endpoint_clear=ok))
        assert len(out[0]['cases'])==16
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=='__main__':
    main()
