# SPDX-License-Identifier: Apache-2.0
"""Von der Sollbahn unabhängiger RK4-Test. Zustand y1,y2,q1,q2,z,r und Geschwindigkeiten."""
import math
L=1+1/65536
# Energien und Massen durch 1/8 geteilt
U=969969/2786752
M=U*L**3
C=L-.5
R=L-1
K=48**2
masses=(U,U,M,M,1.,1.)
def step(t):
    if t<=0:return 0.,0.
    if t>=1:return 1.,0.
    return t**5*(126+t*(-420+t*(540+t*(-315+70*t)))),630*t**4*(1-t)**4
def gate(x):
    b,d=step((64*x-1)/3)
    return 1-b,-64*d/3
def trap(h):
    b,d=gate(h*h)
    return b*(1+h*h),2*h*(b+(1+h*h)*d)
def profile(s):
    t=min(s,1-s)
    d=1 if s<=.5 else -1
    P=32/21
    b=(32*t-2)/7
    if b<=0:f=v=a=j=0.
    elif b>=1:f,v,a,j=.5+P*(t-.5),P,0.,0.
    else:
        g,h=step(b)
        f=b**6*(21+b*(-60+b*(67.5+b*(-35+7*b))))/3
        v,a,j=P*g,P*h*32/7,P*(32/7)**2*2520*b**3*(1-b)**3*(1-2*b)
    return f if d==1 else 1-f,v/L,d*a/L**2,j/L**3

def grad(pos):
    x,y,q,p,z,r=pos
    s=(z-1)/L
    f,v,a,j=profile(s)
    b,db=step(32*s-1)
    h,dh=step(32*s-30)
    X,Y=x*x+y*y,q*q+p*p
    t,dt=trap(X-1)
    l,dl=trap(r)
    u,du=gate(Y)
    c,dc=trap(Y-1)
    pre=t/2+R*l+M*K*Y*u/2
    post=C*c
    H=2/(1+X)
    g,k=H*x,H*y
    i,o=q-f*g,p-f*k
    D=i*i+o*o
    G=g*i+k*o
    V=C+M*(-.5*v*v*(g*g+k*k)-a*G+K*D/2)
    w,dw=gate(D)
    mid=w*V
    # Differentiation nach den Komponenten von g, dann Multiplikation mit Dg.
    def part(e,n):
        target=w*M*(K*e-a*n)+2*dw*V*e
        source=w*M*(-v*v*n-a*e)-f*target
        return target,source
    m1,n1=part(i,g)
    m2,n2=part(o,k)
    proj=H*H*(x*n1+y*n2)
    A=(1-b)*dt-(b-h)*proj
    B=(1-b)*M*K*(u+Y*du)+2*h*C*dc
    dz=-(w*M*(j+K*v)+2*dw*V*v)*G
    return ((1-b)*pre+(b-h)*mid+h*post,
       (x*A+(b-h)*H*n1,y*A+(b-h)*H*n2,q*B+(b-h)*m1,p*B+(b-h)*m2,
        (b-h)*dz+32/L*(db*(mid-pre)+dh*(post-mid)),(1-b)*R*dl))
def energy(X):
    return grad(X[:6])[0]+sum(m*v*v/2 for m,v in zip(masses,X[6:],strict=True))
def field(X):
    return X[6:]+tuple(-g/m for g,m in zip(grad(X[:6])[1],masses,strict=True))
def add(x,v,h):
    return tuple(a+h*b for a,b in zip(x,v,strict=True))
def run(y,n=2048,z=1.,error=0.,speed=1.,duration=L):
    X=(*y,error,0.,z,0.,0.,0.,0.,0.,speed,0.)
    E=energy(X)
    h=duration/n
    drift=0.
    for _ in range(n):
        a=field(X)
        b=field(add(X,a,h/2))
        c=field(add(X,b,h/2))
        d=field(add(X,c,h))
        X=add(X,tuple(i+2*j+2*k+l for i,j,k,l in zip(a,b,c,d)),h/6)
        drift=max(drift,abs(energy(X)-E))
    return X,drift
def check():
    for pos in [(0,1,.02,0,1.047,.04),(.6,.8,.1,.02,1.21,0),(.76,.55,.45,.28,1.5,.1),
                (0,1,.17,.99,1.96,.1),(0,1,.02,1.08,2.,0),(.1,1.08,.16,.02,1.,.16)]:
        for i,exact in enumerate(grad(pos)[1]):
            d=[0.]*6
            d[i]=1.
            num=(grad(add(pos,d,1e-6))[0]-grad(add(pos,d,-1e-6))[0])/2e-6
            assert abs(num-exact)<2e-6*(1+abs(exact)),(num,exact)
    print('36 partielle Ableitungen geprüft')
    for n in (1024,2048,4096):
        e=dr=0.
        for y in [(-1.,0.),(-.8,.6),(0.,1.),(.8,.6),(1.,0.)]:
            X,d=run(y,n)
            e=max(e,max(abs(t-v) for t,v in zip(X,(*y,*y,1+L,0,0,0,0,0,1,0),strict=True)))
            dr=max(dr,d)
        a,b={1024:(5e-8,2e-9),2048:(3e-9,8e-11),4096:(2e-10,5e-12)}[n]
        assert e<a and dr<b
        print(n,'| Endfehler <',a,'| Energiedrift pro w <',b)
    for n in (2048,4096):
        for kw in [dict(error=1e-6),dict(speed=1.0001),dict(z=1+1/64,duration=L+1/128)]:
            X,d=run((0.,1.),n,**kw)
            assert d<8e-11
            if 'error' in kw:
                assert 1.419e-6<X[0]<1.420e-6 and -1.449e-6<X[2]<-1.448e-6
                assert abs(U*(X[0]*X[7]-X[1]*X[6])+M*(X[2]*X[9]-X[3]*X[8]))<1e-12
            elif 'speed' in kw:
                assert 1.87e-6<X[3]-1<1.89e-6 and 3.52e-5<X[9]<3.54e-5
            else:assert abs(X[3]-1)<3e-10 and abs(X[9])<3e-9
    print('PASS | Querfehler, Taktgeschwindigkeit und Phasenrand auf zwei Gittern')
if __name__=='__main__':check()
