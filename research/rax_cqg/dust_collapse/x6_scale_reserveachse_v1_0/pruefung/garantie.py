# SPDX-License-Identifier: Apache-2.0
"""Schärfe des garantierten Wiederholungsbereichs für den zyklischen Tausch aus #593.

Die linearen Spalten und die signierten Zeugen verwenden Taylor-Einschliessungen.
Für den nichtlinearen Rest der gesamten Box genügt die Majorante von #592.
Alle neuen Rechenschritte runden mit den Intervallen von #592 nach aussen.
"""
from fractions import Fraction as Q
from functools import lru_cache
from beweis import I,S,hoch,spalten,passage,zeigen,dez

def div(a,n):
    return I(a.l//n,hoch(a.h,n))
def conv(a,b,k):
    return sum(a[i]*b[k-i] for i in range(k+1))

class J:
    """Taylor-Koeffizienten f^(j)/j! in der lokalen Zellenvariablen 0 ≤ ξ ≤ 1."""
    def __init__(self,c):
        self.c=c
    def coerce(self,b):
        return b.c if isinstance(b,J) else [I(b*S)]+[I(0)]*(len(self.c)-1)
    def __add__(self,b):
        return J([a+v for a,v in zip(self.c,self.coerce(b),strict=True)])
    __radd__=__add__
    def __neg__(self):return J([-a for a in self.c])
    def __sub__(self,b):return self+-b
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):
        if isinstance(b,int):return J([a*b for a in self.c])
        return J([conv(self.c,b.c,k) for k in range(len(self.c))])
    __rmul__=__mul__
    def __truediv__(self,b):
        if isinstance(b,int):return J([div(a,b) for a in self.c])
        z=[]
        for k,v in enumerate(self.c):
            z.append((v-sum(z[j]*b.c[k-j] for j in range(k)))/b.c[0])
        return J(z)
def profil(x,n,r):
    x=J([x,I(S//n)]+[I(0)]*(r-2))
    y=1-x
    w=1+x*(5+x*(15+x*(35+70*x)))
    wp=4*(5+x*(30+x*(105+280*x)))
    z=x*y
    f=1-y*y*y*y*y*w
    fp=2520*z*z*z*z
    fpp=40320*z*z*z*(1-2*x)
    P=2520**2*x*x*x*x*x*x*x*y*y/(w*(1+f))
    K=P*x*y
    H=P*(16*y-6*x-x*y*(wp/w+fp/(1+f))/2)
    return [a.c for a in (f,fp,fpp+K*f,K,H)]

@lru_cache(None)
def tafel(n,r):
    assert S%n==0 and r>2
    return [(profil(I(j*S//n),n,r-1),profil(I(j*S//n,(j+1)*S//n),n,r)) for j in range(n)]

def entwicklung(z,P,n):
    # Koeffizientenvergleich in (1+p) dY/dξ = (MY - e2 HD²)/(4n).
    # Die Werte am linken Rand liefern das Polynom bis Ordnung r−1.
    # Auf der ganzen eingeschlossenen Zelle folgt der Rest der Ordnung r.
    D,p,q,L=([a] for a in z)
    f,fp,G,K,H=P
    DD=[]
    for k in range(len(f)):
        DD.append(conv(D,D,k))
        y=(q[k]-conv(f,p,k),conv(G,D,k)-conv(H,DD,k),-conv(K,D,k)-conv(fp,p,k),-p[k])
        for v,b in zip((D,p,q,L),y,strict=True):
            corr=sum((k+1-i)*p[i]*v[k+1-i] for i in range(1,k+1))
            v.append(div((div(b,4*n)-corr)/(1+p[0]),k+1))
    return D,p,q,L

def taylor(s,a,x,v,n=128,r=12):
    dt=(I(S//4)-s)/(1+a)
    z=(x+dt*v,a,v,dt-I(S//4))
    for A,B in tafel(n,r):
        h=I(0,S//(4*n))
        f,fp,G,K,H=(b[0] for b in B)
        V=z
        for _ in range(8):
            D,p,q,L=V
            Y=(q-f*p,G*D-H*D*D,-K*D-fp*p,-p)
            T=tuple(b+h*y/(1+p) for b,y in zip(z,Y,strict=True))
            if all(a.l<b.l and b.h<a.h for a,b in zip(V,T,strict=True)):break
            V=tuple(aa+I(-d,d) for aa,bb in zip(z,T,strict=True) for d in (1+2*(bb-aa).abs(),))
        else:raise ArithmeticError()
        z=tuple(sum(a)+b[-1] for a,b in zip(entwicklung(z,A,n),entwicklung(V,B,n),strict=True))
    D,p,q,L=z
    return -L+p*(I(S//4)-L),p,D-L+q*(I(S//4)-L),q

def entwicklung_lin(z,P,n):
    D,p,q,L=([a] for a in z)
    f,fp,G,K,H=P
    for k in range(len(f)):
        y=(q[k]-conv(f,p,k),conv(G,D,k),-conv(K,D,k)-conv(fp,p,k),-p[k])
        for v,b in zip((D,p,q,L),y,strict=True):
            v.append(div(b,4*n*(k+1)))
    return D,p,q,L

@lru_cache(None)
def linearer_fluss(n=128,r=8):
    from beweis import schritt
    X=[]
    for i in range(3):
        z=tuple(I(int(i==j)*S) for j in range(4))
        for A,B in tafel(n,r):
            V,_=schritt(z,[b[0] for b in B],S//(4*n))
            z=tuple(sum(a)+b[-1] for a,b in zip(entwicklung_lin(z,A,n),entwicklung_lin(V,B,n),strict=True))
        X.append(z)
    return X
E=Q(1,16384)
N=4096
O=I(0);U=I(S)
def punkt(a,d=1):
    return I(a*S//d,hoch(a*S,d))
def box(e):
    x=hoch(e.numerator*S,e.denominator)
    return I(x)
def wert(form):
    d=sum(u.abs() for u in form)
    return I(-d,d)
def projekt(s,a,fehler,rest):
    """Affine Formen mit Intervallkoeffizienten.

    Eintrag 0 fasst Restintervalle zusammen. Jeder weitere Eintrag steht
    für genau eine unabhängige, auf [-1,1] normierte Eingangsgrösse.
    Lage und Tempo teilen dieselben früheren Variablen. Pro Rampe kommen
    zwei neue hinzu. Die Beträge erst nach gemeinsamer Auswertung nehmen.
    Mit c=1/(1+α) ist −L0=c(σ+α/4) und D0=ρ+Δt β.
    """
    s0,a0=wert(s),wert(a)
    c=U/(1+a0)
    dt=(punkt(1,4)-s0)*c
    fe=wert([fehler])
    y0=(fe+dt*fe,a0,fe)
    X=linearer_fluss()
    zg,zp,zq,zl=(I(-d,d) for d in rest)
    L=dt-punkt(1,4)+sum(row[3]*u for row,u in zip(X,y0,strict=True))+zl
    def linear(koef,phase,z):
        A,B,C=koef
        cs=phase*c
        ca=B+cs*punkt(1,4)
        alt=[cs*i+ca*j for i,j in zip(s,a,strict=True)]
        alt[0]=alt[0]+z
        return alt+[A*fehler,(A*dt+C)*fehler]
    def tempo(arch):
        j=2 if arch else 1
        return linear([x[j] for x in X],0,zq if arch else zp)
    def phase(arch,t):
        j=2 if arch else 1
        m=t+punkt(1,4)-L
        return linear([(x[0] if arch else 0)-x[3]+m*x[j] for x in X],1,(zg if arch else 0)-zl+m*(zq if arch else zp))
    return phase,tempo

def randbedingungen():
    # Grössere gemeinsame Hülle für alle regulären Rampen. Für die letzte
    # Gegenprobe mit langsamem R+ wird der Schalterbereich separat erweitert.
    H=passage(Q(1,100),20*E,E,N)
    M=passage(Q(1,100),40*E,E,N)
    W=passage(Q(12,1000),40*E,E,N)
    for a in (H,M,W):
        assert a['Kraft_s']<Q(6,100) and a['Kraft_b']<40
        assert a['p_innen']<Q(4,1000) and a['q']<Q(14,10000)
        assert a['L_innen']<Q(1,72)
        assert max(a['phi'],a['d'])<Q(1,64)
    assert max(H['phi']+5*H['p']/4,H['d']+5*H['q']/4)<Q(1,64)
    assert W['phi']/(1-W['p'])<Q(1,56)
    # Anlauf und Vorzone auf beiden Anflugbereichen nach #592.
    shift=M['L_innen']
    t0=M['phi']/(1-M['p'])
    assert Q(9,8)*max(shift,t0)<Q(1,64)
    # In L ist der Integrand von I_z konvex in g, dessen Mittel 1/2 ist.
    # Also I_z ≤ (1/c+1/w)/32 und η ≥ −25/32+(49/64) w/c.
    assert -Q(25,32)+Q(49,64)*Q(9019,10000)/Q(31,32)>-Q(685,10000)
    assert Q(1,8)+Q(685,10000)+Q(31,32)*Q(95,10000)<Q(13,64)
    assert (Q(1,4)-shift)*Q(9019,10000)+Q(1,8)-Q(1,64)>Q(17,64)
    assert M['d']+(Q(1,4)+shift)*(1+M['q'])<1
    assert M['q']+Q(35,512)/4<Q(1,50)
    assert 5+M['bei_T_1']+5*(1+Q(1,50))<11
    assert Q(1,32)+Q(5,4)*(Q(1,4)+shift)<1
    assert M['Eintrittsfehler']<Q(1,12)-Q(1,16)
    assert Q(33,10)*(1-Q(1,64))-Q(1,64)>3 and Q(39,10)*(1+Q(1,64))+Q(1,64)<4
    return {k:{j:dez(r) for j,r in a.items()} for k,a in
            [('Archiv',H),('Schalter',M),('Schalter_letzter_Rplus',W)]}

def zert(k,m):
    r=Q(1,2**k)
    e=box(E);b=box(r)
    s,a=[O,e,O],[O,O,e]
    h=g=[O]
    X=passage(Q(1,100),40*r,E,N,True)
    Z=passage(Q(1,100),20*r,r,N,True)
    zeilen=[]
    for i in range(1,m+1):
        assert wert(s).radius()<=Q(1,100) and wert(a).radius()<=40*r
        assert wert(h).radius()<=Q(1,100) and wert(g).radius()<=20*r
        f,v=projekt(s,a,e,X)
        F=wert(f(False,punkt(19,28)))
        assert 112*F.abs()<S
        assert wert(f(False,0)).radius()/(1-wert(v(False)).radius())<Q(95,10000)
        f,v=projekt(h,g,b,Z)
        s,a,h,g=f(False,3),v(False),f(True,punkt(17,4)),v(True)
        phi=f(False,punkt(-5,4))
        zeilen.append(dict(Nr=i,Vorlauf=dez(F.radius()),Archiv_neu=dez(wert(h).radius()),
                          Archivgang_neu=dez(wert(g).radius()),Schalterphase_neu=dez(wert(phi).radius()),
                          Schaltergang_neu=dez(wert(a).radius())))
    # Sämtliche vorangehenden Freigaben sind bereits für alle Eingänge bewiesen.
    hs=ha=O
    for j in range(1,m+1):
        x=b if j==m else -b
        f,p,d,q=taylor(hs,ha,x,x)
        hs,ha=d+q*punkt(17,4),q
    s,a=f+3*p,p
    assert s.radius()<=Q(12,1000) and a.radius()<=40*E
    f,p,d,q=taylor(s,a,e,e)
    F=f+p*punkt(19,28)
    assert (f-(1+p)*punkt(1,56)).h<0 and (f+(1+p)*punkt(1,4)).l>S//16
    assert F.l*112>S
    return dict(Reserve=str(r),Sicher=m,Erste_moegliche_Verfehlung=m+1,
                Vorlauf_max=max(z['Vorlauf'] for z in zeilen),Zeilen=zeilen,
                Gegenprobe=dict(Vorlauf=zeigen(F),sigma=zeigen(s),alpha=zeigen(a),
                                phi=zeigen(f),p=zeigen(p),Muster='-'*(m-1)+'+'))

def run():
    X=linearer_fluss()
    _,Y=spalten(N)
    assert all(y.contains(x) for a,b in zip(X,Y,strict=True) for x,y in zip(a,b,strict=True))
    return dict(Randbedingungen=randbedingungen(),Skala=str(S),Taylor_Zellen=128,
                Restordnung_linear=8,Restordnung_Gegenprobe=12,Majorante_Zellen=N,
                Spalten=[[zeigen(v) for v in col] for col in X],
                Grenzen=[zert(k,m) for k,m in [(14,2),(15,3),(16,6),(17,14),(18,28)]])
