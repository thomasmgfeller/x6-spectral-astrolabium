"""SW64. Adaptation of SW54 integration, preserving keys and scoring."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import trio as a
from trio import old, acquire, seal, audit, above, PROTOCOL

N=36000
REF=json.loads((a.z.OLD/'abgleich.json').read_bytes())


def local():
    def data(events=(),starts=None,n=1,**kwargs):
        return acquire(n,old.lines(n,events,starts),**kwargs)
    ref=data([(34,0)])
    caught=data([(34,0),(37.2,0)])
    assert caught[:4]==ref[:4] and caught[4]!=ref[4]
    blocked={}
    for name,raw,n in [
        ('original_START',data(starts=[4.5,7.75]),1),
        ('original_data',caught,1),
        ('6ns',data([(37,0),(43,0)]),1),
        ('cross_ID',data([(77,0),(83,0)],n=2),2),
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
    held=seal(ref)
    blocked['post_binding']=old.block(audit,1,1,held,seal(data([(44,0)])))
    assert audit(1,1,held,held)==['+']
    for k in range(9):
        broken=list(ref)
        broken[k]=None
        blocked['absent_'+str(k)]=old.block(seal,tuple(broken))
    for name,bank in [('B_overflow',((0,30),)*(a.CAP+1)),('half',((343,),)),
                      ('short',((342,366),)),('backwards',((372,342),))]:
        blocked[name]=old.block(seal,(*ref[:5],(ref[5][0],bank,*ref[5][2:]),*ref[6:]))
    for name,buf in [('missing_code',ref[4][0][1:]),('corrupt',bytes([64])*280)]:
        blocked[name]=old.block(seal,(*ref[:4],(buf,*ref[4][1:]),*ref[5:]))
    for p in range(4):
        one=data([(34.25,p)])
        two=data([(34.25,p),(37.45,p)])
        assert one[:4]==two[:4]
        for k in ("A","B","C","AB"):
            blocked[f'port_{p}_replace_{k}']=old.block(seal,a.replace(two,one,k))
    for name,t in [('overlap',[4,6]),('3.15',[4.5,7.65]),('short_dip',[4,7.175]),
                   ('no_cross',[4,7.17]),('hidden',[4.25,7.45])]:
        blocked[name]=old.block(seal,data(starts=t))
    assert seal(data([(44,0)]))!=held
    for label,kw in [('supply',dict(supplies=(949,1000))),('clock',dict(marks=(0,51))),
                     ('full',dict(overflow=True)),('short',dict(addresses=[range(139)]*5)),
                     ('reorder',dict(addresses=[[1,0,*range(2,140)]]*5))]:
        blocked[label]=old.block(seal,(*ref[:8],a.monitor(1,**kw)))
    for label,slot,val in [('truncated',6,ref[6][0][1:]),('wire',7,bytes(len(ref[7][0]))),
                           ('C_quiet',6,b'\1'+ref[6][0][1:]),('C_format',6,b'\2'+ref[6][0][1:])]:
        damaged=list(ref)
        damaged[slot]=(val,*ref[slot][1:])
        blocked[label]=old.block(seal,tuple(damaged))
    # Different 6-bit codes, same class. Changing even a quiet code must be visible.
    modified=(*ref[:4],(b'\1'+ref[4][0][1:],*ref[4][1:]),*ref[5:])
    blocked['same_class_read']=old.block(seal,ref,1,1,modified)
    blocked['same_class_export']=old.block(audit,1,1,held,seal(modified))
    # Common-mode coherent time relocation before every recorder, outside E.
    shifted=data([(44,0)])
    assert audit(1,1,seal(shifted),seal(shifted))==['+']
    assert shifted[0][1][0]-ref[0][1][0]==10
    assert seal(data(starts=[4.25]))==seal((*data(starts=[4.25,7.45])[:4],
                                          *data(starts=[4.25])[4:]))
    return dict(blocked=blocked,coherent_shift='different accepted record',
                shared_ABC_substitution='same accepted record outside contract')


def evaluate(run,labels,raw):
    assert len(labels)==N
    key=old.blindtest.pack(run,labels)
    held=seal(raw,N,run)
    values=audit(run,N,held,a.snapshot(held))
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
    # Full recordings. The scorer is called only on an accepted control.
    start=[4.25,*range(85,80*N,80)]
    single=acquire(N,source(34.25,starts=start))
    ref,good=evaluate(2401,labels,single)
    assert good==REF['boundary']['reconstructed']
    cases={}
    for case,src in [('6ns',source(37,43)),('old_data',source(34,37.2)),
                     ('old_START',source(34,starts=[4.5,7.75,*start[1:]])),
                     ('shift_data',source(34.25,37.45,starts=start)),
                     ('shift_START',source(34.25,starts=[4.25,7.45,*start[1:]]))]:
        raw=acquire(N,src)
        tests=cases[case]=dict(block=old.block(seal,raw,N,2401))
        if case.startswith('shift'):
            assert raw[:4]==single[:4]
            for k in ("A","B","C","AB"):
                replacement=a.replace(raw,single,k)
                tests['silent_'+k]=old.block(seal,replacement,N,2401)
            assert a.replace(raw,single,'ABC')==single
            assert tests['silent_AB'].startswith('C ')
            tests['ABC_outside_model']='same as accepted control'
    signals=source(34.25,37.45,starts=start)
    starts=[4.25,7.45,*start[1:]]
    # Separate post-binding diagnosis, never visible to the reader.
    assert sum(1 for _ in above(starts,.25))==N+1
    outcomes=[[] for _ in labels]
    for k,line in enumerate(signals[1:]):
        for t,_ in above(line,.25):
            i,tick=divmod(int(t//10),8)
            assert 2<=tick<=5
            outcomes[i].append('+-'[k%2])
    assert [i for i,v in enumerate(outcomes) if len(v)!=1]==[j]
    assert len(outcomes[j])==2
    truth=[v[0] if len(v)==1 else 'double' for v in outcomes]
    diagnostic=old.summary(old.statistik.score(list(labels),truth))
    assert diagnostic==REF['boundary']['oracle']
    return dict(id=j+1,starts=N,cases=cases,physical_STARTs=N+1,
                if_double=diagnostic,accepted_single=good,
                table_sha256=sha256(ref[0][-1]).hexdigest(),Z1=ref[1],Z2=ref[2])


def controls():
    labels=old.systemtest.key(191)
    src=old.systemtest.source_and_detector(labels,old.systemtest.PROFILES['ideal'],191)
    events=[(80*i+35,row[3].bit_length()-1) for i,(_,row) in enumerate(src)]
    held,good=evaluate(191,labels,acquire(N,old.lines(N,events)))
    assert good==REF['sw19']['positive']
    assert sha256(held[0][-1]).hexdigest()==REF['sw19']['identical_table_sha256']
    missing=acquire(N,old.lines(N,events[1:]))
    denied=old.block(seal,(missing[0],held[0][1],held[1],held[2],*held[4:]),N,191)
    lost=seal(missing,N,191)
    assert audit(191,N,lost,lost)[0]=='loss'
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
    held,negative=evaluate(2402,labels,acquire(N,old.lines(N,events)))
    assert negative==REF['sw09']['honest'] and edits==2013
    altered=acquire(N,old.lines(N,fake))[0]
    blocked=old.block(seal,(altered,held[0][1],held[1],held[2],*held[4:]),N,2402)
    return dict(positive=good,negative=negative,SW19_before='loss',
                SW19_after=denied,SW09_edits=edits,SW09_block=blocked)


if __name__=='__main__':
    print(json.dumps(dict(local=local(),boundary=boundary(),controls=controls()),
                     sort_keys=True,indent=2))
