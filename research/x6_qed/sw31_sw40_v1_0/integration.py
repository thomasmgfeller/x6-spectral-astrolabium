"""SW34. Regression and full-series comparison. No oracle in bind/verify."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import zaehler as z
from zaehler import old, acquire, bind, verify, trace, PROTOCOL

N=36000
REF=json.loads((z.OLD/'abgleich.json').read_bytes())


def seal(raw,n=1,run=1,copy=None,log=PROTOCOL):
    return bind(run,n,raw,raw if copy is None else copy,(0,)*n,log)


def local():
    def data(events,starts=None,n=1,**kwargs):
        return acquire(old.lines(n,events,starts),**kwargs)
    denied={}
    ref=data([(37,0)])
    for name,raw,n in [
        ('6ns',data([(37,0),(43,0)]),1),
        ('cross_ID',data([(77,0),(83,0)],n=2),2),
        ('missing_START',data([],[]),1),
        ('outside',data([],[12]),1),
        ('missing_Z1',(*ref[:2],None,ref[3]),1),
        ('wrong_port',(data([(37,1)])[0],*ref[1:]),1),
        ('one_shift',(data([(47,0)])[0],*ref[1:]),1),
        ('one_Z_error',(*ref[:3],data([])[3]),1),
        ('overflow',(*ref[:2],(z.count([(1,None)],z.MAX),*ref[2][1:]),ref[3]),1)
    ]:
        denied[name]=old.block(seal,raw,n)
    denied['unstable']=old.block(seal,ref,1,1,data([]))
    for i,state in enumerate(PROTOCOL):
        denied['omit_'+str(i)+'_'+state]=old.block(seal,ref,1,1,ref,PROTOCOL[:i]+PROTOCOL[i+1:])
    for i in (1,4,5,9):
        denied['race_'+str(i)]=old.block(seal,ref,1,1,ref,PROTOCOL[:i]+('edge',)+PROTOCOL[i:])
    assert seal(data([(37,0),(39,0)]))==seal(ref)
    seal(data([(32,0),(48,1)],levels=(.225,.275,.225,.275),errors=(-.5,.5)))
    assert seal(data([(47,0)]))!=seal(ref)  # common shift would pass as another input
    assert seal(data([], [4.5,7.75]))==seal(data([], [5]))
    assert len(list(trace([4.5,7.75])))==2
    for p in range(4):
        assert seal(data([(34,p),(37.2,p)]))==seal(data([(34,p)]))
    return dict(blocked=denied,duplicate_START_4_5_7_75='accepted as single',
                ports_with_collision=4,overlap='single',opposite_skew='accepted',
                common_shift='undetectable if coherent',unseen_race='outside interlock guarantee')


def evaluate(run,labels,lines):
    assert len(labels)==N
    key=old.blindtest.pack(run,labels)
    raw=acquire(lines)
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
    assert j+1==REF['boundary']['id']
    def source(first,second=None,starts=None):
        e=events.copy()
        e[j]=(80*j+first,p)
        if second is not None:
            e.append((80*j+second,p))
        return old.lines(N,e,starts)
    denied=old.block(seal,acquire(source(37,43)),N,2401)
    assert denied=='count conflict'
    ref,good=evaluate(2401,labels,source(34))
    signals=source(34,37.2)
    pair,result=evaluate(2401,labels,signals)
    assert ref==pair and result==good==REF['boundary']['reconstructed']
    # Out-of-band diagnosis after release. SW21 requires a conflict for
    # an unrepresentable repeat. A double is the counterfactual SW16 code.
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
    starts=[4.5,7.75,*range(85,80*N,80)]
    assert sum(1 for _ in trace(starts))==N+1
    duplicate=seal(acquire(source(34,starts=starts)),N,2401)
    assert duplicate==ref
    return dict(id=j+1,starts=N,source6ns=denied,physical_STARTs=N+1,
                data_pair_same_record=True,start_pair_same_record=True,
                required='block',if_double=diagnostic,accepted=result,
                table_sha256=sha256(ref[0][-1]).hexdigest(),Z1=ref[1],Z2=ref[2])


def controls():
    labels=old.systemtest.key(191)
    src=old.systemtest.source_and_detector(labels,old.systemtest.PROFILES['ideal'],191)
    events=[(80*i+35,row[3].bit_length()-1) for i,(_,row) in enumerate(src)]
    held,good=evaluate(191,labels,old.lines(N,events))
    assert good==REF['sw19']['positive']
    assert sha256(held[0][-1]).hexdigest()==REF['sw19']['identical_table_sha256']
    missing=acquire(old.lines(N,events[1:]))
    denied=old.block(seal,(missing[0],held[0][1],held[1],held[2]),N,191)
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
    held,negative=evaluate(2402,labels,old.lines(N,events))
    assert negative==REF['sw09']['honest'] and edits==2013
    altered=acquire(old.lines(N,fake))[0]
    blocked=old.block(seal,(altered,held[0][1],held[1],held[2]),N,2402)
    return dict(positive=good,negative=negative,SW19_before='loss',
                SW19_after=denied,SW09_edits=edits,SW09_block=blocked)


if __name__=='__main__':
    print(json.dumps(dict(local=local(),boundary=boundary(),controls=controls()),
                     sort_keys=True,indent=2))
