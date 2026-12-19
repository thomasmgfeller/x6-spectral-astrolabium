# SPDX-License-Identifier: Apache-2.0
"""Rationale Schranken, Profilidentitäten und Sollwerte."""
from fractions import Fraction as Q
from math import isqrt
import json
import mechanik,profil

def enc(x):
    return (json.dumps(x,indent=2,ensure_ascii=False,default=str)+'\n').encode()

def bounds(old):
    src=json.loads((old/'daten/Grenzen.json').read_bytes())
    assert src['Anschlussfaelle']==832 and src['Grundenergie']=='292/25'
    assert all(0<Q(lo)<=Q(hi)<Q(1,400) for lo,hi in src['c1_Intervalle'].values())
    assert set(src['c1_Intervalle'])=={'1/64','1/32'}
    R=Q(11,5)
    gp=Q(35,16)
    assert Q(420**2,5**5)<8**2
    assert 2*gp**2+16<26
    k0=Q(401,400)
    mu=Q(1,16)
    assert 8*Q(1,2)**2==32*Q(1,2)**4==2
    speed=1-2*gp*Q(1,2)/4
    assert speed==Q(29,64)
    assert gp*(1+R)==7
    schur=Q(1,2)+(2*gp)**2/256+Q(49,192)+(gp*k0)**2/64
    assert schur<Q('0.906')
    Mmin=R**2/2*(1-(2*gp)**2/128)
    mismatch=26*R/256
    assert Mmin>Q('2.05') and mismatch<Q('0.224')
    reserve=3*Mmin-2*k0**2-2*k0*mismatch
    assert reserve>Q('3.71')
    E=Q(src['Grundenergie'])+2
    assert E==Q(342,25)
    for i in range(57):profil.check(Q(i,56))
    return dict(Kombinationen=832,Profilstellen=57,Transformationsproben=171,
        Grundenergie=E,r_Strich_mindestens=speed,Schur_hoechstens=schur,
        M_mindestens=Mmin,Abstand_X_2c_hoechstens=mismatch,
        DeltaU_mindestens=reserve,Betriebsbudget='1/2')

def sqrt_bounds(q):
    scale=10**26
    k=isqrt(int(q*scale**2))
    assert Q(k,scale)**2<=q<Q(k+1,scale)**2
    return Q(k,scale),Q(k+1,scale)

def delay(H):
    a,b=sqrt_bounds(Q(2))
    lo,hi=sqrt_bounds(2*H)
    # log(1+sqrt(2)) = 2 atanh(sqrt(2)-1)
    def partial(x):
        return 2*sum(x**(2*i+1)/(2*i+1) for i in range(32))
    x=b-1
    low=(a+partial(a-1))/hi
    high=(b+partial(x)+2*x**65/(65*(1-x*x)))/lo
    den=10**10
    L=int(low*den)
    U=int(high*den)+1
    assert L+1==U
    return [Q(L,den),Q(U,den)]

def timings():
    table=[]
    for P in (Q(1,128),Q(1,16),Q(1,2)):
        for v in (Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)):
            h=profil.g(v)
            W=(1-h)**2+h**2
            H=8*P*P*W
            assert 4*P**2<=H<=8*P**2
            assert 2*H/5+3*H/5==H
            table.append(dict(s=2+v,P=P,h=h,H=H,Dauer_Intervall=delay(H)))
    assert Q('103.886')<table[2]['Dauer_Intervall'][0]<Q('103.887')
    assert Q('73.458')<table[4]['Dauer_Intervall'][0]<Q('73.459')
    return table

def controls():
    # At the midpoint the old channel has K=32 eta. In both new versions
    # x has no derivative in a core direction at the permitted impulse.
    out=[]
    for eta in (Q(1,64),Q(1,32)):
        for v in (Q(0),Q(1,4),Q(1,2),Q(3,4),Q(1)):
            h=profil.g(v)
            chi=h+profil.g(v,2)/256
            K=128*eta*h*(1-chi)
            if v==Q(1,2):assert K==32*eta
            if v in (0,1):assert K==0
            else:assert K>0
            out.append(dict(eta=eta,s=2+v,K_585=K,K_A=0,K_B_Ersttreffer=0))
    # Very late hit, then a forbidden hit at mid-reconnection.
    for trigger in (True,False):
        assert mechanik.impulse(Q(3),Q(1,128),trigger)==16
    P=Q(1,128)
    k=profil.g(Q(1,2))
    assert k==Q(1,2) and 16*k*P==Q(1,16)
    # Work can be negative for a weak positive impulse on a moving contact.
    v=Q(1,2)
    w=Q(1,65536)
    a=profil.g(v,1)*Q(1,500)
    work=-a*w+(4+a**2/8)*w*w
    assert work<0
    return dict(Vergleich=out,Spaeter_Treffer=dict(s=3,P=P,Sprung_x_Strich=16*P),
          Unerlaubter_Folgestoss=dict(L=k,P=P,Sprung_c_Strich=16*k*P),
          Negative_Arbeit_Testwert=dict(c1=Q(1,500),P=w,s=Q(5,2),Arbeit=work))

def compute(old):
    return {k+'.json':enc(value) for k,value in [
        ('Grenzen',bounds(old)),('Schaltzeiten',timings()),
        ('Kontrollen',controls()),('Variation',mechanik.run())]}
