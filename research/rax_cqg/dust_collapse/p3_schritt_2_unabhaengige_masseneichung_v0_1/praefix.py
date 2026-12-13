"""Identifizierbarkeit des absoluten Massenfaktors im Präfixtransport aus Schritt 1."""
from fractions import Fraction as F
from quellen.transport_schritt1 import PARENT,TIP,folge,bericht


def pruefen():
    counts={}
    doses=(F(1,4), F(1), F(4))
    for p in (F(1,3),F(2,3)):
        for tip in TIP:
            states=folge(PARENT,tip,p)
            assert sum(states.values())==1
            for (d,e,j,k),prob in states.items():
                clock,signal,end=bericht(PARENT,tip,d,e,j,k)
                signatures=[]
                for mass in doses:
                    # Identischer Kern; positive Gewichte werden allein in die Strombilanz eingesetzt.
                    carrier=tip
                    for node,mark in ((5,j),(6,k)):
                        if mark: carrier=node
                        charge=tuple(mass if i==carrier else 0 for i in range(node+1))
                        assert sum(charge)==mass
                    assert carrier==end
                    signatures.append((d,e,j,k,prob,tuple(clock),tuple(sorted(signal)),
                                       tuple(i for i,x in enumerate(charge) if x>0)))
                assert signatures[0]==signatures[1]==signatures[2]
            counts[str(p)+'/'+str(tip)]=len(states)
    a,b=doses[0],doses[-1]
    best=2*a*b/(a+b);error=(b-a)/(b+a)
    assert best/a-1==1-best/b==error==F(15,17)
    return dict(Historien_je_Parameter_und_Start=counts,positive_Dosen=list(map(str,doses)),
                gemeinsamer_relativ_optimaler_Schaetzwert=str(best),
                kleinster_maximaler_relativer_Fehler_ohne_Amplitudenmessung=str(error))
