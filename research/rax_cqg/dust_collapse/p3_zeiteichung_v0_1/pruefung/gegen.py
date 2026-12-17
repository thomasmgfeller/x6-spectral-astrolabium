# SPDX-License-Identifier: Apache-2.0
"""Mechanische Zeit der Kontakte 8 bis 10 mit den Drehungen aus #554.

Die Präfixe werden aus den Eingängen bis 7 rekonstruiert und an den Siegeln
aus #553 geprüft. Die Zeit eines Phasenbogens folgt aus der Halbwinkel-
identität. Nur die Gleitkommaprobe benutzt die so berechneten Dauern.
"""
import sys
from math import atan2,fsum,sqrt
from pathlib import Path

BASE=Path(__file__).resolve().parent/'vorstudie'
V555=BASE/'vorstudie'/'vorstudie'
sys.path[:0]=[str(V555),str(V555/'vorstudie')]
import historie as h
import drehung as rot

def zeit(a,q,w):
    # Die erste Komponente der Drehung wächst von a auf a+w.
    # Für q>0 gilt tan(w*Dauer/2)=w/(q+q_end).
    end=sqrt(q*q-w*(2*a+w))
    tau=2*atan2(w,q+end)/w
    assert tau>0 and end>sqrt(2)
    return tau,end

def kontakt(zustand,row,H,key):
    p,q,heat=zustand
    label=str(7+len(key))
    j={'t'+i:rot.real(v) for i,v in row['F'].items()}
    j['t'+label]=rot.real(row['T'])
    j['u'+row['parent']]=rot.real(row['U'])
    j['u'+label]=rot.real(row['V'])
    j['t*']=float(h.Q(h.L[key[-1]]))
    j['u*']=-rot.real(row['U'])-rot.real(row['V'])
    C=(H.mid()/h.B)*fsum(rot.real(s)**2 for s in row['s'].values())
    # 1. Spannen, 2. Übertragung, 3. Entspannen mit 1/16 Verlust.
    a,b=zeit(0.,q,sqrt(2*C))
    w=sqrt(2*rot.norm(j))
    proj=fsum(v*p.get(i,0.) for i,v in j.items())/w
    c,d=zeit(proj,b,w)
    w=sqrt(2*(1-1/16)*C)
    e,f=zeit(-w,d,w)
    # Der alte Löser berechnet die Drehwinkel mit arcsin und atan2.
    # Er prüft alle drei Phasen an je neun Stellen gegen das Budget 64.
    nxt=rot.single(p,q,heat,j,C,1/16)
    assert abs(f-nxt[1])<1.e-11
    return a+c+e,nxt

def vorher(n):
    _,links,E,_=h.a.graph0(n)
    adressen={}
    for i in (8,9,10):
        assert {a for a,b in links if b==i}=={i-1}
        past=h.a.past(E,i)-{i}
        assert past==h.a.past(E,i-1)
        assert past.isdisjoint({21,*range(23,n)})
        adressen[i]={str(a) for a in past if sum((a,b) in E for b in past)<4}
    return adressen

def probe():
    src=h.load(h.a.OLD/'daten/Eingaben.json')
    end=h.load(BASE/'daten/Perioden.json')
    aktiv={n:vorher(n) for n in (25,26)}
    out={}
    count=0
    for tag,mode,H,cases in h.cases():
        # Für die Laufzeiten gibt es keine Aufteilung nach den Eltern von X.
        # Die Belegung vor X ist bei allen Elternvarianten identisch.
        start=end[tag+'/'+mode+'/10']['start']
        assert all(obj['start'][a]==start[a]
                   for k,obj in end.items() if k.startswith(tag+'/'+mode+'/')
                   for a in ('P','Q','V'))
        t={'':h.read(src[tag]['start']['zeit']['7'])}
        bank={'':({},sqrt(128.),0.)}
        tests={}
        for key in h.KEYS:
            row,_,stock=cases[key]
            prev=key[:-1]
            i=7+len(key)
            assert set(row['F'])==aktiv[int(tag[:2])][i] and row['parent']==str(i-1)
            t[key]=h.read(row['x'][0])
            dt=t[key]-t[prev]
            assert dt.a>0
            tau,bank[key]=kontakt(bank[prev],row,H,key)
            p,q,heat=bank[key]
            for field,sub in stock.items():
                for name,z in sub.items():
                    assert abs(p[field+name]-rot.real(z))<1.e-11
            if i==10:
                for name,value in [('P',p['u10']),('Q',heat),('V',q*q/2)]:
                    lo,hi=start[name]
                    assert lo/10**24-1.e-10<=value<=hi/10**24+1.e-10
            tests[key]=(dt.mid()/h.B,tau)
            count+=1
        for word in h.WORDS:
            out[tag,mode,word]=[tests[word[:i]] for i in (1,2,3)]
    assert count==2184 and len(out)==1512
    return out

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions erforderlich')
    result=probe()
    print('PASS 2184 Präfixe, 1512 Wörter mit je 3 mechanischen Laufzeiten, Anschluss an #557')
