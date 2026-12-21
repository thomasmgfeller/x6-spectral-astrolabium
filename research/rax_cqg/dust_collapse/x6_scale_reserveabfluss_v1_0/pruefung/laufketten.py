# SPDX-License-Identifier: Apache-2.0
"""Variante B mit laufender Referenz, ohne Archiv und ohne Reservestufe.

Auf z=5/8 bis 9/8 verwenden wir die exakte Endabbildung. Den nachfolgenden
Zweiertausch von #593 entwickeln wir in den kanonischen Messkoordinaten.
"""
from itertools import product
import anlauf, kette, leser, last, flug, folgen, tausch
from fehlkontakt import C

E=1/16384
R=1/1024
A=1/256
W0=(C,0.,9.,0.,0.,4.)

def vorbereitung(i,name):
    # Beide Läufe zusammen überdecken die 16 Ecken des Eingangsquaders.
    chi,r=((R,R),(-R,-R),(-R,R),(R,-R))[i%4]
    x=A if i%2 else -A
    y=x if i<4 else -x
    if name=='Gegenlauf':
        x,y=-x,-y
    return x,y,chi,r

def lesen(messungen,ende,n):
    """Nur Ausläufe, bekannte Lasten und acht lokale Endwerte bei T=3."""
    W=kette.frei(ende[:6],-2.)
    u,pu=ende[6:]
    chi,r=u-3*pu/4,pu/4-1
    rek=[]
    for i in range(len(messungen)-1,-1,-1):
        L,T,w,b,pb,V,a,pa,c,pc=messungen[i]
        alt=kette.alt(L,T-1.75/w,w,b-pb*1.75/(4*w),pb)
        # Beide auslaufenden Achsen sind gespiegelt, um 2 bzw. 7/8.
        phi=4-a+T*pa/4
        s,alpha,rho,beta=anlauf.umkehr((phi,-pa/4-1,W[2]-4-W[5]/4,W[5]/4-1),n//16)
        y=-pc/4
        x=7/8-c-(T-.5)*y
        block=kette.frei(tuple(-z for z in V),-T)
        rek.append((*alt,s,alpha,rho,beta,x,y,chi,r,*block))
        if i:
            chi,r=s-4.25*alpha,alpha
            W=last.integrieren(block,n,True)[0]
    return list(reversed(rek))

def serie(name,n):
    s=alpha=E
    W=W0
    H0=2*(1+alpha)**2+flug.energie(W)
    ein=aus=arbeit=0.
    fehler={}
    daten=[]
    eingang=[]
    zeilen=[]
    def check(k,v):
        fehler[k]=max(fehler.get(k,0.),abs(v))
        assert abs(v)<1e-6,(name,k,v)
    for i in range(8):
        L=i%2==1
        args=(kette.LA if L else kette.RA)[(i//2)%3]
        speed,eps,delta,v=args
        w,eta,nu,D,ti,te=leser.fall(L,*args)[4:10]
        x,y,chi,r=vorbereitung(i,name)
        rho=E if i%3!=1 else -E
        beta=E if i%4<2 else -E
        eingang.append((*args,s,alpha,rho,beta,x,y,chi,r,*W))
        assert abs(s)<=21/4096+1e-10 and abs(alpha)<=R+1e-10
        (phi,p,d,q),drift,fu,fb=anlauf.flug((s,alpha,rho,beta),n//16)
        check('Anlauf',drift)
        assert max(fu,fb)<40
        ta=-.75+(.25-s)/(1+alpha)
        tb=(-.25-phi)/(1+p)
        assert w*ta-.125+eta>(-5/4 if L else -13/16)
        assert w*tb-.125+eta < -17/64 < -13/64 < -w*phi/(1+p)-.125+eta
        assert abs(phi)<.00631 and abs(p)<.00208
        frei_ein=phi+(1+p)*ti-1/16
        frei_aus=11/16-phi-(1+p)*te
        assert min(frei_ein,frei_aus)>0
        vor,drift=kette.vorzone(w,eta,nu,D,d,q,n//4)
        check('Vorzone',drift)
        t0,w0,B,P,spur,lokal,err=kette.kontakt(w,eta,d,q,vor,W,n)
        check('Hauptkontakt',err)
        W=kette.frei(lokal,1.)
        W=(W[0]+C,)+W[1:]
        # Am Ende der neuen Drehung sind z und w ungestört. Die Referenz
        # läuft auf a in den Zweiertausch. C driftet ab jetzt frei.
        eta0=.75-t0*w0
        td=t0+.5/w0
        c0=7/8-x-(td-.5)*y
        pc=-4*y
        tref=(11/8-eta0)/w0
        assert te<t0<td<tref and (1-phi)/(1+p)<tref
        T1=(19/8-eta0)/w0
        z,pz,u,pu,a,pa=tausch.kontakt(w0,eta0,phi,p,chi,r,n//16)
        soll=(9/4,w0,chi+(1+r)*T1,4*(1+r),4-phi-(1+p)*T1,-4*(1+p))
        check('Zweiertausch',flug.abstand((z,pz,u,pu,a,pa),soll))
        T=T1+(19/8-z)/pz
        assert T1<T<3
        V=kette.frei(spur,T-t0)
        b=B+P*(T-t0)/4
        aaus=a+pa*(T-T1)/4
        c=c0+pc*(T-td)/4
        daten.append((L,T,pz,b,P,V,aaus,pa,c,pc))
        ende=(*kette.frei(W,2.),u+(3-T1)*pu/4,pu)
        f,g=u-T1*pu/4,pu/4-1
        check('Enduhr',flug.abstand((f,g),(chi,r)))
        Eres=2*y*y
        Eref=2*(1+r)**2
        Eein=speed*speed/2+2*v*v+2*beta*beta+(0 if L else 2)+Eres+Eref
        Eaus=pz*pz/2+P*P/8+flug.energie(V)+pa*pa/8+pc*pc/8
        ein+=Eein
        aus+=Eaus
        Elok=pu*pu/8+flug.energie(ende[:6])
        check('Gesamt',H0+ein+arbeit-Elok-aus)
        row=(name,i+1,'L' if L else 'R+',*args,s,alpha,rho,beta,x,y,chi,r,phi,p,
             frei_ein,frei_aus,f,g,Eres,Eref,pa*pa/8,pc*pc/8,Eein,Eaus,H0,ein,aus,
             arbeit,Elok,H0+ein+arbeit,Elok+aus,T,pz,b,P,*V,aaus,pa,c,pc,*ende)
        zeilen.append(row)
        if i+1<8:
            assert 3<f+3.3*(1+g)<f+3.9*(1+g)<4
            s,alpha=f+4.25*g,g
            W,arbeit_neu,drift,spitze=last.integrieren(W,n)
            assert spitze==4.
            check('Port',drift)
            arbeit+=arbeit_neu
    for soll,ist in zip(eingang,lesen(daten,ende,n),strict=True):
        for j,k in enumerate(('Anflug','Schalter','Hilfsachse','Reserve','Referenz','W')):
            a,b=(0,4,6,8,10,12,18)[j:j+2]
            check('Ruecklesen_'+k,flug.abstand(soll[a:b],ist[a:b]))
    return zeilen,fehler

KOPF=('Folge;Nr;Flug;Flugtempo;epsilon;delta;v;sigma;alpha;rho;beta;x;y;chi;r;phi;p;'
      'Rest_Eintritt;Rest_Austritt;nach_phi;nach_p;E_Reserve_ein;E_Referenz_ein;'
      'E_a_aus;E_C_aus;E_ein;E_aus;E_Anfang;Ein_kumuliert;Aus_kumuliert;Arbeit;'
      'E_lokal;Links;Rechts;T;Pz;b;Pb;VY;VD;VR;VPY;VPD;VPR;a;Pa;C;PC;'
      'WY;WD;WR;WPY;WPD;WPR;u;Pu')

def aus_csv(zeilen,n):
    messungen=[]
    for z in zeilen:
        felder=z.split(';')
        t=tuple(map(float,felder[34:48]))
        messungen.append((felder[2]=='L',*t[:4],t[4:10],*t[10:]))
    ende=tuple(map(float,zeilen[-1].split(';')[-8:]))
    return lesen(messungen,ende,n)

def run():
    if not __debug__:
        raise RuntimeError('Prüfung ohne Python-Optimierung starten.')
    csv=[KOPF]
    fehler={}
    result={}
    for name in ('Wechsel','Gegenlauf'):
        grob,g=serie(name,8192)
        fein,f=serie(name,16384)
        result[name]=fein
        for k in f:
            fehler[k]=max(fehler.get(k,0.),f[k],g[k])
        fehler['Gitter']=max([fehler.get('Gitter',0.)]+[
             flug.abstand(a[3:],b[3:]) for a,b in zip(grob,fein,strict=True)])
        fehlt=sum(t[24] for t in fein)
        assert fein[-1][32]-fein[-1][33]+fehlt>1e-4
        zeilen=list(map(folgen.zeilen,fein))
        rek=aus_csv(zeilen,16384)
        fehler['Ruecklesen_CSV']=max([fehler.get('Ruecklesen_CSV',0.)]+[
             flug.abstand(a[3:15],b[:12]) for a,b in zip(fein,rek,strict=True)])
        csv.extend(zeilen)
    for a,b in zip(result['Wechsel'],result['Gegenlauf'],strict=True):
        assert a[1:11]==b[1:11] and a[11:13]!=b[11:13]
        assert a[13:46]==b[13:46] and a[46:48]!=b[46:48] and a[48:]==b[48:]
    alle=result['Wechsel']+result['Gegenlauf']
    assert {t[11:15] for t in alle}==set(product((-A,A),(-A,A),(-R,R),(-R,R)))
    assert all(len(s.split(';'))==len(KOPF.split(';')) for s in csv)
    assert len(csv)==17 and max(fehler.values())<1e-8,fehler
    return dict(Folgen=2,Einsaetze=16,Pulse=56,Gitter=[8192,16384],
                Kleinster_Austrittsrest=round(min(t[18] for t in alle),10),
                Arbeit_je_Folge=round(alle[-1][30],10),Auslaufenergie_C_je_Folge=fehlt,
                Eingangsecken=16,Paare_mit_identischem_Geraet=8,
                Fehler_unter={k:kette.folge.grenze(v) for k,v in fehler.items()}), ('\n'.join(csv)+'\n').encode()
