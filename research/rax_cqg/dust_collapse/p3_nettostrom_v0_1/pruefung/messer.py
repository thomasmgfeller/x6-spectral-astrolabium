# SPDX-License-Identifier: Apache-2.0
"""Bilanz aus frühen Daten. Kein Zugriff auf Ausgangswerte oder den Löser."""
from fractions import Fraction as Q
P=tuple(range(8))+tuple(range(11,21))+(22,)
Z=(15,17,20,22)
K=2**21
H=Q(1,2**20)
S=Q(786361718748578919257229775609,2*10**32)
I=(3,4,15,19,22)
def div(a,b):
    c=a/b
    unit=10**56
    return type(c)(Q(c.l*unit//1,unit),Q(-(-c.h*unit//1),unit))
def strict(z):
    assert z.l>0 or z.h<0
    return min(abs(z.l),abs(z.h))

def prepare(env,pkt,box,eps):
    assert set(pkt)=={'t','w','W','digits'}
    assert set(map(int,pkt['t']))==set(P)-{0,1,2}
    assert set(map(int,pkt['w']))==set(P)-{0,1,2,3,7,*Z}
    t={int(i):box.around(Q(v),eps)for i,v in pkt['t'].items()}
    t.update({0:box.Box(0),1:box.Box(1),2:box.Box(2+Q(32,K))})
    w={int(i):box.around(Q(v),eps)for i,v in pkt['w'].items()}
    w.update({i:box.Box(Q(1,8))for i in range(4)})
    w.update({i:box.Box(0)for i in Z});w[7]=box.Box(S)
    d={i:t[7]-t[i]for i in P}
    J={i:box.Box(0)for i in P}
    for (i,j),c in env['past'].items():
        a=c*w[j]*(t[j]-t[i]);J[i]+=a;J[j]-=a
    z={i:t[i]-u for i,u in zip(Z,env['tau'],strict=True)}
    p={i:K*(z[i]-sum(z.values())/5) for i in Z}
    p[3]=K*(t[3]-Q(19,6))-(pkt['W']-2048)
    p[7]=K*(t[7]-7)
    # Nur diese sieben Zeilen der Zeitgleichungen zur Trennung des Nebenasts.
    r={i:p.get(i,0)-J[i]for i in (*I,14,18)}
    slope=div(r[14]-r[18],d[14]-d[18])
    rhs={i:r[i]for i in I}
    for i in (19,22):rhs[i]-=r[14]+slope*(d[i]-d[14])
    return t,w,d,J,p,rhs

def branch(side,n,data):
    t,w,d,J,p,rhs=data
    L,G=(-9,16)if n==25 else (16,-8)
    # Elimination der fünf Nebenastmomente A,B,C,D,E.
    c0=-rhs[3]/8
    e0=(rhs[4]-c0)/L-H*d[4];e1=(d[3]-d[4])/L
    a0=rhs[15]/16+c0/2;a1=(d[15]-d[3])/2
    def row(i,b):
        return (b*(d[i]-d[15]), b*a1-9*(d[i]-d[3])+G*e1,
                rhs[i]-b*a0+9*c0-G*(e0+H*d[i]))
    u,v,h=row(19,1);U,V,k=row(22,Q(20225,256))
    det=u*V-U*v
    B=div(h*V-k*v,det);D=div(u*k-U*h,det)
    C=c0-d[3]*D;A=a0+a1*D-d[15]*B;E=e0+e1*D
    # T liegt nach 4. Einem Widerspruch geht die Fallauswahl voraus.
    age=E/H+d[4]
    if age.h<0:return dict(age=age)
    if min(age.l,D.l,B.l)<=0:return dict(age=age,unknown=True)
    T=n-1
    clk={**t,21:t[7]+div(A,B),T:t[7]+E/H}
    for i in range(23,T):clk[i]=t[7]+div(C,D)
    if min((clk[j]-clk[i]).l for i,j in side)<=0:return dict(age=age,unknown=True)
    # Das alte J am Endpunkt. Gleiche Elternzeiten bei N26 siehe #537.
    jt=-H*sum(c*(clk[j]-clk[i])for(i,j),c in side.items() if j==T)
    starts=[J[0],J[1],J[2]-8*(A+d[2]*B)]
    parts=[*starts,p[3],p[7],sum(p[i]for i in Z),jt]
    delta=-sum(parts)
    return dict(n=n,delta=delta,parts=parts,det=det,age=age,
                code=[A,B,C,D,E],times=[clk[21],clk[23],clk[T]])

def read(env,pkt,box,eps):
    data=prepare(env,pkt,box,eps)
    result={n:branch(side,n,data) for n,side in env['sides'].items()}
    choices=[z for z in result.values() if 'delta' in z]
    if len(choices)!=1:return None
    good=choices[0];bad=result[51-good['n']]
    if bad['age'].h>=0:return None
    good['excluded_age']=bad['age']
    return good
