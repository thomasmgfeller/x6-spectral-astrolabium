# SPDX-License-Identifier: Apache-2.0
"""Rationale Rechnungen zur Abschirmung des Kanals 18. Keine externe Bibliothek."""
from fractions import Fraction as Q
from math import factorial
from itertools import product
from pathlib import Path
import json

ETA = (Q(1,64), Q(1,32))
M = Q(1,16)
m = Q(1,64)
BASE = Q(73,25)
R = Q(11,5)
A = Q(1,400)
def enc(x):
    return (json.dumps(x, ensure_ascii=False, indent=2, default=str)+'\n').encode()

def g(x,k=0):
    if x < 0 or x > 1:
        return Q(int(x>1 and k==0))
    return sum(Q(a*factorial(i),factorial(i-k))*x**(i-k)
               for i,a in enumerate([35,-84,70,-20],4))

def primitive(x):
    assert 0<=x<=1
    return sum(Q(a,i+1)*x**(i+1) for i,a in enumerate([35,-84,70,-20],4))

def wall(y):
    return 2*max(abs(y)-1,Q(0))**4

def bounds(path):
    data=lambda name: json.loads((path/'daten'/(name+'.json')).read_text('utf8'))
    geom=data('Kette')
    reg=data('Register')
    assert Q(reg['Schalter']['Gesamt'])==BASE and len(reg['Schalter']['Verlauf'])==87
    assert geom['Boxen']==52
    branches={i for i,v in geom['Varianten'].items() if i!='z1' and v['S2'] and v['Wurzel']}
    assert set(reg['Kapazitaet'])==branches and len(branches)==4
    assert all({(Q(x['eta1']),Q(x['eta2'])) for x in v['Lastpaare']}==
               set(product(ETA,repeat=2)) for v in reg['Kapazitaet'].values())
    f=list(map(Q,geom['Varianten']['z1']['d']))
    assert 0<f[0]<=f[1] and max(ETA)*f[1]/2 < A
    assert all(Q(du)==2*Q(eta)*Q(e) and Q(work)==2*Q(e)**2
        for eta,e,work,du in data('Variation')['Querstoerungen'])
    assert len(data('Variation')['Querstoerungen'])==4
    slope=Q(35,16)
    # Three disjoint regions for rho: first ramp, transfer, otherwise zero.
    rho=max(slope*R/2,slope*(A+4))
    theta=Q(1,2)+rho*rho/192
    Mmin=R**2/2*(1-slope**2/128)
    Umin=3*Mmin-6-16*A-6*A*A
    assert Mmin>Q('2.329') and theta<Q('0.9') and Umin>Q('0.94')
    assert primitive(Q(1))==Q(1,2)
    assert 8*Q(1,2)**2==wall(Q(2))==2
    assert A+32*Q(1,128)<1
    assert 8*Q(1,128)**2==wall(Q(9,8))==Q(1,2048)
    assert 16*Q(1,128)==Q(1,8)
    return dict(Anschlussfaelle=52*4*4,Adressen=sorted(branches),
        c1_Intervalle={str(a):[a*fi/2 for fi in f] for a in ETA},
        Grundenergie=4*BASE,Mehrbedarf=3*BASE,Stoerenergie_bis=2,
        M_mindestens=Mmin,Schur_hoechstens=theta,DeltaU_mindestens=Umin,
        Impuls_absolut_bis='1/2',kleiner_Test='1/128',
        Frei_bis_s3_bis='1/128',kleiner_Test_Energie='1/2048')

def transform(H,c,y,d):
    return H*c+(1-H)**2*y-H*d, H*y+(1-H)*d

def inverse(H,c,x,b):
    det=(1-H)**3+H**2
    assert det>=Q(1,8)
    return ((1-H)*(x-H*c)+H*b)/det, (-H*(x-H*c)+(1-H)**2*b)/det

def test_coordinates():
    # Check the coordinate inverse and the coefficient of the old velocity.
    tests=0
    for step,c,y,d in product(range(65),(Q(1,6),-A),(Q(2),Q(-3,7)),(Q(0),Q(-1,9))):
        s=Q(step,16)
        G,H=g(s),g(s-2)
        Gp,Hp=g(s,1),g(s-2,1)
        x,b=transform(H,c,y,d)
        assert inverse(H,c,x,b)==(y,d)
        u,dc,nu,dd=Q(5,7),Q(2,9),Q(-3,11),Q(1,10)
        dy=nu+(1-G)*dc+Gp*c*u
        dx=H*dc+(1-H)**2*dy-H*dd+Hp*u*(c-2*(1-H)*y-d)
        r=H+(1-H)**2*(1-G)
        rho=(1-H)**2*Gp*c+Hp*(c-2*(1-H)*y-d)
        assert dx==r*dc+(1-H)**2*nu-H*dd+rho*u
        assert r*r+(1-H)**4+H**2<=2
        tests+=1
    return tests

def pulse(P,v):
    # Inside the holding window. y below is measured relative to c1.
    G=g(v)
    vel=16*P*G
    Y=16*P*primitive(v)
    f=P*g(v,1)
    assert M*(16*P*g(v,1))==f
    assert M*vel**2/2==8*P**2*G**2
    assert f*vel==16*P**2*G*g(v,1)
    return Y,vel

def tracks():
    checks=0
    rows=[]
    # G' is symmetric. The primitive of G at 1 is 1/2.
    for P in (Q(-1,128),Q(0),Q(1,128)):
        for j in range(33):
            v=Q(j,32)
            H,Hp=g(v),g(v,1)
            assert g(1-v)==1-H and g(1-v,1)==Hp and Hp==140*v**3*(1-v)**3
            assert g(v,2)==420*v**2*(1-v)**2*(1-2*v)
            Y0,V0=pulse(P,v)
            disp=16*P*(Q(1,2)+v)
            e=(1-H)**2*disp
            b=H*disp
            edot=(1-H)**2*16*P-2*(1-H)*Hp*disp
            for c1 in (A,-A):
                # Two rational surrogates, no substitution for a physical root.
                c=H*c1
                assert Hp*c1-(1-H)*Hp*c1-Hp*c==0
                c=(1-H)*c1
                x0,b0=transform(H,c,c1,0)
                x1,b1=transform(H,c,c1+disp,0)
                assert x0==c and x1-x0==e and b1-b0==b
                assert abs(c1+disp)<1 and wall(c1+disp)==0
                assert M*(16*P)**2/2==8*P**2
                if j==32:
                    assert e==edot==0 and b1==c1+24*P
                checks+=1
            if j%4==0 and P>0:
                rows.append(dict(s=1+v,Abweichung_x=Y0,Abweichung_b=Q(0),
                                 Energie_y=M*V0**2/2))
                if j:
                    rows.append(dict(s=2+v,Abweichung_x=e,Abweichung_b=b,Energie_y=8*P**2))
    rows.sort(key=lambda r:r['s'])
    assert len(rows)==17 and rows[8]['Abweichung_x']==Q(1,16)
    assert rows[12]['Abweichung_x']==Q(1,32) and rows[-1]['Abweichung_b']==Q(3,16)
    return dict(Analytische_Stichproben=checks,Koordinatenproben=test_coordinates(),
                Kraftprofil='P g-prime(s-1)',P='1/128',Verlauf=rows)

def controls():
    cases=[]
    # D F1 = 0. On the transfer leg DX_18 = -(1-chi)*eta.
    for eta,P in product(ETA,(Q(-1,128),Q(1,128))):
        eps=Q(1,1000)
        old=2*eta*eps
        H=g(Q(1,2))
        chi=H+g(Q(1,2),2)/256
        assert H==chi==Q(1,2)
        dv=H*P/M
        late=8*eta*(1-chi)*dv
        assert late==32*eta*P!=0
        # Comparison with the always-coupled difference channel.
        dc=P/M
        de=P/M
        assert M*(dc**2+de**2)/2==16*P**2
        assert 8*eta*dc==128*eta*P
        assert M*de**2/2==8*P**2
        cases.append(dict(eta=eta,Impuls=P,D_U_582_bei_plus_1_1000=old,
                          Anfangssteigung_Daueranschluss=8*eta*dc,
                          Anfangssteigung_Fenster=0,Anfangssteigung_bei_5_2=late))
    # A position-only error in B can be prepared by a zero-net pulse.
    e=Q(1,1000)
    assert e*Q(35,128)<Q(1,128)
    return dict(Gegenproben=cases,Lagetest=dict(epsilon=e,
        alte_Federarbeit=2*e**2,Spitze_B=e**2*Q(35,16)**2/32,Netto_B=0))

def compute(old):
    return {'Grenzen.json':enc(bounds(old)), 'Uebergabe.json':enc(tracks()),
            'Gegenproben.json':enc(controls())}
