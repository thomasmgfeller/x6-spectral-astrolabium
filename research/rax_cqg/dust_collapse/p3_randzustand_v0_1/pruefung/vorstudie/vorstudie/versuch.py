# SPDX-License-Identifier: Apache-2.0
"""Präfixe aus den rekonstruierten Feldzuständen, Test der Zeigerdaten und numerische Gegenrechnung."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from messung import *
import zeugen,quadratur
def reject(x):
    try:a.run(x)
    except ValueError:return
    raise AssertionError('Negativkontrolle nicht erkannt')
def controls(obs,t):
    u,v,w=obs
    reject([u,v,dict(w,feld=t)])
    reject([u,v,dict(w,vorher='0'*64)])
    reject([u,v,dict(w,rad=w['rad'][:-1])])
    reject([u,dict(v,tempo=[1,2])])
    reject([u,v,dict(w,winkel=[w['winkel'][0]+10000,w['winkel'][1]])])
    reject([u,v,w,v['feld']])
    left=a.run(obs+[t]);right=a.run(obs+[t+1000000])
    assert enc(left['Test'],72)==enc(right['Test'],72)
    assert enc(left['Vergleich'],72)!=enc(right['Vergleich'],72)
    store('Eichung.json',obs[:2])
    store('Prognose.json',obs)
    store('Aufloesung.json',obs+[t])
    store('Ergebnis.json',left)
def test():
    allm=dict(**masses,angepasst=num(load(ROOT/'Zusatz.json')['Pruefwert']))
    checkboxes=load(ROOT/'daten/Bereiche.json')
    extra=load(ROOT/'daten/Anpassung.json')
    reference=quadratur.probe()
    paths={};raw=[];docs={};err=0.0;tail=0.0;nc=0;trials=0;firstcount=0;maxdiff=0
    for tag,mode,H,chain in h.cases():
        name=tag+'/'+mode
        if mode in ('Eingang','Bilanz'):docs[name]=zeugen.trial(tag,mode,H,chain)
        for label,value in allm.items():
            prior={'':(initial(),[],None,[])}
            for key in h.KEYS:
                event,fields,stock=chain[key]
                n=7+len(key)
                j,C=arrivals(event,H,n,num(h.L[key[-1]]))
                z,obs,frozen,times=prior[key[:-1]]
                seal=h.a.seal(enc(z,72))
                new=advance(z,j,C,H,value)
                assert h.a.seal(enc(z,72))==seal
                for channel,oldstock in stock.items():
                    for k,x in oldstock.items():meet(new['P'][channel+k],read(x))
                r=new['records'][-1]
                if label in masses:
                    for k,lim in checkboxes[name][label]['Abschluesse'][n-8].items():
                        vs=r[k] if type(r[k])==list else [r[k]]
                        for t,bounds in zip(vs,lim if len(vs)>1 else [lim],strict=True):
                            lower,upper=t.pack(24)
                            assert bounds[0]<=lower<=upper<=bounds[1],(name,key,label,k)
                    if set(key)=={'0'}:
                        ref=reference[name,label][n-8]
                        u=[r['q'],*r['Y'],*r['O'],r['S'],r['C']+r['D'],r['M'],r['Nachlauf']]
                        deltas=[abs(x.mid()/B-y)for x,y in zip(u,quadratur.entries(ref),strict=True)]
                        err=max(err,*deltas);tail=max(tail,deltas[-1]);nc+=1
                curr=measure(obs,r,read(event['x'][0])if n<10 else None,[name,label,key,seal])
                target=None
                if n==9:
                    frozen=a.first(*curr);check(frozen,r)
                    firstcount+=1
                if n==10:
                    t=read(event['x'][0])
                    pred,target,v=finish(curr,frozen,r,t)
                    if name=='26_2042/Eingang' and label=='gekoppelt'and key=='000':
                        controls(curr,target)
                    d=times[1]-times[0];e=t-times[1];x,y=new['records'][1:]
                    direct=d*y['S']/(e*x['S'])-1
                    contains(v['Fehler'],direct)
                    maxdiff=max(maxdiff,(v['Fehler']-direct).norm())
                    lim=checkboxes[name][label]['Fehler'] if label in masses else extra[name+(':'+key.replace('0','+')if mode.startswith('Bilanz')else '')]['angepasst']
                    lo,hi=direct.pack(24)
                    assert lim[0]<=lo<=hi<=lim[1],(name,key,label)
                    assert v['Fehler'].b<0 if mode=='Eingang' and label=='gekoppelt'else v['Fehler'].a>0
                    # Kennwerte für die Anzeige. Differenzen und Dauern aus Zeigern,
                    # Federzeiten und Winkelwege direkt aus dem Zustandsprotokoll.
                    paths.setdefault(name+'/'+key,{})[label]=[compact(k)for k in
                         (frozen['d'],v['d'],frozen['A'],pred['B'],x['Nachlauf'],y['Nachlauf'],x['Weg'],y['Weg'],v['Fehler'])]
                    trials+=1
                prior[key]=(new,curr,frozen,times+[read(event['x'][0])])
                raw.append(dict(Reihe=name,Modell=label,Last=key,Anzeige=curr[-1],Ziel=target))
    assert len(raw)==6552 and firstcount==1512 and trials==4536 and len(paths)==1512
    assert nc==336 and err<1e-9 and tail<1e-10
    assert maxdiff<10**67
    print('PASS',len(raw),'Präfixe',firstcount,'Eichungen',trials,'Vergleiche. Maximaler Abstand der Fehlerintervalle',maxdiff/B)
    print('PASS 336 numerische Kontrollen, maximale Differenz',err,'davon Nachlauf',tail)
    print('PASS 6 ungültige Eingaben und Zieländerung bei unveränderter Prognose')
    zeugen.check(docs)
    compare('Messungen.jsonl',b''.join(h.a.raw(r)+b'\n'for r in raw))
    compare('Raster.json',h.a.raw(paths)+b'\n')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    test()
