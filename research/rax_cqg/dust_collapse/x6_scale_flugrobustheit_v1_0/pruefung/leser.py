# SPDX-License-Identifier: Apache-2.0
"""Kontinuierliche Schranken, Stufenzeiten und Rücklesen der beiden neuen Varianten."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt
from functools import lru_cache
from grenzen import wurzel
from flug import g

def schranken():
    c0,c1=Q(31,32),Q(33,32)
    v0,v1=Q(127,128),Q(129,128)
    h=Q(1,64)
    w0=Q(9019,10000)
    assert (c0-Q(67,1000))**2 < w0*w0 < c0*c0-Q(1,8)
    assert v0*v0-Q(31,32)>Q(1,8)**2
    assert v1*v1-Q(31,32)<Q(7,32)**2
    tr0,tr1=(-1-h)/v0,(-1+h)/v1
    tz0,tz1=(-Q(13,16)-h)/c0,(-Q(13,16)+h)/c1
    assert tr0*c1-Q(1,8)-h > -Q(5,4)
    assert tr1+Q(1,8)<-Q(85,100)
    assert tz0>-Q(855,1000) and tz1+Q(1,16)/w0<-Q(7,10)
    # Interzept nach Abbremsen. Die verlorene Strecke ist begrenzt
    # durch (c-w)*(-t_z), weil der Stufenanfang vor u=0 liegt.
    eta0=Q(-73,1000)
    assert -h-Q(67,1000)*Q(855,1000)>eta0
    assert -c1/2-Q(1,8)+eta0>-Q(5,4)
    assert -w0/4-Q(1,8)+h<-Q(17,64) and eta0-Q(1,8)>-Q(13,64)
    assert (Q(5,32)-h)/c1>Q(1,16)
    assert (Q(17,32)-eta0)/w0<Q(11,16)
    assert (Q(3,4)-eta0)/w0<1
    # Ableitungen sind 1 und invers zueinander in jedem 2er-Block.
    assert 1<v0*v0/(v0*v0-Q(31,32))<64
    e=Q(1,4096)
    df=(Q(9,8)+Q(13,14)+e)*e
    dp=(1+Q(5,4)+(Q(13,14)+e)/4)*e
    assert df<Q(1,1900) and dp<Q(1,1600)
    # Ablesen ohne Flugtempo ist mehrdeutig.
    assert (Q(3,4)-Q(3,64))/Q(15,16)==(Q(3,4)+Q(3,64))/Q(17,16)==Q(3,4)
    return dict(L_min_w_strikt=str(w0),L_min_eta_strikt=str(eta0),
                L_tz=list(map(str,(tz0,tz1))),L_tr=list(map(str,(tr0,tr1))),
                R_plus_Messfehler=str(e),Fehler_epsilon_max=str(df),Fehler_delta_max=str(dp))

@lru_cache(None)
def zeit(t,flug,n=1024):
    m,l=(1/8,1/16) if flug else (31/32,1/64)
    return l/(3*n)*sum((1 if i in (0,n) else 4 if i%2 else 2)/
        sqrt(t*t-m*g(i/n)) for i in range(n+1))

def einschluss(t,flug,n=1024):
    # Monotone Integranden. Nach aussen gerundete linke und rechte Summen.
    m,l=(Q(1,8),Q(1,16)) if flug else (Q(31,32),Q(1,64))
    S=10**14
    lo=hi=0
    for i in range(n+1):
        x=Q(i,n)
        r=35*x**4-84*x**5+70*x**6-20*x**7
        p,q=wurzel(1/(t*t-m*r),S)
        if i<n:lo+=p
        if i:hi+=q
    a,b=l*lo/(S*n),l*hi/(S*n)
    x=zeit(float(t),flug)
    assert a<x<b and b-a<Q(11,100000)
    assert abs(x-zeit(float(t),flug,512))<1e-11
    return dict(Tempo=str(t),Gruppe='Flug' if flug else 'Zeiger',
                Untergrenze=str(a),Obergrenze=str(b),Simpson=round(x,12))

def fall(L,c,e,d,v):
    if L:
        w,n=sqrt(c*c-1/8),sqrt(v*v-31/32)
        eta=-.75-w*((-13/16-e)/c+zeit(c,True))
        D=-63/64-n*((-1-d)/v+zeit(v,False))
        assert -.073<eta<=e and 1/8<n<7/32
    else:
        w,n,eta,D=c,v,e,d
    a,b,t=((x-eta)/w for x in (5/32,17/32,3/4))
    assert 1/16<a<b<11/16 and b<t<1
    assert -.25*w-.125+eta<-17/64 and -.125+eta>-13/64
    B=-4-D-n*t
    P=-4*n
    E=c*c/2+2*v*v+(0 if L else 2)
    out=w*w/2+P*P/8+2
    assert abs(out-E)<1e-13
    # Nur die vier Messwerte, keine Eingabedaten.
    T=.75-w*t
    N=-P/4
    DD=-4-B-N*t
    if L:
        C,V=sqrt(w*w+1/8),sqrt(N*N+31/32)
        ee=C*((T+.75)/w+zeit(C,True))-13/16
        dd=V*((DD+63/64)/N+zeit(V,False))-1
    else:
        C,ee,dd,V=w,T,DD,N
    err=max(abs(c-C),abs(e-ee),abs(d-dd),abs(v-V))
    assert err<1e-12
    return (c,e,d,v,w,eta,N,DD,a,b,t,B,P,E,out,C,ee,dd,V)

def run():
    bounds=schranken()
    rows=['Variante;c;epsilon;delta;v;w;eta;nu;d;Eintritt;Austritt;Leser;b;p_b;E_ein;E_aus_ohne_Last;c_alt;epsilon_alt;delta_alt;v_alt']
    tests=[]
    for L,name in [(False,'R+'),(True,'L')]:
        div=(128,256,256,512) if L else (32,64,32,4)
        if L:
            for i in range(-4,5):
                tests.extend((einschluss(1+Q(i,div[0]),True),einschluss(1+Q(i,div[3]),False)))
        for i,j,k,m in product(range(-4,5),repeat=4):
            v=1+m/div[3] if L else (m+1)/4
            r=fall(L,1+i/div[0],j/div[1],k/div[2],v)
            rows.append(name+';'+';'.join('%.11f'%(0 if abs(x)<5e-12 else x) for x in r))
    assert len(rows)==2*9**4+1
    return dict(Schranken=bounds,Stufenzeiten=tests,Proben_je_Variante=9**4,
                Lesefehler_unter='1e-12',Bilanzfehler_unter='1e-13'),('\n'.join(rows)+'\n').encode()

