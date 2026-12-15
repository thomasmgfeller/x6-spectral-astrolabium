# SPDX-License-Identifier: Apache-2.0
"""Beide Vorhersagen sehen nur Daten im inklusiven Vergangenheitskegel.
Keine Eingaben w8,w9,w10,t9,t10, keine vollständigen Zielspalten."""
from fractions import Fraction as Q

def residual(t,w,c,i):
    """Soll minus bekannte Reaktion. Nur c innerhalb der Vergangenheit von 7."""
    ext=2**21*(t[7]-t[0]-7*(t[1]-t[0])) if i==7 else 0
    return ext-sum(a*w[j]*(t[j]-t[k]) for (k,j),a in c.items()if k==i and a)+sum(
        a*w[j]*(t[j]-t[k]) for (k,j),a in c.items()if j==i and a)

def fit(d,e,r,s):
    m=(r-s)/(d-e)
    return r-d*m,m

def look(t,w,c):
    t7=t[7]
    d=lambda i:t7-t[i]
    r=lambda i:residual(t,w,c,i)
    p,m=fit(d(12),d(13),r(12),r(13))
    if 8 in t:
        x=t[8]-t7
        a=-r(11)/(8*(x+d(11)))
        u=x*a
    else:
        q,h=fit(d(14),d(18),r(14),r(18))
        u=(r(7)+Q(23,8)*p+2*q)/29
        a=(-r(11)/8-u)/d(11)
        x=u/a
    b=2*a-m/8
    v=2*u-p/8
    y=v/b
    out=dict(w8=a,w9=b,x=x,y=y,contrast=(a-b)/(a+b))
    if 8 not in t:
        z=(23*u-2*p-q)/8
        g=(23*a-2*m-h)/8
        out.update(w10=g,t10=t7+z/g)
    return out

def moments(t,shells):
    first=[]; second=[]
    for group in shells:
        d=[t[7]-t[i] for i in group]
        first.append(sum(d))
        second.append(sum(x*x for x in d))
    a,b,e=first
    A,B,E=second
    return -9*a+16*b-8*e,16*a-8*b,(25*A-24*B+8*E)/2

def law(mom,x):
    alpha,beta,gamma=mom
    return (39*x+beta)/40,37*x*x+(beta-alpha)*x+gamma

def work(signal,z):
    length,base=signal
    return base+20*z*(2*length+z)

def increment(length,z,step):
    return 20*step*(2*(length+z)+step)
