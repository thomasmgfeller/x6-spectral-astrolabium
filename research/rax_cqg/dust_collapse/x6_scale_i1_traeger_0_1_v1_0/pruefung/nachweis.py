# SPDX-License-Identifier: Apache-2.0
"""Geometrie, Bewegung, Energie, erste und zweite Variation. Kein numerischer Integrator."""
from pathlib import Path
import sys
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from traeger import (W,A,Q,B,P,L,R,G,Q0,I,MU,KAPPA,comb,val,d,integral,mul,
                      hub,spur,sk,skala,diff,invers,potential,richtung,chi)
sys.path.insert(0,str(Path(__file__).resolve().parent/'ref'))
import kanal

def profil():
    b=B
    assert d(b)==(0,)*4+tuple(630*(-1)**i*comb(4,i) for i in range(5))
    for j in range(5):
        assert val(b,0)==0 and val(b,1)==int(j==0)
        b=d(b)
    assert val(integral(B),1)==Q(1,2)
    assert G==Q(38251,92378)
    assert P*L*Q(3,4)==1 and R*L==4
    assert 2*P*G/R*P+P**2*L/2==I==Q(1393376,969969)
    assert Q0==Q(914403,1478048)
    assert MU==Q(969969,2786752) and MU*I==Q(1,2)
    for t,h in [(0,0),(Q(1,16),0),(Q(9,32),Q(1,6)),(Q(1,2),Q(1,2)),
                (Q(23,32),Q(5,6)),(Q(15,16),1),(1,1)]:
        assert hub(t)[0]==h
    # B'=630 r^4 (1-r)^4. B''=2520 r^3 (1-r)^3(1-2r).
    assert Q(630,4**4)<Q(5,2) and Q(2520,4**3)<40
    a=P*R*Q(5,2)
    j=P*R**2*40
    assert P<2 and a<18 and j<1300
    assert MU*(P**2+a**2/KAPPA**2)<Q('0.855')
    # Globale Kraftgrenzen in Vielfachen von w. |e|<=1/4 im inneren Träger.
    b=Q(1,2)+MU*(a/4+KAPPA**2/32)
    gy=MU*(a+KAPPA**2/4)
    gx=MU*(2*a/4+2*KAPPA**2/4)
    gz=MU*(j+KAPPA**2*P)/4
    assert b<28 and gy<208 and gx<405 and gz<430
    dc=Q(5,2)*Q(64,3)/2
    gy+=b*dc
    gx+=2*b*dc
    gz+=P*b*dc
    # Ring |h| <= 1/4, |y| < 9/8, |grad h| < 9/4, |eta'|<=80.
    ring=Q(17,32)
    gr=Q(9,4)*(Q(1,4)+dc*ring)
    assert max(gy,gr)<1000 and gx<2000 and gz+80*(b+ring)<4000
    assert W*MU*a<Q('0.758')
    assert Q('0.0505127')<W*MU*P**2/2<Q('0.0505128')
    assert W/2-W*MU*P**2/2>Q('0.0119872')
    print('Hub | Integral der quadrierten Geschwindigkeit =',I,'| m/w =',MU,'| globale Potentialgrenze unten 0')
    print('Kräfte | pro w kleiner als 2000, 1000, 4000 (x, y, z) | auf der Bahn bei w=1/8 kleiner als 0.758')

def ableitungen():
    # Rationale Parametrisierung des Einheitskreises. Identitäten als Polynome.
    c=(1,0,1)
    u,v=(0,2,0),(1,0,-1)
    plus=lambda a,b: tuple(x+y for x,y in zip(a,b,strict=True))
    assert plus(mul(u,u),mul(v,v))==mul(c,c)
    assert plus(c,v)==(2,0,0)
    # d' = (2-2x², -4x)/(1+x²)²
    deriv=lambda a: tuple(x-y for x,y in zip(mul(d(a),c),mul(a,d(c)),strict=True))
    du,dv=deriv(u),deriv(v)
    assert du==(2,0,-2,0) and dv==(0,-4,0,0)
    assert not any(plus(mul(du,u),mul(dv,v)))
    assert plus(mul(du,du),mul(dv,dv))==tuple(4*b for b in mul(c,c))+(0,0)
    # Polynome in separaten Symbolen für f, v, a, j, y.d, y², y.d'.
    # Vor Einsetzen der Sollbahn wird der volle Potentialkern differenziert.
    from bestand22.bestand import P as Poly
    const=lambda x: Poly(x)
    var=lambda i: Poly({(i,):Q(1)})
    f,s,a,j,Y,Z,YP=[var(i) for i in range(7)]
    def partial(p,i):
        return Poly({t[:t.index(i)]+t[t.index(i)+1:]:h*t.count(i) for t,h in p.items() if i in t})
    def ideal(p):
        r=const(0)
        for t,h in p.items():
            m=const(h)
            for k in t:m=m*[f,s,a,j,f,f*f,const(0)][k]
            r=r+m
        return r
    U=const(Q(1,2))+MU*(-Q(1,2)*s*s-a*(Y-f)+Q(KAPPA**2,2)*(Z-2*f*Y+f*f))
    Xkraft=-partial(U,4)*YP
    Zkraft=-partial(U,0)*s-partial(U,1)*a-partial(U,2)*j
    assert not ideal(Xkraft) and not ideal(Zkraft)
    assert not ideal(partial(U,4)+2*f*partial(U,5)+MU*a)
    assert not ideal(U+Q(1,2)*MU*s*s-const(Q(1,2)))
    assert not (Xkraft-MU*(a+KAPPA**2*f)*YP)
    assert not (Zkraft-MU*(j+KAPPA**2*s)*(Y-f))
    # Bei x=0, z=1/2, Querabweichung 10^-6.
    ex=Q(1,10**6)
    D=potential(0,(ex,Q(1,2)),Q(1,2))-potential(0,(0,Q(1,2)),Q(1,2))
    assert D==W*MU*KAPPA**2*ex*ex/2
    F=W*MU*KAPPA**2*ex
    assert Q('0.0001002')<F<Q('0.0001003')
    print('Gradient | erkannter Quereffekt bei x=0 und t=1/2 | Kraft',F,'| Potentialzuwachs',D)

def pruefe():
    # δB und δT für die gesamte Ruhezone, nicht nur diskrete Fälle.
    # S/w = MU*Integral f'² - T. Entwicklung T=1+h.
    alt=(Q(-1,2),-1,Q(-1,2))
    neu=(MU*I-1,-1,0)
    assert tuple(x-y for x,y in zip(neu,alt))==(0,0,Q(1,2))
    assert neu[:2]==alt[:2] and W*neu[0]==-Q(1,16)
    assert W*(neu[1]-alt[1])==0
    assert W*(1-Q(101,100))==-Q(1,800)
    assert W*Q(1,100)**2/2==Q(1,160000)
    n=0
    for x,t in product(map(lambda j:Q(j,8),range(-8,9)),(Q(k,64) for k in range(65))):
        r=spur(x,t)
        assert r['H']==W and r['potential']>=0 and r['takt']==W/2
        assert sk(r['p'],r['p'])==2*r['bewegung']*W*MU
        assert sk(r['kraft'],r['kraft'])==(W*MU*hub(t)[2])**2
        assert sk(r['y'],r['y'])==hub(t)[0]**2
        assert sk(r['p'],r['kraft'])/(W*MU)==W*MU*hub(t)[1]*hub(t)[2]
        if t>=Q(31,32):assert invers(r['y'])==x and not any(r['p'])
        n+=1
    assert n==1105
    for off,end in product([Q(-1,64),0,Q(1,64)],[Q(63,64),1,Q(65,64)]):
        assert off<=Q(1,16) and end+off>=Q(31,32)
        for x in (-1,0,1):
            start=spur(x,0,phase=off)
            stop=spur(x,end,phase=off)
            assert start['y']==(0,0) and not any(start['p']) and not any(stop['p'])
            assert stop['y']==richtung(x)
    print('Bahn |',n,'rationale Kontrollen und 27 Randfälle | J0 = +1/8, J1 = -1/8 für den Ersatzanteil')
    print('Dauer 101/100 | Differenz Wirkung +1/160000 | Differenz J0 -1/800 und J1 +1/800')

def daten():
    assert A==kanal.A
    M=max(Q(sum(j*abs(v) for (_,j),v in z.items()),kanal.N) for z in kanal.C.values())
    assert M<Q('5.105536e-6')
    for delta,K,bound in [(Q('9e-7'),None,Q('9.20e-12')),(Q('2.5e-8'),524288,Q('9.995e-12'))]:
        budget=Q('1e-18')+M*(2*delta/(1-delta)+(Q(1,K) if K else 0))
        assert budget<bound<Q('1e-11')
        print('A3 | Koordinatenfehler',delta,'| Stufen',K or 'ideal','| Grenze kleiner als',bound)
    n=0
    for i in range(-100,101):
        x=Q(i,100)
        h=richtung(x)
        assert invers(h)==x and h[1]>=0
        for s,D in product([-1,1],[1941,Q('1941.875'),Q('1942.75')]):
            def rechnung(xx,K):
                p=kanal.relais1(kanal.sende0(D,xx*A,K))
                return kanal.vorhersage3(kanal.schalter2(p,s))[0]
            ref=rechnung(x,None)
            delta=Q('2.5e-8')
            for du,dv in product((-delta,delta),repeat=2):
                xx=invers((h[0]+du,h[1]+dv))
                assert abs(rechnung(xx,524288)-ref)+Q('1e-18')<Q('9.995e-12')
                n+=1
    assert n==4824
    print('Anschluss |',n,'Vergleiche mit I1.21 inklusive beider Zweige')
if __name__=='__main__':
    profil()
    ableitungen()
    pruefe()
    daten()
