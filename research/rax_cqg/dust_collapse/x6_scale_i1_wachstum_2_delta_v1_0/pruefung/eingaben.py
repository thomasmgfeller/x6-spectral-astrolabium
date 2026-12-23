# SPDX-License-Identifier: Apache-2.0
"""I1.18 · Daten bis 2 und Kontrast der Geschwister in der festen Paarregel."""
import sys
from pathlib import Path
from fractions import Fraction as Q
from math import ceil,prod
if not __debug__:raise SystemExit('Ohne -O starten.')
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'ref'))
from symmetrie import I,feld,wert,FENSTER,FEHLER,baue,struktur
from schalter import schalte
A=Q('1.5e-9')
W=Q(2049)

def ableitungen(m,s):
    """Jacobi-Einschluss aus dem Originaloperator von I1.5."""
    T,r,q,_,b,frei,_,t,w,origin,status=baue(m,s)
    n=len(w)
    assert t[:3]==[{},{():Q(1)},{():Q(131073,65536)}] and w[:3]==[{():Q(1,8)}]*3
    assert not set(frei).intersection((0,1,2,n,n+1,n+2))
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
    inds=[frei.index(i) for i in (3,n+4,n+6,n+16,n+19)]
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


def schaltertest():
    for n in (25,26):
        assert struktur(n)[0][2]=={0,1}
    for m,(l,h) in FENSTER.items():
        for s in (-1,1):
            def j(D):
                v=schalte(m,D,s,0)
                assert v[5]==W
                return v
            for D in (l,Q(1941),h):
                j0,_,j2,*_=j(D)
                if m=='U':
                    assert j(D)==schalte('U',None,s,0)==schalte('L',1941,s,0)
                elif m=='B':
                    assert j0<Q('-.187') and 1901-149*(j0+Q('.56644'))/Q('.94265')==D
                    assert schalte(m,D,-1,0)[2]<schalte(m,D,1,0)[2]
                else:
                    assert m=='L' and j0==Q('-.187')
                    assert 1941+(j2-Q('.3585245')-s*Q('.0298695'))/(Q('.00635995')+s*Q('.00004045'))==D
            if m=='L':
                assert j(l)[2]<j(h)[2] and schalte(m,h,-1,0)[2]<schalte(m,l,1,0)[2]


def verlust(m,s):
    """Exakte Einschliessung des halben Durchmessers bei W=2049."""
    pol=feld(m,s)
    def point(D,a):
        def gewicht(i):
            b=wert(pol[f'w{i}'],D,a,W,*FENSTER[m])
            return I(b-FEHLER,b+FEHLER)
        return gewicht(4)-gewicht(6)
    l,h=FENSTER[m] if m=='U' else (Q(1941),Q(1941))
    lo,hi=((point(h,-A)-point(l,A))/2).ints(10**16)
    assert lo+1==hi
    print(m,s,'Minimalfehler mal 10^16 in',lo,hi)


def maxabs(c):
    return max(abs(c.l),abs(c.h))


def pruefe(m,s):
    (td,xd,yd,vd,zd),(ta,xa,ya,va,za),(_,xw,yw,_,_)=ableitungen(m,s)
    p,q=xd-yd,xa-ya
    md,ma=2*xd+yd,2*xa+ya
    assert p.l>0 and q.h<-400 and (xw-yw).h<Q('-.00016')
    assert ta.l>Q('.0015') and ma.h<-12
    verlust(m,s)
    if m=='U':
        assert (td*ma-ta*md).l>Q('2.3e-6')
        for hd,ha,lo,hi in [(td,ta,'-16.13','-15.43'),(md,ma,651,690),
                            (vd,va,670,671),(zd,za,328,333)]:
            assert hd.l*hd.h>0 and A*maxabs(ha)<Q('.0005')*min(abs(hd.l),abs(hd.h))
            r=q-p*ha/hd
            assert Q(lo)<r.l<=r.h<Q(hi)
    return p,q


def haupt():
    schaltertest()
    for m in 'ULB':
        (p,q),(r,t)=[pruefe(m,s) for s in (-1,1)]
        if m=='U':
            det=p*t-r*q
            assert Q('-1.143')<det.l<=det.h<Q('-1.094')
            l,h=FENSTER[m]
            assert (l,h)==(Q('1940.9995'),Q('1941.002'))
            radius=(h-l)/2
            unten=(-det.h)/max((maxabs(q)+maxabs(t))/radius,(p.h+r.h)/A)
            oben=A*max(maxabs(q+5577*p),maxabs(t+5577*r))
            assert Q('1.109e-8')<unten<oben<Q('1.161e-8')
            print('U det mal 10^6',det.ints(10**6))
            print('U Skalar vor s, Fehler mal 10^12 zwischen',int(unten*10**12),ceil(oben*10**12))
    print('I1.18 Eingaben OK')


if __name__=='__main__':
    haupt()
