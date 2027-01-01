"""Compare full SW111 records plus the new bank before SW16 scoring."""
import sys
import json
from pathlib import Path
from decimal import Decimal as D

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE.parent/'sw111_sw120_v1_0'))
from serien114 import N,b,w,h,cell,e,first_register,digest,deliver
from melder133 import sense,seal,verdict,streams_from_intervals,NAMES

PULSES = (('20','0'), ('2','0'), ('0.000001','0'), ('0.5','-0.5'), ('0.5','0'))


def test(run,profile,positive,control=False):
    key=b.deck.key_for(run)
    bound=b.deck.pack(run,key)
    wave,_=b.deck.fixture(run,profile,key)
    lines,aborts=b.drive(wave)
    if control:
        lines=(tuple(80*i+5 for i in range(N)),*lines[1:])
        assert not any(aborts) and min(y-x-3 for row in lines for x,y in zip(row,row[1:]))==47
    epoch=(run,'all5' if control else 'public')
    ranges=w.nominal(lines)
    raw=e.acquire(N,lines)
    q=raw[6]
    r=h.seal(N,h.observe(lines,N))
    rows=h.zero(N)
    def acquire(signal,d,edits):
        packet,banks=deliver(epoch,d,q,edits)
        return (epoch,packet,run,N,raw[:6]+raw[7:],banks,rows,r,w.observe(signal,N),aborts)

    bank=streams_from_intervals(ranges,N)
    normal=seal(epoch,bank)
    old=acquire(ranges,first_register(ranges),())
    v=verdict(epoch,normal,old[5][0],N)
    assert all(x=='allow' for x in v.values())
    good=cell.read(*old)
    labels=b.deck.reveal(run,bound,key)
    stats=e.old.statistik.score(labels,good)
    assert stats['pass'] is positive and len(good)==N
    ref=json.loads((HERE.parent/'sw111_sw120_v1_0/serien114.json').read_bytes())
    base=next(x for x in ref if x['run']==run and x['all5']==control)
    assert digest(old[5][0])==base['P_sha256']
    assert {k:z['bound_numerator'] for k,z in stats['arms'].items()}==base['bounds']
    result=dict(run=run,all5=control,decision=stats['pass'],ids=N,read=v,bounds=base['bounds'])
    if not control:
        return result
    cases=[]
    for i in (23,26):
        t=1000*i+750
        start,end=ranges[0][0]
        assert start-2000<t<end and min(abs(start-t),abs(end-t))>1400
        for width,offset in PULSES:
            left,right=D(offset)-D(width)/2,D(offset)+D(width)/2
            alt=w.insert(ranges,0,D(t)+D(offset),D(width))
            actual=first_register(alt)
            errors=[j for j,(x,y) in enumerate(zip(q[0],actual[0])) if x!=y]
            assert errors==([i] if left<0<right else []) and actual[1:]==q[1:]
            obs=acquire(alt,actual,[(0,i,'invert',0)] if errors else [])
            assert old==obs
            # All other windows are on the same established plateaus.
            codes,analog=sense(int(start<t<end),[float(left),float(right)])
            changed={s:list(lanes) for s,lanes in bank.items()}
            for s,c in zip('VLF',codes):
                lane=bytearray(changed[s][0])
                lane[i]=c
                changed[s][0]=bytes(lane)
            record=seal(epoch,changed)
            actions=verdict(epoch,record,obs[5][0],N)
            equal={name:all(tuple(f for f in x if f.sensor in name)==tuple(f for f in y if f.sensor in name)
                            for x,y in zip(normal,record)) for name in NAMES}
            assert all(equal[k]==(v=='allow') for k,v in actions.items())
            # Common downstream evaluation for all admitting candidates only.
            if any(equal.values()):
                answers=cell.read(*obs)
                assert answers==good and e.old.statistik.score(labels,answers)==stats
            cases.append(dict(i=i,width=width,offset=offset,D=actual[0][i],P=obs[5][0][0][i],
                codes=codes,analog=analog,old_equal=True,visible_equal=equal,actions=actions,
                identical_outcomes_if_allowed=N if any(equal.values()) else None))
            del obs,record,changed
    result['cases']=cases
    return result


if __name__=='__main__':
    control=test(*b.PLAN[0],control=True)
    print(json.dumps([control]+[test(*p) for p in b.PLAN],sort_keys=True,indent=2))
