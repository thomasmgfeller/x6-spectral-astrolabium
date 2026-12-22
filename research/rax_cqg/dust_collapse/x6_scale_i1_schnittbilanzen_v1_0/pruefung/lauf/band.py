# SPDX-License-Identifier: Apache-2.0
"""Gleichmässiger Vergleich des Kindgesetzes mit dem polynomialen Referenzstamm."""
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'schluss'))
from schluss import (schalte,FENSTER,Q,band,mal,plus,sub,norm,TAU,feld,struktur,W,schichten,I)

def betr(v):
    return max(abs(v.l),abs(v.h))
def pruefe(typ,n,P,team,kinder,c):
    s=2*n-51
    p=feld(typ,s)
    assert all(abs(v)<19 for d in FENSTER[typ] for v in schalte(typ,d,s,0)[:3])
    assert Q('3.16666')<band(p['t3']).l<=band(p['t3']).h<Q('3.16667')
    t={i:p['t'+str(i)] for i in range(1,24) if i not in (8,9,10)}
    t[0]={}
    w=p['w23']
    ue=t[23]
    m=len(kinder)
    b=(-9,16)[m-1]
    assert m==(3+s)//2 and kinder==set(range(23,n-1))
    assert all(t[23]==p['t'+str(i)] and w==p['w'+str(i)] for i in kinder)
    assert all(c[21,e]==b for e in (n-1,n))
    for j in (21,23):
        assert {k for i,k in c if i==j}==({n-1,n}|(kinder if j==21 else set()))
        assert set(P[j])=={i for i,k in c if k==j}
    def G(j):
        return plus(*(mal(c[i,j],sub(t[j],t[i])) for i in P[j]))
    gu=G(23)
    A=sum(c[i,23] for i in P[23])
    x=sub(ue,t[21])
    assert A>0 and band(gu).l>19 and band(x).l>1
    assert min((band(ue)-band(t[j])).l for j in team-kinder|P[23])>1
    F=plus({0:Q(19)},*(mal(c[i,23],mal(sub(ue,t[i]),sub(ue,t[i]))) for i in P[23]))
    assert norm(F)<Q('1.8e-27')
    # Monotonie auf dem Intervall um die alte Uhr, dann Rundung nach unten.
    radius=Q('1e-28')
    assert band(gu).l-A*radius>19 and 38*radius>norm(F)
    dt=norm(F)/38+Q(1,10**68)
    assert dt<radius
    assert (2*betr(band(gu))+2*A*radius)/10**68<Q('1e-65')
    den=plus(mal(m,x),mal(b,gu))
    D=abs(den[0])-sum(abs(v) for k,v in den.items() if k)-abs(m+b*A)*dt
    assert D>160
    # R ist genau die alte Reaktionsabweichung an 21 nach Einsetzen der Kindzeile.
    R=sub(plus(mal(w,den),mal(b*W,x)),mal(p['w21'],G(21)))
    dw=(norm(R)+(abs(m+b*A)*norm(w)+abs(b)*W)*dt)/D
    assert band(w).l-dw>Q('9e-8') and band(w).h+dw<1
    dL=dw*(norm(gu)+A*dt)+norm(w)*A*dt
    dT=dt+dL/W
    assert band(x).h+dt<Q('1.5') and band(gu).l-A*dt>19
    assert (band(w).l-dw)*(band(gu).l-A*dt)/W>Q('1.94')
    # Exakter Fehlertransport ausserhalb der geschlossenen Zeilen von 21 und Kindern.
    e=n-1
    # Direkter Vergleich zur alten Enduhr erst nach Herleitung.
    T0=p['t'+str(e)]
    Rh=sub(mal(W,sub(T0,ue)),mal(w,gu))
    R21=sub(plus(mal(m,mal(w,x)),mal(b*W,sub(T0,t[21]))),mal(p['w21'],G(21)))
    direkt=(m*((norm(x)+dt)*(W*dt+norm(Rh))+norm(w)*dt*norm(sub(mal(A,x),gu)))+norm(R21)*(norm(gu)+A*dt))/(W*D)
    assert direkt<Q('1.36e-25')
    delta={}
    for i in range(23):
        if i in (8,9,10,21):continue
        co=[c.get((i,j),0) for j in kinder]
        assert len(set(co))==1 and c.get((i,e),0)==c.get((i,n),0)
        delta[i]=m*abs(co[0])*((norm(sub(ue,t[i]))+dt)*dw+norm(w)*dt)+abs(c.get((i,e),0))*W*dT
    assert c[17,23]==c[20,23]==16 and c.get((17,e),0)==c.get((20,e),0)
    paar=m*16*norm(sub(t[17],t[20]))*dw
    assert max(delta.values())<Q('1e-27') and paar<Q('1e-48')
    assert dT<Q('5.89e-24') and dw<Q('3e-31') and dt<Q('2.73e-30')
    assert D>177 and D>=(177 if n==25 else 319)
    assert Q('6.9e-21')+max(delta.values())<Q('6.91e-21')
    assert Q('5e-42')+paar<Q('5.01e-42')
    print(typ,n,'direkt zu T0 ×10^36 ≤',-(-direkt*10**36//1),'D×10^3 ≥',int(D*1000),'×10^36 obere Schranken',*(-(-v*10**36//1) for v in (dt,dw,dT,max(delta.values()))),
          'Paar ×10^60 ≤',-(-paar*10**60//1),flush=True)
if __name__=='__main__':
    for n in (25,26):
        netz=struktur(n)
        for typ in 'LBU':pruefe(typ,n,*netz)

    # Mit den in I1.9 erneuerten Referenzschranken und den Zeitgrenzen des Schnittpakets.
    r=Q('6.91e-21')
    tq=2**21*Q('1.71e-24')+7*r
    tk=39*Q('4.6e-25')+400*Q('1.71e-24')+7*16*r+125*(34*(Q('1e-55')+Q('1e-52'))+Q('1e-55'))
    # Auch die Projektion des Online-Lesers darf das endliche t16 verwenden.
    assert 125*34*Q('1e-55')/19<Q('3e-53') and 7*(5*20+34*25)<10000
    tk+=Q('3e-49')
    assert tq<Q('3.64e-18') and tk<Q('7.75e-19')
    print('PASS | 6 Quader, Kinduhren und Gewichte lokal, Schnittfehler Q < 3,64e-18 und K < 7,75e-19')
