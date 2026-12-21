# SPDX-License-Identifier: Apache-2.0
"""Nach aussen gerundete Einschliessung der vollständigen Anlauframpe.

Intervallarithmetik auf einem dyadischen Festkommagitter. Die drei
Spalten des linearen Flusses werden mit Vorzeichen transportiert. Die
Abweichung der exakten Bahn wird separat durch eine Majorante begrenzt.
"""
from fractions import Fraction as F
from functools import lru_cache

S=1<<70
def hoch(a,b):
    return -(-a//b)

class I:
    __slots__=('l','h')
    def __init__(self,l,h=None):
        self.l=l
        self.h=l if h is None else h

    def __add__(u,v):
        if isinstance(v,int):return I(u.l+S*v,u.h+S*v)
        return I(u.l+v.l,u.h+v.h)
    __radd__=__add__

    def __neg__(u):
        return I(-u.h,-u.l)
    def __sub__(u,v):
        return u+(-v)
    def __rsub__(u,v):
        return (-u)+v

    def __mul__(u,v):
        if isinstance(v,int):
            return I(u.l*v,u.h*v) if v>=0 else I(u.h*v,u.l*v)
        a=(u.l*v.l,u.h*v.l,u.l*v.h,u.h*v.h)
        return I(min(a)//S,hoch(max(a),S))
    __rmul__=__mul__

    def __truediv__(u,v):
        assert v.l>0
        return I((u.l*S)//(v.h if u.l>=0 else v.l),
                 hoch(u.h*S,v.l if u.h>=0 else v.h))

    def abs(u):
        return max(-u.l,u.h)
    def radius(u):
        return F(u.abs(),S)
    def contains(u,v):
        return u.l<=v.l and v.h<=u.h

def koe(x):
    y=1-x
    # w(x)=(1-f)/(1-x)^5 mit positiven Koeffizienten
    w=1+x*(5+x*(15+x*(35+70*x)))
    wp=4*(5+x*(30+x*(105+280*x)))
    z=x*y
    f=1-y*y*y*y*y*w
    fp=2520*z*z*z*z
    fpp=40320*z*z*z*(1-2*x)
    # K=A/2 und H=A'/4; A=2f'^2/(1-f^2), ohne Pol am rechten Rand
    P=2520**2*x*x*x*x*x*x*x*y*y/(w*(1+f))
    K=P*x*y
    H=P*(16*y-6*x-x*y*(wp/w+fp/(1+f))*I(S//2))
    return f,fp,fpp+K*f,K,H

def lin(B,w):
    f,fp,G,K,H=B
    D,p,q,L=w
    return (q-f*p,G*D,-K*D-fp*p,-p)

def advance(X,K,h):
    return tuple(x+h*k for x,k in zip(X,K,strict=True))

def einh(X,r):
    return tuple(x+I(-v,v) for x,v in zip(X,r,strict=True))

def schritt(X,B,step):
    # Einschlüsse auf [0,step]. Strikte Inklusion schliesst ersten Austritt aus.
    h=I(0,step)
    A=[k.abs() for k in lin(B,X)]
    V=einh(X,[2*hoch(step*a,S)+hoch(S,10**9) for a in A])
    for _ in range(10):
        d=lin(B,V)
        Y=advance(X,d,h)
        if all(u.l>v.l and u.h<v.h for u,v in zip(Y,V)):
            return Y,advance(X,lin(B,Y),I(step))
        V=einh(X,[2*hoch(step*a.abs(),S)+hoch(S,10**9) for a in d])
    raise ArithmeticError('Linearer Einschluss')

@lru_cache(None)
def spalten(n):
    assert S%(4*n)==0
    X=[tuple(I(S*int(i==j)) for i in range(4)) for j in range(3)]
    g=[]
    for j in range(n):
        B=koe(I(j*S//n,(j+1)*S//n))
        innen,neu=zip(*(schritt(v,B,S//(4*n)) for v in X))
        g.append((tuple(c.abs() for c in B),tuple(tuple(y.abs() for y in row) for row in zip(*innen))))
        X=neu
    return g,X

def up(a,b):
    return hoch(a*b,S)

def mul(B,w):
    f,fp,G,K,H=B
    D,p,q,L=w
    return (q+up(f,p),up(G,D),up(K,D)+up(fp,p),p)

def rest(B,M,Z):
    Y=[a+b for a,b in zip(M,Z)]
    D,p,q,l=Y
    assert p<S//2
    # Z'=B Z+(-p B Y + (0,-H D^2,0,0))/(1+p)
    b=mul(B,Z)
    return [v+hoch(p*t+(B[4]*up(D,D) if i==1 else 0),S-p)
            for i,(v,t) in enumerate(zip(b,mul(B,Y)))]

def startfehler(s,a,e):
    dt=(F(1,4)+s)/(1-a)
    return tuple(hoch(k.numerator*S,k.denominator) for k in
                 (e*(1+dt),a,e,(s+a/4)/(1-a)))

def passage(s,alpha,e,n,mit_rest=False):
    g,X=spalten(n)
    R=startfehler(s,alpha,e)
    def grenze(row,i):
        return sum(up(c,v) for c,v in zip(row,R))+(R[3] if i==3 else 0)
    Z=[0]*4
    maxima=[0]*4
    fu=fb=0
    for B,cells in g:
        M=[grenze(row,i) for i,row in enumerate(cells)]
        test=[1+v+2*hoch(k,4*n) for v,k in zip(Z,rest(B,M,Z))]
        for _ in range(10):
            neu=[v+hoch(k,4*n) for v,k in zip(Z,rest(B,M,test))]
            if all(w<v for w,v in zip(neu,test)):break
            test=[1+2*w-v for w,v in zip(neu,Z)]
        else:
            raise ArithmeticError('Restschranke')
        Z=neu
        maxima=[max(w,m+z) for w,m,z in zip(maxima,M,Z)]
        _,fp,G,K,H=B
        D=M[0]+Z[0]
        fu=max(fu,4*(up(G,D)+up(H,up(D,D))))
        fb=max(fb,4*(fp+up(K,D)))
    if mit_rest:return Z
    D,p,q,L=[F(grenze([v.abs() for v in row],i)+Z[i],S) for i,row in enumerate(zip(*X))]
    phi=L+p*(F(1,4)+L)
    d=D+L+q*(F(1,4)+L)
    return dict(D=D,p=p,q=q,L=L,phi=phi,d=d,
                D_innen=F(maxima[0],S),p_innen=F(maxima[1],S),
                q_innen=F(maxima[2],S),L_innen=F(maxima[3],S),
                Kraft_s=F(fu,S),Kraft_b=F(fb,S),
                Eintrittsfehler=phi+p/12,Austrittsfehler=phi+p*F(19,28),
                naechstes_sigma=phi+p*F(17,4),bei_T_1=d+q,bei_T_5=d+5*q,
                bei_u_0=D+(p+q)/4/(1-p),bei_u_1=D+5*(p+q)/4/(1-p),
                Tempo_relativ=(p+q)/(1-p))

def reihe(k,n):
    e=F(1,2**k)
    a=passage(e,e,e,n)
    b=passage(a['naechstes_sigma'],a['p'],e,n)
    return a,b


def dez(u):
    scale=10**10
    h=hoch(u.numerator*scale,u.denominator)
    return f'{h//scale}.{h%scale:010d}'

def zeigen(a):
    return [format((a.l*10**9//S)/10**9,'.9f'),format(hoch(a.h*10**9,S)/10**9,'.9f')]

def zeuge(k,anzahl,n):
    e=F(1,2**k)
    s=a=I(S>>k)
    R=s
    _,X=spalten(n)
    daten=[]
    for nummer in range(1,anzahl+1):
        dt=(I(S//4)-s)/(1+a)
        y0=(R+R*dt,a,R,dt-I(S//4))
        Z=passage(s.radius(),a.radius(),e,n,True)
        D,p,q,L=einh(tuple(sum(v*y for v,y in zip(row,y0))+(y0[3] if i==3 else 0) for i,row in enumerate(zip(*X))),Z)
        phi=-L+p*(I(S//4)-L)
        d=D-L+q*(I(S//4)-L)
        spät=phi+p*19/I(28*S)
        # Langsamster später R+-Anflug. Freie Extrapolation nur bis zum
        # Nachweis, ob die Abschaltung vor dem geometrischen Ende beginnt.
        assert y0[3].radius()<F(1,40) and L.radius()<F(1,40)
        # T_vor in [-1/7,-1/56], T_haupt in [1/4,19/28].
        assert (phi+(1+p)*I(S//4)).l>S//16
        if nummer<anzahl:
            assert spät.h*112<S
        else:
            assert spät.l*112>S
        daten.append(dict(Nr=nummer,phi=zeigen(phi),p=zeigen(p),d=zeigen(d),q=zeigen(q),
                           Fehler_am_freien_Endtermin=zeigen(spät),
                           voll_bis_zum_Austritt=nummer<anzahl))
        s,a=phi+p*17/I(4*S),p
    return daten

def run(n=4096):
    a,b=reihe(14,n)
    for z in (a,b):
        assert z['D_innen']<F(36,100000) and z['L_innen']<F(57,10000)
        assert z['p_innen']<F(22,10000) and z['q_innen']<F(16,10000)
        assert z['Kraft_s']<F(53,1000) and z['Kraft_b']<40
        assert z['phi']<F(624,100000) and z['d']<F(633,100000)
        assert z['q']<F(113,100000) and z['p']<F(216,100000)
        assert z['Eintrittsfehler']<F(1,12)-F(1,16)
        assert z['Austrittsfehler']<F(77,10000)<F(1,112)
        assert z['bei_T_1']<F(75,10000)
        assert z['bei_u_1']<F(45,10000)
        assert z['Tempo_relativ']<F(33,10000)
    assert a['naechstes_sigma']<F(1,200)
    # Gemeinsame Zeit- und Wegreserven bis zur vollständigen Drehung.
    bound=F(57,10000)
    assert F(9,8)*bound<F(1,64)
    assert F(624,100000)/(1-F(216,100000))<F(63,10000)
    assert F(9,8)*F(63,10000)<F(1,64)
    # Engere L-Grenze für die Lage nach dem Bremsen.
    assert F(31,32)**2-F(1,8)>F(9019,10000)**2
    assert F(31,32)-F(9019,10000)<F(67,1000)
    # eta >= e - .067 (13/16+e)/(31/32); monoton in e.
    assert -F(1,64)-F(67,1000)*F(51,62)>-F(71,1000)
    assert F(1,8)+F(71,1000)+F(31,32)*F(63,10000)<F(13,64)
    assert (F(1,4)-bound)*F(9019,10000)+F(1,8)-F(1,64)>F(17,64)
    assert (F(17,32)+F(71,1000))/F(9019,10000)<F(19,28)
    assert (F(5,32)-F(1,64))/F(31,32)>F(1,12)
    # Zwischen beiden Kontakten: Kraftfenster und Kinematik.
    assert F(1,32)+F(5,4)/4<1
    assert F(633,100000)+F(1,4)*(1+F(113,100000))<1
    assert F(1,4)+F(57,10000)<F(3,10)
    assert F(624,100000)+F(216,100000)*4<F(1,10)
    assert F(9,40)<F(1,2) and F(11,25)<F(1,2)
    assert F(35,16)*F(1,4)*F(1,4)*F(1,2)==F(35,512)
    assert F(113,100000)+F(35,512)/4<F(1,50)
    assert 5+F(75,10000)+5*(1+F(1,50))<11
    _,X=spalten(n)
    assert X[1][1].l>S # d p_aus / d alpha bei fehlerfreier Lage
    return dict(Zellen=n,Skala=str(S),Fehler_je_Achse='1/16384',
                Spalten_D_alpha_beta=[[zeigen(k) for k in col] for col in X],
                Komponentengrenzen=[{k:dez(v) for k,v in z.items()} for z in [a,b]],
                gleichgerichtet_1_8192=zeuge(13,2,n),
                gleichgerichtet_1_16384=zeuge(14,3,n))

