# SPDX-License-Identifier: Apache-2.0
"""Erst nach Erzeugung der Tafel. Abgleich mit den Originalgleichungen in I1.3."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from entwurf import *
from empfaenger import antwort,TAFEL,signal
from intervall import system,PARTS,parameter
from lokal import kern,zustand
def ersetze(p,x):
    v=Poly()
    for k,c in p.items():
        w=Poly(c)
        for j in k:w*=x[j] if j>=0 else sym(j)
        v+=w
    return v
def pruefe():
    count=0
    for s in [-1,1]:
        eq,b,free,E=aufbau(s)
        n=len(b)//2
        assert (n,s) in [(25,-1),(26,1)]
        assert all((3,i) not in E and (i,3) not in E for i in (16,19))
        assert all(e in E for e in [(0,2),(2,15),(15,16),(16,19),(19,21)])
        for t,(l,r) in P.items():
            assert PARTS[t]==[l,r] and TAFEL['regeln'][t]['D']==list(map(str,(l,r)))
            alt,f,u,w,edges,G,j2,d=system(t,n,l,r)
            assert E==edges and f==free
            assert d==(l+r+(r-l)*sym(-1))/(2*10**6)
            assert tuple(parameter(t,n,d)[0])==eingabe(t,s,10**6*d)
            # Verschiebe die freien Koordinaten der alten Gleichungen auf die
            # neue Basis. Die Zahlen aus Kerne.json müssen dabei herausfallen.
            x=[]
            for i,k in enumerate(free):
                v=(u+w)[k]
                a=b[k]+sym(i)
                x.append(a-(v-sym(i)))
                assert ersetze(v,x)==a
            for p,v in zip(alt,spez(eq,t,s),strict=True):
                assert ersetze(p,x)==v
                count+=(len(free)+2)*(len(free)+3)//2
            # Der Signalgeber erzeugt ohne Ordnungsindex beide Möglichkeiten.
            for D in [l,r,Q(1941),(l+2*r)/3,(2*l+r)/3]:
                dd=D/10**6
                inp=dd if t!='U' else None
                assert signal(t,dd)==zustand(t,inp)
                mu,delta=signal(t,dd)
                for a in kern(t,inp):
                    pair=antwort(t,dd,a.nach15)
                    if a.nach15==mu-s*delta:
                        assert a.nach3==eingabe(t,s,D)[2]
                        (xl,xh),(yl,yh)=pair
                        assert 0<yl<=yh<xl<=xh<Q(1,8)
                        assert all(s*(y-Q('.0252')*x-Q('.005476'))>Q('.000026') for x in (xl,xh)for y in (yl,yh))
                try:antwort(t,dd,mu)
                except ValueError:pass
                else:raise ValueError('Ungültiger Kanalwert wurde akzeptiert')
    print('PASS unveränderte stationäre Gleichungen und Vorgaben,',count,'Koeffizienten einschliesslich Nulltermen.')
if __name__=='__main__':pruefe()

