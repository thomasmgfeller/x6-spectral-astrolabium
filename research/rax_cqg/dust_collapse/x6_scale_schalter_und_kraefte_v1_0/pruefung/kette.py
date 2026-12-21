# SPDX-License-Identifier: Apache-2.0
"""Zwei W-Kontakte mit durchlaufendem Schalter, voller auslaufender Information
und glatter Portlast. Anlauf in u, Drehungen in mechanischer Zeit T.
"""
from math import sqrt,ceil,cos,sin
from itertools import product
import anlauf, folge, flug, last, leser
from fehlkontakt import C

E=1/16384
# Zwei Endlagen des Flugrechtecks, dazu ein nominaler Anflug
RA=[(7/8,-1/16,1/32,-5/4),(9/8,1/16,-1/32,5/4),(1.,0.,0.,0.)]
LA=[(31/32,-1/64,1/64,127/128),(33/32,1/64,-1/64,129/128),(1.,0.,0.,1.)]

def frei(q,t):
    y,d,r,py,pd,pr=q
    assert max(abs(y),abs(y+16*t*py))<.5
    return (y+16*t*py,d*cos(8*t)+2*pd*sin(8*t),r+pr*t/4,
            py,pd*cos(8*t)-.5*d*sin(8*t),pr)

def vorfeld(x):
    # Eingesetzt sind beide Achsen relativ zum Zentrum 4
    z,pz,r,b,P,B=x
    a,h,k,kz=flug.profil(8*z+17/8)
    k*=8
    kz*=64
    L=r*B-b*P
    dz=pz-k*L
    w=k*dz
    return dz,kz*dz*L,P/4+w*b,B/4-w*r,w*B,-w*P

def vorzone(w,eta,nu,D,d,q,n):
    ta=(-9/64-eta)/w
    te=(-5/64-eta)/w
    assert -.245<ta<te<-.004
    y=(-17/64,w,D+nu*ta,d+(1+q)*ta,4*nu,4*(1+q))
    h=(te-ta)/n
    maximum=0.
    for i in range(n):
        y=flug.schritt(vorfeld,y,h)
        if i%8==7:
            v=vorfeld(y)[0]
            maximum=max(maximum,abs(v-w),abs((v*v-w*w)/2+(y[4]**2+y[5]**2)/8-2*(nu**2+(1+q)**2)))
    soll=(-13/64,w,d+(1+q)*te,-D-nu*te,4*(1+q),-4*nu)
    maximum=max(maximum,flug.abstand(y,soll))
    return (y[0]-te*y[1],y[1],4+y[2]-te*y[4]/4,4+y[3]-te*y[5]/4,y[4],y[5]),maximum

def kontakt(w,eta,d,q,vor,block,n):
    z,pz,r,b,pr,pb=vor
    x=(z,pz)+block+(0.,0.,r,0.,0.,pr)
    ende=(17/32-eta)/w
    drift=0.
    energie0=flug.energie(block)+2*(1+q)**2+w*w/2
    # Genau bis zum Eintritt frei. Keine Schritte über den Profilrand.
    anfang=(1/32-z)/pz
    x=(z+anfang*pz,pz)+frei(x[2:8],anfang)+frei(x[8:],anfang)
    np=ceil(n*(ende-anfang))
    for i in range(np):
        x=flug.schritt(folge.feld,x,(ende-anfang)/np)
        if i%8==7 or i==np-1:
            _,_,Q,B,_,_,_,_,_,v=folge.zerlegen(x)
            drift=max(drift,abs(v-w),abs(flug.energie(Q)+flug.energie(B)+v*v/2-energie0))
    # Freie Fortsetzung bis zur Leseebene und Rückextrapolation zu T=0
    assert abs(x[0]-13/32)<1e-7 and x[1]>0
    T=ende+(.625-x[0])/x[1]
    spur=frei(x[8:],T-ende)
    rueck=frei(tuple(-v for v in spur),-T)
    lokal=frei(x[2:8],-ende)
    err=max(drift,flug.abstand(rueck,block),flug.abstand(lokal,(0.,0.,4+d,0.,0.,4*(1+q))))
    return T,x[1],b+T*pb/4,pb,spur,lokal,err

def alt(L,T,w,b,pb):
    D=4-b+pb*T/4
    v=-pb/4
    e=.75-T*w
    if not L:return w,e,D,v
    c=sqrt(w*w+1/8)
    V=sqrt(v*v+31/32)
    return c,c*((e+.75)/w+leser.zeit(c,True))-13/16,V*((D+63/64)/v+leser.zeit(V,False))-1,V

def rueckweg(T_leser,spur,T_kopie,schaltertempo,kopie):
    """Nur zweiter Auslauf, zweiter lokaler Endzustand, bekannte Zeit- und Lastdaten.
    Keine gespeicherte Lage oder Geschwindigkeit des ersten lokalen Zeigers.
    """
    p=schaltertempo-1
    q=kopie[5]/4-1
    phi=1-schaltertempo*T_kopie
    d=kopie[2]-4-(1+q)*T_kopie
    s2,a2,r2,b2=anlauf.umkehr((phi,p,d,q),1024)
    phi1,p1=s2-4.25*a2,a2
    alt=frei(tuple(-v for v in spur),-T_leser)
    vorher=last.integrieren(alt,8192,True)[0]
    q1=vorher[5]/4-1
    d1=vorher[2]-5-q1
    return anlauf.umkehr((phi1,p1,d1,q1),1024)+(r2,b2)

def lauf(L,zeichen,j,n):
    inputs=LA if L else RA
    s,a,r,b,r2,b2=(i*E for i in zeichen)
    H=2+2*(1+a)**2
    aus=ein=W=0.
    start=(C,0.,9.,0.,0.,4.)
    rows=[]
    fehler={}
    def check(k,v):
        assert abs(v)<1e-6,(k,v)
        fehler[k]=max(fehler.get(k,0.),abs(v))
    for nummer in (1,2):
        args=inputs[(j+nummer-1)%3 if j else 0]
        c,e,delta,v=args
        f=leser.fall(L,*args)
        w,eta,nu,D=f[4:8]
        z=(s,a,r,b)
        (phi,p,d,q),drift,fu,fb=anlauf.flug(z,1024)
        check('Anlauf',drift)
        check('Schalter_und_Achsenenergie',2*(1+p)**2+2*(1+q)**2-2*(1+a)**2-2*b*b-2)
        check('Schalter_und_Achse_rueckwaerts',flug.abstand(z,anlauf.umkehr((phi,p,d,q),1024)))
        assert phi+(1+p)*f[8]>1/16 and phi+(1+p)*f[9]<11/16
        vor,drift=vorzone(w,eta,nu,D,d,q,n//4)
        check('Vorzonentausch',drift)
        T,Wflug,B,P,spur,lokal,err=kontakt(w,eta,d,q,vor,start,n)
        check('Kontakt_und_Spur',err)
        check('Vier_Anflugwerte',flug.abstand(args,alt(L,T,Wflug,B,P)))
        # Lokale Achse wird bei tatsächlichem u=1 ausgewertet
        bereit=(1-phi)/(1+p)
        kopie=frei(lokal,bereit)
        kopie=(kopie[0]+C,)+kopie[1:]
        check('Lokaler_Zeiger',kopie[2]-4-d-(1+q)*bereit)
        Ei=c*c/2+2*v*v+2*b*b+(0 if L else 2)
        Eo=Wflug*Wflug/2+P*P/8+flug.energie(spur)
        ein+=Ei
        aus+=Eo
        EF=2*(1+p)**2+flug.energie(kopie)
        check('Gesamt',H+ein+W-aus-EF)
        rows.append((nummer,s,a,r,b,c,e,delta,v,phi,p,d,q,bereit,kopie[2]-5,T,
                     Ei,Eo,2*(1+p)**2,flug.energie(kopie),ein,aus,W,H+ein+W,aus+EF))
        if nummer==1:
            # Bei T=1 das freie, nach dem Schreiben extrapolierte Datum verwenden.
            # Bis zu den Pulsen ist die Wand flach und die Schreibkopie vollständig.
            local1=frei(kopie,1-bereit)
            start,W,drift,spitze=last.integrieren(local1,8192)
            assert spitze==4.
            check('Last',drift)
            check('Last_rueckwaerts',flug.abstand(local1,last.integrieren(start,8192,True)[0]))
            s,a,r,b=phi+4.25*p,p,r2,b2
    gelesen=rueckweg(T,spur,bereit,1+p,kopie)
    check('Sechs_Geraetefehler_aus_zweitem_Auslauf',
          flug.abstand(gelesen,tuple(i*E for i in zeichen)))
    return rows,fehler

def run():
    kopf='Modell;Fall;Nr;sigma;alpha;rho;beta;c;epsilon;delta;v;phi;p;d;q;T_bei_u_1;R_minus_5;T_Leser;Ein;Aus;E_Schalter;E_W;Ein_kumuliert;Aus_kumuliert;Arbeit;Gesamt_vor_plus_Arbeit;Gesamt_nach'
    zeilen=[kopf]
    fehler={}
    for L in (False,True):
        for j,zeichen in enumerate([(1,)*6,(1,-1,1,-1,-1,1),(0,)*6,(-1,)*6]):
            for n in [8192,16384]:
                r,f=lauf(L,zeichen,j%3,n)
                for k,v in f.items():fehler[k]=max(fehler.get(k,0.),v)
                if n==8192:
                    alt=r
                    continue
                fehler['Gittervergleich']=max(fehler.get('Gittervergleich',0.),
                    max(flug.abstand(t,u) for t,u in zip(alt,r)))
                for werte in r:
                    zeilen.append(('L' if L else 'R+')+';'+str(j)+';'+
                               ';'.join('%.12f'%(0. if abs(x)<5e-13 else x) for x in werte))
    assert len(zeilen)==17 and max(fehler.values())<1e-7
    return dict(Folgen=8,Kontakte=16,Schritte_pro_Einheit=[8192,16384],
                Vorzonentausch_Schritte=[2048,4096],Rampe_Schritte=1024,
                Fehler_unter={k:folge.grenze(v) for k,v in fehler.items()}),('\n'.join(zeilen)+'\n').encode()

