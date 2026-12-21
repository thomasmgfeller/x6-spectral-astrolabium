# SPDX-License-Identifier: Apache-2.0
"""Nichtlineare Drift für beliebig kleine, wiederholte Fehler der Reserve."""
from fractions import Fraction as Q
from math import ceil
import beweis as B
from beweis import I, S

N = 4096
ZIEL = Q(187,20000)
MAX = Q(1, 2**18)
R = I(0, S >> 18)
T = I(S//4)
ARCH = I(0, B.hoch(S, 100))

def normiert(s, g, x, v):
    """Start (s, r*g, r*x, r*v). Ausgänge ((phi-s)/r,p/r,(d-s)/r,q/r).

    D,p,q und L+s werden durch r geteilt. Der lineare Einfluss von L
    auf die anderen Komponenten ist null. Im Restantrieb treten Produkte
    kleiner Fehler auf, die L nicht enthalten. Die Restschranke bei MAX
    skaliert daher mindestens linear zum Ursprung, wie in #593.
    """
    _, X = B.spalten(N)
    dt = (T-s)/(1+g*R)
    y = I(x*S)+dt*v, g, I(v*S), -g*dt
    h = B.passage(s.radius(),g.radius()*MAX,MAX*max(abs(x),abs(v)),N,True)
    lin = tuple(sum(c*a for c,a in zip(row,y[:3],strict=True)) +
                (y[3] if k==3 else 0) for k,row in enumerate(zip(*X)))
    D,p,q,L = B.einh(lin,[u<<18 for u in h])
    t = T+s-R*L
    return -L+p*t,p,D-L+q*t,q

def fall(x,v,k,a,b,c):
    g = I(0,k*S)
    f,p,d,q = normiert(ARCH,g,x,v)
    ds = d+17*T*q
    dsig = f+3*p
    sig = ARCH+R*dsig
    df,P,_,_ = normiert(sig,p,0,0)
    F = dsig+df+19*P/I(28*S)
    assert 0 < q.l and max(q.abs(),p.abs()) < k*S
    assert dsig.abs() < 56*S and sig.radius() <= Q(1,100)+56*MAX
    assert a*S < ds.l and ds.h < b*S and F.abs() < c*S
    # s_1=0 unmittelbar vor der ersten Rückstellung. Bei Erfolg bis
    # einschliesslich j wäre s_j > (j-1)*a*r für j>1. F_{j+1} misst
    # nur, ob der vollständig offene Kontakt bis zum Sollende reicht.
    assert ZIEL+2*b*MAX < Q(1,100) and ZIEL-c*MAX > Q(1,112)
    def fenster(r):
        # Wenn (j-1)*b*r+c*r <= 1/112, ist Einsatz j+1 noch sicher.
        # Die Grenzen gelten ausschliesslich für diesen Zeugen.
        return [3+((Q(1,112)/r-c)//b), 2+ceil(ZIEL/(a*r))]
    beispiele = []
    for m in (18,19,20):
        r = Q(1,2**m)
        lo,hi = fenster(r)
        u = versuch(x,v,r,hi,128)
        w = versuch(x,v,r,hi,256)
        assert lo <= u[0] == w[0] <= hi
        assert max(abs(i-j) for i,j in zip(u,w,strict=True)) < 1e-8
        beispiele.append(dict(r=str(r),Erste_Verletzung_im_Intervall=[lo,hi],
                              Numerisch=w[0],F_davor=round(w[1],10),
                              F_bei_Verletzung=round(w[2],10)))
    cert = {n:B.zeigen(i) for n,i in dict(p=p,q=q,ds=ds,dsig=dsig,
                                          df=df,P=P,F_minus_s=F).items()}
    return dict(Fehler_in_r=[x,v],Gangbetrag_unter=k,Drift_zwischen=[a,b],
                F_minus_s_Betrag_unter=c,Intervalle_in_r=cert,Beispiele=beispiele)

def versuch(x,v,r,hi,n):
    """Illustration ohne Einfluss auf den Beweis. Abbruch am ersten Fehlfenster."""
    from anlauf import flug
    s = g = sig = alfa = alt = 0.
    for i in range(1,hi+1):
        (f,p,_,_),err,_,_ = flug((sig,alfa,0.,0.),n)
        assert err < 1e-7
        vor = f+19*p/28
        if vor > 1/112:
            return i,alt,vor
        alt = vor
        (f,p,d,q),err,_,_ = flug((s,g,float(r*x),float(r*v)),n)
        assert err < 1e-7
        s,g,sig,alfa = d+4.25*q,q,f+3*p,p
    raise AssertionError('Beispiel hat kein Fehlfenster')

def raum():
    """Hüllen aus #592 und #593 bis zum Beginn der vorzeitigen Abschaltung."""
    A = B.passage(Q(1,100),17*MAX,MAX,N)
    U = B.passage(Q(1,100)+56*MAX,17*MAX,Q(0),N)
    klein = Q(11,1000)
    for h in (A,U):
        assert max(h['p_innen'],h['q_innen']) < Q(1,1000)
        assert h['Kraft_s'] < Q(1,100) and h['Kraft_b'] < 40
        assert h['L_innen'] < klein
        assert max(h['phi'],h['d']) + Q(5,4)*max(h['p'],h['q']) < klein
    w=Q(7,8)
    def z(T):
        return w*T-Q(3,16)
    # Hauptanlauf ganz in der Maske. Drehung vor dem Nulldurchgang.
    assert z(-Q(1,2)-klein)>-Q(13,16)
    assert z(-Q(1,4)+klein)<-Q(17,64)
    assert z(-U['phi']/(1-U['p']))>-Q(13,64)
    assert z(-Q(5,56))==-Q(17,64) and z(-Q(1,56))==-Q(13,64)
    # Später Hauptkontakt und volle Freigabe am Eintritt.
    assert z(Q(1,4))==Q(1,32) and z(Q(19,28))==Q(13,32)
    assert Q(1,4)-U['phi']-U['p']/4>Q(1,16)
    assert Q(11,16)-Q(19,28)==Q(1,112)
    # Die Archivmaske beginnt frühestens am freien Ende des Hauptkontakts.
    assert z(Q(3,4)-klein)>Q(7,16) and z(1+klein)<Q(9,8)
    # Zyklischer Tausch in der Uhrmaske aus #593. Die Lagen sind
    # konvexe Kombinationen dreier freier Geraden mit Fehlern <1/64.
    lo,hi,leser = Q(23,14),Q(39,14),Q(41,14)
    assert z(lo)==Q(5,4) and z(hi)==Q(9,4) and z(leser)==Q(19,8)
    assert lo-(1+lo)/64 > Q(11,10) and hi+(1+hi)/64 < 3 and leser<3
    assert klein < Q(1,64)
    # Unbelastetes W0. Zentrierte Vorzone, ankommender Zeiger 4+T.
    # Die vorherige Kopie läuft im nächsten Hauptkontakt seit maximal
    # T=5+19/28 im alten Bezug. Der erste örtliche Zeiger steht bei 9+T.
    assert U['d']+(1+U['q'])/7<1 and 1+U['q']<Q(5,4)
    assert 4+U['d']+(5+Q(19,28))*(1+U['q'])<11 and 9+Q(19,28)<11
    return {name:{i:B.dez(h[i]) for i in
                  ('p_innen','q_innen','L_innen','phi','d','p','q','Kraft_s','Kraft_b')}
            for name,h in [('Archiv',A),('Schalter',U)]}

def run():
    return dict(Zellen=N,Fehler_bis=str(MAX),Schwelle=str(ZIEL),
                Start='s_1=gamma_1=sigma_1=alpha_1=0, b exakt, R+ spaet, W0 ohne Last',
                Raum=raum(),Faelle=[fall(*k) for k in
                     [(-1,0,13,45,63,61),(0,-1,5,13,21,20),(-1,-1,17,58,82,80)]])

