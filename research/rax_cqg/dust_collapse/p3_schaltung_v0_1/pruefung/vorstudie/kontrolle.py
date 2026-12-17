# SPDX-License-Identifier: Apache-2.0
"""Vorzeichenprüfung ohne Newton-Schritte. Grenzen der im Bericht genannten Aussagen."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from historie import *
from intervall import span
def check():
    data=load(ROOT/'daten/Lastbereich.json');src=load(a.OLD/'daten/Eingaben.json')
    S=a.S;G=a.gM;eps=num('1/1000000')
    count=0
    for tag,g in data.items():
        start=src[tag]['start'];k,h=map(read,(start['k'],start['H']))
        m=h/k
        assert m.a>4*B and m.b<num('4.001').a and k.a>104*B and h.a>400*B
        for d in g.values():
            t=[read(start['zeit']['7'])]+[read(y['x'][0])for y in d['Reihe']]
            u=read(d['Reihe'][-1]['x'][2])
            c=[-8,16,-9]
            A=total(v*(t[-1]-x)for x,v in zip(t[:3],c))
            D=total(v*sq(t[-1]-x)for x,v in zip(t[:3],c))
            assert num('-1.025').a<A.a<=A.b<num('-0.908').a and D.b<num('-16').a
            assert num('-0.0197').a<u.a<=u.b<num('0.009').a
            assert read(d['Endimpuls']['u10']).b<-7*B
            count+=1
    # Widerspruch aus mu >= -1/1000, d>0, 0<w<1 und den drei Feldgleichungen.
    # U = (m U10 +1 -d -v)/(m-2), v > -1.
    assert (num('-0.0197')-num('0.001')/400).a>num('-0.020').a
    assert ((num('4.001')*num('0.009')+2)/2).b<num('1.019').a
    assert (1+num('1.019')+(num('1.025')+eps)/104).b<num('2.04').a
    assert (num('-0.908')+G*num('2.04')).b<num('-0.907').a
    assert (1-num('0.020')-eps/104).a>num('0.979').b
    upper=-16-2*num('0.908')*num('0.979')+G*sq(num('2.04'))
    dmax=S*(19+upper)/2
    low=S*(1-num('0.020')-dmax/104)
    assert low.a>num('0.00385').b
    assert (-num('0.907')*low+eps+dmax).b<num('-0.001').a
    assert count==56
    print('PASS analytischer Widerspruch aus 56 Originalbereichen, auch bei kleiner neuer Zeitlast und variabler Trägerkopplung')
    g=load(HERE/'daten/Grenzen.json')
    for key,lo,hi in [('mu','-0.002050','-0.001779'),('Netto','0.000054','0.16041'),
                      ('Bziel','7.1066','7.1167'),('GewinnPaar','5.936','8.279'),('M','0.01471','0.01633'),
                      ('d','0.98041','1.00901'),('w','0.00385','0.00397'),('Mehrlast','0.00190','0.00219'),
                      ('Zeit','-0.17666','-0.01512'),('Spitze','43','44.029')]:
        x=read(g[key]);assert num(lo).b<x.a<=x.b<num(hi).a,key
    steps=load(HERE/'daten/Folgeschritte.json')
    z=[(p['Zyklen'],p['Schaltungen']) for rec in steps.values() for r in rec.values() for p in r.values()]
    assert len(z)==1512 and min(x for x,y in z)==4608 and max(x for x,y in z)==14754
    assert max(y for x,y in z)==18
    print('PASS Berichtsgrenzen, Schaltzahl und Reichweiten')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    check()
