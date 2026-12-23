# SPDX-License-Identifier: Apache-2.0
"""I1.16. Eine feste Ordnung, zwei freie Endparameter und zwei Zielbeträge."""
import sys
from pathlib import Path
if not __debug__: raise SystemExit('Ohne -O ausführen.')
R=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'ref'/'ref'))
from gegenprobe import (Q,N,Poly,INFO,H,HALB,OFFEN,JIDS,FIDS,sym,sub,referenz,
    direkt,ordnung,daten,pruefe_felder,beweis,lo,hi,normiere,transform,metriken)
S=2**21
def summen(t,w,c):
    def g(j):return sum(a*(t[j]-t[i]) for (i,k),a in c.items() if j==k and a)
    return [g(6)*w[6],g(7)*w[7]+S*(t[7]-7)]
def aufbau(ref,gruppen):
    basis,z,G,x,b,frei=ref
    _,P,sp,alt=daten(N)
    E=ordnung(G,P,gruppen)
    lam=sym(36)
    t=z[:N]+[sym(35)]
    w=z[N:-1]+[H*lam,H*(1-lam)]
    h,c=direkt(E,t[:25]+[Poly(),Poly()],w)
    for l,i in enumerate(JIDS,len(FIDS)):
        h[l]+=H*sum(c.get((i,j),0)*t[j] for j in (25,26))
        assert h[l]==basis[l]+H*(c.get((i,25),0)*(t[25]-lam*z[i])+c.get((i,26),0)*(t[26]-(1-lam)*z[i])-sp[alt][i]*(z[25]-z[i]))
    assert h[:len(FIDS)]==basis[:len(FIDS)]
    (idx,)= (k[0] for k in z[25] if k)
    start=x+[b[25]/2,Q(1,2)];start[idx]-=b[25]/2
    return t,w,h,c,start
# Auf allen Seiten der Testfläche bleiben die Gewichte und die Zeitordnung zulässig.
MITTE=(Q('-.036288'),Q('.286434'))
WEITE=(Q('1e-5'),Q('1e-3'))
GRUPPEN=((11,13,23,24),(23,24))
def punkt():
    assert INFO==('L',1941,0,1,2049)
    ref=referenz()
    t,w,h,c,start=aufbau(ref,GRUPPEN)
    assert len(h)==35
    a=summen(t,w,c)
    z=h+[p-v for p,v in zip(a,MITTE)]
    # Quadratisches System in 37 Unbekannten. Vorzeichen der freien Variablen
    # entsprechen den angeforderten ausgehenden Summen, nicht den J-Resten.
    L,r,_,_=beweis(z,start,37)
    y=[L[i].get((),Q()) for i in range(37)]
    arg=h+[a[i]-MITTE[i]-WEITE[i]*sym(-1-i) for i in range(2)]
    U=transform(normiere(arg,y))
    center=[Poly(v)+Poly({k:a for k,a in row.items() if k in ((-1,),(-2,))}) for v,row in zip(y,U)]
    F=transform(normiere(arg,center))
    from arithmetik import propose
    rad=propose(F)
    m,q=metriken(F,rad)
    assert min(rad)>0 and max(rad)<Q("2e-9")
    assert m<Q(".801") and q<Q(".00022")
    repl={i:v+sym(i) for i,v in enumerate(center)}
    t1,w1=([sub(p,repl)for p in u]for u in (t,w))
    d=[w1[i] if i in OFFEN else Poly(1) for i in range(25)]+[w1[25]/H,w1[26]/H]
    pruefe_felder(c,t1,w1,d,ref[4],rad)
    assert d[25]+d[26]==Poly(1)
    for j in (21,23,24):
        assert lo(sum(v*(t1[j]-t1[i]) for (i,k),v in c.items() if k==j and v),rad)>0
    assert all(not c.get((i,j),0) for i in (2,3,15) for j in (25,26))
    d_end={25:sym(36),26:1-sym(36)}
    for i,p in zip((6,7),a):
        # Direkter Vergleich gegen den Ausdruck der ursprünglichen Zeile.
        aus=sum(v*(t[j]-w[j]*t[i] if j in OFFEN else w[j]*(t[j]-t[i]))
                for (k,j),v in c.items() if k==i and v and j<25)
        aus+=H*sum(c.get((i,j),0)*(t[j]-d_end[j]*t[i]) for j in (25,26))
        assert aus-p==h[len(FIDS)+JIDS.index(i)]
    assert lo(d[25],rad)>Q(".33") and hi(d[25],rad)<Q(".67")
    assert min(lo(t1[j]*d[i]-t1[i]*d[j],rad)for i,j in c)>Q("2e-5")
    # An der Lösung folgt A_i aus der vollständigen Reaktionsbedingung.
    assert t1[0]==Poly() and w1[7]==Poly(ref[4][N+7])
    print('PASS | 37 Gleichungen, alle Zielpaare des Rechtecks, Bild < 0.801, q < 0.00022.')
    print('A6 in [-0.036298, -0.036278], A7 in [0.285434, 0.287434], 0.33 < Anteil A < 0.67.')
    return t1,d,rad
if __name__=='__main__':punkt()
