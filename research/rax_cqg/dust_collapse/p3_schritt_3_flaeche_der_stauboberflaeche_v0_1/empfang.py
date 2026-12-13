"""Zusatzversuch: zwei leere zukünftige Empfänger am maximalen N23-Ereignis 21."""
from fractions import Fraction as F

def plus(a,b):return a[0]+b[0],a[1]+b[1]
def minus(a,b):return a[0]-b[1],a[1]-b[0]
def mal(a,k):
    v=(a[0]*k,a[1]*k)
    return min(v),max(v)

def auswerten(n22,n23):
    old=set(map(tuple,n22['relation']))|{(i,22) for i in n23['Vergangenheit_22']}|{(22,j) for j in n23['Zukunft_22']}
    past={i for i,j in old if j==21}|{21}
    assert not any(i==21 for i,j in old)
    neu=old|{(i,j) for i in past for j in (23,24)}
    assert all((i,k) in neu and i!=k for i,j in neu for l,k in neu if j==l)
    def k(g,i,j):
        return (1,-9,16,-8,0)[min(4,sum((i,v) in g and (v,j) in g for v in range(25)))]
    assert all(k(old,i,j)==k(neu,i,j) for i,j in old)
    assert [(i,j) for i,j in neu if i>=23]==[]
    coeff={i:k(neu,i,23) for i in sorted(past)}
    assert coeff[21]==1 and all(k(neu,i,24)==val for i,val in coeff.items())
    cases={}
    for side,v in n23['Randpraeparationen'].items():
        for variant in ('Zwei_Links_Nennpunkt','Zwei_Links_Parameterrechteck'):
            row=v[variant]
            y=[tuple(map(F,ab)) for ab in row['rohe_Uhren']]
            x=F(9,16)
            neuzeit=plus(mal(y[3],1-x),mal(y[7],x))
            grenzen={i:minus(neuzeit,y[i]) for i in past}
            assert min(l for l,h in grenzen.values())>0
            d=(F(19),F(19))
            for i,(l,h) in grenzen.items():
                d=plus(d,mal((l*l,h*h),coeff[i]))
            assert d[0]>0
            cases[side+'/'+variant]=dict(D_beider_Empfaenger=list(map(str,d)),kleinster_Abstand_unten=str(min(l for l,h in grenzen.values())))
    return dict(Ereignisse=25,Relationen=len(neu),Vergangenheit_je_Empfaenger=sorted(past),
                normierte_Empfangsuhr='9/16',aktive_Koeffizienten={str(i):v for i,v in coeff.items() if v},
                Schrittgleichung_21_bei_positiver_Besetzung='w23*(Y23-Y21)+w24*(Y24-Y21)',
                neue_Uhrbilanzen_bei_Nullgewicht='0',Faelle=cases)
