# SPDX-License-Identifier: Apache-2.0
"""I1.14. Rationale Koeffizientennormen, Resttransport und Intervallkontrollen."""
import sys
from pathlib import Path
if not __debug__: raise SystemExit('Ohne -O starten')
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'ref'/'schluss')]
from ort21 import (E,H,K,P7,VOR,ZEILEN,KAP,TAU22,DELTA,L,R,g,basis,uhr4,matrix)
from schluss import Q,I,feld,FENSTER,schalte,struktur,plus,mal,norm,TAU
from zertifikat import baue,Operator

def groesse(i):
    return max(abs(i.l),abs(i.h))
def unter(i):
    assert i.l*i.h>0
    return min(abs(i.l),abs(i.h))
def oben(x,d=80):
    a=10**d
    return Q(-(-x*a//1),a)
def h(x):
    return x if isinstance(x,Ball) else Ball(x)
class Ball:
    """Polynom plus uniformer Rest. Multiplikation ohne Gradabschneidung."""
    def __init__(self,p,r=0):
        self.p=p if isinstance(p,dict) else ({0:Q(p)} if p else {})
        self.n=norm(self.p)
        self.r=oben(r)
        self.d=max((i%32+i//32%32+i//1024 for i in self.p),default=0)
        assert self.r>=0 and self.d<32
    def __add__(a,b):
        b=h(b)
        return Ball(plus(a.p,b.p),a.r+b.r)
    __radd__=__add__
    def __neg__(a):return Ball({k:-v for k,v in a.p.items()},a.r)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return -a+b
    def __mul__(a,b):
        b=h(b)
        assert a.d+b.d<32
        return Ball(mal(a.p,b.p),a.n*b.r+b.n*a.r+a.r*b.r)
    __rmul__=__mul__
    def __truediv__(a,c):return a*(Q(1)/c)
    def box(a,extra=0):
        v=a.p.get(0,Q())
        r=a.n-abs(v)+a.r+extra
        return I(v-r,v+r).raster(10**68)
    def bound(a):return oben(a.n+a.r)
    def mehr(a,e):return Ball(a.p,a.r+e)

def F(t,j):
    return 19+sum(a*(t[j]-t[i])*(t[j]-t[i]) for i,a in ZEILEN[j].items())

def root(t,j,sgn,rad,eps):
    """t[j] ist das Vergleichspolynom. Die übrigen Felder enthalten ihre Fehler."""
    a=sum(ZEILEN[j].values())
    low=2*((sgn*g(t,j).box()).l-abs(a)*rad)
    res=F(t,j).bound()
    assert low>0 and low*rad>res
    e=oben(res/low+eps)
    assert e<rad
    return t[j].mehr(e)

def zeilen(c,P,kinder,s):
    assert set(P[21])==VOR and max(i for i in P[21])==22
    assert P[21]-frozenset().union(*(P[i] for i in P[21]))=={19,22}
    for j,row in ZEILEN.items():
        assert row=={i:a for (i,k),a in c.items() if k==j and a}
    assert all({i:a for (i,k),a in c.items() if k==j and a}==ZEILEN[4] for j in (5,6))
    assert all({i:a for (i,k),a in c.items() if k==j and a}==ZEILEN[23] for j in kinder)
    assert len(kinder)==(3+s)//2

def pruefe(typ,n,netz):
    P,team,kinder,c=netz
    s=2*n-51
    zeilen(c,P,kinder,s)
    p=feld(typ,s)
    assert p['w7']=={0:P7}
    m=len(kinder)
    b,hc=((-9,16) if s<0 else (16,-8))
    t={j:Ball(p['t'+str(j)]) for j in range(1,n) if j not in (8,9,10)}
    t[0]=Ball(0)
    w={j:Ball(p['w'+str(j)]) for j in (16,18,19,21,23)}
    assert t[4].p==t[5].p==t[6].p
    orig=t.copy()
    x,y=w[16],w[19]
    assert x.box().l>0 and y.box().l>0 and x.box().h<1 and y.box().h<1
    j0,j1=(Ball({0:(l+r)/2,1:(r-l)/2}) for l,r in zip(*(schalte(typ,d,s,0)[:2] for d in FENSTER[typ])))
    d=K*(t[20]-t[17])/E
    assert d.box().l>Q('.0019') and d.box().h<Q('.0021')
    assert t[22].p[0]==TAU22
    assert all((t[j]-Q(39,8)).bound()<Q(1,2**51) for j in (17,20))
    gap=(t[20]-t[17]).box()
    assert Q('4.53e-21')<gap.l<gap.h<Q('4.89e-21')
    for j,sign in [(18,-1),(21,s)]:
        t[j]=root(t,j,sign,Q('1e-40'),Q('2e-68'))
        assert t[j].box().l>max(t[i].box().h for i in P[j])
    assert (t[22]-t[19]).box().l>Q('.13')
    A=(t[17]-t[16])*(t[18]-t[20])
    assert A.box().l>Q('.12')
    vr=d*((Q(39,8)-t[16])+(g(t,16)*x-(t[19]-t[16])*y)/K)-w[18]*A
    v=w[18].mehr(vr.bound()/A.box().l)
    z=t[3]
    Z=I(L,R)
    bn=t[2].box()
    f=uhr4(Z,bn)
    U=basis(Z,bn,j0.box())-t[16].box()*x.box()
    fp=(Z-f)/(16-9*bn+Z)
    deriv=-Q(9,64)+(1-1/f)/2+2*U*fp/(f*f)
    assert deriv.l>Q('.14') and 3<f.l<f.h<4
    # Abgleich ohne Division, mit neu berechneter Uhr 4 bei z0.
    div=2*(16-9*bn+Z)
    assert div.l>2
    f0=t[4].mehr(F(t,4).bound()/div.l)
    pz=f0*(((t[2]-2-9*(z-1))/8-j1)/8 + 2*(t[16]-1)*x-(t[19]-1)*y-(t[18]-1)*v)
    pz+=2*(f0-1)*(basis(z,t[2],j0)-t[16]*x)
    dz=oben(pz.bound()/(f.l*deriv.l)+(R-L)/2**192)
    assert L<z.box(dz).l and z.box(dz).h<R
    t[3]=z.mehr(dz)
    t[4]=t[5]=t[6]=f0.mehr(groesse(fp)*dz)
    t[23]=root(t,23,1,Q('1e-20'),Q('2e-68'))
    u=t[23]
    assert g(t,23).box().l>19 and (t[21]-t[19]).box().l>Q('.2')
    assert all((u-t[j]).box().l>1 for j in P[23])
    box={j:v0.box(Q('6e-20')) for j,v0 in t.items()}
    # p22 is affine. The wider box is only used for a determinant independent of p22.
    _,B,D,G,M,_=matrix(box,x.box(),y.box(),v.box(),s)
    det=B*M+D*G
    assert unter(det)>(1137 if n==25 else 2053) and unter(M)>(177 if n==25 else 319)
    assert (s*G).l>Q('.003') and groesse(G)<Q('.005')
    # Evaluate the two residuals before taking absolute values. Multiply row 1 by t22−t19.
    a=t[22]-t[19]
    k=t[18]-t[19]
    lam=E*a-k*KAP
    kap=((1-E)*x*(t[16]-t[15])-9*v*(t[18]-t[15])-9*y*(t[19]-t[15]))/8
    q,r=w[21],w[23]
    X=u-t[21]
    row1=a*v*g(t,18)-(a-k)*y*g(t,19)-k*K*(t[22]-TAU22)+lam*kap
    row1+=P7*(E*a*(t[15]-t[18])-k*KAP*(t[15]-t[22]))+a*hc*H*(u-t[18])
    row1+=q*(a*(t[21]-t[18])+k*DELTA*(t[21]-t[22])+2*lam*(t[21]-t[15]))
    row1+=r*(-9*m*a*(u-t[18])-m*lam*(u-t[15])+a*hc*g(t,23))
    row2=-q*g(t,21)+(m*X+b*g(t,23))*r+b*H*X
    dq=oben((groesse(M)*row1.bound()/a.box().l+groesse(D)*row2.bound())/unter(det)+Q('1e-68'))
    q=q.mehr(dq)
    assert 0<q.box().l<q.box().h<1
    # Für die Kinder gelten wieder die tatsächlichen Uhren aus der eigenen Vergangenheit.
    hilfe=t.copy()
    t=orig.copy()
    t[21]=hilfe[21]
    t[23]=root(t,23,1,Q('1e-22'),Q('1e-68'))
    dt=t[21].r
    du=t[23].r
    u=t[23]
    X=u-t[21]
    M=m*X+b*g(t,23)
    md=unter(M.box())
    assert md>(177 if n==25 else 319)
    dr=oben((r*M+b*H*X-q*g(t,21)).bound()/md)
    r=r.mehr(dr)
    assert Q('9e-8')<r.box().l<r.box().h<1
    assert g(t,23).box().l>19 and u.box().l>max(t[j].box().h for j in (P[23]|(team-kinder)))
    assert (r*g(t,23)).box().l>Q('1.94')*H
    altT=t[n-1]
    dT=(m*X*H*(u-altT)+g(t,23)*(q*g(t,21)-b*H*(altT-t[21]))).bound()/(H*md)
    assert all((altT-t[j]).box().l-dT>1 for j in team-kinder)
    # The baseline uses one end at the I1.6 polynomial, verified directly below.
    def old(i,j):
        if j in (8,9,10):return Ball(p['X'+str(j)])-Ball(p['w'+str(j)])*orig[i]
        k=(Q(1,8) if j<4 else H if j>=n-1 else 0 if j in TAU else Ball(p['w'+str(j)]))
        return k*(orig[min(j,n-1)]-orig[i])
    resid={i:Ball(0) for i in range(n-1) if i not in (8,9,10)}
    for (i,j),coef in c.items():
        if i not in resid or not coef or j==n:continue
        flow=coef*old(i,j)
        resid[i]+=flow
        if j in resid:resid[j]-=flow
    for i,(l,rr) in enumerate(zip(*(schalte(typ,d0,s,0)[:3] for d0 in FENSTER[typ]))):
        resid[i]-=Ball({0:(l+rr)/2,1:(rr-l)/2})
    resid[3]-=2**21*(orig[3]-Q(19,6))-Ball({0:Q(1),1024:Q('.01')})
    resid[7]-=2**21*(orig[7]-7)
    for j in TAU:resid[j]-=K*(orig[j]-TAU[j])
    changes={}
    for i in resid:
        if i==21 or i in kinder:continue
        assert c.get((i,n-1),0)==c.get((i,n),0)
        changes[i]=(abs(c.get((i,21),0))*(dq*(t[21]-t[i]).bound()+w[21].n*dt)
                    +m*abs(c.get((i,23),0))*(dr*(u-t[i]).bound()+w[23].n*du)
                    +abs(c.get((i,n),0))*H*dT)
    js=max(resid[i].bound()+v0 for i,v0 in changes.items())
    pair=(resid[20]-resid[17]).bound()+(t[20]-t[17]).bound()*(9*dq+16*m*dr)
    fs=max(F(t,j).bound() for j in (21,23))
    assert js<Q('6.91e-21') and pair<Q('5.01e-42') and fs<Q('1.8e-27')
    # The other F rows are unchanged and checked again in ref/schluss/schluss.py.
    T,rad,lip,_,_,free,*_=baue(typ,s)
    assert 0<lip<Q(".057")
    op=Operator(T)
    poly=op.loese(4)
    eta=max(b0/r0 for b0,r0 in zip(op.normen(poly),rad,strict=True))/(1-lip)
    exact=dq+eta*rad[free.index(n+21)]
    stats={'dt21':dt,'dv18':v.r,'dz':dz,'du_hilf':hilfe[23].r,'dq':dq,'exakt':exact,
           'du':du,'dr':dr,'dT':dT,'J':js,'Paar':pair,'F_neu':fs}
    assert dq<Q('2.15e-28') and exact<Q('3.41e-25') and dt<Q('4.29e-44')
    assert v.r<Q('3.41e-30') and dz<Q('1.26e-24') and du<Q('2.61e-30') and dr<Q('2.88e-31')
    assert dT<Q('1.52e-25')
    def zeige(a):
        # Aufrundung auf sechs signifikante Stellen mit ganzen Zahlen.
        p=0
        assert a>0
        while a<100000:
            a*=10
            p+=1
        u=int(a)+1
        return f'{u//100000}.{u%100000:05}e{5-p}'
    print(typ,n,'det × 1e3',det.ints(1000),'|',*(k+' < '+zeige(v0) for k,v0 in stats.items()),flush=True)
    return stats
if __name__=='__main__':
    vals=[]
    for n in (25,26):
        netz=struktur(n)
        for typ in 'LBU':vals.append(pruefe(typ,n,netz))
    print('PASS | 6 vollständige Parameterbereiche, |η| < 1.')
