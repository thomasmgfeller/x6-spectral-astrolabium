"""SW44. Adaptation of SW34 integration, preserving keys and scoring."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import analog as a
from analog import old, acquire, bind, verify, trace, PROTOCOL

N=36000
REF=json.loads((a.z.OLD/'abgleich.json').read_bytes())


def seal(raw,n=1,run=1,copy=None,log=PROTOCOL):
    return bind(run,n,raw,raw if copy is None else copy,(0,)*n,log)


def local():
    def data(events=(),starts=None,n=1,**kwargs):
        return acquire(old.lines(n,events,starts),**kwargs)
    ref=data([(34,0)])
    caught=data([(34,0),(37.2,0)])
    assert caught[:4]==ref[:4] and caught[4][1]
    blocked={}
    for name,raw,n in [
        ('original_START',data(starts=[4.5,7.75]),1),
        ('original_data',caught,1),
        ('6ns',data([(37,0),(43,0)]),1),
        ('cross_ID',data([(77,0),(83,0)]),2),
        ('edge_before',data(starts=[1.7]),1),
        ('edge_inside',data(starts=[2.05]),1),
        ('edge_end',data(starts=[7.9]),1),
        ('missing_START',data(starts=[]),1),
        ('wrong_port',(data([(34,1)])[0],*ref[1:]),1),
        ('wrong_time',(data([(44,0)])[0],*ref[1:]),1),
        ('missing_A',ref[:4],1),
        ('missing_Z',(*ref[:2],None,*ref[3:]),1),
        ('overflow',(*ref[:2],((a.z.MAX,True),*ref[2][1:]),*ref[3:]),1),
        ('edge_tick',data([(39,0)]),1)
    ]:
        blocked[name]=old.block(seal,raw,n)
    for i in range(len(PROTOCOL)):
        blocked['omit_'+str(i)]=old.block(seal,ref,1,1,ref,PROTOCOL[:i]+PROTOCOL[i+1:])
    for i in (1,4,5,9):
        blocked['race_'+str(i)]=old.block(seal,ref,1,1,ref,PROTOCOL[:i]+('edge',)+PROTOCOL[i:])
    blocked['gap']=old.block(seal,ref,1,1,ref,PROTOCOL[:3]+('missed_sample',)+PROTOCOL[3:])
    blocked['readback']=old.block(seal,ref,1,1,caught)
    assert seal((*caught[:4],ref[4]))==seal(ref)  # silent failure of A
    assert seal(data([(44,0)]))!=seal(ref)        # coherent shift accepted
    assert seal(data([(34,0),(36,0)]))==seal(ref)
    assert seal(data(starts=[4.25]))==seal(data(starts=[4.25,7.45]))
    for p in range(4):
        assert seal(data([(34.25,p)]))==seal(data([(34.25,p),(37.45,p)]))
    levels=(.225,.275,.225,.275)
    q=data(starts=[4.17,7.35],levels=levels,errors=(-.5,.5))
    assert seal(q)==seal(data(starts=[4.17],levels=levels,errors=(-.5,.5)))
    assert len(list(trace([4.17,7.35])))==2
    for dt in (-.02,0,.02):
        for dv in (-.005,0,.005):
            assert seal(data(starts=[4.25,7.45],skew=dt,bias=dv))==seal(data(starts=[4.25]))
    s=[4.5,7.65]
    assert len(list(a.z.trace(s)))==2 and len(list(trace(s)))==1
    blocked['3.15ns_new_load']=old.block(seal,data(starts=s,levels=(.25,.25,.225,.230)))
    return dict(blocked=blocked,silent_A='accepted',coherent_shift='accepted',
                mixed_threshold_records=q,collision_ports=4,overlap='single')


def evaluate(run,labels,raw):
    assert len(labels)==N
    key=old.blindtest.pack(run,labels)
    held=seal(raw,N,run)
    values=verify(run,N,held,held)
    revealed=old.blindtest.reveal(run,key,labels)
    return held,old.summary(old.statistik.score(revealed,values))


def boundary():
    labels=old.blindtest.key_for(2401)
    counts=Counter()
    events=[]
    for i,(arm,state) in enumerate(labels):
        counts[arm]+=1
        hit=counts[arm]<=(4289 if arm=='XY' else 4000)
        port=int((state[1]=='-')==hit)
        events.append((80*i+34,port))
        if arm=='XY' and counts[arm]==4289:
            j,p=i,port
    assert j+1==REF['boundary']['id']==25824
    def source(first,second=None,starts=None):
        e=events.copy()
        e[j]=(80*j+first,p)
        if second is not None:
            e.append((80*j+second,p))
        return old.lines(N,e,starts)
    old_cases={}
    for case,src in [('6ns',source(37,43)),('old_data',source(34,37.2)),
                     ('old_START',source(34,starts=[4.5,7.75,*range(85,80*N,80)]))]:
        raw=acquire(src)
        old_cases[case]=dict(reason=old.block(seal,raw,N,2401),flags=raw[4])
    single=acquire(source(34.25,starts=[4.25,*range(85,80*N,80)]))
    ref,good=evaluate(2401,labels,single)
    signals=source(34.25,37.45,starts=[4.25,*range(85,80*N,80)])
    pair=acquire(signals)
    held,result=evaluate(2401,labels,pair)
    assert pair==single and held==ref and result==good==REF['boundary']['reconstructed']
    starts=[4.25,7.45,*range(85,80*N,80)]
    duplicate=acquire(source(34.25,starts=starts))
    assert duplicate==single and seal(duplicate,N,2401)==ref
    # Separate post-binding diagnosis, never visible to the reader.
    assert sum(1 for _ in trace(starts))==N+1
    outcomes=[[] for _ in labels]
    for k,line in enumerate(signals[1:]):
        for t,_ in trace(line):
            i,tick=divmod(int(t//10),8)
            assert 2<=tick<=5
            outcomes[i].append('+-'[k%2])
    assert [i for i,v in enumerate(outcomes) if len(v)!=1]==[j]
    assert len(outcomes[j])==2
    truth=[v[0] if len(v)==1 else 'double' for v in outcomes]
    diagnostic=old.summary(old.statistik.score(list(labels),truth))
    assert diagnostic==REF['boundary']['oracle']
    return dict(id=j+1,starts=N,old_cases=old_cases,physical_STARTs=N+1,
                data_pair_same_record=True,start_pair_same_record=True,
                required='block',if_double=diagnostic,accepted=result,
                table_sha256=sha256(ref[0][-1]).hexdigest(),Z1=ref[1],Z2=ref[2],
                flags=ref[-1])


def controls():
    labels=old.systemtest.key(191)
    src=old.systemtest.source_and_detector(labels,old.systemtest.PROFILES['ideal'],191)
    events=[(80*i+35,row[3].bit_length()-1) for i,(_,row) in enumerate(src)]
    held,good=evaluate(191,labels,acquire(old.lines(N,events)))
    assert good==REF['sw19']['positive']
    assert sha256(held[0][-1]).hexdigest()==REF['sw19']['identical_table_sha256']
    missing=acquire(old.lines(N,events[1:]))
    denied=old.block(seal,(missing[0],held[0][1],held[1],held[2],held[-1]),N,191)
    lost=seal(missing,N,191)
    assert verify(191,N,lost,lost)[0]=='loss'
    labels=tuple(row for _,row in sorted(enumerate(old.blind.schedule()),
                  key=lambda z:old.blind.digest(str(z[0]).encode())))
    events=[]
    fake=[]
    edits=0
    for i,(arm,s) in enumerate(labels,1):
        sign=s[1] if s[0]=='Z' else '+-'[sha256(f'test{i}'.encode()).digest()[0]%2]
        t=80*(i-1)+35
        events.append((t,int(sign=='-')))
        if arm=='XY' and sign!=s[1]:
            edits+=1
            if i%3==1:
                fake.extend([(t,0),(t,1)])
            elif i%3==2:
                fake.append((t-30,int(sign=='-')))
        else:
            fake.append(events[-1])
    held,negative=evaluate(2402,labels,acquire(old.lines(N,events)))
    assert negative==REF['sw09']['honest'] and edits==2013
    altered=acquire(old.lines(N,fake))[0]
    blocked=old.block(seal,(altered,held[0][1],held[1],held[2],held[-1]),N,2402)
    return dict(positive=good,negative=negative,SW19_before='loss',
                SW19_after=denied,SW09_edits=edits,SW09_block=blocked)


if __name__=='__main__':
    print(json.dumps(dict(local=local(),boundary=boundary(),controls=controls()),
                     sort_keys=True,indent=2))
