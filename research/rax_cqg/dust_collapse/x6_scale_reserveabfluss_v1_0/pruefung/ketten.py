# SPDX-License-Identifier: Apache-2.0
"""Lastprüfung nach #594 mit der regulären Vierteldrehung statt der Scherung.

Der neue Kanal wird bei z=19/8 gemeinsam mit den übrigen Ausläufen gelesen.
Für die Verkettung gilt der exakte Endwert der Drehung. Ihre Bewegung wird
zusätzlich in den gekoppelten kanonischen Messkoordinaten integriert.
"""
import anlauf, kette, leser, last, flug, folgen
from fehlkontakt import C

E=1/16384
W0=(C,0.,9.,0.,0.,4.)
MUSTER={'Null':8,'Wechsel':8,'Archiv':8,'Leerwechsel':2,'Leergemischt':6}

def eingangsfehler(name,i):
    # Faktoren für x,y (Reserve) und l,m (zusätzliche Achse) bei T=1/2.
    if name=='Null':
        return 0.,0.,0.,0.
    x,y=((-1,-1),(1,1),(-1,1),(1,-1),(.5,-.25),(0.,.75))[i%6]
    l=m=0.
    if name=='Leerwechsel':
        l=m=1 if i==0 else -1
    if name=='Leergemischt':
        l=(-.25,.125,.25,-.125,.25,0.)[i]
        m=(.25,-.25,.125,.25,-.125,-.25)[i]
    return x*E,y*E,l*E,m*E

def feld(z,energie=False):
    h,a,c,ph,pa,pc=z
    # flug.profil verwendet das Argument 2*z. Kettenregel mit z=8h−11/2.
    _,_,k,dk=flug.profil(8*h-5.5)
    k*=8
    dk*=64
    J=a*pc-c*pa
    dh=(ph+k*J)/4
    if energie:
        return 2*dh*dh+(pa*pa+pc*pc)/8
    omega=k*dh
    return dh,pa/4-omega*c,pc/4+omega*a,-dk*dh*J,-omega*pc,omega*pa

def drehung(hs,ha,x,y,l,m,n):
    v=1+ha
    # Zeiten relativ zur gemeinsamen Vorbereitung bei T=1/2.
    t=(3/16-hs)/v
    u=(1/4-hs)/v
    # Bei fehlerhafter Leerachse kann das enge Archivbudget verlassen
    # werden. Dieselben Profilgrenzen |κ|≤70 und κ'²+κ⁴<7400² gelten
    # auch dann. Hier jede wirklich durchlaufene Drehung einschließen.
    assert max(map(abs,(x,y,l,m)))<=E
    assert abs(hs)<1/128 and abs(ha)<1/512 and 0<t<u<.26
    # ||X||≤√2·1,26 E, ||V||≤√2 E, |J|≤8 E².
    assert 2*1.26**2<1.8**2 and 2<1.42**2
    assert 4*E*(7400*v*v*1.8+2*70*v*1.42)<10/3
    assert 4*70*v*1.42*E<1/40 and 8*5500*v*E**2<1/5000
    z=(11/16,x+t*y,l+t*m,4*v,4*y,4*m)
    ziel=(3/4,-l-u*m,x+u*y,4*v,-4*m,4*y)
    E0=2*v*v+2*y*y+2*m*m
    err=0.
    for i in range(n):
        z=flug.schritt(feld,z,(u-t)/n)
        if i%8==7:
            err=max(err,abs(feld(z,True)-E0),abs(feld(z)[0]-v))
    return max(err,flug.abstand(z,ziel))

def lesen(messungen,ende,n):
    """14 Werte je Träger mit Typ, 10 letzte Gerätewerte bei T=3.
    Die vier Lastpulse von #592 in allen Zwischenräumen sind bekannt.
    """
    W=kette.frei(ende[:6],-2.)
    u,pu,h,ph=ende[6:]
    p=pu/4-1
    f=u-3*pu/4
    v=ph/4-1
    d=h-3*ph/4
    rek=[]
    for i in range(len(messungen)-1,-1,-1):
        L,T,w,b,pb,V,a,pa,c,pc=messungen[i]
        alt=kette.alt(L,T-1.75/w,w,b-pb*1.75/(4*w),pb)
        phi=a-T*pa/4
        s,alpha,rho,beta=anlauf.umkehr((phi,pa/4-1,W[2]-4-W[5]/4,W[5]/4-1),n//16)
        # Zyklus und Archivladung rückwärts. Die Vierteldrehung liefert
        # zwei verschiedene Auslesewege für die beiden Eingangsachsen.
        hs,ha,bx,by=anlauf.umkehr((f+1.25*p,p,d+1.25*v,v),n//16)
        y=pc/4
        x=c-7/8-(T-.5)*y
        block=kette.frei(tuple(-z for z in V),-T)
        rek.append((*alt,s,alpha,rho,beta,hs,ha,x,y,-bx,-by,*block))
        if i:
            f,p=s-4.25*alpha,alpha
            d,v=hs-5.5*ha,ha
            W=last.integrieren(block,n,True)[0]
    return list(reversed(rek))

def serie(name,n):
    rand=name=='Leerwechsel'
    s=E
    alpha=E if rand else -E
    hs,ha=(E/4,E/8) if name=='Archiv' else (0.,0.)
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
    for i in range(MUSTER[name]):
        L=not rand and i%2==1
        args=(kette.LA if L else kette.RA)[0 if rand else (i//2)%3]
        speed,eps,delta,v=args
        w,eta,nu,D,ti,te=leser.fall(L,*args)[4:10]
        x,y,l,m=eingangsfehler(name,i)
        rho=E if rand or i%2==0 else -E
        beta=E if rand or i%4<2 else -E
        eingang.append((*args,s,alpha,rho,beta,hs,ha,x,y,l,m,*W))
        (phi,p,d,q),drift,fu,fb=anlauf.flug((s,alpha,rho,beta),n//16)
        check('Anlauf',drift)
        assert max(fu,fb)<40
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
        # Die Drehung ist nach dem Hauptkontakt beendet, bevor die
        # Archivrampe anläuft. Die zugehörige Speicherstufe bleibt bei 2.
        tr=.5+(3/16-hs)/(1+ha)
        th=.5+(.25-hs)/(1+ha)
        assert te<tr<th
        check('Vierteldrehung',drehung(hs,ha,x,y,l,m,n//16))
        (hh,hv,ad,av),drift,fh,fa=anlauf.flug((hs,ha,-l,-m),n//16)
        check('Archivrampe',drift)
        assert max(fh,fa)<40
        Eres=2+2*y*y
        Eleer=2*m*m
        Ekanal=2*y*y
        check('Archivbilanz',2*((1+hv)**2+(1+av)**2-(1+ha)**2)+Ekanal-Eres-Eleer)
        tk=1.25+(-.25-hh)/(1+hv)
        assert 7/16<w*th-.125+eta<w*tk-.125+eta<9/8
        Y=((phi,p),(hh-1.25*hv,hv),(ad-1.25*av,av))
        assert max(abs(t) for paar in Y for t in paar)<1/64
        eta0=.75-t0*w0
        T1=(19/8-eta0)/w0
        assert (1-phi)/(1+p)<(11/8-eta0)/w0
        (z,pz,u,h,a,pu,ph,pa),err=folgen.dreier(w0,eta0,Y,n//8)
        check('Zyklus',err)
        T=T1+(19/8-z)/pz
        assert T1<T<3
        V=kette.frei(spur,T-t0)
        b=B+P*(T-t0)/4
        aaus=a+pa*(T-T1)/4
        c=7/8+x+(T-.5)*y
        pc=4*y
        daten.append((L,T,pz,b,P,V,aaus,pa,c,pc))
        ende=(*kette.frei(W,2.),u+(3-T1)*pu/4,pu,h+(3-T1)*ph/4,ph)
        f,g=u-T1*pu/4,pu/4-1
        hs1,ha1=h+(5.5-T1)*ph/4-5.5,ph/4-1
        check('Enduhr',flug.abstand((f,g),Y[1]))
        check('Endarchiv',flug.abstand((hs1,ha1),(ad+4.25*av,av)))
        Eein=speed*speed/2+2*v*v+2*beta*beta+(0 if L else 2)+Eres+Eleer
        Eaus=pz*pz/2+P*P/8+flug.energie(V)+pa*pa/8+pc*pc/8
        ein+=Eein
        aus+=Eaus
        Elok=pu*pu/8+ph*ph/8+flug.energie(ende[:6])
        check('Gesamt',H0+ein+arbeit-Elok-aus)
        row=(name,i+1,'L' if L else 'R+',*args,s,alpha,rho,beta,hs,ha,x,y,l,m,phi,p,
             frei_ein,frei_aus,f,g,hs1,ha1,Eres,Eleer,pa*pa/8,Ekanal,Eein,Eaus,H0,ein,aus,
             arbeit,Elok,H0+ein+arbeit,Elok+aus,T,pz,b,P,*V,aaus,pa,c,pc,*ende)
        zeilen.append(row)
        if i+1<MUSTER[name]:
            assert 3<f+3.3*(1+g)<f+3.9*(1+g)<4
            s,alpha=f+4.25*g,g
            hs,ha=hs1,ha1
            W,A,drift,spitze=last.integrieren(W,n)
            assert spitze==4.
            check('Port',drift)
            arbeit+=A
    for soll,ist in zip(eingang,lesen(daten,ende,n),strict=True):
        for j,k in enumerate(('Anflug','Schalter','Hilfsachse','Archiv','Reserve','Leerachse','W')):
            a,b=(0,4,6,8,10,12,14,20)[j:j+2]
            check('Ruecklesen_'+k,flug.abstand(soll[a:b],ist[a:b]))
    return zeilen,fehler

KOPF=('Folge;Nr;Flug;Flugtempo;epsilon;delta;v;sigma;alpha;rho;beta;hs;ha;x;y;l;m;phi;p;'
      'Rest_Eintritt;Rest_Austritt;nach_phi;nach_p;Archiv_s_neu;Archiv_gang_neu;'
      'E_Reserve_ein;E_Leer_ein;E_a_aus;E_c_aus;E_ein;E_aus;E_Anfang;Ein_kumuliert;Aus_kumuliert;'
      'Arbeit;E_lokal;Links;Rechts;T;Pz;b;Pb;VY;VD;VR;VPY;VPD;VPR;a;Pa;c;Pc;'
      'WY;WD;WR;WPY;WPD;WPR;u;Pu;H;PH')

def aus_csv(zeilen,n):
    messungen=[]
    for z in zeilen:
        felder=z.split(';')
        t=tuple(map(float,felder[38:52]))
        messungen.append((felder[2]=='L',*t[:4],t[4:10],*t[10:]))
    ende=tuple(map(float,zeilen[-1].split(';')[-10:]))
    return lesen(messungen,ende,n)

def run():
    if not __debug__:
        raise RuntimeError('Prüfung ohne Python-Optimierung starten.')
    csv=[KOPF]
    info={}
    fehler={}
    result={}
    for name,kontakte in MUSTER.items():
        grob,g=serie(name,8192)
        fein,f=serie(name,16384)
        result[name]=fein
        for k in f:
            fehler[k]=max(fehler.get(k,0.),f[k],g[k])
        fehler['Gitter']=max([fehler.get('Gitter',0.)]+[
             flug.abstand(a[3:],b[3:]) for a,b in zip(grob,fein,strict=True)])
        assert len(fein)==kontakte
        fehlt=sum(t[28] for t in fein)
        if name!='Null':
            assert fein[-1][36]-fein[-1][37]+fehlt>1e-8
        info[name]={'Einsaetze':kontakte,'Pulse':4*(kontakte-1),
                    'Kleinster_Austrittsrest':round(min(t[20] for t in fein),10),
                    'Arbeit':round(fein[-1][34],10),
                    'Auslaufenergie_c':round(fehlt,14)}
        zeilen=list(map(folgen.zeilen,fein))
        rek=aus_csv(zeilen,16384)
        fehler['Ruecklesen_CSV']=max([fehler.get('Ruecklesen_CSV',0.)]+[
             flug.abstand(a[3:17],b[:14]) for a,b in zip(fein,rek,strict=True)])
        csv.extend(zeilen)
    # Bei sonst identischen Eingängen ändert nur die Zusatzspur ihren Zustand.
    for a,b in zip(result['Null'],result['Wechsel'],strict=True):
        assert a[1:13]==b[1:13] and a[13:15]!=b[13:15] and a[15:25]==b[15:25]
        assert a[34:36]==b[34:36] and a[38:50]==b[38:50] and a[52:]==b[52:]
        assert a[50:52]!=b[50:52]
        assert max(map(abs,a[21:25]))<1e-8
    # Leerachse +e, dann −e liefert die aus #594 bekannte Überschreitung
    # im dritten langsamen, späten R+-Einsatz. Kein dritter Endzustand.
    z=result['Leerwechsel'][-1]
    s,alpha=z[21]+4.25*z[22],z[22]
    (phi,p,_,_),_,_,_=anlauf.flug((s,alpha,E,E),1024)
    vor=phi+19*p/28
    assert vor>1/112 and abs(vor-.01581114946)<1e-8
    assert all(len(s.split(';'))==len(KOPF.split(';')) for s in csv)
    assert len(csv)==33 and max(fehler.values())<1e-8,fehler
    return dict(Folgen=info,Einsaetze=len(csv)-1,Pulse=sum(v['Pulse'] for v in info.values()),
                Paarvergleich='Null und Wechsel, 8 gleiche lokale Ausgaenge und je 6 gleiche alte Auslaufpaare',
                Leerwechsel_Vorlauf_3=round(vor,10),Gitter=[8192,16384],
                Fehler_unter={k:kette.folge.grenze(v) for k,v in fehler.items()}), ('\n'.join(csv)+'\n').encode()
