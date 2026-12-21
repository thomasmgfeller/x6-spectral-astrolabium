# SPDX-License-Identifier: Apache-2.0
"""Zeitfenster, Induktion und signierte Gegenbeispiele auf dem Gitter von #592."""
from fractions import Fraction as Q
import beweis as B
from beweis import I,S

E=Q(1,16384)
N=4096
def nachweis():
    # Hülle für jede neue Rampeneingabe nach beliebiger frischer Referenz.
    r=Q(1,1024)
    a=B.passage(Q(21,4)*r,r,E,N)
    assert a['p_innen']<Q(21,10000) and a['q_innen']<Q(16,10000)
    assert a['L_innen']<Q(58,10000)
    assert a['Kraft_s']<Q(53,1000) and a['Kraft_b']<40
    assert a['phi']<Q(631,100000) and a['d']<Q(641,100000)
    assert a['q']<Q(112,100000) and a['p']<Q(208,100000)
    assert a['Austrittsfehler']<Q(772,100000)<Q(1,112)
    assert a['Eintrittsfehler']<Q(65,10000)<Q(1,12)-Q(1,16)
    assert a['bei_u_1']<Q(434,100000) and a['bei_T_1']<Q(753,100000)
    # Neu prüfen, da die alte Eingangsbox von #592 vergrössert ist.
    shift=Q(58,10000)
    t0=a['phi']/(1-a['p'])
    assert Q(9,8)*max(shift,t0)<Q(1,64)
    assert Q(1,8)+Q(71,1000)+Q(31,32)*t0<Q(13,64)
    assert (Q(1,4)-shift)*Q(9019,10000)+Q(1,8)-Q(1,64)>Q(17,64)
    assert a['d']+(Q(1,4)+shift)*(1+a['q'])<1
    assert a['q']+Q(35,512)/4<Q(1,50)
    assert 5+a['bei_T_1']+5*(1+Q(1,50))<11
    assert Q(1,32)+Q(5,4)*(Q(1,4)+shift)<1
    # Das Resetmodul liegt zwischen Schreiben und Last.
    lo=(Q(11,8)-Q(1,16))/Q(9,8)
    hi=(Q(19,8)+Q(71,1000))/Q(7,8)
    assert lo==Q(7,6) and hi<Q(14,5)
    assert lo-(lo+1)/64>Q(11,10)
    assert hi+(hi+1)/64<3
    assert Q(33,10)*(1-r)-r>3 and Q(39,10)*(1+r)+r<4
    assert Q(1,64)>max(a['phi'],a['p'],r)
    # Endleser liegt nach dem Kontakt, vor dem ersten Puls.
    assert (Q(19,8)+Q(1,8)+Q(71,1000))/Q(7,8)<3
    assert Q(63,64)-Q(5,2)*2*(1+Q(14,5))/64>=Q(11,16)
    return dict(Zellen=N,Referenzbetrag=str(r),Zusatzbetrag=str(E),
                Schalter_am_Start=[str(Q(21,4)*r),str(r)],
                Schranken={k:B.dez(v) for k,v in a.items()},
                Kontakt_T=[str(lo),str(hi)],Leser_z='19/8')

def kontraktion():
    # Bei D0=q0=0 ist (D,p,q) unabhaengig von sigma. Fuer |alpha|<=E
    # skaliert der lineare Teil mit t=|alpha|/E, der Rest höchstens mit t:
    # Zaehler mindestens quadratisch, Nenner nach unten monoton begrenzt.
    b=B.passage(Q(0),E,Q(0),N)
    k={x:y/E for x,y in b.items() if not x.startswith('Kraft')}
    assert k['p']<Q(1102,1000) and k['q']<Q(108,1000)
    assert k['phi']<Q(774,1000) and k['d']<Q(703,1000)
    # Die Verschiebung s am Termin T=1/2 addiert (1+p)*s/(1+alpha)
    # bzw. (1+q)*s/(1+alpha) zu den Achsenabschnitten.
    p,q=Q(1102,1000),Q(108,1000)
    f=Q(774,1000)+E*(1+p)/(1-E)
    d=Q(703,1000)+E*(1+q)/(1-E)
    assert f<Q(775,1000) and d<Q(704,1000)
    assert d+(Q(17,4)+5)*q<Q(171,100)<5
    assert f+3*p<Q(409,100)<5
    assert p/5<1 and q<1
    # |s|+5|alpha|<=E, neue Archivbox und #592 am nächsten Schalterstart.
    assert f+Q(5,4)*p<5 and d+Q(5,4)*q<5
    assert (k['L_innen']+1/(1-E))*E<Q(1,64)
    assert b['Kraft_s']<Q(1,1000) and b['Kraft_b']<40
    return dict(e=str(E),Zellen=N,Skalierte_Schranken={i:B.dez(k[i]) for i in ['p','q','d','phi','L_innen']},
                Delta_phi='0.775',Delta_d='0.704',Gangfaktor='0.108',
                Norm='|s| + 5|alpha|',Archivbeitrag_unter='1.71',Schalterbeitrag_unter='4.09')

def dh(f):
    z=S*f
    assert int(z)==z
    return I(int(z))

def signiert(s,a,x,v,n=N):
    """Überträgt signierte Intervalle, benutzt Schranken von #592 für den Rest."""
    dt=(dh(Q(1,4))-s)/(1+a)
    y0=x+dt*v,a,v,dt-dh(Q(1,4))
    rest=B.passage(s.radius(),a.radius(),max(x.radius(),v.radius()),n,True)
    _,X=B.spalten(n)
    D,p,q,L=B.einh(tuple(sum(i*j for i,j in zip(row,y0[:3],strict=True))+(y0[3] if k==3 else 0)
                     for k,row in enumerate(zip(*X))),rest)
    phi=-L+p*(dh(Q(1,4))-L)
    d=D-L+q*(dh(Q(1,4))-L)
    return phi,p,d,q,y0[3],L

def schaltzeit(s,a,n=N):
    e=dh(E)
    phi,p,d,q,l0,l1=signiert(s,a,e,e,n)
    # R+ spaet, langsam. z=-3/16+(7/8)T.
    # Rampe bleibt in der offenen Maske. Vorzone endet bei T=-1/56.
    assert max(l0.radius(),l1.radius())<Q(1,32)
    assert (phi-(1+p)/I(56*S)).h<0
    assert max(phi.radius(),p.radius())<Q(1,64)
    assert (phi+(1+p)*dh(Q(1,4))).l>S//16
    return phi+p*19/I(28*S),phi,p

def gegen(zyklisch,n=N):
    e=dh(E)
    s,a=dh(Q(21,4*512)),dh(Q(1,512))
    F,_,_=schaltzeit(s,a,n)
    assert 112*F.l>S
    # Ein anfangs ideales Archiv laedt wiederholt fehlerhafte Reserveachsen.
    # Der einfache Zweiertausch laesst die Rueckwirkung auf das Archiv stehen.
    hs=ha=I(0)
    bc=-E if zyklisch else 15*E/16
    blank=dh(bc)
    s=a=e
    protokoll=[]
    for j in range(1,5):
        F1,f,p=schaltzeit(s,a,n)
        rec={'Nr':j,'Vorlauf':B.zeigen(F1),'sigma':B.zeigen(s),'alpha':B.zeigen(a)}
        protokoll.append(rec)
        if j==4:break
        assert F1.h*112<S
        ph,v,d,q,l0,l1=signiert(hs,ha,blank,blank,n)
        # Ortsprofil der Archivstufe für z=(7/8)T−3/16.
        assert Q(7,8)*(Q(3,4)-l0.radius())-Q(3,16)>Q(7,16)
        assert Q(7,8)*(1+l1.radius())-Q(3,16)<Q(9,8)
        assert max(f.radius(),p.radius(),(d-5*q*dh(Q(1,4))).radius(),q.radius())<Q(1,64)
        if zyklisch:
            assert max((ph-5*v*dh(Q(1,4))).radius(),v.radius())<Q(1,64)
            ph,v,d,q=d,q,ph,v
        rec.update(Archivgang=B.zeigen(v),Uebertragener_Gang=B.zeigen(q))
        s,a=d+3*q,q
        hs,ha=ph+17*v*dh(Q(1,4)),v
    assert 112*F1.l>S
    return dict(Zellen=n,Achsenfehler=str(bc),Referenz_1_512=B.zeigen(F),Ruhende_Achse_mit_Fehler=protokoll)

def run():
    a,b,c=nachweis(),kontraktion(),dict(Einfach=gegen(False),Zyklisch=gegen(True))
    return dict(Wiederholung=a,Zyklus=b,Gegenbeispiele=c)
