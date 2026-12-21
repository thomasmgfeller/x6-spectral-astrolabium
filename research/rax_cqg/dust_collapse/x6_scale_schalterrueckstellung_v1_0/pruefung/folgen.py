# SPDX-License-Identifier: Apache-2.0
"""Durchläufe vom Anflug bis zum zweiten Leser. Uhrzustände werden nicht ersetzt."""
import anlauf, kette, leser, last, flug, tausch
from fehlkontakt import C
from zyklus import differenz, invers

E=1/16384
def nmal(j,x):
    return tuple((1-j)*x[i]+j*x[(i+1)%3] for i in range(3))

def da(x):
    return tuple(x[(i-1)%3]-x[i] for i in range(3))

def feld(x,energie=False):
    z,pz,*daten=x
    X,P=daten[:3],daten[3:]
    t=min(1.,max(0.,z-1.25))
    j=t**4*(35+t*(-84+t*(70-20*t)))
    l=140*(t*(1-t))**3
    h=420*(t*(1-t))**2*(1-2*t)
    Z=differenz(invers(j,X))
    R=differenz(invers(j,Z))
    V=da(P)
    Q=[a+j*b for a,b in zip(P,V)]
    G=invers(j,V,True)
    w=pz+l*sum(a*b for a,b in zip(P,Z))
    if energie:return w*w/2+sum(a*a for a in Q)/8
    dz=-w*sum(a*(h*b-l*l*c) for a,b,c in zip(P,Z,R))-l*sum(a*b for a,b in zip(Q,V))/4
    dX=tuple(a/4+w*l*b for a,b in zip(nmal(j,Q),Z))
    return (w,dz)+dX+tuple(-w*l*a for a in G)

def schritt(x,h):
    def add(d,k):return tuple(v+k*b for v,b in zip(x,d))
    a=feld(x)
    b=feld(add(a,h/2))
    c=feld(add(b,h/2))
    d=feld(add(c,h))
    return tuple(v+h*(l+2*m+2*n+o)/6 for v,l,m,n,o in zip(x,a,b,c,d))

def dreier(w,eta,werte,n):
    t=(11/8-eta)/w
    u=(19/8-eta)/w
    a,b,c=werte
    def lage(k,r):
        return tuple(f+(1+p)*r for f,p in k)+tuple(4*(1+p) for _,p in k)
    x=(5/4,w)+lage(werte,t)
    e=feld(x,True)
    error=0.
    for i in range(n):
        x=schritt(x,1/(n*w))
        if i%16==15:
            f=feld(x)
            assert min(f[0],*f[2:5])>.67
            error=max(error,abs(feld(x,True)-e),abs(f[0]-w))
    return x,max(error,flug.abstand(x,(9/4,w)+lage((b,c,a),u)))

def zeilen(row):
    return ';'.join(str(x) if isinstance(x,(str,int)) else '%.11f'%(x if abs(x)>5e-12 else 0.) for x in row)

def auslesen(werte,alt,zyklisch,letzter,letztes_h,fehl):
    # Die vier Daten eines Anflugs, beide Fehler der Zusatzachse,
    # Schalter und ggf. Archiv werden vom Ende her rekonstruiert.
    # 'alt' sind nur die protokollierten Ausgänge und bekannten Lastkennungen.
    W,f1,f2=letzter
    hs,ha=letztes_h
    rek=[]
    for L,T,w,b,pb,V,a,pa,art in reversed(alt):
        # Früherer freier Schalterzustand U.
        v=(pa if zyklisch else -pa)/4
        phi=(a if zyklisch else 4-a)-v*T
        s1,a1,r,beta=anlauf.umkehr((phi,v-1,W[2]-4-W[5]/4,W[5]/4-1),1024)
        vorher=kette.frei(tuple(-u for u in V),-T)
        # Vom neuen Leser zur alten Messebene z=5/8 frei zurückrechnen.
        original=kette.alt(L,T-1.75/w,w,b-pb*1.75/(4*w),pb)
        if zyklisch:
            # Zurück von Zeit T=5,5 auf T=1,25.
            hh=f1+1.25*f2
            dd=hs-4.25*ha
            h0,v0,lage,tempo=anlauf.umkehr((hh,f2,dd,ha),1024)
            hs,ha=h0,v0
        else:
            h0,v0,lage,tempo=0.,0.,f1,f2
        rek.append((*original,s1,a1,r,beta,h0,v0,lage,tempo))
        f1,f2=s1-4.25*a1,a1
        if art=='Pulse':
            W=last.integrieren(vorher,8192,True)[0]
        elif art=='Frei':
            W=kette.frei(vorher,-4.)
        else:
            fehl('Anfang_W',flug.abstand(vorher,(C,0.,9.,0.,0.,4.)))
    for alt,neu in zip(werte,reversed(rek),strict=True):
        fehl('Vier_Anflugwerte',flug.abstand(alt[:4],neu[:4]))
        fehl('Schalter_und_Hilfsachse',flug.abstand(alt[4:8],neu[4:8]))
        fehl('Archiv_und_Reserve',flug.abstand(alt[8:],neu[8:]))

def folge(mode,n,k=6):
    zyklisch=mode in ('Archiv','Archivgang')
    s=a=E
    hs=E/4 if mode=='Archivgang' else 0.
    ha=E/8 if mode=='Archivgang' else 0.
    W=(C,0.,9.,0.,0.,4.)
    H=2*(1+a)**2+2+2*(1+ha)**2
    ein=aus=arbeit=0.
    fehler={}
    def check(name,v):
        fehler[name]=max(fehler.get(name,0.),abs(v))
        assert abs(v)<1e-5,(mode,name,v)
    auslauf=[];eingang=[];rows=[]
    art='Start'
    for i in range(k):
        L=i%2==1
        args=(kette.LA if L else kette.RA)[(i//2)%3]
        c,eps,delta,v=args
        w,eta,nu,D,ti,te=leser.fall(L,*args)[4:10]
        r=E*(1 if i%3!=1 else -1)
        beta=E*(1 if i%4<2 else -1)
        (phi,p,d,q),drift,_,_=anlauf.flug((s,a,r,beta),1024)
        check('Anlauf',drift)
        assert phi+(1+p)*ti>1/16 and phi+(1+p)*te<11/16
        vor,drift=kette.vorzone(w,eta,nu,D,d,q,n//4)
        check('Vorzone',drift)
        t0,w0,B,P,spur,lokal,err=kette.kontakt(w,eta,d,q,vor,W,n)
        check('Hauptkontakt',err)
        W=kette.frei(lokal,1.)
        W=(W[0]+C,)+W[1:]  # exakte Schreibfortsetzung auf T=1 bezogen
        if zyklisch:
            (h0,hv,ad,av),drift,_,_=anlauf.flug((hs,ha,0.,0.),1024)
            check('Archivrampe',drift)
            achse=(0.,0.)
            xi,rr=ad-1.25*av,av
            f,k0=h0-1.25*hv,hv
            Aenergie=2.
        else:
            xi=rr=0.
            if mode=='Rand':xi=rr=1/1024
            achse=(xi,rr)
            Aenergie=2*(1+rr)**2
        eingang.append((*args,s,a,r,beta,hs,ha,*achse))
        # Alle Zeiten nach #592 beziehen sich auf die ungestörte Flugkoordinate.
        eta0=0.75-t0*w0
        T1=(19/8-eta0)/w0
        if zyklisch:
            (z,pz,u,h,y,pu,ph,py),err=dreier(w0,eta0,((phi,p),(f,k0),(xi,rr)),n//8)
            check('Zyklus',err)
            hs,ha=h+(5.5-T1)*ph/4-5.5,ph/4-1
            ziel=(f,k0)
        else:
            z,pz,u,pu,y,py=tausch.kontakt(w0,eta0,phi,p,xi,rr,n//16)
            ziel=(xi,rr)
        f1,f2=u-pu*T1/4,pu/4-1
        check('Enduhr',flug.abstand((f1,f2),ziel))
        # Die Messfläche z=19/8 folgt nach dem gesamten Rückstellkontakt.
        T=T1+(19/8-z)/pz
        assert T<3
        V=kette.frei(spur,T-t0)
        b=B+P*(T-t0)/4
        aaus=y+py*(T-T1)/4
        auslauf.append((L,T,pz,b,P,V,aaus,py,art))
        Ei=c*c/2+2*v*v+2*beta*beta+(0 if L else 2)+Aenergie
        Eo=pz*pz/2+P*P/8+flug.energie(V)+py*py/8
        ein+=Ei;aus+=Eo
        lokalE=pu*pu/8+2*(1+ha)**2+flug.energie(W)
        check('Gesamt',H+ein+arbeit-lokalE-aus)
        rows.append((mode,i+1,'L' if L else 'R+',art,s,a,phi,p,f1,f2,hs,ha,T,aaus,py,
                     Aenergie,py*py/8,Ei,Eo,lokalE,ein,aus,arbeit,H+ein+arbeit,lokalE+aus))
        if i+1<k:
            s,a=f1+4.25*f2,f2
            if i in (0,1,3,4):
                art='Pulse'
                W,Wp,drift,spitze=last.integrieren(W,8192)
                check('Port',drift)
                arbeit+=Wp
            else:
                art='Frei'
                W=kette.frei(W,4.)
    auslesen(eingang,auslauf,zyklisch,(W,f1,f2),(hs,ha),check)
    return rows,fehler

def run():
    csv=['Art;Nr;Flug;Letzte_Last;sigma;alpha;phi;p;nach_phi;nach_p;Archiv_s_neu;Archiv_gang_neu;T_Leser;a_aus;P_aus;E_Reserve_ein;E_Reserve_aus;E_ein;E_aus;E_lokal;Ein_kumuliert;Aus_kumuliert;Arbeit;Links;Rechts']
    fehler={}
    for modus in ('Frisch','Rand','Archiv','Archivgang'):
        grob,g=folge(modus,8192)
        fein,f=folge(modus,16384)
        for j in f:
            fehler[j]=max(fehler.get(j,0.),f[j],g[j])
        fehler['Gitter']=max([fehler.get('Gitter',0.)]+[flug.abstand(x[4:],y[4:]) for x,y in zip(grob,fein,strict=True)])
        csv.extend(map(zeilen,fein))
    assert len(csv)==25 and max(fehler.values())<1e-7,fehler
    return dict(Folgen=4,Einsaetze=24,Lastpulse_je_Folge=16,Gitter=[8192,16384],
                Fehler_unter={k:kette.folge.grenze(y) for k,y in fehler.items()}),('\n'.join(csv)+'\n').encode()

