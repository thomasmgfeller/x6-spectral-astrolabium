# SPDX-License-Identifier: Apache-2.0
"""Unbegrenzte Wiederholung, Summenschranke und Fehlergegenproben.
Die Rechnungen verwenden mit #592–594 dieselben normierten Rampen.
"""
from fractions import Fraction as Q
import beweis as B
import vertrag
from itertools import product

E=Q(1,16384)
N=4096

def budget():
    # Nichtlinearer Rest über der Box max(|gamma|,r)<=e bei |s|<=e.
    # Skalierung um t<=1: Die linearen Teile von D,P,Q sind <=t mal
    # Boxschranke. L0 beeinflusst keinen Ableitungsterm. Für den Rest
    # t*Z ist der lineare Anteil homogen, der inhomogene höchstens
    # t² mal so gross und der Nenner wird grösser. Die Einschliessung
    # der Vollbox skaliert somit auch bei t=0 (dann exakt freie Uhr).
    full=B.passage(E,E,E,N)
    rest=[Q(k,B.S)/E for k in B.passage(E,E,E,N,True)]
    X=list(zip(*B.spalten(N)[1]))
    dt=Q(251,1000)
    assert (Q(1,4)+E)/(1-E)<dt
    assert full['L_innen']<Q(1,4000)
    # Jede Komponente gegen |gamma| und r getrennt. L0+s = -gamma*Delta.
    faktoren=[]
    for j,(row,z) in enumerate(zip(X,rest,strict=True)):
        a,b,c=(i.radius() for i in row)
        faktoren.append((b+z+(dt if j==3 else 0),a*(1+dt)+c+z))
    D,p,q,L=faktoren
    a=Q(1,4)+full['L_innen']
    def plus(x,y,k=1):
        return tuple(i+k*j for i,j in zip(x,y,strict=True))
    f=plus(L,p,a)
    d=plus(plus(D,L),q,a)
    ordnung={'p':p,'q':q,'f_minus_s':f,'d_minus_s':d}
    box=[(Q(115,100),17),(Q(19,100),17),(Q(80,100),7),(Q(76,100),10)]
    for row,lim in zip(ordnung.values(),box,strict=True):
        assert all(a<b for a,b in zip(row,lim,strict=True))
    pp,qq,ff,dd=box
    archiv=plus(dd,qq,Q(37,4))
    schalter=plus(ff,pp,3)
    assert archiv[0]<5 and archiv[1]<168
    assert schalter[0]<5 and schalter[1]<=58 and pp[0]<5 and pp[1]<=17
    # Eingangsbox für #592, Massen und Kräfte im Archiv, termingerechte Drehung.
    assert full['Eintrittsfehler']<Q(1,12)-Q(1,16)
    assert full['Austrittsfehler']<Q(1228,10**6)<Q(1,112)
    assert full['Kraft_s']<Q(1,20) and full['Kraft_b']<40
    assert Q(1,2)+(Q(3,16)-E)/(1+E/5)>Q(19,28)
    assert max(full['phi']+5*full['p']/4,full['d']+5*full['q']/4)<Q(1,64)
    assert full['L_innen']<Q(1,64)
    # Flat 2 bis H=3/4, z=1/2 wechselt zwischen konstanten Zweigen.
    assert Q(7,8)*Q(47,64)-Q(1,8)-Q(71,1000)>Q(7,16)
    assert Q(9,8)*Q(65,64)-Q(1,8)+Q(1,16)<Q(9,8)
    # Abseits des engen Budgets für die fünf Zeugen aus #594.
    # |s|<=.01 und |gamma|<=.002. Während des Kontakts z<9/8.
    w=Q(501,500)
    assert Q(1,2)+(Q(1,4)+Q(1,100))/(2-w)<Q(77,100)
    assert Q(9,8)*Q(77,100)-Q(1,16)<Q(9,8)
    assert 2*Q(127,100)**2<Q(9,5)**2
    assert 4*(7400*w*w*Q(9,5)+140*w*Q(71,50))*E<Q(10,3)
    assert 4*70*w*Q(71,50)*E<Q(1,40) and 44000*w*E*E<Q(1,5000)
    # Auch bei den Gegenproben darf die ursprüngliche Reserve bei 1/256 liegen.
    R=Q(1,256)
    assert 4*(7400*w*w*Q(9,5)+140*w*Q(71,50))*R<213
    assert 4*70*w*Q(71,50)*R<2 and 44000*w*R*R<1
    assert 70*Q(9,5)*R<Q(1,2)
    # Summenbeispiel als rationale Identität 1/i − 1/(i+1).
    for j in (1,2,3,10,1000,10**12):
        assert E/(168*j*(j+1))==E/168*(Q(1,j)-Q(1,j+1))
    return dict(e=str(E),Zellen=N,Rest_pro_E=[B.dez(x) for x in rest],
                Koeffizienten_gamma_und_r={k:[B.dez(x) for x in row] for k,row in ordnung.items()},
                Archiv=[str(x) for x in archiv],Schalter=[str(x) for x in schalter],
                Summenfaktor=168,Summenbeispiel='r_i=e/(168 i (i+1))',
                Schranken_e={k:B.dez(v) for k,v in full.items()})

def korrelation():
    # Die Drehung mit halbem Tangensprofil hat die Abschlusswerte 3/5,4/5.
    # Alle Werte beziehen sich auf die freie Extrapolation zu T=1/2.
    t=Q(1,2)
    c,s=(1-t*t)/(1+t*t),2*t/(1+t*t)
    assert (c,s)==(Q(3,5),Q(4,5)) and c*c+s*s==1
    n=0
    for x,y,dl,dm in product((-E,Q(0),E),repeat=4):
        l,m=3*x/4+dl,3*y/4+dm
        if max(abs(l),abs(m))>E:continue
        u,v=c*x-s*l,c*y-s*m
        w,r=s*x+c*l,s*y+c*m
        assert (u,v)==(-s*dl,-s*dm)
        assert (w,r)==(5*x/4+c*dl,5*y/4+c*dm)
        assert c*u+s*w==x and c*v+s*r==y
        assert -s*u+c*w==l and -s*v+c*r==m
        assert 2*v*v+2*r*r==2*y*y+2*m*m
        n+=1
    assert 4*(1+Q(3,4)**2)==4*Q(5,4)**2
    return dict(Faelle=n,cos=str(c),sin=str(s),Formfaktor='25/16')

def rang():
    # Auf n vollen Paaren und einer unabhängigen Richtung auf jedem
    # Zusatzpaar hat die eingeschränkte Zweiform Nullität n. Ihr Kern
    # liegt im symplektischen Orthogonalraum der Bildtangenten.
    t=[]
    for n in (1,2,3,8,1024):
        for extra in (0,1,2):
            d=(2+extra)*n
            null=n if extra==1 else 0
            minimum=(d+null)//2
            assert 2*minimum==d+null and minimum==(1+int(extra>0))*n
            if extra and n>1:assert minimum>n+1
            t.append(dict(N=n,Zusatzdimension_je_Einsatz=extra,Dimension=d,
                          Nullitaet=null,Paare_noetig=minimum,
                          Paare_mit_einem_Restarchiv=n+1))
    return t

def run():
    # Der laufende Eingang wird beim zweiten Tausch mit den gleichen
    # Randdaten wie die laufende Referenz in #593 an den Schalter gegeben.
    referenz=vertrag.nachweis()
    assert Q(referenz['Schranken']['Austrittsfehler'])<Q(772,100000)
    return dict(Geparkt=budget(),Idealer_Zulauf=vertrag.kontraktion(),
                Laufend=referenz,Korrelation=korrelation(),Rang=rang())
