# SPDX-License-Identifier: Apache-2.0
"""I1.17. Berechnung mit der Vorgängeruhr 3 und ohne Reaktionszeile 18."""
from fractions import Fraction as Q
from decimal import Decimal as D, localcontext
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne -O ausführen.')
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'ref'/'ref'))
from auswahl import S,K,W7,TAU,H,AUS,regel,quellen,gauss,dez

def block(j0,t3):
    """Vorgegebene Anfangsuhren und -gewichte. Ergebnis f und f M + t16 w16."""
    t2=2+Q(32,S)
    B=16-9*t2+t3
    f=(35-9*t2*t2+t3*t3)/(2*B)
    return f,((1-9*t2+16*t3)/8-j0)/8

def berechne(j,s,quelle,a,W,t3):
    """Bedingter Rechner. Keine Endwahl, keine später gemessenen Felder."""
    if s not in (-1,1) or len(j)!=3 or not all(type(v) in (int,Q) for v in (*j,quelle,a,W,t3)):
        raise ValueError('Eingaben als ganze Zahlen und Brüche erforderlich.')
    with localcontext() as ctx:
        ctx.prec=110
        d=Q(quelle)/10**6
        p=quellen(Q(a),d)
        e,g,f,w=regel(s)
        t={0:D(0),1:D(1),2:dez(2+Q(32,S)),3:dez(t3),
           **{i:dez(TAU[i]+p[i]/K) for i in TAU}}
        c={(i,k):dez(u) for (i,k),u in g.items() if u and (i,k)!=(18,e)}
        for k in f:
            col={i:b for (i,h),b in c.items() if h==k}
            A=sum(col.values())
            B=sum(v*t[i] for i,v in col.items())
            C=19+sum(v*t[i]*t[i] for i,v in col.items())
            sign=s if k==21 else 1 if k==11 or k>=23 else -1
            t[k]=(B+sign*(B*B-A*C).sqrt())/A if A else C/(2*B)
        soll={**dict(enumerate(j)),**p,3:S*(t3-Q(19,6))-(W-2048)}
        # Die Gleichung an 18 entfällt. Stattdessen t7 als Parameter setzen.
        cols=[k for k in range(e) if k not in w]+[e+k for k in AUS]+[7,e]
        rows=[i for i in range(e) if i not in (7,18,*AUS)]
        def leer():return dict.fromkeys(cols+[-1],D(0))
        M={i:leer() for i in rows}
        for i in M:M[i][-1]=dez(soll.get(i,0))
        for (i,k),v in c.items():
            if i not in M:continue
            for h in ((i,k) if k in M else (i,)):
                b=v if h==i else -v
                if k in (7,e):
                    M[h][k]+=b*dez(w[k])
                    M[h][-1]+=b*dez(w[k])*t[i]
                elif k in w:
                    M[h][-1]-=b*dez(w[k])*(t[k]-t[i])
                elif k in AUS:
                    M[h][e+k]+=b
                    M[h][k]-=b*t[i]
                else:
                    M[h][k]+=b*(t[k]-t[i])
        # Die Differenz 20 minus 17 wird wie in I1.15 normiert.
        M[20]=leer()
        M[20][18]=t[18]-t[17]
        M[20][-1]=dez(d)
        for (i,k),v in c.items():
            if i==20:
                if k in w:M[20][-1]+=dez(d/K)*v*dez(w[k])
                else:M[20][k]-=dez(d/K)*v
        def kurve(v):
            U=leer()
            U[7],U[-1]=D(1),v
            A=[list(m.values()) for m in M.values()]+[list(U.values())]
            x=dict(zip(cols,gauss(A),strict=True))
            r=sum(b*(x[e+k]-v*x[k]) for (i,k),b in c.items() if i==7)
            r-=dez(W7)*sum(b*(v-t[i]) for (i,k),b in c.items() if k==7)
            r-=S*(v-7)
            return x,r
        x,r=kurve(D(7))
        y,rp=kurve(D(8))
        rm=kurve(D(6))[1]
        # R7(7+u) = A*u*u + B*u + r. Die zulässige Wurzel fällt.
        A=(rp+rm)/2-r
        B=(rp-rm)/2
        discr=B*B-4*A*r
        if discr<=0:raise ValueError('Keine einfache Wurzel')
        u=2*r/(discr.sqrt()-B) if B<0 else (-B-discr.sqrt())/(2*A)
        w4,w5,w6=(Q(x[i]+u*(y[i]-x[i])) for i in (4,5,6))
        if not all(0<z<1 for z in (w4,w5,w6)):
            raise ValueError('Unzulässige Gewichte')
        return w4,w5,w6

def trennung():
    """Globale Intervallprüfung für die Reaktionsdifferenzen bei festem t3."""
    from monoton import I,system,solve,GRENZEN
    assert GRENZEN['B']==(1901,2050)
    for s in (-1,1):
        e,g,f,w=regel(s)
        assert {k:b for (i,k),b in g.items() if i==0 and b and w.get(k,1)}=={
            1:1,2:-9,3:16,4:-8,5:-8,6:-8,16:-8}
        assert {k:b for (i,k),b in g.items() if i==15 and b}=={
            7:-8,16:1-Q('1e-11'),18:-9,19:-9,21:16,**{k:-8 for k in range(23,e)}}
        assert {k:b for (i,k),b in g.items() if i==7 and b}=={8:1,9:-9,10:16}
        _,cols,t,_,M,_=system(s,'B',I(-32,34))
        rows=[i for i in range(e) if i not in (7,*AUS)]
        for row,i in zip(M,rows,strict=True):row[-1]=I(int(i==18))
        v,_=solve(None,M,[[I(0)]*len(M[0]) for _ in M])
        v=dict(zip(cols,v))
        assert 500<v[7].l<=v[7].h<550
        assert 3<t[15].l<=t[15].h<4 and t[21].h<6 and t[16].h<5
        assert t[15].h+(t[16].h-t[15].l+16*(t[21].h-t[15].l))/(8*W7)<2000
        z=sum(b*(v[e+k]-v[k]*I(0,2000)) for (i,k),b in g.items() if i==7 and b)
        z-=v[7]*(S+W7*sum(b for (i,k),b in g.items() if k==7)+I(-9,17))
        assert z.h < -10**9 and (z/v[7]).h < -1800000
        print(25+(s+1)//2,'| Richtung t7 x 10^4',v[7].ints(10**4),
              '| dR7/dt7', (z/v[7]).ints(1))

def varianten():
    """N26, nur der Anschluss 18 darf abweichen. Nachweis echter Lösungen."""
    sys.path.insert(0,str(ROOT/'ref'/'ref'/'ref'))
    from gegenprobe import (beweis,referenz,daten,ordnung,direkt,sub,Poly,sym,
         transform,normiere,metriken,lo,hi,FIDS,JIDS,OFFEN,Z,INFO)
    from arithmetik import propose
    from schalter import schalte
    assert INFO==('L',1941,0,1,2049)
    h,z,G,x,b,_=referenz()
    K,P,sp,U=daten(26)
    assert U|{18} in sp and all(sp[U|{18}][i]-sp[U][i]==int(i==18) for i in range(25))
    E=ordnung(G,P,((11,13,18,23,24),(11,13,23,24)))
    t=z[:25]+[z[25]]*2
    lam=(1+sym(-1))*Q(1,200)
    w=z[26:-1]+[H*lam,H*(1-lam)]
    F,c=direkt(E,t,w)
    assert len(F)==len(h)==35
    i18=len(FIDS)+JIDS.index(18)
    for i,r in enumerate(h):
        assert F[i]==r+(w[25]*(t[25]-t[18]) if i==i18 else 0)
    # Ein einziger uniformer Nachweis für 0 <= lam <= 0.01.
    L,_,_,_=beweis([sub(f,{-1:Q()}) for f in F],x,35)
    y=[L[i].get((),Q()) for i in range(35)]
    V=transform(normiere(F,y))
    center=[Poly(v)+Poly({k:a for k,a in row.items() if k==(-1,)}) for v,row in zip(y,V)]
    T=transform(normiere(F,center))
    rad=propose(T)
    m,q=metriken(T,rad)
    assert max(rad)<Q('1.35e-8') and m<Q('.801') and q<Q('.000031')
    repl={i:v+sym(i) for i,v in enumerate(center)}
    tt,ww=([sub(p,repl)for p in u] for u in (t,w))
    den=[ww[i] if i in OFFEN else Poly(1) for i in range(27)]
    assert all(ww[i]==Poly() for i in Z)
    assert all(0<lo(v,rad)<=hi(v,rad)<1 for i,v in enumerate(ww[:25]) if i not in Z)
    assert ww[25]==H*lam and ww[26]==H*(1-lam)
    assert min(lo(tt[k]*den[i]-tt[i]*den[k],rad) for i,k in c)>Q('1.15e-5')
    z3=(tt[3]-Q(19,6))*S
    assert -3<lo(z3,rad)<=hi(z3,rad)<-2
    for k in FIDS:
        sign=1 if k in (11,21,23,24) else -1
        assert lo(sum(sign*v*(tt[k]-tt[i]) for (i,j),v in c.items() if j==k),rad)>0
    def diff(v):
        a,b=[sub(v,{-1:Q(i)}) for i in (1,-1)]
        return lo(a,rad)-hi(b,rad),hi(a,rad)-lo(b,rad)
    for v,L,R in ((tt[3],'-8.481e-10','-8.480e-10'),(ww[4],'7.1889e-5','7.1891e-5'),
                  (ww[6],'-0.000140969','-0.000140967'),(sum(ww[4:7]),'2.810e-6','2.813e-6')):
        l,r=diff(v)
        assert Q(L)<l<=r<Q(R),(l,r)
    assert Q('.000140967')>166000*Q('8.481e-10')
    # Drei Punktzertifikate mit abweichender Anschlusswahl und variabler Teilung.
    jj=schalte('L',1941,1,0)[:3]
    for eta in (Q(-1,2),Q(),Q(1)):
        pt,rr,m0,_=beweis([sub(f,{-1:eta})for f in F],x,35)
        coords={i:v.get((),Q()) for i,v in pt.items()}
        assert all(abs(coords[i]-sub(center[i],{-1:eta}).get((),Q()))+m0*rr[i]<rad[i] for i in range(35))
        z3=sub(t[3],coords).get((),Q())
        z4=berechne(jj,1,1941,0,2049,z3)
        assert max(abs(a-sub(w[i],coords).get((),Q())) for i,a in enumerate(z4,4))<Q('1e-55')
    print('PASS | Anschluss 18, 0 bis 1 % des Endgewichts. 35 Gleichungen, q < 0.000031, 3 Punktvergleiche < 1e-55.')

def referenzen():
    from positiv import kandidaten
    n=0
    for typ,s,d,a,W,j,t,w,k in kandidaten():
        f,C=block(j[0],t[3])
        assert abs(f-t[4])<Q('1e-100')
        assert abs(f*sum(w[i] for i in (4,5,6))+t[16]*w[16]-C)<Q('1e-100')
        p=berechne(j,s,d,a,W,t[3])
        assert max(abs(w[i]-v) for i,v in enumerate(p,4))<Q('1e-85')
        n+=1
    assert n==216
    print('PASS | 216 gewichtete Summen und 648 Geschwistergewichte, Differenzen < 1e-85.')

if __name__=='__main__':
    trennung()
    referenzen()
    varianten()
