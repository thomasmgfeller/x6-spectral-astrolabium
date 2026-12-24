# SPDX-License-Identifier: Apache-2.0
"""Autonome Gegenprobe. Nur der Anfangszustand wird vorgegeben. Gleitkommatest."""
import math
M=969969/2786752
K=48**2

def B(t):
    if t<=0:return 0.,0.
    if t>=1:return 1.,0.
    return t**5*(126+t*(-420+t*(540+t*(-315+t*70)))),630*t**4*(1-t)**4

def hub(z):
    # Zweiter Hub ist das zurückgespiegelte Profil des ersten.
    d=1
    if z>1:z=2-z;d=-1
    a=1
    if z>.5:z=1-z;a=-1
    v=32/21
    if z<=1/16:
        g,h,r,s=0.,0.,0.,0.
    elif z>=9/32:
        g,h,r,s=.5+v*(z-.5),v,0.,0.
    else:
        t=(32*z-2)/7
        g=t**6*(21+t*(-60+t*(67.5+t*(-35+t*7))))/3
        b,p=B(t)
        h=v*b
        r=v*p*32/7
        s=v*(32/7)**2*2520*t**3*(1-t)**3*(1-2*t)
    return (g if a==1 else 1-g),d*h,a*r,d*s

def potential(x,u,v,z):
    # Skala w=1. Vollständige Ableitungen, auch ausserhalb der Sollbahn.
    f,l,a,j=hub(z)
    D=1+x*x
    r=2*x/D
    s=(1-x*x)/D
    dr,ds=2*s/D,-2*r/D
    i,k=u-f*r,v-f*s
    q=i*i+k*k
    g=r*i+s*k
    U=.5+M*(-.5*l*l-a*g+K*q/2)
    dx=-M*(a+K*f)*(dr*u+ds*v)
    dy=M*(K*i-a*r)
    dt=M*(K*k-a*s)
    dz=-M*(j+K*l)*g
    b,bp=B((64*q-1)/3)
    b,bp=1-b,-64*bp/3
    h=u*u+v*v-1
    c,cp=B((64*h*h-1)/3)
    c,cp=1-c,-64*cp/3
    J=.5*(1+h*h)*c
    gr=2*h*(c+(1+h*h)*cp)
    alpha,beta=B(32*(z if z<=1 else 2-z)-30)
    beta*=32 if z<=1 else -32
    Ux=b*dx-2*bp*U*f*(dr*i+ds*k)
    Uy=b*dy+2*bp*U*i
    Ut=b*dt+2*bp*U*k
    Uz=b*dz-2*bp*U*l*g
    return ((1-alpha)*b*U+alpha*J,(1-alpha)*Ux,(1-alpha)*Uy+alpha*gr*u,
            (1-alpha)*Ut+alpha*gr*v,(1-alpha)*Uz+beta*(J-b*U))

def feld(A):
    x,u,v,z,r,s,t,l=A
    _,dx,dy,dt,dz=potential(x,u,v,z)
    return r,s,t,l,-dx,-dy/M,-dt/M,-dz

def energie(A):
    x,u,v,z,r,s,t,l=A
    return (r*r+M*(s*s+t*t)+l*l)/2+potential(x,u,v,z)[0]

def add(a,b,h):
    return tuple(x+h*y for x,y in zip(a,b))

def lauf(x,N,delta=0.,phi=0.,speed=1.,rueck=False):
    # Keine Vorgaben an die Ausgabe oder an die Bahn von z.
    y=x,delta,0.,phi,0.,0.,0.,speed
    E=energie(y)
    h=1/N
    dev=0.
    for n in range((1+int(rueck))*N):
        a=feld(y)
        b=feld(add(y,a,h/2))
        c=feld(add(y,b,h/2))
        d=feld(add(y,c,h))
        y=tuple(t+h/6*(i+2*j+2*k+l) for t,i,j,k,l in zip(y,a,b,c,d))
        dev=max(dev,abs(energie(y)-E))
    return y,dev

def differenzen():
    # Unabhängige Kontrolle der vier partiellen Ableitungen an der Rampe,
    # am äusseren Übergang, am Ring und beim Rückhub.
    step=1.e-6
    for a in ((0.,.01,.021,.13),(.5,.17,.1,.11),(.2,.42,.44,.44),(.2,.5,.93,.96),
              (0.,0.,1.08,.996),(.44,.7,.7,1.24),(.1,.1,.11,1.88)):
        p=potential(*a)
        for i in range(4):
            v=[0.]*4
            v[i]=1.
            num=(potential(*add(a,v,step))[0]-potential(*add(a,v,-step))[0])/(2*step)
            assert abs(num-p[i+1])<1.e-6*(1+abs(p[i+1])),(a,i,num,p)
def ziel(x,t=1):
    return (x,2*x/(1+x*x) if t==1 else 0.,(1-x*x)/(1+x*x) if t==1 else 0.,t,0.,0.,0.,1.)
def abstand(a,b):return max(abs(x-y) for x,y in zip(a,b))

if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne Optimierung starten.')
    import sys
    differenzen()
    if len(sys.argv)>1:
        print(lauf(float(sys.argv[1]),int(sys.argv[2]),*map(float,sys.argv[3:])))
        raise SystemExit
    for n in (1024,2048,4096):
        maximum=drift=0
        for x in (-1.,-.5,0.,.5,1.):
            sol,err=lauf(x,n)
            maximum=max(maximum,abstand(sol,ziel(x)))
            drift=max(drift,err)
        lim={1024:(5e-8,2e-9),2048:(3e-9,8e-11),4096:(2e-10,6e-12)}[n]
        assert maximum<lim[0] and drift<lim[1],(n,maximum,drift)
        print('RK4',n,'| Zustandsfehler <',lim[0],'| Energiedrift pro w <',lim[1])
    for x in (-.5,0.,1.):
        sol,err=lauf(x,4096,rueck=True)
        assert abstand(sol,ziel(x,2))<8e-10 and err<6e-12
    print('Rückhub | drei Tests mit Zustandsfehler < 8e-10 und Energiedrift pro w < 6e-12')
    for n in (2048,4096):
        A,err=lauf(0.,n,delta=1e-6)
        assert -1.254e-6<A[0]<-1.253e-6 and -2.426e-5<A[4]<-2.425e-5
        assert 8.82e-7<A[1]/(1+A[2])<8.84e-7 and err<8.e-11
    print('Startfehler 1e-6 | x-Endwert zwischen -1.254e-6 und -1.253e-6 | 28 Ableitungsvergleiche')
