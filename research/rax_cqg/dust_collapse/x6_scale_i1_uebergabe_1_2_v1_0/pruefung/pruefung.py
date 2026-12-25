# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from itertools import product
import sys
if not __debug__:raise SystemExit('Ohne Optimierung starten.')
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from relais import (F,W,MU,hub,sk,skala,diff,richtung,invers,A,L,E,R,C,M,K,profil,potential,lokal,abweichung)
from traeger import spur,P,Q0,I
import simulation
sys.path.insert(0,str(root/'ref'/'bestand22'))
import bestand as b
sys.path.insert(0,str(root/'ref'/'ref'))
import kanal

def variation():
    assert b.B==1+L and E-W==R==F(1,524288) and W==F(1,8)
    assert b.S==2**21 and M*I/L==W*L**2/2
    assert MU*P**2*(1+(F(5,2)*F(32,7)/K)**2)<F(855,1000)
    for s in [-1,1]:
        b.zweig(s)
        j=kanal.schalter2(kanal.sende0(1941,0),s).j2
        e,c,f,t,w,eq,_,_=b.system(s,[F('-.187'),F('3.465'),j],F(1941),F(),F(2049),F(-3))
        assert c[0,1]==c[1,2]==1 and w[1]==w[2]==b.Poly(W)
        assert t[1]==b.Poly(1) and t[2]==b.Poly(1+L)
        full=sum(k*(t[i]-w[i]*t[1] if i in b.AUS else w[i]*(t[i]-t[1]))
                 for (a,i),k in c.items() if a==1)-W
        assert full-F('3.465')==eq[len(f)+1]
        rest=full+W-E
        assert rest+E-W==full
        assert F('3.590')-E+E-W==F('3.465')
        print('N'+str(e+1),'| komplette J1-Zeile einschliesslich offener Enden | Rest auf Lösung',F('3.590')-E)
    x,y,z,u,w=map(b.var,(0,1,2,101,102))
    a,t=y-x,z-y
    old=-F(1,2)*(u*a*a+w*t*t)
    new=u*(F(1,2)-a)+w*(L**2/2-L*t)
    D=new-old
    assert D==F(1,2)*(u*(a-1)*(a-1)+w*(t-L)*(t-L))
    v={0:0,1:1,2:1+L,101:W,102:W}
    assert not D.setze(v)
    assert all(not D.d(i).setze(v) for i in (0,1,2,101,102))
    assert D.d(1).d(1).setze(v)==b.P(2*W)
    assert D.d(0).d(1).setze(v)==D.d(1).d(2).setze(v)==b.P(-W)
    battery=-(w*L-u)*a
    assert [battery.d(i).setze(v) for i in (0,1,2,101,102)]==list(map(b.P,(R,-R,0,1,-L)))
    assert not (battery+(w*L-u)*a)
    assert abweichung(F(1),L+F(1,1000))==(F(1,16000000),0,-F(1,8000),F(1,8000),0,F(1,2000000))
    print('PASS | Wirkung, fünf erste Ableitungen, Zeitkrümmung, Speicher vor 1, Lastaufteilung und Laufzeit')

def tests():
    count=0
    for i in range(-32,33):
        x=F(i,32)
        # Ausschliesslich der Zustand am Schnitt geht an die Mechanik.
        stop=spur(x,1)
        for k in range(65):
            t=L*k/64
            q,p,V,T,free=lokal(stop['y'],stop['z'],t)
            f,v,a,j,B,H=profil(1+t)
            assert sk(q,q)==f*f and sk(p,p)==2*M*T and V>=0
            assert sk(p,skala(M*a,stop['y']))==M*M*v*a
            assert free==(k>=62)
            if free:assert invers(q)==x and p==(0,0)
            count+=1
    print('PASS |',count,'Bahnwerte mit Brüchen')
    n=m=0
    for x,phi,da,dt in product([F(-1),F(-1,2),F(),F(1,2),F(1)],*[[F(-1,128),F(),F(1,128)]]*3):
        stop=spur(x,1+da,phase=phi)
        assert stop['H']==W and stop['p']==(0,0)
        q,p,V,T,ok=lokal(stop['y'],stop['z'],L+dt)
        assert ok and q==stop['y'] and V==C and p==(0,0)
        DI,J0,J1,J2,du,dw=abweichung(1+da,L+dt)
        assert J0+J1+J2==0 and J1==W*(da-dt) and DI==W*(du+dw)
        n+=1
    for i in range(-100,101):
        x=F(i,100)
        y=spur(x,1)['y']
        q=lokal(y,F(1),L)[0]
        for D,s in product([1941,F('1941.875'),F('1942.75')],[-1,1]):
            def vorgabe(a):
                return kanal.vorhersage3(kanal.schalter2(kanal.sende0(D,a),s))
            assert vorgabe(A*invers(q))==vorgabe(A*x)
            m+=1
    print('PASS |',n,'Zeitfälle und',m,'Vergleiche mit I1.21')
    # Das Auslesen ignoriert den Sender. Rotierte Eingabe mit gleichem Energieinhalt.
    y=richtung(F(1,1000))
    assert lokal(y,F(1),L)[0]==y and y!=richtung(0)
    print('PASS | falsche Richtung trotz gleicher Energie')
if __name__=='__main__':
    variation()
    tests()
    simulation.check()
    print('PASS I1.23 | Lokale Kopie mit offener Energiebilanz am Eingang. P3 HOLD.')
