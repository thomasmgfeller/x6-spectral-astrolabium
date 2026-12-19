# SPDX-License-Identifier: Apache-2.0
"""Zusatzgleichungen in physischen Koordinaten, orthogonale erste Variationen.
Hyperdualzahl (Wert, Zeit, Variation, gemischt) über den rationalen Zahlen.
"""
from fractions import Fraction as Q
from itertools import product
M=Q(1,16)
A=Q(1,400)

class Jet:
    def __init__(self,a,b=0,c=0,d=0):
        self.v,self.t,self.p,self.tp=map(Q,(a,b,c,d))
    def __add__(self,k):
        k=j(k)
        return Jet(self.v+k.v,self.t+k.t,self.p+k.p,self.tp+k.tp)
    __radd__=__add__
    def __neg__(self):
        return Jet(-self.v,-self.t,-self.p,-self.tp)
    def __sub__(self,k):
        return self+(-j(k))
    def __rsub__(self,k):
        return j(k)+(-self)
    def __mul__(self,k):
        k=j(k)
        return Jet(self.v*k.v, self.v*k.t+self.t*k.v, self.p*k.v+self.v*k.p,
                   self.v*k.tp+self.tp*k.v+self.t*k.p+self.p*k.t)
    __rmul__=__mul__
    def __pow__(self,k):
        a=self.v
        if k==0:return Jet(1)
        if k==1:return self
        return Jet(a**k,k*a**(k-1)*self.t,k*a**(k-1)*self.p,
                   k*a**(k-1)*self.tp+k*(k-1)*a**(k-2)*self.t*self.p)
    def __truediv__(self,k):
        return self*j(k)**(-1)

def j(x):
    return x if isinstance(x,Jet) else Jet(x)

def shape(x):
    if x.v<0:return Jet(0),Jet(0)
    if x.v>1:return Jet(1),Jet(0)
    return x**4*(35+x*(-84+x*(70-20*x))),140*x**3*(1-x)**3


def F(z):
    if z.v<1:return 1+z,Jet(1)
    if z.v>2:return Jet(Q(5,2)),Jet(0)
    t=z-1
    return 1+z-(7*t**5-14*t**6+10*t**7-Q(5,2)*t**8),1-shape(t)[0]

def invert(t,u,A,B,VA,VB):
    D=(1-t)**2+t**2
    assert D.v>=Q(1,2)
    def pair(a,b):
        return ((1-t)*a+t*b)/D,((1-t)*b-t*a)/D
    p,q=pair(A,B)
    dp,dq=pair(VA+u*(p+q),VB-u*(p-q))
    return p,q,dp,dq

def lag(q,v,trigger=False,total=False):
    # Physical coordinates. C stands for the local second readout, held
    # independent to probe the extra derivative seen by all its inputs.
    s,c,r,x,b1,b2,xi,z,C=q
    vs,vc,vr,vx,vb1,vb2,vxi,vz,_=v
    G,Gp=shape(s)
    h,hp=shape(r-2)
    k,kp=shape(s-3)
    L,vl=(shape(z)[0],shape(z)[1]*vz) if trigger else (k,kp*vs)
    a,e,va,ve=invert(L,vl,x-(1-L)*k*xi-L*c,b2,
      vx-vl*(c-k*xi)-(1-L)*(kp*vs*xi+k*vxi)-L*vc,vb2)
    y,d,vy,vd=invert(h,hp*vr,a,b1,va,vb1)
    f=F(z)[0] if trigger else Jet(1)
    wall=Jet(0) if abs(y.v)<=Q(1,2) else 32*(y-(Q(1,2) if y.v>0 else -Q(1,2)))**4
    nu=vy-(1-G)*vc-Gp*c*vs
    om=vxi-kp*C*vs
    T=2*vr**2+M/2*(f*(nu**2+vd**2)+ve**2+om**2)
    if trigger:T+=Q(1,2)*vz**2
    if total:T+=2*vs**2+M/2*vc**2
    return T-2*e**2-(wall+2*d**2)/f

def timejet(pos,vel=0,acc=0):
    return Jet(pos,vel,vel,acc)

def forward(s,c,r,y,d,e,xi,z,C,trigger):
    h=shape(r-2)[0]
    k=shape(s-3)[0]
    L=shape(z)[0] if trigger else k
    a=(1-h)*y-h*d
    x=(1-L)*(a+k*xi)+L*(c-e)
    b1=h*y+(1-h)*d
    b2=L*a+(1-L)*e
    return [s,c,r,x,b1,b2,xi,z,C]

def residual(q,force,trigger):
    def state(i,speed):
        pts=[Jet(u.v,u.t,int(n==i and not speed)) for n,u in enumerate(q)]
        vel=[Jet(u.t,u.tp,int(n==i and speed)) for n,u in enumerate(q)]
        return lag(pts,vel,trigger)
    for i in range(9):
        if not trigger and i==7:continue
        lhs=state(i,True).tp-state(i,False).p
        assert lhs==(force if i==3 else 0),(i,lhs,force)
    return 9 if trigger else 8

def nominal(s,trigger,c1=A,C=Q(-1,5)):
    S=timejet(s,1)
    G,H,k=[shape(S-n)[0] for n in (0,2,3)]
    c=G*(1-H)*c1+k**2*C
    y=G*c1
    q=forward(S,c,S,y,Jet(0),Jet(0),k*C,Jet(0),Jet(C),trigger)
    assert q[3].v==c.v and q[3].t==c.t
    return q

def local(s,trigger,z=0,force=0):
    # Synthetic rational states testing the local differential equations.
    # No claim that these particular states belong to a single trajectory.
    assert s>=1 and (not force or (not trigger and s<=3))
    q=nominal(s,trigger)
    S,c,_,_,_,_,xi,_,C=q
    y,vy,d,vd=Q(5,8),Q(-1,16),Q(1,13),Q(1,5)
    r,vr=Q(9,4),Q(7,8)
    h,hp=(v.v for v in shape(Jet(r-2)))
    ar=-hp*(y+d)*force/4
    f,fp=(v.v for v in F(Jet(z)))
    vz=Q(2,7) if trigger else Q(0)
    wall=32*(y-Q(1,2))**4
    H0=M*f**2*(vy**2+vd**2)/2+wall+2*d*d
    az=H0*fp/f**2 if trigger else Q(0)
    ay=((1-h)*force-128*(y-Q(1,2))**3/f)/M/f-fp*vz*vy/f
    ad=(-h*force-4*d/f)/M/f-fp*vz*vd/f
    return forward(S,c,timejet(r,vr,ar),timejet(y,vy,ay),timejet(d,vd,ad),
            Jet(0),xi,timejet(z,vz,az),C,trigger)

def momentum(q,trigger):
    result=[]
    for i in range(8):
        if i==7 and not trigger:continue
        pos=[Jet(a.v) for a in q]
        vel=[Jet(a.t,0,int(i==n)) for n,a in enumerate(q)]
        result.append(lag(pos,vel,trigger,True).p)
    return result

def impulse(s,P,trigger,omit=False):
    q=nominal(s,trigger)
    S,c,r,x,b1,b2,xi,z,C=q
    h,hp=(v.v for v in shape(S-2))
    vr=1 if omit else 1-hp*A*P/4
    after=forward(S,c,timejet(s,vr),timejet(A,16*P*(1-h)),
          timejet(0,-16*P*h),Jet(0),xi,z,C,trigger)
    pre,post=momentum(q,trigger),momentum(after,trigger)
    assert [b-a for a,b in zip(pre,post)]==[P if i==3 else 0 for i in range(len(pre))]
    mobility=16*((1-h)**2+h**2)+(hp*A)**2/4
    assert after[3].t-x.t==P*mobility
    work=2*(vr**2-1)+8*P**2*((1-h)**2+h**2)
    assert work==P*(x.t+after[3].t)/2
    return mobility

def run():
    n=rows=jumps=0
    for trigger in (False,True):
        for i in range(17):
            rows+=residual(nominal(Q(i,4),trigger),0,trigger)
            n+=1
        for i,P in product(range(17),(Q(1,128),-Q(1,2))):
            assert impulse(1+Q(i,8),P,trigger)>=8
            jumps+=1
    for i in range(13):
        s=1+Q(i,4)
        force=Q(1,17) if s<=3 else 0
        rows+=residual(local(s,False,force=force),force,False)
        rows+=residual(local(s,True,z=Q(i,6)),0,True)
        n+=2
    for fn in [lambda:impulse(Q(5,2),Q(1,128),True,True),
               lambda:residual(local(2,False,force=Q(1,17)),0,False)]:
        try:fn()
        except AssertionError:pass
        else:raise AssertionError('Negativkontrolle')
    return dict(Zustaende=n,Variationszeilen=rows,Impulsspruenge=jumps,
         Negativkontrollen=['fehlender Impuls der Hilfsuhr','fehlende Kraft an x'])
