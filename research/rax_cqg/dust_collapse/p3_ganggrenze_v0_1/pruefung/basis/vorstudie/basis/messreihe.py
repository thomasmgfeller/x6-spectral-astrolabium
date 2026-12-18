# SPDX-License-Identifier: Apache-2.0
"""Hauptversuch. Die Prüffälle und das Anzeigenprotokoll sind offline reproduzierbar."""
import sys,hashlib,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from kette import *
from leser import estimate,bound,tick,FEHL
from gegenlauf import pruefe
anschluss=plan('Anschluss.json','Anschluss.sha256')
m=alt.v.m
cases={**setup(),**extra()}
assert len(cases)==15 and len(variants())==18
assert f.K.a==f.K.b==B//32 and f.eta.a==f.eta.b==B//8192

def write(name,data):
    content=(json.dumps(enc(data,24),ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode()
    dest=DIR/'daten'/(name+'.json')
    if '--generate'in sys.argv:dest.write_bytes(content)
    else:assert content==dest.read_bytes(),name
def eligible(n,e):
    return e==16384 and n in (64,128)
def contact(i):
    return str(i+8)if i<3 else 'X'+str(i-2)
def attest(seq,d,H,rec,n,e,old):
    K=ONE/n;eta=ONE/e
    rate=d[1]/rec[1]['S']
    results=[];fail=None;low=B;fixed=old[1]
    for i,r in enumerate(rec):
        if i:
            for o,y,jump,prev in zip(r['Vorher'],r['Y'],r['J'],rec[i-1]['J'],strict=True):
                f.meet(jump-prev,K*o*r['S'])
            assert all(o.a>0 for o in r['O'])
        if fail is None:
            try:
                live=bound(r,i,K,eta)
                if i==1:
                    gang=(d[1]+2*FEHL)/live['A']
                    m.contains(gang,rate)
                if i:low=min(low,live['Minimum'].a)
            except ValueError as ex:fail=dict(Ort=contact(i),Grund=str(ex))
        if i<2:continue
        err=rate*r['S']/d[i]-1
        frozen=old[0]*r['S']/d[i]-1
        row=dict(Ort=contact(i),Direkt=err,Alt=frozen)
        if fail is None:
            show=gang*live['B']/(d[i]+2*FEHL)-1
            frozen_read=fixed*live['B']/(d[i]+2*FEHL)-1
            m.contains(show,err);m.contains(frozen_read,frozen)
            row.update(Anzeige=show,Altanzeige=frozen_read)
        results.append(row)
    return dict(Gang=rate,Test=results,Offen=fail,Reserve=h.minimum(*(r['kleinsteReserve']for r in rec)),
                KruemmungMin=I(low,low) if low<B else None)

def readpoint(seq,d,rec,n,e,case,certificate):
    obs=[];out=[];fail=None;g=None;previous=None
    for i,r in enumerate(rec):
        new=m.measure(obs,r,seq[i][0]if i<2 else None,[case,n,e,i])[-1]
        if fail is None:
            try:
                z=estimate(obs,new,ONE/n,ONE/e,g)
            except ValueError as ex:
                fail=dict(Ort=contact(i),Grund=str(ex))
                assert certificate['Offen'] is not None
        obs.append(new)
        if fail is not None:continue
        if i:
            for name in ('A','B'):m.contains(z[name],r['S'])
            m.contains(z['Rad'],r['Aktiv'])
        if i==1:
            g=z['Gang'];previous=new['feld']
            m.contains(g,d[1]/r['S'])
        if i>=2:
            # Die Auswertung erhält die Zielzeit erst nach der Prognose.
            target=m.quant(seq[i][0])
            span=tick(target)-tick(previous)
            err=z['Prognose']/span-1
            direct=d[1]*r['S']/(rec[1]['S']*d[i])-1
            m.contains(err,direct)
            entry=certificate['Test'][i-2]
            if 'Anzeige'in entry:m.contains(entry['Anzeige'],err)
            out.append(dict(Ziel=target,Prognose=z['Prognose'],Fehler=err))
            previous=target
    return dict(Messung=obs,Ergebnis=out,Abbruch=fail)
def safe_old(d,rr):
    v=bound(rr[1],1,ONE/32,ONE/8192)
    return d[1]/rr[1]['S'],(d[1]+2*FEHL)/v['A']
def check562(tag,p,seq,d,H):
    ref=alt.weiter(p,Band,False)
    assert ref[-1][-1]['Sperre']
    rec,sg=clock(seq,H,32,8192)
    assert len(rec)==10 and sg
    for i,s in enumerate(ref[2]):f.meet(s['S'],rec[i]['S'])
    for i,item in enumerate(ref[-1],3):
        f.meet(item['d'],d[i])
        if i<10:f.meet(item['Fehler'],d[1]*rec[i]['S']/(rec[1]['S']*d[i])-1)
        else:f.meet(item['S'],sg['S'])
    return safe_old(d,rec)

def test(tag):
    p=cases[tag]
    seq,d,H=runfield(p,Band,17)
    seq0,d0,H0=runfield(p,ZERO,17)
    old=check562(tag,p,seq,d,H)
    for x,y in zip(d[1:],d0[1:],strict=True):m.contains(x,y)
    data={};points={};trusted=0;accepted=0;peak=0
    for n,e in variants():
        end=20 if eligible(n,e)else 15
        rec,blocked=clock(seq[:end],H,n,e)
        rec0,block0=clock(seq0[:end],H0,n,e)
        assert len(rec)==len(rec0)and bool(blocked)==bool(block0)
        for a,b in zip(rec,rec0,strict=True):
            for field in ('S','Aktiv','V'):m.contains(a[field],b[field])
        peak=max(peak,pruefe(seq0[:len(rec0)],rec0,H0,ONE/n,ONE/e))
        result=attest(seq,d,H,rec,n,e,old)
        if blocked:
            result['Sperre']=dict(Ort=contact(len(rec)),Davor=blocked['Davor'],Versuch=blocked['Danach'],Reserve=blocked['Reserve'])
        check=readpoint(seq0,d0,rec0,n,e,tag,result)
        trusted+=int(result['Offen']is None)
        accepted+=int(check['Abbruch']is None)
        assert result['Reserve'].a>50*B
        key=str(n)+'_'+str(e)
        data[key]=result;points[key]=check
    pref=tag.replace('/','-')
    write('Zeit_'+pref,dict(Feld=d,Altgang=old,Reihen=data))
    write('Signale_'+pref,points)
    return f'PASS {tag} · 18 Folgen · vollständige Lesegarantie bis zur Sperre oder Testgrenze {trusted} · Nulllast gelesen {accepted} · Simpson/RK4 < 1e-8'
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    from concurrent.futures import ProcessPoolExecutor
    jobs=int(sys.argv[sys.argv.index('--jobs')+1])if '--jobs'in sys.argv else 4
    assert 1<=jobs<=8
    selected=[tag for tag in cases if tag in sys.argv] or list(cases)
    with ProcessPoolExecutor(max_workers=jobs)as pool:
        for a in pool.map(test,selected):print(a,flush=True)
