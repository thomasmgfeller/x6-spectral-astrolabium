# SPDX-License-Identifier: Apache-2.0
"""I1.26. Exakte Flächen- und Fehlergrenzen. Stichprobe mit getrenntem Empfänger."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne Optimierung ausführen.')
root=Path(__file__).resolve().parent.parent/'ref'
sys.path[:0]=[str(root),str(root/'ref'/'ref')]
import kanal as K
import relais as R
import traeger as P
S=(-1,1)
T,eps=F('1e-11'),F('1e-18')
X,Y=2**30,2**19
k=1530
B=1+F(k,X)
assert B*(1-F(1,Y))<1
C={s:{ij:F(c,K.N) for ij,c in K.C[s].items()} for s in S}
def H(s,x,v):
    return sum(c*x**i*v**j for (i,j),c in C[s].items())
def J(s,x):
    return K.schalter2(K.sende0(F('1941.875')+F('.875')*x,0),s).j2
def quant(a,n):
    assert abs(a)<=1
    return min(n-1,(a+1)*n//2)
def centre(index,n):
    assert 0<=index<n
    return F(2*index+1-n,n)
def send49(x,v):
    i=quant(x,X)
    return i*Y+quant((v-k*(x-centre(i,X)))/B,Y)
def get49(word):
    i,j=divmod(word,Y)
    return centre(i,X),B*centre(j,Y)
# Projektion auf einen schmalen Streifen
p,q=C[-1],C[1]
c0=p[0,0]
ratio=q[1,0]/p[1,0]
d0=q[0,0]
radius=sum(abs(c) for ij,c in p.items() if ij!=(0,0))
strip=sum(abs(q.get(ij,0)-ratio*p.get(ij,0)) for ij in set(p)|set(q) if ij!=(0,0))
step=F('9.99e-12')
def ceil(a):return -(-a//1)
n=ceil(radius/step)
m=ceil((strip+abs(ratio)*step)/step)
def send44(x,v):
    i=quant((H(-1,x,v)-c0)/radius,n)
    residual=H(1,x,v)-d0-ratio*radius*centre(i,n)
    return i*m+quant(residual/(strip+abs(ratio)*step),m)
def get44(word):
    i,j=divmod(word,m)
    a=radius*centre(i,n)
    return {-1:c0+a,1:d0+ratio*a+(strip+abs(ratio)*step)*centre(j,m)}

def bounds():
    err={}; lo={}; hi={}
    for s,coeff in C.items():
        a,b=coeff[1,0],coeff[0,1]
        U=sum(i*abs(c) for (i,j),c in coeff.items())
        V=sum(j*abs(c) for (i,j),c in coeff.items())
        lo[s]=(-2*a-U,2*b-V)
        hi[s]=(U,V)
        assert min(lo[s])>0
        slope=abs(a+k*b)+U-abs(a)+k*(V-b)
        err[s]=eps+slope/X+V*B/Y
        g=J(s,1)-J(s,0)
        assert g==F('.875')*(F('.00635995')+s*F('.00004045'))
        assert err[s]<(F('9.394e-12') if s<0 else F('9.872e-12'))<T
        assert g/X<F('5.216e-12')<T
        print('N'+str(25+(s+1)//2),'| obere Schranken A3, j2 (gerundet)',format(float(err[s]),'.12g'),format(float(g/X),'.12g'))
    lower49=g*lo[1][1]/(T*(T+eps)) # letzter Zweig +1
    det=lo[-1][0]*lo[1][1]-hi[1][0]*hi[-1][1]
    lower44=det/(T+eps)**2
    assert 2**48<lower49<X*Y==2**49
    assert step+eps<T and 2**43<lower44<n*m<=2**44
    print('Wörter für A3 und j2 mindestens',ceil(lower49),'verwendet',X*Y)
    print('Wörter nur für A3 mindestens',ceil(lower44),'verwendet',n,'x',m,'=',n*m)
    print('Determinante Betrag mindestens (gerundet)',format(float(det),'.12g'))
    return err

def checks():
    err=bounds()
    grid=[F(i,4) for i in range(-4,5)]+[F(-1)+F(1,X),F(1)-F(1,X)]
    count=0
    for x,v in product(grid,repeat=2):
        w=send49(x,v)
        a,b=get49(w)
        assert (0<=w<2**49 and abs(a)<=1 and abs(b)<=1 and abs(x-a)<=F(1,X)
            and abs(v-b)<=F(k,X)+B/Y)
        d=get44(send44(x,v))
        for s in S:
            r=K.vorhersage3(K.schalter2(K.sende0(F('1941.875')+F('.875')*x,K.A*v),s))[0]
            assert H(s,x,v)==r
            assert abs(r-d[s])<=step
            assert abs(r-H(s,a,b))+eps<=err[s]
            assert abs(J(s,x)-J(s,a))<T
            count+=1
    # Gegenbeispiel für die unabhängige Rundung mit gleicher Wortlänge
    x,v=F(1),F(-1)
    bad=abs(H(1,x,v)-H(1,centre(X-1,X),centre(0,Y)))
    assert bad-eps>F('1.68e-11')
    print('Unabhängige Rundung bei N26 (1,−1), Differenz',format(float(bad),'.12g'))
    print('PASS |',count,'Zweigtests je Code, inkl. Randwerte')
def dynamics():
    # Die zwei Kopien verwenden je die halbe Wirkung und unabhängige Takte.
    u=w=R.W/2
    count=0
    for i,j in product(range(-1,2),repeat=2):
        pair=F(i),F(j)
        for values in (pair,get49(send49(*pair))):
            for h in range(17):
                z=F(h,16)
                before=after=F()
                for a in values:
                    before+=P.spur(a,z,u)['H']
                    y=P.spur(a,1,u)['y']
                    q,p,V,T0,free=R.lokal(y,F(1),z*R.L)
                    V1=R.potential(y,q,1+z*R.L,u=u,w=w)
                    assert V1==V/2
                    after+=u/2+T0/2+V1
                    if h==16: assert free and P.invers(q)==a and p==(0,0)
                assert before==R.W and after==R.E and after-before==R.R
                count+=1
    for d,e in product((F(),F(1,128),F(-1,128)),repeat=2):
        du=R.abweichung(1+d,R.L+e,u,w)
        # Kettenregel für die beiden halben Gewichte
        assert tuple(2*a for a in du[:4])+du[4:]==R.abweichung(1+d,R.L+e)
    print('PASS |',count,'Bahnpaare, 9 Variationsfälle, zusätzliche Energie',R.R)
if __name__=='__main__':
    checks()
    dynamics()
