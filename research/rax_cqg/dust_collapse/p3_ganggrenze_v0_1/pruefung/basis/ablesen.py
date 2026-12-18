# SPDX-License-Identifier: Apache-2.0
"""Kausale Kopplung und Auswertung der Impulse, aufbauend auf #564."""
import sys,json
from pathlib import Path
sys.path[:0]=[str(Path(__file__).resolve().parent/'vorstudie')]
from lesung import I,B,ONE,ZERO,tick,require,wheel

def wahl(anfang,impulse,n):
    """Benutzt nur P an 8, Winkel bis jetzt und den bisherigen Nenner."""
    om=[32*tick(v) for v in anfang]
    for row in impulse[1:]:
        om=[x-2*tick(y) for x,y in zip(om,row,strict=True)]
    require(len(om)==len(impulse[-1])==2 and min(v.a for v in om)>0,'Resttempo')
    d=1
    while any(16*tick(y).b>d*x.a for x,y in zip(om,impulse[-1],strict=True)):
        d*=2
    return n*d

def lesen(rows,e,mode,wechsel=None):
    if wechsel is not None:
        require(e==32768 and mode=="Regel" and type(wechsel) is int and 1<=wechsel<=30,"Wechsel")
    require(e in (32768,65536) and mode in ('Regel','Fest'),'Variante')
    n=128 if mode=='Regel' else 512
    prev=None
    impulses=[]
    out=[]
    seen=set()
    for i,row in enumerate(rows):
        need={'n','id','vorher','winkel','rad','tempo'}
        if i<2:need.add('feld')
        require(set(row)==need and row['n']==8+i and i<=32,'Kontakt')
        require(row['vorher']==prev and type(row['id']) is str and len(row['id'])==64 and row['id'] not in seen,'Reihenfolge')
        prev=row['id']
        seen.add(prev)
        require(len(row['winkel'])==2 and len(row['tempo'])==(0 if i else 2),'Paare')
        for v in row['winkel']+row['tempo']:tick(v)
        if i<2:tick(row['feld'])
        r={'N':n}
        if i==0:
            require(row['rad']==[],'Anfang')
            probe=row['tempo']
            om=[32*tick(v) for v in probe]
            start=tick(row['feld'])
        else:
            eta=ONE/(65536 if wechsel is not None and i>=wechsel+2 else e)
            c,m,t=wheel(row['rad'],eta)
            times=[]
            for o,y,z in zip(om,row['winkel'],impulses[-1],strict=True):
                change=n*tick(y)-out[-1]['N']*tick(z)
                require(o.a>0 and change.a>0,'Bewegung')
                times.append(change/o)
            a,b=times
            both=a.meet(b)
            require(both is not None and both.a>t.b,'Radzeit')
            r.update(A=a,B=b,C=c,Mitte=m,Aktiv=t,Positiv=c.a>0 and m.a>0)
            if i==1:
                diff=tick(row['feld'])-start
                require(diff.a>0,'Eichung')
                rate=diff/a
                r['Gang']=rate
            else:
                r['Schaetzung']=rate*b
            om=[x-2*tick(y) for x,y in zip(om,row['winkel'],strict=True)]
        require(all(x.a>0 for x in om),'Umkehr')
        out.append(r)
        impulses.append(row['winkel'])
        if mode=='Regel' and i<32:n=wahl(probe,impulses,n)
    return out

if __name__=='__main__':
    for line in sys.stdin:
        output=lesen(*json.loads(line))
        print(json.dumps(output,default=lambda val:val.pack(24),separators=(',',':')),flush=True)
