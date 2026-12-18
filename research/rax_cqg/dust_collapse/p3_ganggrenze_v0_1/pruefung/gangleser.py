# SPDX-License-Identifier: Apache-2.0
"""Kausale Kopplung und Auswertung der Impulse, aufbauend auf #564."""
import sys,json
from pathlib import Path
sys.path[:0]=[str(Path(__file__).resolve().parent/"basis"/"vorstudie")]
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

def winkel(rows,e,mode,wechsel=None):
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
        require(set(row)==need and row['n']==8+i and i<=50,'Kontakt')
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
        if mode=='Regel' and i<50:n=wahl(probe,impulses,n)
    return out

from lesung import active
eta=ONE/65536
lam=(1+eta)*(1+eta)

def wiederaufbau(q,c,m,W):
    # q ist das Tempo unmittelbar NACH dem Abgriff.
    free=[]
    for x in q:
        W=W-(lam-1)*x*x/2
        v=x*x-2*W
        require(v.a>0,'Energie')
        free.append(v.sqrt())
    return active(free,ZERO,c,m),W

def rad(rows):
    require(2<=len(rows)<=51,'Länge')
    out=winkel(rows[:2],65536,'Regel')
    P=[tick(x)for x in rows[0]['tempo']]
    J8=[tick(x)for x in rows[0]['winkel']]
    J9=[tick(x)for x in rows[1]['winkel']]
    W=sum((j*34*p for j,p in zip(J8,P,strict=True)),ZERO)
    G=sum((j*(32*p-2*j)for j,p in zip(J9,P,strict=True)),ZERO)
    require(G.a>0,'Winkel')
    d=tick(rows[1]['feld'])-tick(rows[0]['feld'])
    seen={rows[0]['id'],rows[1]['id']}
    for i,row in enumerate(rows[1:],1):
        if i>1:
            require(set(row)=={'n','id','vorher','tempo','winkel','rad'} and row['n']==8+i,'Felder')
            require(row['vorher']==rows[i-1]['id'] and type(row['id']) is str and len(row['id'])==64 and row['id'] not in seen,'Kette')
            seen.add(row['id'])
            require(row['tempo']==row['winkel']==[],'Winkel fehlen absichtlich')
        c,u,t=wheel(row['rad'],eta)
        require(c.a>0 and u.a>0,'Krümmung')
        q=[tick(x)/eta for x in row['rad']]
        if i>1:
            require((lam*q[0]*q[0]/2-last*last/2-(G if i==2 else ZERO)).zero(),'Anschluss')
        last=q[-1]
        t0,W=wiederaufbau(q,c,u,W)
        if i==1:
            W+=G
            R=out[1]['A']-t
            require(R.a>0,'Rücklauf')
            g=d/(t0+R)
            h=out[1]['Gang']
            out[1].update(FreierGang=g,R=R,Frei=t0+R,W=W)
        else:
            out.append(dict(Gemessen=h*(t+R),Korrigiert=g*(t0+R),Konstant=d,Frei=t0+R,W=W))
    return out

def lesen(rows,mode):
    require(mode in ('Fest','Regel','Rad'),'Gerät')
    return rad(rows) if mode=='Rad' else winkel(rows,65536,mode)

if __name__=='__main__':
    for line in sys.stdin:
        print(json.dumps(lesen(*json.loads(line)),default=lambda val:val.pack(24),sort_keys=True,separators=(',',':')),flush=True)
