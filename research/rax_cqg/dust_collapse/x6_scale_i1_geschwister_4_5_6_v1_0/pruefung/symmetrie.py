# SPDX-License-Identifier: Apache-2.0
"""I1.17. Geschwisterrollen, Gleichteilung und zwei stetige Eingangsgrössen."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod,ceil
from pathlib import Path
import sys

if not __debug__: raise SystemExit('Ohne -O ausführen.')
ROOT = Path(__file__).resolve().parent
REF = ROOT/'ref'/'ref'
sys.path[:0] = [str(REF),str(REF/"ref"),str(REF/'ref'/'ref'/'schluss')]
from positiv import kandidaten
from schluss import struktur, feld, band, FENSTER, I
from polynom import baue
from vorwaerts import wert

GES=(4,5,6)
PRE=(0,1,2,3)
FEHLER=Q('6e-20')


def rollen(n):
    P,team,kinder,c=struktur(n)
    assert all(P[j]==set(PRE) for j in GES)
    assert all(tuple(c[i,j] for i in PRE)==(-8,16,-9,1) for j in GES)
    assert all(c.get((4,j))==c.get((5,j)) for j in range(n+1))
    assert c[4,11]==c[5,11]==1 and (6,11) not in c
    assert all(c.get((i,n-1))==c.get((i,n)) for i in range(n+1))
    # Alle früheren Markierungen und alle späteren Ereignisse punktweise fest.
    def ok(abb,bis):
        p=lambda i:abb.get(i,i)
        return all(c.get((p(i),p(j)))==c.get((i,j)) for i in bis for j in bis)
    lokal,bis11,alle=[],[],[]
    for perm in permutations(GES):
        abb=dict(zip(GES,perm))
        for gruppe,teil in ((lokal,PRE+GES),(bis11,PRE+GES+(11,)),(alle,range(n+1))):
            if ok(abb,teil):gruppe.append(perm)
    assert len(lokal)==6 and bis11==alle==[(4,5,6),(5,4,6)]
    assert {p[2] for p in lokal}==set(GES)


def ableitungen(m,s):
    """Jacobi-Einschluss aus dem Originaloperator von I1.5."""
    T,r,q,_,b,frei,_,t,w,origin,status=baue(m,s)
    n=len(w)
    l,h=FENSTER[m]
    assert n==25+(s+1)//2 and status=='OK' and 0<q<Q('.057')
    assert all(len(k)<=2 and all(-3<=j<len(T) for j in k) for row in T for k in row)
    M=[[Q() for _ in T] for _ in T]
    C=[[Q() for _ in T] for _ in range(3)]
    V=[[Q() for _ in T] for _ in range(3)]
    # M >= |T_b|, C ist der konstante Teil von T_p, V >= |T_p-C|.
    for i,row in enumerate(T):
        for key,coef in row.items():
            for j,k in enumerate(key):
                z=abs(coef)*prod(r[u] for u in key[:j]+key[j+1:] if u>=0)
                if k>=0:M[i][k]+=z
                elif len(key)==1:C[-k-1][i]+=coef
                else:V[-k-1][i]+=z
    def mv(x):
        return [sum(a*b for a,b in zip(row,x,strict=True) if a and b) for row in M]
    assert all(a<=q*d for a,d in zip(mv(r),r,strict=True))
    inds=[frei.index(n+i) for i in (4,6)]
    out=[]
    for par,scale in enumerate((Q(2,h-l),1/Q('1.5e-9'),Q(100))):
        c=C[par]
        d=[a+b for a,b in zip(V[par],mv(list(map(abs,c))),strict=True)]
        bound=max(a/ri for a,ri in zip(d,r,strict=True))/(1-q)
        err=[bound*ri for ri in r]
        for _ in range(3):
            err=[Q(ceil((a+b)*10**50),10**50) for a,b in zip(d,mv(err),strict=True)]
        def komponente(i):
            assert set(origin[i])<={(),(-1,)}
            middle=c[i]+origin[i].get((-par-1,),Q())
            return I(middle-err[i],middle+err[i])*scale
        out.append(tuple(map(komponente,inds)))
    return out


# Alle Grenzen sind Striktschranken für die exakten Referenzlösungen.
# 10^6 * Differenz, 10^6 * Anteil von 6, 10^5 * det d(w4,w6)/d(D,a)
GRENZEN={
    ('L',-1):((-76947,-12468),(418224,907188),(9000,9460)),
    ('L', 1):((-12374,52915),(1297,417839),(9680,10150)),
    ('B',-1):((-34059,-1899),(343926,533844),(466,477)),
    ('B', 1):((30714,63717),(1235,164789),(500,512)),
    ('U',-1):((-61735,-61546),(782203,783592),(-21051,-20011)),
    ('U', 1):((3028,3220),(311793,313071),(-21322,-20212)),
}


def bereich(m,s):
    n=25+(s+1)//2
    pol=feld(m,s)
    assert pol['w4']==pol['w5'] and pol['t4']==pol['t5']==pol['t6']
    B=16-9*band(pol['t2'])+band(pol['t3'])
    assert B.l>Q('1.1665')
    x,y=band(pol['w4']),band(pol['w6'])
    assert x.l>0 and y.l>0
    (dx,dy),(ax,ay),(wx,wy)=ableitungen(m,s)
    assert dx.l>0 and dy.h<0 and ax.h<0 and ay.l>0 and wx.h<0 and wy.l>0
    assert (dx-dy).l>Q('.000215') and (dx-dy).h<Q('.07441')
    assert (ax-ay).h<-400 and (wx-wy).h<Q('-.00016')
    det=dx*ay-dy*ax
    kb,kp,kd=GRENZEN[m,s]
    assert kd[0]<10**5*det.l<=10**5*det.h<kd[1]
    l,h=FENSTER[m]
    a0=Q('1.5e-9')
    def grenzpunkt(D,a,W):
        r=[]
        for j in (4,6):
            val=wert(pol['w'+str(j)],D,a,W,l,h)
            r.append(I(val-FEHLER,val+FEHLER))
        x,y=r
        return x-y, y/(2*x+y)
    links,pmax=grenzpunkt(l,a0,Q('2049.01'))
    rechts,pmin=grenzpunkt(h,-a0,Q('2048.99'))
    for (lo,hi),u,v in ((kb,links,rechts),(kp,pmin,pmax)):
        assert lo<u.l*10**6<=u.h*10**6<lo+1
        assert hi-1<v.l*10**6<=v.h*10**6<hi
    # Untergrenze des Fehlers einer einzigen zusätzlichen stetigen Zahl
    # bei Kenntnis von m,s,W, ohne weitere Messung von Vorgängerfeldern.
    absmax=lambda u:max(abs(u.l),abs(u.h))
    unteren=min(abs(det.l),abs(det.h))
    invnorm=max((absmax(ax)+absmax(ay))*2/(h-l),
                (absmax(dx)+absmax(dy))/a0)/unteren
    assert invnorm*Q("4.07e-9")<1
    print(m,n,'| Differenz × 1e6',*kb,'| Anteil × 1e6',*kp,
          '| Det × 1e5',*kd,'| Fehler >',10**12//invnorm,'× 1e-12',flush=True)
    if (m,s)==('L',1):
        assert grenzpunkt(Q('1940.56437'),-a0,Q('2048.99'))[0].h<0
        assert grenzpunkt(Q('1940.56509'),a0,Q('2049.01'))[0].l>0
        assert grenzpunkt(Q('1940.56473189071875'),Q(),2049)[0].h<0
        assert grenzpunkt(Q('1940.56473189071876'),Q(),2049)[0].l>0
        print('PASS | Einzige Gleichteilung in L/N26 bei festem a und W. '
              'Für a=0 und W=2049 gilt 1940.56473189071875 < D* < 1940.56473189071876.')
    else:
        assert kb[0]*kb[1]>0


def eingriffe():
    from auswahl import regel
    count=0
    werte=[]
    neg={k:0 for k in GRENZEN}
    for m,s,D,a,W,start,t,w,_ in kandidaten():
        e,c,_,_=regel(s)
        assert t[4]==t[5]==t[6] and abs(w[4]-w[5])<Q('1e-96')
        assert all(w[i]>0 for i in GES)
        differenz=w[4]-w[6]
        if differenz<0:neg[m,s]+=1
        M=sum(w[i] for i in GES)
        B=16-9*t[2]+t[3]
        gleich={**w,**dict.fromkeys(GES,M/3)}
        assert sum(gleich[i] for i in GES)==M
        def reaktion(weights):
            J=dict.fromkeys(range(e+1),Q())
            for (i,j),v in c.items():
                f=v*weights[j]*(t[j]-t[i])
                J[i]+=f
                J[j]-=f
            return J
        orig,neu=map(reaktion,(w,gleich))
        assert {i for i in orig if orig[i]!=neu[i]}==set(GES)
        for i in GES:
            assert abs(orig[i])<Q('1e-87') and neu[i]-orig[i]==B*(gleich[i]-w[i])
        fehler=max(abs(gleich[i]-w[i]) for i in GES)
        rest=max(abs(neu[i])for i in GES)
        assert abs(fehler-2*abs(differenz)/3)<Q('1e-96')
        werte.append((abs(differenz),fehler,rest))
        count+=1
    assert count==216 and sum(neg.values())==117 and neg['L',1]==9
    mind=tuple(min(v) for v in zip(*werte))
    assert mind[0]>Q('.00189967') and mind[1]>Q('.00126644') and mind[2]>Q('.001477')
    print('PASS | 216 erzwungene Gleichteilungen. 117-mal w6 > w4, 99-mal w6 < w4. '
          'Genau die Zeilen 4, 5 und 6 ändern sich.')
    print('Minima × 1e9 abgerundet | Abstand, Gewichtsfehler, Rest',*(v*10**9//1 for v in mind))


if __name__=='__main__':
    for n in (25,26):rollen(n)
    print('PASS | Vertauschungen 6 vor dem weiteren Wachstum, 2 mit 11, 2 in der Paarregel.')
    for m in 'LBU':
        for s in (-1,1):bereich(m,s)
    eingriffe()
