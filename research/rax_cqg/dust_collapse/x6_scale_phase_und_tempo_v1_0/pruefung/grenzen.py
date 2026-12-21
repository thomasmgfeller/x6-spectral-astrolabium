# SPDX-License-Identifier: Apache-2.0
"""Rationale Schranken, Rangsatz und eingeschlossene Durchgangszeiten."""
from fractions import Fraction as Q
from math import isqrt
from raum import A,B,C,L
from bilanz import einheit,eingeschraenkt

def grenzen():
    v0,v1=Q(127,128),Q(129,128)
    lo,hi=Q(967,1000),Q(1032,1000)
    assert lo**2 < 4*v0*v0-3 < 1 < 4*v1*v1-3 < hi**2
    # t0=(-A-delta)/v, q(t0)=-A
    dt=(A/128+Q(1,64))/v0
    assert dt < Q(19,1000)
    assert max(1/lo-1,1-1/hi)<Q(35,1000)
    assert hi*(dt+L*Q(35,1000))+B*(1-lo)<Q(34,1000)
    # |q-u|, zuerst im freien Anflug, dann nach Erreichen der Stufe
    err=Q(3,100)
    assert Q(1,64)+Q(5,8)/128<err
    assert dt+(A+dt-Q(1,8))*(1-lo)<err
    # ell durchläuft die ganze H-Rampe. D0 ist konvex auf der G-Rampe.
    assert -Q(5,8)+2*err/3 < -Q(19,32)
    assert -Q(1,8)-2*err/3 > -Q(5,32)
    # max |x-1/2| g'(x) liegt bei (2x-1)^2=1/7.
    assert (140*Q(3,14)**3)**2/28 < Q(261,1000)**2
    assert Q(16,7)*Q(35,16)==5
    h_d=max(Q(261,1000),Q(5,32))+5*Q(8,3)*err
    assert h_d==Q(661,1000)
    low=lo-h_d*(2+2*v1)/3
    assert low>Q(2,25)
    assert -Q(1,8)-lo/8+Q(34,1000)<-Q(3,16)
    assert (Q(1,8)-Q(34,1000))/hi > Q(1,16)
    assert (Q(5,8)+Q(34,1000))/lo < Q(11,16)
    assert (Q(3,4)+Q(34,1000))/lo < Q(13,16)
    ranks={}
    for label,n,k in [('F',8,8),('Z_R',10,9)]:
        dim,r,null,need=eingeschraenkt([einheit(n,i,4 if i==7 else 1) for i in range(k)])
        assert (dim,r,null,need)==(k,8,k-8,n)
        ranks[label]=dict(Dimension=dim,Rang=r,Nullitaet=null,Paare=need//2)
    # Prüffälle zu Energie, Zeitreferenz und Identifizierbarkeit.
    assert 4*Q(3,4)**2-3<0
    assert Q(1,2)+2*Q(127,128)**2 < Q(5,2)
    assert 2-2*v0**2==Q(255,8192)
    assert 4*v0>0
    assert Q(1,2)+2==Q(5,2)
    assert (1+Q(1,128))*Q(1,128)<=Q(1,64)
    # Zeitverschiebung eines ganzen Zulaufs ohne zusätzliche Referenz.
    theta=Q(1,128)
    for u in [Q(-1),Q(-3,4),Q(-1,2)]:
        assert (u-Q(1,8)+theta,4+v1*u+v1*theta)==(u+theta-Q(1,8),4+v1*(u+theta))
    # Energie für n unabhängige Durchgänge inklusive Grundgerät und Arbeit.
    from itertools import product
    for v,res,W in product([v0,Q(1),v1],[0,2],[Q(-1,16),0,Q(1,8)]):
        flight2=4*v*v-3 if res==0 else Q(1)
        aux=0 if res==0 else 2*v*v
        assert Q(1,2)+2*v*v+res+W==flight2/2+2+W+aux
    return dict(Untergrenze_Flugtempo_in_F=str(low),Rang=ranks,
                Schranken_F_Z=dict(w=['0.967','1.032'],Betrag_eta='0.034',
                Betrag_q_minus_u='0.030',H_prim_mal_abs_D='0.661'),
                Defizit_bei_v_min='255/8192',Reserve_bei_Stillstand='2',
                Gegenprobe_v='3/4',Zeitverschiebung='1/128')

def wurzel(r,scale=10**14):
    j=isqrt(r.numerator*scale**2//r.denominator)
    assert j*j*r.denominator<=r.numerator*scale**2<(j+1)**2*r.denominator
    return j,j+1

def stufenzeit(v,n=1024):
    # I(v) ist das Integral von Y'/sqrt(Y'^2+4(v²−1)) über [-A,-B].
    # Rechte und linke Summen, mit rational nach aussen gerundeten Wurzeln.
    S=10**14
    lower=upper=0
    for j in range(n+1):
        x=Q(j,n)
        h=x**4*(35+x*(-84+x*(70-20*x)))
        y=(2-h)**2
        lo,hi=wurzel(y/(y+4*(v*v-1)),S)
        if j:
            lower+=min(last_lo,lo)
            upper+=max(last_hi,hi)
        last_lo,last_hi=lo,hi
    return L*lower/(n*S),L*upper/(n*S)

def einschluss():
    out=[]
    last_hi=Q(0)
    for i in range(-8,9):
        v=1+Q(i,1024)
        w0,w1=[Q(x,10**14) for x in wurzel(4*v*v-3)]
        assert w0>last_hi
        last_hi=w1
        low,high=stufenzeit(v)
        assert high-low<Q(2,10**6)
        last=None
        for j in range(-8,9):
            delta=Q(j,512)
            t0=(-A-delta)/v
            times=[]
            for x in [Q(1,8),Q(5,8),Q(3,4)]:
                l,h=(x+B)/w1+t0+low,(x+B)/w0+t0+high
                times.append((l,h))
            assert Q(1,16)<times[0][0]<times[1][1]<Q(11,16)
            assert times[-1][1]<Q(13,16)
            if last is not None: assert times[-1][1]<last
            last=times[-1][0]
        out.append(dict(v=str(v),w=list(map(str,[w0,w1])),I=list(map(str,[low,high]))))
    return out

