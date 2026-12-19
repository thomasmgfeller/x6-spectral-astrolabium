# SPDX-License-Identifier: Apache-2.0
"""Zusatzversuche mit einem neuen Quellenapparat. Keine Aussage über alle Steller."""
from itertools import permutations
from fractions import Fraction as Q
import kompensation as c

def kopie(root):
    # Alle q_i liegen zwischen 18 und z. Keine weiteren Vorgänger von z
    # ausserhalb der alten abgeschlossenen Vergangenheit von 18 und den q_i.
    model,data=c.read(root/'Modell.json',c.MODELL)
    for n in (25,26):
        I,past,fut=c.order(model,n)
        assert [len((past[18]|{18}) & fut[i]) for i in (0,1,2)]==[7,4,3]
    assert set(data)=={'G','H'} and len(data['G'])==12 and len(data['H'])==64
    pairs=list(permutations(range(4),2))
    orders=[]
    for code in range(1<<len(pairs)):
        E={p for i,p in enumerate(pairs) if (code>>i)&1}
        if all((i,l) in E for i,j in E for k,l in E if j==k):
            b=tuple(c.BETA[sum(p==i for p,j in E)] for i in range(4))
            orders.append((sorted(E),b))
    assert len(orders)==219
    delta=Q(5,10**7*2**21)
    Ds=[]
    for group,tab in sorted(data.items()):
        for k,tau in sorted(tab.items()):
            t=list(map(Q,tau))
            assert len(t)==4 and t[1]==t[2]
            for E,b in orders:
                if any(t[j]+delta<=t[i]-delta for i,j in E):
                    continue
                A=sum(b)
                B=sum(i*j for i,j in zip(t,b))
                C=19+sum(i*i*j for i,j in zip(t,b))
                eB=delta*sum(map(abs,b))
                eC=delta*sum((2*abs(i)+delta)*abs(j) for i,j in zip(t,b))
                D=B*B-A*C
                sep=abs(D)-eB*(2*abs(B)+eB)-abs(A)*eC
                assert sep>Q(6361,1000)
                Ds.append((sep,group,k,E,b))
    assert len(Ds)==4180
    m,g,k,E,b=min(Ds)
    return dict(Ordnungen=len(orders),Zeilen=76,Paare=76*len(orders),
                offen_nach_Zeitordnung=len(Ds),D_Abstand_unten=str(m),
                Zeuge=[g,k,E,b],Zulaessige=0)

def entwurf():
    # Speziell neu gesetzte Quelle, s^2=152/89. Nur Koeffizienten von s
    # werden gespeichert, die gemeinsame Verschiebung ist separat.
    r=Q(152,89)
    K=2**21
    w=Q(1,2**30)
    b=c.BETA[:4]
    v=[Q(1),Q(2),Q(3),Q(31,8)]
    T=6
    assert T*T>v[-1]**2*r and v==sorted(set(v))
    p=[w*a*x for a,x in zip(b,v)]
    assert sum(p)==0 and all(0 < y*y*r < Q(1,10**14) for y in p)
    assert sum(a*x for a,x in zip(b,v))==0
    assert 19+r*sum(a*x*x for a,x in zip(b,v))==0
    assert sum(b)==0
    # t_q - t_18 = T - v*s, tau=T - l*s, pi=p*s
    l=[x+y/K for x,y in zip(v,p)]
    assert l[1]!=l[2] and T*T>max(l)**2*r and l==sorted(set(l))
    for i in range(4):
        assert l[i]-v[i]==(p[i]+sum(p))/K and w*b[i]*v[i]==p[i]
        assert v[i]==l[i]/(1+w*b[i]/K)
    den=[1+w*a/K for a in b]
    assert min(den)>0
    C=[a*a/u for a,u in zip(b,den)]
    m0,m1,m2=[sum(z*x**j for z,x in zip(C,v)) for j in (0,1,2)]
    Gy=sum(a/u for a,u in zip(b,den))
    Gw=-m1/K
    Fy=2*sum(a*x/u for a,x,u in zip(b,v,den))
    Fw=-2*r*m2/K
    det=Gy*Fw-r*Gw*Fy
    assert Gy==-w*m0/K and Fy==2*w*Gw
    assert det==2*w*r*(m0*m2-m1*m1)/K**2 and det>0
    # Vor z verlangt das identische Gerät pi=0. Der unveränderte
    # q-Zustand erfüllt die Reaktionsgleichungen nach z dann nicht.
    assert all(p)
    return dict(s_Quadrat=str(r),w=str(w),K=K,T=T,Abstand_durch_s=list(map(str,v)),
                Pi_durch_s=list(map(str,p)),T_minus_Tau_durch_s=list(map(str,l)),
                Determinante=str(det),Rueckwirkung_18='0',
                Aenderung_der_vier_Impulse_erforderlich=True)
