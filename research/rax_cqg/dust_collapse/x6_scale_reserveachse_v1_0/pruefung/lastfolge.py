# SPDX-License-Identifier: Apache-2.0
"""Zyklischer Auslauf aus #593. Eigene Reservefehler je Einsatz, volle Last,
Auslesen aus sechs Paaren pro Träger und dem letzten lokalen Zustand.
Die Eingaben der Vorwärtsrechnung dienen erst nach der Inversion zum Vergleich.
"""
import anlauf, kette, leser, last, flug, folgen
from fehlkontakt import C

E=1/16384
W0=(C,0.,9.,0.,0.,4.)
# Fehlerfaktoren in Einheiten von E bei T=1/2, unabhängig von der Anlaufachse b.
MUSTER={
    'Gleich':((-1,-1),)*3,
    'Umschlag':((-1,-1),(1,1)),
    'Kreuz':((-.5,.5),(.5,.5),(.5,-.5),(-.5,-.5))*2,
    'Gegenlauf':((-1,1),(1,-1))*4,
    'Tempo':((0,1),(0,-1))*4,
    'Korrektur_Gleich':((-1,-1),)*12,
    'Korrektur_Wechsel':((-1,-1),(1,1))*6,
}

def schub(name):
    return (4.9,4.8342) if name.startswith('Korrektur_') else (0.,0.)

def lesen(messungen,ende,n,ku,kh):
    """Je Träger sind Typ, Durchgangszeit, Flugimpuls, b, Pb,
    sechs Spurwerte, a und Pa bekannt. Jede Zwischenlast umfasst die vier Pulse
    aus #592. Der lokale Endzustand enthält sechs W-Werte und u, Pu, H, PH
    beim gemeinsamen Termin T=3 des letzten Einsatzes.
    """
    W=kette.frei(ende[:6],-2.)     # freie Fortsetzung nach der Kopie bei T=1
    u,pu,h,ph=ende[6:]
    p=pu/4-1
    f=u-3*pu/4
    v=ph/4-1
    d=h-3*ph/4
    rek=[]
    for i in range(len(messungen)-1,-1,-1):
        L,T,w,b,pb,V,a,pa=messungen[i]
        # Messdaten des Trägers, ohne Zugriff auf seine Eingangswerte.
        alt=kette.alt(L,T-1.75/w,w,b-pb*1.75/(4*w),pb)
        phi=a-T*pa/4
        s,alpha,rho,beta=anlauf.umkehr((phi,pa/4-1,W[2]-4-W[5]/4,W[5]/4-1),n//16)
        # Zyklischer Tausch zurück, die beiden Geraden auf T=5/4 beziehen.
        hs,ha,x,y=anlauf.umkehr((f+(1.25+ku)*p,p,d+(1.25+kh)*v,v),n//16)
        block=kette.frei(tuple(-z for z in V),-T)
        rek.append((*alt,s,alpha,rho,beta,hs,ha,x,y,*block))
        if i:
            f,p=s-4.25*alpha,alpha
            d,v=hs-5.5*ha,ha
            W=last.integrieren(block,n,True)[0]
    return list(reversed(rek))

def serie(name,n):
    ku,kh=schub(name)
    rand=name in ('Gleich','Umschlag') or ku!=0
    s=E
    alpha=E if rand else -E
    hs=ha=0.
    W=W0
    H0=2*(1+alpha)**2+2*(1+ha)**2+flug.energie(W)
    ein=aus=arbeit=0.
    fehler={}
    daten=[]
    eingang=[]
    zeilen=[]
    def check(k,v):
        fehler[k]=max(fehler.get(k,0.),abs(v))
        assert abs(v)<1e-6,(name,k,v)
    for i,(fx,fy) in enumerate(MUSTER[name]):
        L=not rand and i%2==1
        args=(kette.LA if L else kette.RA)[0 if rand else (i//2)%3]
        c,eps,delta,v=args
        w,eta,nu,D,ti,te=leser.fall(L,*args)[4:10]
        x,y=fx*E,fy*E
        rho=E if rand or i%2==0 else -E
        beta=E if rand or i%4<2 else -E
        eingang.append((*args,s,alpha,rho,beta,hs,ha,x,y,*W))
        (phi,p,d,q),drift,fu,fb=anlauf.flug((s,alpha,rho,beta),n//16)
        check('Anlauf',drift)
        assert max(fu,fb)<40
        # Ortsmaske der Vorzone, volle Drehung vor u=0, Hauptkontakt.
        ta=-.75+(.25-s)/(1+alpha)
        tb=(-.25-phi)/(1+p)
        assert w*ta-.125+eta>(-5/4 if L else -13/16)
        assert w*tb-.125+eta < -17/64 < -13/64 < -w*phi/(1+p)-.125+eta
        assert abs(d+q)<.02 and abs(q)<.002
        frei_ein=phi+(1+p)*ti-1/16
        frei_aus=11/16-phi-(1+p)*te
        assert min(frei_ein,frei_aus)>0
        vor,drift=kette.vorzone(w,eta,nu,D,d,q,n//4)
        check('Vorzone',drift)
        t0,w0,B,P,spur,lokal,err=kette.kontakt(w,eta,d,q,vor,W,n)
        check('Hauptkontakt',err)
        W=kette.frei(lokal,1.)
        W=(W[0]+C,)+W[1:]
        (hh,hv,ad,av),drift,fh,fa=anlauf.flug((hs,ha,x,y),n//16)
        check('Archivrampe',drift)
        assert max(fh,fa)<40
        Eres=2+2*y*y
        check('Archivbilanz',2*((1+hv)**2+(1+av)**2-(1+ha)**2)-Eres)
        # H=3/4 und H=1 markieren Anfang und Ende der Archivrampe.
        th=.5+(.25-hs)/(1+ha)
        tk=1.25+(-.25-hh)/(1+hv)
        assert 7/16<w*th-.125+eta<w*tk-.125+eta<9/8
        Y=((phi,p),(hh-1.25*hv,hv),(ad-1.25*av,av))
        assert max(abs(t) for paar in Y for t in paar)<1/64
        eta0=.75-t0*w0
        T1=(19/8-eta0)/w0
        assert (1-phi)/(1+p)<(11/8-eta0)/w0
        (z,pz,u,h,a,pu,ph,pa),err=folgen.dreier(w0,eta0,Y,n//8)
        check('Zyklus',err)
        # Exakte Abbildung der Scherung relativ zum freien Auslauf bis z=19/8.
        # Die Geraden werden rechnerisch auf T1 zurückbezogen. Die Verschiebung
        # erfolgt über ein endliches Ortsintervall, nicht durch einen Sprung.
        u-=ku*(pu/4-1)
        h-=kh*(ph/4-1)
        T=T1+(19/8-z)/pz
        assert T1<T<3
        V=kette.frei(spur,T-t0)
        b=B+P*(T-t0)/4
        aaus=a+pa*(T-T1)/4
        daten.append((L,T,pz,b,P,V,aaus,pa))
        ende=(*kette.frei(W,2.),u+(3-T1)*pu/4,pu,h+(3-T1)*ph/4,ph)
        f,g=u-T1*pu/4,pu/4-1
        hs1,ha1=h+(5.5-T1)*ph/4-5.5,ph/4-1
        check('Enduhr',flug.abstand((f,g),(Y[1][0]-ku*hv,hv)))
        check('Endarchiv',flug.abstand((hs1,ha1),(ad+(4.25-kh)*av,av)))
        Eein=c*c/2+2*v*v+2*beta*beta+(0 if L else 2)+Eres
        Eaus=pz*pz/2+P*P/8+flug.energie(V)+pa*pa/8
        ein+=Eein
        aus+=Eaus
        Elok=pu*pu/8+ph*ph/8+flug.energie(ende[:6])
        check('Gesamt',H0+ein+arbeit-Elok-aus)
        # Alle Messwerte für eine unabhängige Inversion im CSV festhalten.
        row=(name,i+1,'L' if L else 'R+',*args,s,alpha,rho,beta,hs,ha,x,y,phi,p,
             frei_ein,frei_aus,f,g,hs1,ha1,Eres,pa*pa/8,Eein,Eaus,H0,ein,aus,arbeit,
             Elok,H0+ein+arbeit,Elok+aus,T,pz,b,P,*V,aaus,pa,*ende)
        zeilen.append(row)
        if i+1<len(MUSTER[name]):
            assert 3<f+3.3*(1+g)<f+3.9*(1+g)<4
            s,alpha=f+4.25*g,g
            hs,ha=hs1,ha1
            W,A,drift,spitze=last.integrieren(W,n)
            assert spitze==4.
            check('Port',drift)
            arbeit+=A
    # Keine Zwischenwerte der lokalen Achsen an die Rückrechnung geben.
    for soll,ist in zip(eingang,lesen(daten,ende,n,ku,kh),strict=True):
        for j,k in enumerate(('Anflug','Schalter','Hilfsachse','Archiv','Reserve','W')):
            a,b=(0,4,6,8,10,12,18)[j:j+2]
            check('Ruecklesen_'+k,flug.abstand(soll[a:b],ist[a:b]))
    return zeilen,fehler

KOPF=('Folge;Nr;Flug;c;epsilon;delta;v;sigma;alpha;rho;beta;hs;ha;x;y;phi;p;'
      'Rest_Eintritt;Rest_Austritt;nach_phi;nach_p;Archiv_s_neu;Archiv_gang_neu;'
      'E_Reserve_ein;E_Reserve_aus;E_ein;E_aus;E_Anfang;Ein_kumuliert;Aus_kumuliert;'
      'Arbeit;E_lokal;Links;Rechts;T;Pz;b;Pb;VY;VD;VR;VPY;VPD;VPR;a;Pa;'
      'WY;WD;WR;WPY;WPD;WPR;u;Pu;H;PH')

def aus_csv(zeilen,n,ku,kh):
    """Nur die zwölf Messspalten je Träger, Flugtyp und zehn letzte Gerätedaten."""
    messungen=[]
    for z in zeilen:
        felder=z.split(';')
        t=tuple(map(float,felder[34:46]))
        messungen.append((felder[2]=='L',*t[:4],t[4:10],*t[10:]))
    ende=tuple(map(float,zeilen[-1].split(';')[-10:]))
    return lesen(messungen,ende,n,ku,kh)

def run():
    csv=[KOPF]
    info={}
    fehler={}
    for name,muster in MUSTER.items():
        grob,g=serie(name,8192)
        fein,f=serie(name,16384)
        for k in f:
            fehler[k]=max(fehler.get(k,0.),f[k],g[k])
        fehler['Gitter']=max([fehler.get('Gitter',0.)]+[
             flug.abstand(a[3:],b[3:]) for a,b in zip(grob,fein,strict=True)])
        assert len(fein)==len(muster)
        # Bei ausgelassenem kinetischem Anteil der Reserve wird die Bilanz
        # am Ende jeder Folge um mehr als die geprüfte Toleranz verletzt.
        fehlt=2*E*E*sum(y*y for x,y in muster)
        assert fein[-1][32]-fehlt-fein[-1][33] < -1e-8
        info[name]={'Einsaetze':len(fein),'Pulse':4*(len(fein)-1),
                    'Kleinster_Austrittsrest':round(min(t[18] for t in fein),10),
                    'Arbeit':round(fein[-1][30],10),
                    'Ohne_Reservebewegung_fehlend':round(fehlt,14)}
        zeilen=list(map(folgen.zeilen,fein))
        rek=aus_csv(zeilen,16384,*schub(name))
        fehler['Ruecklesen_CSV']=max([fehler.get('Ruecklesen_CSV',0.)]+[
             flug.abstand(a[3:15],b[:12]) for a,b in zip(fein,rek,strict=True)])
        csv.extend(zeilen)
    assert all(len(s.split(';'))==len(KOPF.split(';')) for s in csv)
    assert len(csv)==54 and max(fehler.values())<1e-8,fehler
    return dict(Folgen=info,Einsaetze=len(csv)-1,Pulse=sum(v['Pulse'] for v in info.values()),
                Gitter=[8192,16384],Fehler_unter={k:kette.folge.grenze(v) for k,v in fehler.items()}), ('\n'.join(csv)+'\n').encode()
