"""SW154 extends #715 serien144.py. One full run per common transfer function."""
import sys
import json
from pathlib import Path
from decimal import Decimal as D

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE.parent/'sw141_sw150_v1_0'))
from serien144 import (N,b,w,h,cell,e,first_register,digest,deliver,sense,seal,
                       verdict,streams_from_intervals,NAMES,absolute,inspect,
                       charge,pending,PULSES)
from waechter153 import mount,seal_w,read_w,actions as combine,response


def normal_w(ranges,n=N):
    lanes=[]
    for row in ranges:
        flags=bytearray([2])*(80*n+60)
        for a,z in row:
            for t in (a,z):
                assert abs((t-750)-1000*round((t-750)/1000))>=100
            assert z-a>200
            lo,hi=int((a-750)//1000)+1,int((z-750)//1000)+1
            flags[lo:hi]=bytes([1])*(hi-lo)
        lanes.append(bytes(flags))
    return lanes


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
    m=absolute(epoch,bank)
    assert inspect(epoch,m,old[5][0],N)
    assert not inspect(epoch,m[:-1],old[5][0],N)
    for fields in [dict(alarm=True),dict(times=(-100,211,350,600)),dict(epoch='old')]:
        bad=(m[0][0]._replace(**fields),)+m[0][1:]
        assert not inspect(epoch,(bad,)*3,old[5][0],N)
    wl=normal_w(ranges)
    ref_w=seal_w(epoch,wl)
    wr=read_w(epoch,ref_w,old[5][0],N)
    assert wr=='allow'
    good=cell.read(*old)
    labels=b.deck.reveal(run,bound,key)
    stats=e.old.statistik.score(labels,good)
    assert stats['pass'] is positive and len(good)==N
    ref=json.loads((HERE.parent/'sw111_sw120_v1_0/serien114.json').read_bytes())
    base=next(x for x in ref if x['run']==run and x['all5']==control)
    assert digest(old[5][0])==base['P_sha256']
    assert {k:z['bound_numerator'] for k,z in stats['arms'].items()}==base['bounds']
    result=dict(run=run,all5=control,decision=stats['pass'],ids=N,read=v,bounds=base['bounds'])
    result['protection']=combine(v['VLF']=='allow' and inspect(epoch,m,old[5][0],N),wr)
    if not control:
        return result
    cases=[]
    for i in (23,26):
        t=1000*i+750
        start,end=ranges[0][0]
        assert start-2000<t<end and min(abs(start-t),abs(end-t))>1400
        for width,offset,model in ([(a,b,'RC') for a,b in PULSES]+
                                   [(a,'0','triangle') for a in ('0.125','0.0625','0.000001')]):
            left,right=D(offset)-D(width)/2,D(offset)+D(width)/2
            alt=w.insert(ranges,0,D(t)+D(offset),D(width))
            actual=first_register(alt)
            errors=[j for j,(x,y) in enumerate(zip(q[0],actual[0])) if x!=y]
            assert errors==([i] if left<0<right else []) and actual[1:]==q[1:]
            obs=acquire(alt,actual,[(0,i,'invert',0)] if errors else [])
            assert old==obs
            # All other windows are on the same established plateaus.
            initial=int(start<t<end)
            if model=='RC':
                codes,analog=sense(initial,[float(left),float(right)])
            else:
                # Target crossings at ±h/3. Plateau formula has negligible
                # residual (<2^-1300) at the two indices, see SW142.
                half=1.5*float(width)
                area=.75*half
                assert area/8+.02<.25 and area/32+.01<1/16
                codes=(initial,charge(initial+(1-2*initial)*area/32),
                       pending(initial,[float(left),float(right)],0,3))
                analog=dict(absolute_upper_ps=area,half_support_ps=half)
            if model=='RC':
                assert abs((8*analog[2])%1-.5)>.001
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
            mr=absolute(epoch,changed)
            ma=inspect(epoch,mr,obs[5][0],N)
            assert ma==(mr==m)==(codes[1]==8*initial)
            joint=ma and equal['VLF']
            fc,dt=response(initial,model,float(width),float(offset))
            lanes=list(wl)
            lane=bytearray(lanes[0])
            lane[i]=fc
            lanes[0]=bytes(lane)
            wp=seal_w(epoch,lanes)
            decision=read_w(epoch,wp,obs[5][0],N)
            assert (decision=='allow')==(wp==ref_w)
            final=combine(joint,decision)
            for name,status in final.items():
                same_view=(obs==old and mr==m and normal==record
                           and (name in ('Rs','Cs') or wp==ref_w))
                assert (status=='allow')==same_view
            assert not any(x=='allow' for x in final.values()) or any(equal.values())
            # Also reproduce legacy readings for channels that would allow in isolation.
            if any(equal.values()):
                answers=cell.read(*obs)
                assert answers==good and e.old.statistik.score(labels,answers)==stats
            cases.append(dict(i=i,model=model,M_equal=ma,joint_release=joint,width=width,offset=offset,D=actual[0][i],P=obs[5][0][0][i],
                codes=codes,analog=analog,old_equal=True,visible_equal=equal,actions=actions,
                identical_outcomes_if_allowed=N if any(equal.values()) else None,
                W_flags=fc,W_durations=dt,W_records_equal=wp==ref_w,protection=final,
                released_ids={k:N if x=='allow' else 0 for k,x in final.items()}))
            del wp,lanes,lane
            del obs,record,changed
    result['cases']=cases
    return result


if __name__=='__main__':
    control=test(*b.PLAN[0],control=True)
    print(json.dumps(dict(mounts=mount(),groups=[control]+[test(*p) for p in b.PLAN]),
                     sort_keys=True,indent=2))
