# SPDX-License-Identifier: Apache-2.0
"""Freies Eingangsfeld wie #562. Ereignisse X1 bis X12 ohne Rücksetzung."""
from pathlib import Path
import sys,json,hashlib
DIR=Path(__file__).resolve().parent
sys.path.insert(0,str(DIR/'vorstudie'))
import reichweite as alt
from reichweite import h,f,nf,I,B,Band,num,read,ONE,ZERO,cell,S,setup,extra,enc,energy,sq,total
sys.path.insert(0,str(DIR))
from geraet import advance
def plan(name,seal):
    s=(DIR/name).read_bytes()
    assert hashlib.sha256(s).hexdigest()==(DIR/seal).read_text().split()[0]
    return json.loads(s)
cfg=plan('Plan.json','Vorgabe.sha256')
def variants():
    return [(n,8192) for n in cfg['Winkelnenner']]+[(n,e)for e in cfg['Kreuzung']['Radnenner'] for n in cfg['Kreuzung']['Winkelnenner']]
def runfield(p,load,extent=12):
    H=read(p['H']);k=read(p['k'])
    seq=[];steps=[]
    for n in range(8,11):
        p,_,row,_=cell(p,ZERO,load,False,str(n))
        j,C=f.arrivals(row,H,n,num(load))
        seq.append((read(row['x'][0]),j,C))
        steps.append(None if n==8 else seq[-1][0]-seq[-2][0])
    first=read(next(t for label,t,_ in p['active'] if label=='7'))
    gaps=[seq[0][0]-first,*steps[1:]]
    for i in range(1,extent+1):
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
        seq.append((x[0],j,C));steps.append(val['d'])
    return seq,steps,H
def clock(seq,H,n,e):
    K=ONE/n;eta=ONE/e;st=f.initial()
    for i,(_,j,C) in enumerate(seq):
        out=advance(st,j,C,H,K,eta)
        if 'Sperre'in out:
            assert all(x.b<0 for x in out['Danach'])
            return st['records'],out
        st=out
    return st['records'],None
if __name__=='__main__':
    for label,p in {**setup(),**extra()}.items():
        seq,d,H=runfield(p,Band)
        for n,e in [(32,8192),(64,8192),(128,8192),(128,16384),(128,32768)]:
            rr,stop=clock(seq,H,n,e)
            if label in ('P','Z','116_17/4','96_15/4'):
                print(label,n,e,len(rr)-3,[100*(d[1]*z['S']/(rr[1]['S']*d[i])-1) for i,z in enumerate(rr)if i in [9,10,11,14]],min(w.a for z in rr[1:]for w in z['Frequenz'])/B,flush=True)
