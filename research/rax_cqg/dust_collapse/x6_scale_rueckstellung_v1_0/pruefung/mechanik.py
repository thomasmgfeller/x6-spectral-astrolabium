# SPDX-License-Identifier: Apache-2.0
"""Zusatzgleichungen in physischen Koordinaten, orthogonale erste Variationen.
Hyperdualzahl (Wert, Zeit, Variation, gemischt) über den rationalen Zahlen.
"""
from fractions import Fraction as Q
from itertools import product
M=Q(1,16)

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



# From here on, new tests for the physical port, working axes and archive.
B=Q(1,4)
def tj(x,v=0,a=0):return Jet(x,v,v,a)
def phi(y):
    if abs(y.v)<=Q(1,2):return Jet(0)
    return 32*(y-(Q(1,2) if y.v>0 else -Q(1,2)))**4
def grad(y):
    return (128 if y>=0 else -128)*max(abs(y)-Q(1,2),0)**3
def ramp(s):
    a,ap=shape(s-5)
    t,tp=shape(s-8)
    return a-t,ap-tp

def forward(z):
    """Build observed positions/derivatives, including the two complements."""
    s,c,y,d,r,Y,D,R,e=z
    u=shape(s-4)[0]
    a,b=(1-u*u)/(1+u*u),2*u/(1+u*u)
    assert (a*a+b*b).v==1
    W=[a*m+b*n for m,n in zip(z[2:5],z[5:8])]
    A=[a*n-b*m for m,n in zip(z[2:5],z[5:8])]
    w,v,l=W
    if s.v<5:
        H=u+(1-u)*shape(l-2)[0]
        x=c-e
        b1,b2=H*w+(1-H)*v,(1-H)*w-H*v
    else:
        t=ramp(s)[0]
        x=(1-t)*(c-e)+t*(w-B*shape(l-7)[0]*v)
        b1,b2=(1-t)*w+t*e,-v
    return [s,c,x,b1,b2,l]+A

def invert(q,v,omit=False):
    """Reconstruction in physical variables, before using any equations of motion."""
    s,c,x,b1,b2,l=q[:6]
    vs,vc,vx,vb1,vb2,vl=v[:6]
    u,up=shape(s-4)
    if s.v<5:
        h,hp=shape(l-2)
        H=u+(1-u)*h
        dH=up*vs*(1-h)+(1-u)*hp*vl
        den=H**2+(1-H)**2
        assert den.v>=Q(1,2)
        def inv(i,k):return (H*i+(1-H)*k)/den,((1-H)*i-H*k)/den
        y,d=inv(b1,b2)
        vy,vd=inv(vb1-dH*(y-d),vb2+dH*(y+d))
        e,ve=c-x,vc-vx
    else:
        t,tp=ramp(s)
        dt=tp*vs
        h,hp=shape(l-7)
        d,vd=-b2,-vb2
        z=x-(1-t)*c+t*B*h*d
        vz=vx-(1-t)*vc+dt*c+B*(dt*h*d+t*hp*vl*d+t*h*vd)
        den=t*t+(1-t)**2
        assert den.v>=Q(1,2)
        def inv(i,k):return (t*i+(1-t)*k)/den,(-(1-t)*i+t*k)/den
        y,e=inv(z,b1)
        vy,ve=inv(vz-dt*(y+e),vb1+dt*(y-e))
    a,b=(1-u*u)/(1+u*u),2*u/(1+u*u)
    omega=0 if omit else (2*up*vs)/(1+u*u)
    pos=[];speed=[]
    for W,F,VW,VF in zip([y,d,l],q[6:],[vy,vd,vl],v[6:]):
        pos.append([a*W-b*F,b*W+a*F])
        VW,VF=VW-omega*F,VF+omega*W
        speed.append([a*VW-b*VF,b*VW+a*VF])
    return ([s,c]+[p[j] for j in (0,1) for p in pos]+[e],
            [vs,vc]+[p[j] for j in (0,1) for p in speed]+[ve])

def lag(q,v,omit=False):
    z,vel=invert(q,v,omit)
    s,c,y,d,r,Y,D,R,e=z
    vs,vc,vy,vd,vr,vY,vD,vR,ve=vel
    T=2*(vs**2+vr**2+vR**2)+M/2*(vc**2+vy**2+vd**2+vY**2+vD**2+ve**2)
    U=phi(y)+phi(Y)+2*(d**2+D**2+e**2)
    return T-U

def data(s,force=0,P=0,drop_clock=False,clean=False):
    assert not (force or P) or 6<=s<=8
    c=Q(-1,5)
    y,d,r=Q(-5,8),Q(2,13),Q(17,8)
    Y,D,R=Q(3,5),Q(-1,7),Q(29,4)
    w,vd,vr=Q(-1,5),Q(1,13),Q(17,16)
    if clean:
        Y,D,R,w,vd,vr=c,Q(0),s,Q(0),Q(0),Q(1)
    h,hp=(p.v for p in shape(Jet(R-7)))
    f=-B*h
    k=-B*hp*D
    return [tj(s,1),tj(c),
            tj(y,Q(-1,7),-16*grad(y)),tj(d,Q(3,8),-64*d),tj(r,Q(15,16)),
            tj(Y,w+16*P,16*(force-grad(Y))),tj(D,vd+16*P*f,16*f*force-64*D),
            tj(R,vr+(0 if drop_clock else P*k/4),force*k/4),tj(0)]

def evaluate(q,i,vel=False,omit=False):
    pos=[Jet(p.v,p.t,int(not vel and j==i)) for j,p in enumerate(q)]
    speed=[Jet(p.t,p.tp,int(vel and j==i)) for j,p in enumerate(q)]
    return lag(pos,speed,omit)

def rows(z,force=0,omit=False):
    q=forward(z)
    pos,vel=invert([Jet(p.v,p.t) for p in q],[Jet(p.t,p.tp) for p in q])
    for a,b,x in zip(pos,vel,z):
        assert (a.v,a.t,b.v,b.t)==(x.v,x.t,x.t,x.tp)
    for i in range(len(q)):
        lhs=evaluate(q,i,True,omit).tp-evaluate(q,i,False,omit).p
        assert lhs==(force if i==2 else 0),(i,lhs,force)
    return len(q)

def moment_energy(q):
    p=[evaluate(q,i,True).p for i in range(len(q))]
    E=sum(x.t*y for x,y in zip(q,p))-evaluate(q,-1).v
    return p,E

def impulse(s,P,clean=False,drop=False):
    z=data(s,clean=clean)
    a=forward(z)
    b=forward(data(s,P=P,clean=clean,drop_clock=drop))
    p,U=moment_energy(a)
    q,V=moment_energy(b)
    assert all(x.v==y.v for x,y in zip(a,b))
    assert [v-u for u,v in zip(p,q)]==[P if i==2 else 0 for i in range(9)]
    h,hp=(p.v for p in shape(Jet(z[7].v-7)))
    drift=16*(1+(B*h)**2)+(B*hp*z[6].v)**2/4
    assert b[2].t-a[2].t==P*drift
    assert V-U==P*(b[2].t+a[2].t)/2
    assert all(a[i].t==b[i].t for i in (0,1,6,7,8))

def run():
    n=count=jumps=sync=0
    for i,clean in product(range(41),(False,True)):
        s=4+Q(i,8)
        p=Q(-1,17) if 6<=s<=8 else 0
        z=data(s,p,clean=clean)
        count+=rows(z,p)
        n+=1
        x=forward(z)[2]
        if clean or s<=5 or s==9:
            assert (x.v,x.t)==(z[1].v,z[1].t)
            sync+=1
    for s,P,clean in product([6+Q(i,8) for i in range(17)],[Q(1,128),-Q(1,2)],(True,False)):
        impulse(s,P,clean)
        jumps+=1
    # Controls must fail for the intended reason.
    failures=[]
    for label,test in [
        ('Geschwindigkeitskopplung der Drehung entfernt',lambda:rows(data(Q(9,2)),omit=True)),
        ('Zeigerimpuls beim Folgetreffer entfernt',lambda:impulse(Q(15,2),Q(1,8),False,True)),
        ('äussere Kraft in der Bilanz fehlt',lambda:rows(data(7,Q(1,11))))]:
        try:test()
        except AssertionError:failures.append(label)
        else:raise AssertionError(label)
    return dict(Zustaende=n,Variationszeilen=count,Impulsspruenge=jumps,
                Gleichlaufproben=sync,Negativkontrollen=failures)

