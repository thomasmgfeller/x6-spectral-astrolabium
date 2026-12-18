# SPDX-License-Identifier: Apache-2.0
"""Gleiche Vergangenheit, zwei Lasten, Beobachtbarkeit aus reinen Anzeigewerten."""
import sys,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gangtest import *
from kette import read,cell,h,nf,total,S
digits=plan('Aufloesung')['Stellen']
assert digits==list(range(11,17))
def grids(x):
    a=[]
    for q in digits:
        unit=B//10**q
        value=(x.mid()+unit//2)//unit
        assert max(abs(x.a-unit*value),abs(x.b-unit*value))*2<unit
        a.append(value)
    return a
cfg=plan('Paarplan')
goals=cfg['Kontakte']
assert goals==[1,24,48]
# Einzelkontakt aus kette.py von #566, mit lokaler Kopie der Präparation.
def next_one(p,gaps,i,k,H,load):
    p=copy.deepcopy(p)
    gaps=list(gaps)
    name='X'+str(i)
    recent=sorted(p['active'],key=lambda t:-t[-1])
    assert [d for _,t,d in recent]==[3,2,1,0]
    t=[read(t)for _,t,_ in recent];u=read(p['u'])
    # Alle Momente hängen nur von Differenzen ab. Alte Zeitursprünge
    # werden damit nicht als mehrfach unabhängige Lasten fortgepflanzt.
    translated=[-total(gaps[-i:])for i in (3,2,1)]+[ZERO]
    for tt,a in zip(t,translated,strict=True):f.meet(tt-t[-1],a)
    val,forces=nf.schritt(translated,u,k,H,last=num(load))
    val['t']=t[-1]+val['d']
    val['U']=f.meet(val['U'],u+val['mu']/H)
    gaps.append(val['d'])
    x=[val['t'],val['w']/S-1,val['U']]
    row,p=h.a.step(p,dict(id=name,L=load,x=list(map(h.bit,x))))
    p['loads'][-1]=h.bit(num(load))
    assert read(row['T']).zero()and read(row['V']).zero()
    j,C=h.request(h.stripped(row),H,name)
    f.meet(j['t*'],num(load));j['t*']=num(load)
    for (lab,_,_),force in zip(recent,forces,strict=True):
        j['t'+lab]=f.meet(j['t'+lab],force)
    j['u'+row['parent']]=f.meet(j['u'+row['parent']],val['mu'])
    j['u'+name]=f.meet(j['u'+name],ZERO)
    j['t'+name]=f.meet(j['t'+name],ZERO)
    j['u*']=f.meet(j['u*'],-val['mu'])
    C=f.meet(C,val['C'])
    return p,gaps,(x[0],j,C),val['d']

def canonical(obs):
    seq=[]
    for x in obs:
        row={k:v for k,v in x.items()if k not in ('id','vorher')}
        row['vorher']=seq[-1]['id'] if seq else None
        row['id']=hashlib.sha256(json.dumps(row,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        seq.append(row)
    return seq

def prove(t):
    s,d,H=runfield(cases[t],ZERO,48)
    p=cases[t]
    k=read(p['k'])
    for n in range(8,11):p,_,_,_=cell(p,ZERO,ZERO,False,str(n))
    first=read(next(tt for lab,tt,_ in p['active'] if lab=='7'))
    gaps=[s[0][0]-first,d[1],d[2]]
    st=f.initial();signals=[];pairs=[]
    for ix,(time,j,C)in enumerate(s):
        if ix>=3:
            number=ix-2
            if number in goals:
                variants=[];scales=[]
                for u in (-ONE/10**6,ONE/10**6):
                    _,_,(_,inc,c),span=next_one(p,gaps,number,k,H,u)
                    assert all(key not in inc for pair in quad.PAIRS for key in pair)
                    z=langlauf.advance(st,inc,c,H,None,eta)
                    row=z['records'][-1]
                    sample=m.measure(signals,row,None,[t,ix])[-1]
                    for x,y in zip(row['T'],sample['rad'],strict=True):
                        assert (x-num(y)/10**11).norm()<r.readout.UNIT//2
                    arr=list(map(list,zip(*(grids(v)for v in row['T']))))
                    assert arr[0]==sample['rad']
                    scales.append(arr)
                    payload=canonical(signals+[sample])
                    pred=readout.lesen(payload,'Rad')[-1]
                    m.contains(pred['Frei'],bare(row))
                    variants.append((span,payload,pred))
                (a,pre,x),(b,post,y)=variants
                assert a.b<b.a
                assert pre[:-1]==post[:-1]
                dif=max(abs(q-z)for q,z in zip(pre[-1]['rad'],post[-1]['rad'],strict=True))
                assert (dif==0)==(pre==post)
                if dif==0:assert enc(x,72)==enc(y,72)
                loss=(b-a)/(b+a)
                assert loss.a>0
                pairs.append(dict(Ort=contact(ix),Minus=a,Plus=b,Differenz=b-a,Minimax=loss,
                      Raster=scales,Abstand=dif,MinusSignal=pre[-1],PlusSignal=post[-1],Praefix=pre[-2]['id']))
            p,gaps,new,dt=next_one(p,gaps,number,k,H,ZERO)
            assert enc(new,72)==enc(s[ix],72)and dt.pack(72)==d[ix].pack(72)
        st=langlauf.advance(st,j,C,H,ONE/128 if ix<2 else None,eta)
        row=st['records'][-1]
        signals=m.measure(signals,row,time if ix<2 else None,[t,'Rad',ix,128 if ix<2 else None])
        for key,col in [('J','winkel'),('T','rad'),('P','tempo')]:
            for a,y in zip(row[key],signals[-1][col],strict=True):
                assert (a-num(y)/10**11).norm()<r.readout.UNIT//2
        if ix<2:assert (time-num(signals[-1]['feld'])/10**11).norm()<r.readout.UNIT//2
    return t,pairs,signals

if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions müssen aktiv sein.')
    from concurrent.futures import ProcessPoolExecutor
    from collections import Counter
    jobs=int(sys.argv[sys.argv.index('--jobs')+1]) if '--jobs'in sys.argv else 4
    source=load(D/'daten/Messung_Rad.json')
    result={}
    with ProcessPoolExecutor(jobs)as pool:
        for t,pairs,prefix in pool.map(prove,cases):
            assert prefix==source[t]['Messung']
            result[t]=pairs
    save('Paarprobe',result)
    for idx,n in enumerate(goals):
        ls=[p[idx]for p in result.values()]
        print('PASS X'+str(n),dict(Counter(x['Abstand']for x in ls)),min(x['Differenz'].a for x in ls)/B,max(x['Differenz'].b for x in ls)/B)
