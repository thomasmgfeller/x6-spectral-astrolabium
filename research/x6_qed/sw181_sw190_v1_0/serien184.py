"""SW184. Extended #718 serien174.py for three additional charge readers."""
import json
from pathlib import Path
import sys
from decimal import Decimal as D
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import ladung183 as u
from richtung173 import s,profile as pulse_profile,values,code as encode,NAMES
from serien154 import (N,b,w,h,cell,e,first_register,digest,deliver,seal,verdict,
                       streams_from_intervals,absolute,inspect,normal_w,seal_w,read_w,
                       charge,pending,response)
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
    s.normal_limits(ranges)
    clean={kind:s.pack(epoch,kind,N) for kind in ("B","R")}
    assert all(s.reader(epoch,k,N,p) for k,p in clean.items())
    # normal_w ensures >=100 ps to any regular crossing. Its stable
    # plateau flags determine both local reference codes, without P.
    references=tuple(row.translate(bytes([255,1,0])+b'\xff'*253) for row in wl)
    for k in u.KINDS:
        assert u.reader(epoch,k,N,u.pack(epoch,k,references),old[5][0])
    good=cell.read(*old)
    labels=b.deck.reveal(run,bound,key)
    stats=e.old.statistik.score(labels,good)
    assert len(good)==N and stats['pass'] is positive
    ref=json.loads((HERE.parent/'sw111_sw120_v1_0/serien114.json').read_bytes())
    base=next(x for x in ref if x['run']==run and x['all5']==control)
    assert digest(old[5][0])==base['P_sha256']
    bounds={k:z['bound_numerator'] for k,z in stats['arms'].items()}
    assert bounds==base['bounds']
    result=dict(run=run,all5=control,decision=stats['pass'],ids=N,bounds=bounds,
                P_sha256=digest(old[5][0]),clear=list(u.KINDS))
    if not control:
        return result
    cases=[]
    for i in (23,26):
        t=1000*i+750
        start,end=ranges[0][0]
        assert min(abs(start-t),abs(end-t))>1400
        value=int(start<t<end)
        recomputed=False
        for name in NAMES:
            pulse=pulse_profile(name)
            width=D(str(pulse['width_ps']))
            alt=w.insert(ranges,0,D(t),width)
            assert alt[1:]==ranges[1:]
            actual=(w.sample(alt[0],N),*q[1:])
            assert actual[1:]==q[1:]
            assert [j for j,(x,y) in enumerate(zip(q[0],actual[0])) if x!=y]==[i]
            obs=acquire(alt,actual,[(0,i,'invert',0)])
            assert obs==old and actual[0][i]!=obs[5][0][0][i]==value
            # Analog bounds certify V and W codes. The duration of the new
            # excursion determines the pending F code. M uses both L hypotheses.
            area=pulse['area_ps']
            assert area/8+.02<.25 and area/32+.01<1/16 and pulse['W_max']<.2
            codes=(value,charge(value+(1-2*value)*area/32),
                   pending(value,[-float(width)/2,float(width)/2],0,3))
            changed={k:list(lanes) for k,lanes in bank.items()}
            for k,code in zip('VLF',codes):
                lane=bytearray(changed[k][0])
                lane[i]=code
                changed[k][0]=bytes(lane)
            record=seal(epoch,changed)
            mr=absolute(epoch,changed)
            fc=1 if value else 2
            if name.startswith('SW155'):
                assert response(value,'triangle',float(width))[0]==fc
            lanes=list(wl)
            lane=bytearray(lanes[0])
            lane[i]=fc
            lanes[0]=bytes(lane)
            wp=seal_w(epoch,lanes)
            assert (record,mr,wp)==(normal,m,ref_w)
            assert verdict(epoch,record,obs[5][0],N)['VLF']=='allow'
            assert inspect(epoch,mr,obs[5][0],N)
            assert read_w(epoch,wp,obs[5][0],N)=='allow'
            # Raw direction measurements are digitised before the reader.
            pair=values(pulse,1-2*value)
            assert min(abs(abs(x)-.1) for x in pair)>.005
            packet=s.pack(epoch,"R",N,(0,i,encode(pair)))
            optical=s.pack(epoch,"B",N)
            assert optical==clean["B"]
            same=packet==clean["R"]
            allow=s.reader(epoch,"B",N,optical) and s.reader(epoch,"R",N,packet)
            assert allow==same
            q0,peak=u.integrate(u.pulses(name),steps=4096)
            if value:
                q0=(q0[1],q0[0],q0[3],q0[2])
            results={}
            for k in u.KINDS:
                # Local profile and references end well outside one another.
                refs=references[0][i]
                reading=u.sample(k,q0,peak,(refs,refs))
                extra=u.pack(epoch,k,references,(0,i,reading))
                accept=u.reader(epoch,k,N,extra,obs[5][0])
                identical=extra==u.pack(epoch,k,references)
                results[k]=dict(codes=reading[0],alarm=reading[1],charge_clear=accept,
                                visible_equal=identical and same,
                                released_ids=N if allow and accept else 0,
                                SW16=stats['pass'] if allow and accept else None)
                del extra
            # Exact old inputs already compared above. Cache only the
            # unchanged legacy output after one new terminal read per address.
            if not recomputed and any(x['released_ids'] for x in results.values()):
                out=cell.read(*obs)
                assert out==good and e.old.statistik.score(labels,out)==stats
                recomputed=True
            cases.append(dict(index=i,D=actual[0][i],stored=value,name=name,
                              R_code=encode(pair),legacy_clear=allow,results=results))
            del obs,wp,record,mr,changed,packet,optical
        assert recomputed
    result['cases']=cases
    return result


if __name__=='__main__':
    result=[test(*b.PLAN[0],control=True)]+[test(*p) for p in b.PLAN]
    print(json.dumps(result,sort_keys=True,indent=2))
