# SPDX-License-Identifier: Apache-2.0
"""Stückweise RK4-Kontrolle mit vollständigem Hamilton-System im räumlichen Kontakt.
Innere Zustände in der Reihenfolge (q1,q2,q3,p1,p2,p3), ohne Skalierung.
Die numerische Kontrolle ist von den rationalen Nachweisen getrennt.
"""
from math import isfinite
import json

NULL = ()
PLUS1 = ((1.25,.125),(2.25,-.125),(2.75,.125),(3.,.125))
PLUS2 = ((6.125,-.125),(7.25,.125),(7.625,.125),(8.,-.125))
MINUS1 = ((1.,.03),(2.,-.03),(2.5,.125))
MINUS2 = ((7.525,.25),(7.5625,-.25))
VIER = ((7.5,.18),(7.6,-.20),(7.75,.07),(8.,-.05))
SOLL = (0.,0.,4.,0.,0.,4.)

def g(x):
    if x<=0: return 0.
    if x>=1: return 1.
    return x**4*(35+x*(-84+x*(70-20*x)))

def gp(x):
    return 140*(x*(1-x))**3 if 0<x<1 else 0.

def profil(z):
    x=2*z
    r=g(x)
    d=1+r*r
    h=gp(x)
    j=420*(x*(1-x))**2*(1-2*x) if 0<x<1 else 0.
    return (1-r*r)/d,2*r/d,4*h/d,8*j/d-16*r*h*h/d**2

def gradient(q):
    return ((128 if q[0]>=0 else -128)*max(0.,abs(q[0])-.5)**3,4*q[1],0.)

def energie(q):
    y,d,r,p,f,l=q
    return 8*(p*p+f*f)+l*l/8+32*max(0.,abs(y)-.5)**4+2*d*d

def frei(q):
    x,y,r=gradient(q)
    return (16*q[3],16*q[4],q[5]/4,-x,-y,-r)

def gemischt(w):
    z,pz=w[:2]
    U,V=w[2:8],w[8:]
    a,b,k,dk=profil(z)
    Q=tuple(a*u-b*v for u,v in zip(U,V))
    B=tuple(b*u+a*v for u,v in zip(U,V))
    L=sum(U[i]*V[i+3]-V[i]*U[i+3] for i in range(3))
    v=pz-k*L
    return U,V,Q,B,a,b,k,dk,L,v

def feld(w):
    # H=(P_z-k L)^2/2 + H0(Q,P_Q)+H0(B,P_B)
    U,V,Q,B,a,b,k,dk,L,v=gemischt(w)
    G,F=gradient(Q),gradient(B)
    omega=k*v
    dp=dk*v*L+k*sum(G[i]*B[i]-F[i]*Q[i] for i in range(3))
    du=tuple(j*U[i+3]+omega*V[i] for i,j in enumerate((16,16,.25)))
    dv=tuple(j*V[i+3]-omega*U[i] for i,j in enumerate((16,16,.25)))
    pu=tuple(omega*V[i+3]-a*G[i]-b*F[i] for i in range(3))
    pv=tuple(-omega*U[i+3]+b*G[i]-a*F[i] for i in range(3))
    return (v,dp)+du+pu+dv+pv

def abstand(a,b):
    return max(abs(x-y) for x,y in zip(a,b,strict=True))

def schritt(f,y,h):
    def add(v,d):
        return tuple(x+d*u for x,u in zip(y,v,strict=True))
    k=f(y)
    l=f(add(k,h/2))
    m=f(add(l,h/2))
    n=f(add(m,h))
    return tuple(x+h*(a+2*b+2*c+d)/6 for x,a,b,c,d in zip(y,k,l,m,n,strict=True))

def last(q,P,erstes):
    # Virtuelle Arbeit am äusseren Anschluss, im jeweiligen Fenster.
    y,d,r,p,f,l=q
    h= g(r-(2 if erstes else 7))
    hp=gp(r-(2 if erstes else 7))
    a,b,c=(1-h,-h,-hp*(y+d)) if erstes else (1.,-h/4,-hp*d/4)
    neu=(y,d,r,p+P*a,f+P*b,l+P*c)
    work=P*(8*a*(p+neu[3])+8*b*(f+neu[4])+c*(l+neu[5])/8)
    assert abs(energie(neu)-energie(q)-work)<1.e-13
    return neu,work

def versuch(erstes,pulse,n,werte,uebernahme=None):
    assert n%320==0
    s0,t=(1,5) if erstes else (5,9)
    c=werte['c1' if erstes else 'C']
    q=(c,0.,float(s0),0.,0.,4.)
    if uebernahme is not None:
        assert not erstes
        q=uebernahme
    W=0.
    impulse={round(n*s):p for s,p in pulse}
    assert all(abs(s*n-round(s*n))<1.e-8 for s,p in pulse)
    assert sum(abs(p) for s,p in pulse)<=.50000000000001
    for i in range(n*s0,n*t):
        if i in impulse:
            q,dW=last(q,impulse[i],erstes)
            W+=dW
        q=schritt(frei,q,1/n)
    # A=-Z nach #587. Der nächste Kontakt am Arbeitsblock beginnt mit Q=W.
    if erstes: q=tuple(-x for x in q)
    start=q
    w=(-.125,1.)+q+SOLL
    maxE=maxv=maxQ=maxB=maxP=0.
    trace=[]
    for i in range(3*n//4+1):
        u=i/n
        U,V,Q,B,a,b,k,dk,L,v=gemischt(w)
        assert all(map(isfinite,w))
        energie_ganz=v*v/2+energie(Q)+energie(B)
        sauber=(0.,0.,4+u,0.,0.,4.)
        maxE=max(maxE,abs(energie_ganz-(4.5+W)))
        maxv=max(maxv,abs(v-1),abs(w[0]-(u-.125)))
        maxQ=max(maxQ,abstand(q,Q))
        maxB=max(maxB,abstand(sauber,B))
        maxP=max(maxP,abs(w[1]-1))
        if i%(n//80)==0:
            trace.append((u,w[0],w[1],v,a,b,*U,*V,energie_ganz))
        if i!=3*n//4:
            w=schritt(feld,w,1/n)
            q=schritt(frei,q,1/n)
    # Auslesen an fester Sollzeit. Auch die Abweichung von der Lesefläche prüfen.
    assert abs(w[0]-.625)<2.e-6 and w[0]>.5
    aus=energie(V)+w[1]**2/2
    rueck=tuple(-v for v in V)
    for _ in range(3*n//4):
        rueck=schritt(frei,rueck,-1/n)
    ergebnisse=(maxE,maxv,maxQ,maxB,abstand(U,sauber),abs(aus-2.5-W),abstand(rueck,start))
    return W,aus,maxP,ergebnisse,trace,start,V,U

def weiterschreiben(U,C):
    # Auf der Referenz c=C, s=tau. Freier Nachlauf mit lokalem Schreibterm.
    # Rundungsfehler in U werden mitgenommen, nicht vorab auf null gesetzt.
    from math import cos,sin
    y,d,r,p,f,l=U
    assert max(abs(y),abs(y+4*p))+abs(C)<.5
    return (y+4*p+C, d*cos(2)+2*f*sin(2), r+l/16, p,
            f*cos(2)-.5*d*sin(2), l)

def run(old):
    werte=json.loads((old/'daten/Belastung.json').read_bytes())
    alle=[('A0',True,NULL),('A+',True,PLUS1),('A-',True,MINUS1),
          ('W0',False,NULL),('W+',False,PLUS2),('W-',False,MINUS2),('W4',False,VIER)]
    protokoll={}
    rest={}
    lines=['Fall,u,z,P_z,z_punkt,a,b,U1,U2,U3,pU1,pU2,pU3,V1,V2,V3,pV1,pV2,pV3,E_Kontakt']
    labels=['Gesamtenergie','Ort_und_Tempo','Quellbahn','Zulaufbahn','Rueckstellung',
            'Transportbilanz','Ruecklesen']
    maxmerkmale=[0.]*len(labels)
    fehler=0.
    for name,erst,puls in alle:
        grob=versuch(erst,puls,2560,werte)
        W,aus,dp,merkmale,spur,start,end,U=versuch(erst,puls,5120,werte)
        rest[name]=U
        maxmerkmale=[max(x,y) for x,y in zip(maxmerkmale,merkmale)]
        diff=max(abstand(x,y) for x,y in zip(grob[4],spur,strict=True))
        fehler=max(diff,fehler)
        assert len(spur)==61
        for row in spur:
            lines.append(name+','+','.join(f'{x:.8f}' if abs(x)>=5e-9 else '0.00000000' for x in row))
        protokoll[name]=dict(Impulse=puls,Arbeit=round(W,10),Auslauf=round(aus,8),
                             Pz_Abweichung=round(dp,5),
                             Start=[round(x,8) for x in start],Leser=[round(x,8) for x in end])
    assert abs(protokoll['A+']['Arbeit']-.55120)<.00001
    assert abs(protokoll['W+']['Arbeit']-.11874)<.00001
    assert protokoll['A-']['Arbeit']<-.0669
    assert abs(protokoll['W-']['Arbeit']+.001487936888)<1.e-9
    assert abs(protokoll['W4']['Arbeit']+.0035131684)<1.e-9
    assert max(maxmerkmale)<1e-6 and fehler<1.e-5,(maxmerkmale,fehler)
    def schwelle(x):
        return next('1e'+str(i) for i in range(-14,2) if x<10.**i)
    folge={}
    C=werte['C']
    for name in ('W0','W+','W4'):
        bereit=weiterschreiben(rest[name],C)
        d=abstand(bereit,(C,0.,5.,0.,0.,4.))
        # Freie Schalterzeit lokal um fünf zurückversetzt, R wird nicht verschoben.
        test=versuch(False,VIER,5120,werte,bereit)
        dW=abs(test[0]+.003513168388)
        dd=abstand(weiterschreiben(test[7],C),(C,0.,5.,0.,0.,4.))
        assert max(d,dW,dd)<1e-7
        folge[name+' / W4']=dict(Bereit_bei_10_unter=schwelle(d),Fehler_Arbeit_3_unter=schwelle(dW),
                                Bereit_bei_15_unter=schwelle(dd),Auslauf_3=round(test[1],8))
    return dict(Beispiele=protokoll,Fenster_3_bei_festem_Kern=folge,Schritte_pro_Einheit=[2560,5120],
                Differenz_alle_Spalten_unter=schwelle(fehler),
                Abweichungen_fein_unter={key:schwelle(v) for key,v in zip(labels,maxmerkmale)},
                Ort_der_Messung='5/8',Werte_je_Lauf=61), ('\n'.join(lines)+'\n').encode()
