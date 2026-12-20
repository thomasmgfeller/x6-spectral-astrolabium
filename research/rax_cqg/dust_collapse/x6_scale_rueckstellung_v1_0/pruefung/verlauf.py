# SPDX-License-Identifier: Apache-2.0
"""Ergänzender numerischer Lauf. Integrator in den unabhängigen Koordinaten.
Konvergenztest gegen doppelte Schrittzahl. Keine externe Bibliothek.
"""
from fractions import Fraction as Q
from math import isfinite
from itertools import product

PULSES={10:1,18:-1,22:1,24:1,49:-1,58:1,61:1,64:-1}
def g(t):
    if t<=0:return 0.
    if t>=1:return 1.
    return t**4*(35+t*(-84+t*(70-20*t)))
def gp(t):
    return 140*(t*(1-t))**3 if 0<t<1 else 0.
def acc(y):return -2048*max(0.,abs(y)-.5)**3*(1 if y>=0 else -1)

def step(z,h):
    y,v,d,w,r,u=z
    def pair(y,v,f):
        a=f(y)
        b=f(y+h*v/2)
        c=f(y+h*v/2+h*h*a/4)
        e=f(y+h*v+h*h*b/2)
        return y+h*v+h*h*(a+b+c)/6,v+h*(a+2*b+2*c+e)/6
    return (*pair(y,v,acc),*pair(d,w,lambda d:-64*d),r+h*u,u)
def energy(z):
    y,v,d,w,r,u=z
    return (v*v+w*w)/32+32*max(0.,abs(y)-.5)**4+2*d*d+2*u*u

def impact(z,P,second):
    y,v,d,w,r,u=z
    H=g(r-(7 if second else 2))
    H1=gp(r-(7 if second else 2))
    a,b,c=(1.,-H/4,-H1*d/4) if second else (1-H,-H,-H1*(y+d))
    t=(y,v+16*P*a,d,w+16*P*b,r,u+P*c/4)
    work=P*(a*(v+t[1])+b*(w+t[3])+c*(u+t[5]))/2
    assert abs(energy(t)-energy(z)-work)<2.e-13
    return t,work

def sim(n,c1,C,first,second):
    assert n%64==0
    z=(c1,0.,0.,0.,1.,1.)
    f=(C,0.,0.,0.,4.,1.) # only introduced at 4, as established by the copy equation
    work=0.
    err=0.
    out=[]
    for j in range(n,9*n+1):
        s=j/n
        if j%(n//8)==0 and j//(n//8) in PULSES:
            t=j//(n//8)
            P=PULSES[t]/8
            if s<=3 and first:
                z,w=impact(z,P,False)
                work+=w
            if s>=6 and second:
                f,w=impact(f,P,True)
                work+=w
        # Until s=4, the second energy contribution is that of R, exactly two.
        err=max(err,abs(energy(z)+energy(f)-4-work))
        if j%(n//64)==0:
            y,v,d,w,r,u=z
            Y,V,D,W,R,U=f
            if s<=4:
                k=g(s-3)
                # c=(1-H)c1+k^2*C. The copy has k*xi=k^2*C.
                e=(1-k)*((1-g(r-2))*y-g(r-2)*d-(1-g(s-2))*c1)
            else:
                e=(g(s-5)-g(s-8))*(Y-C-g(R-7)*D/4)
            out.append((s,e,energy(z)-2,energy(f)-2,y,d,r-s,Y-C if s>=4 else 0.,
                        D if s>=4 else 0.,R-s if s>=4 else 0.))
        if j<9*n:
            z=step(z,1/n)
            if s>=4:f=step(f,1/n)
    assert all(isfinite(v) for row in out for v in row)
    return out,err

def run(csv):
    name,X,i,j,l,h,u,v=csv.decode().splitlines()[1].split(';')
    c1,C=float((Q(l)+Q(h))/2),float((Q(u)+Q(v))/2)
    # Illustrative midpoint data, not a new solution certificate.
    full,error=sim(2048,c1,C,True,True)
    coarse,error0=sim(1024,c1,C,True,True)
    a,_=sim(2048,c1,C,True,False)
    b,_=sim(2048,c1,C,False,True)
    zero,_=sim(2048,c1,C,False,False)
    assert error<1e-8 and error0<1e-7
    diff=max(abs(x-y) for r,t in zip(full,coarse) for x,y in zip(r,t))
    assert diff<1e-7
    assert max(abs(row[1]) for row in zero)<1e-14
    assert all(r[1]==(p[1] if r[0]<4 else q[1]) for r,p,q in zip(full,a,b))
    assert all(r[2]==p[2] and r[3]==q[3] for r,p,q in zip(full,a,b))
    assert all(abs(r[1])<1e-14 for r in full if r[0] in (4.,5.,6.,9.))
    assert max(abs(r[4]) for r in full)>.5 and max(abs(r[7]+C) for r in full if r[0]>=4)>.5
    assert len(full)==513
    stats=dict(Box=name,X=X,eta1=i,eta2=j,c1=c1,C=C,Schritte_pro_Einheit=[1024,2048],
               Max_Differenz_unter='1e-7',Energierest_fein_unter='1e-8',
               Stuetzstellen=len(full),Impulse=[[k/8,v/8] for k,v in PULSES.items()],
               Vergleich='Zweiter Verlauf mit und ohne erste Störfolge identisch.',
               Spitze_bis_4=round(max(abs(r[1]) for r in full if r[0]<=4),7),
               Spitze_ab_6=round(max(abs(r[1]) for r in full if r[0]>=6),7))
    lines=['s,x_minus_c,E1_minus_2,E2_minus_2,y,d,r_minus_s,Y_minus_C,D,R_minus_s']
    for r in full:
        lines.append(','.join(f'{x:.8f}' for x in r))
    return stats,('\n'.join(lines)+'\n').encode()

