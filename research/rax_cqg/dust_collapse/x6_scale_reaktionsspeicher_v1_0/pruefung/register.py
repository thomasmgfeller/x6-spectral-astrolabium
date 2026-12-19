# SPDX-License-Identifier: Apache-2.0
"""Exakte Energiebilanz eines gemeinsamen Registers, Anhang Register.md.
Kein Integrator. Polynomidentitäten, Trennung der Eingänge und Intervallschranken.
"""
from fractions import Fraction as Q
from itertools import product
import rampe

R = Q(11,5)
E0 = R*R/2
ETA = (Q(1,64),Q(1,32))
CHANNELS = ('z2+3,4','z2+3,5','z2+3,6','z2+3,4,5,6')

def dec(v,up=False,places=10):
    q=10**places
    u=-((-v*q)//1) if up else (v*q)//1
    return ('-' if u<0 else '')+str(abs(u)//q)+'.'+str(abs(u)%q).zfill(places)

def pair(x):
    assert x[0]<=x[1]
    return [dec(x[0]),dec(x[1],True)]

def capacity(k):
    cases=k['Varianten']
    assert k['Boxen']==52
    assert cases['z1']['Wurzel'] and cases['z1']['S2']
    assert tuple(key for key in CHANNELS if cases[key]['Wurzel'] and cases[key]['S2'])==CHANNELS
    assert {key for key,v in cases.items() if v['Wurzel'] and v['S2']}==set(CHANNELS)|{'z1'}
    assert all(cases[key]['S2'] is False for key in ('z2+22','z2+3,22','z2+19,22'))
    assert len(cases)==12 and not cases['z2+']['Wurzel']
    A=list(map(Q,cases['z1']['G11']))
    assert list(map(Q,cases['z1']['A']))==[-18,-18]
    out={}
    for key in CHANNELS:
        v=cases[key]
        B,C=[list(map(Q,v[z])) for z in ('G22','G12')]
        assert A[0]*B[0]-max(map(abs,C))**2>0
        D=1-Q(v['A'][0])
        assert v['A'][0]==v['A'][1] and D==(-26 if key==CHANNELS[-1] else -23)
        assert min(7,7+19,7+19+D)>=0
        rows=[]
        for u,w in product(ETA, repeat=2):
            e1=[a*u*u/2 for a in A]
            work=[w*w*b/2+u*w*c for b,c in zip(B,C)]
            e12=[a+h for a,h in zip(e1,work)]
            assert min(e1+e12)>0 and max(e1+e12)<Q('2.41065126')<E0
            assert (work[1]<0 if u>w else work[0]>0)
            rest=[E0-e for e in reversed(e12)]
            assert rest[0]>Q('0.00934874')
            rows.append(dict(eta1=str(u),eta2=str(w),E1=pair(e1),Delta_E=pair(work),
                             E12=pair(e12),E_Ausgleich=pair(rest)))
        if key!=CHANNELS[-1]:
            assert Q(rows[1]['E12'][0])>Q('2.41065084')
            assert Q(rows[2]['Delta_E'][1])<Q('-0.04180248')
        else:
            assert Q(rows[3]['E12'][1])<Q('1.600847')
            assert Q(rows[2]['Delta_E'][1])<Q('-0.1780853')
        out[key]=dict(Delta_D=[19,int(D)],Lastpaare=rows)
    # Alternative R = 2 fail on the second step of the short attachment.
    assert Q(out[CHANNELS[0]]['Lastpaare'][1]['E12'][0])>2
    return out

def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))

def audit():
    # Coordinates in the orthogonal endpoint directions, first endpoint absent
    # on the first leg. g, chi, b and h are exact polynomials.
    trace=[]
    for leg in range(3):
        z=int(leg>0)
        for step in range(29):
            v=Q(step,28)
            g,dg,ddg,dddg=[rampe.g(v,i) for i in range(4)]
            c,dc=g+ddg/256,dg+dddg/256
            b,db=2*c-g,2*dc-dg
            h,dh=c*b,dc*b+c*db
            assert 0<=g<=1 and 0<=c<=1 and 0<=b<=1 and 0<=h<=1
            u=(z*R*(1-g)/2,R*g/2)
            du=(-z*R*dg/2,R*dg/2)
            ddu=(-z*R*ddg/2,R*ddg/2)
            A=(z*R*(1-c),R*c)
            dA=(-z*R*dc,R*dc)
            B=(z*R*(1-b)/2,R*b/2)
            dB=(-z*R*db/2,R*db/2)
            assert all(A[i]==B[i]+u[i] for i in range(2))
            assert all(ddu[i]/64==2*(B[i]-u[i]) for i in range(2))
            E=dot(B,B)+dot(u,u)+dot(du,du)/128
            dE=2*dot(B,dB)+2*dot(u,du)+dot(du,ddu)/64
            assert dE==2*dot(B,dA)==R*R*((1+z)*b-z)*dc
            assert 0<=E<=E0
            H=[(h,Q(0)),(Q(1),Q(0)),(Q(1),h)][leg]
            if leg:
                assert dot(B,B)>=R*R/8
            for j in range(2):
                # X=A+C_j*eta_j*F_j. Cleared denominator when leg > 0.
                if leg==0:
                    C=(Q(0),-c/(2*R) if j==0 else Q(0))
                    assert H[j]/2+2*dot(B,C)==0
                else:
                    num=tuple(-H[j]*a for a in B)
                    assert H[j]*2*dot(B,B)+2*dot(B,num)==0
                    C=tuple(e/(4*dot(B,B)) for e in num)
                if step in (0,28):
                    assert dg==ddg==dc==db==dh==0
                    assert C[step//28]==-H[j]/(2*R) and C[1-step//28]==0
            if step in (0,28):
                assert E==(0 if leg==step==0 else E0)
                assert H==[[(0,0),(1,0)],[(1,0),(1,0)],[(1,0),(1,1)]][leg][step//28]
            trace.append(dict(Stufe=leg+1,s=str(leg+v),Schalterenergie='1/2',
                     Feder_fest=str(dot(u,u)),Feder_gesteuert=str(dot(B,B)),
                     Bewegung=str(dot(du,du)/128),Vorrat=str(E0-E),
                     w1_durch_eta1=str(H[0]),w2_durch_eta2=str(H[1]),Gesamt=str(E0+Q(1,2))))
    # K(eta1) in a separate 2-D plane. Independent of the second choice.
    directions=[]
    for eta in ETA:
        x=32*eta
        v=((1-x*x)/(1+x*x),2*x/(1+x*x))
        dv=(-4*x/(1+x*x)**2,2*(1-x*x)/(1+x*x)**2)
        assert dot(v,v)==1 and dot(v,dv)==0
        directions.append(list(map(str,v)))
    assert directions[0]!=directions[1] and E0==Q(121,50)
    return dict(R=str(R),Gesamt=str(E0+Q(1,2)),Puffer=directions,Verlauf=trace)

def run(k):
    if not __debug__:
        raise RuntimeError('Ohne -O prüfen.')
    return {'Kapazitaet':capacity(k),'Schalter':audit(),'Ruecklesen':decode_test(k)}

def decode_test(k):
    """Echte Rückleseadressen. Werte an z1,z2 dienen als Basis.
    Die Rechnung in Anteilen von f_1,f_2 vermeidet Wurzelrundung.
    """
    v=k['Varianten']
    for name in ('z1',)+CHANNELS:
        ev=v[name]
        A=Q(ev['A'][0])
        b=[Q(u) for u in ev['B']]
        d=[Q(u) for u in ev['d']]
        interval=[-(A*y+x) for y in d for x in b]
        assert min(interval)>6 or max(interval)<-6
        if name=='z1':assert min(interval)>6
        else:assert max(interval)<-6
    lo,hi=ETA
    delta=(hi-lo)/4
    def clip(t):
        return rampe.g(min(Q(1),max(Q(0),t)),0)
    def read(x):
        return lo+(hi-lo)*clip((x-lo-delta)/(2*delta))
    assert read((hi+lo)/2)==(hi+lo)/2
    for a in ETA:
        assert read(a-delta)==read(a+delta)==a
    tests=0
    for a,d in product(ETA,repeat=2):
        x=32*a
        K=((1-x*x)/(1+x*x),2*x/(1+x*x))
        L=(-K[0]+2*K[1])/64
        assert L==a
        for i in range(15):
            t=Q(i,14)
            g=rampe.g(t,0)
            p=clip(2*t-1)
            # Erste Stufe. L auf der leeren Pufferebene ist null.
            a1=a if not p else (1-p)*a+p*read((g*a)/g)
            # Zweite Stufe. Kein Zugriff auf a,d als externe Eingänge.
            a2=read((1-g)*a+g*L)
            # Dritte Stufe. Die z2-Komponente hat keinen Beitrag von f1.
            d3=d if not p else (1-p)*d+p*read((g*d)/g)
            # In der z1-Komponente gilt die Subtraktion für jeden f2-Anteil.
            for r in [Q(0),Q(1),-Q(4,9)]:
                a3=read(g*a+g*d*r-g*d3*r+(1-g)*L)
                assert a1==a2==a3==a and d3==d
                tests+=1
    return dict(Lastpaare=4,Pruefungen=tests,Plateauradius=str(delta),
                Gewicht1_am_Ende='aus z1 nach Abzug des zweiten Anteils',
                Gewicht2_am_Ende='aus z2')
