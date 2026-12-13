"""Koeffizientenvergleich der fünf Uhrzeilen vor jeder Intervallschätzung."""
from collections import defaultdict
from fractions import Fraction as F
from modell import ZERO, DEVICE

EPS=F(1,10**11)
A={17:1,20:1,21:1,22:1,19:3}
def compare(rel,edges):
    weights=lambda i:A.get(i,0)
    def cleaned(table):
        return {k:v for k,v in table.items() if v}
    raw=defaultdict(F)
    def gap(row,w,j,i,k):
        row[w,j]+=k
        row[w,i]-=k
    for (i,j),k in edges.items():
        if j not in ZERO:
            gap(raw,j,j,i,k*(weights(i)-weights(j)))
    rhs=defaultdict(F)
    for i in (17,20):
        for j,k in [(7,16),(8,-8)]:
            gap(rhs,j,j,i,k)
        gap(rhs,18,18,i,1-EPS if i==17 else 1)
    for i,m in [(22,1),(19,3)]:
        for j,k in [(7,1),(8,-9),(9,16),(10,-8)]:
            gap(rhs,j,j,i,m*k)
    for j,k in [(1,-8),(2,16),(15,-9),(16,1)]:
        rhs[19,j]+=3*k
    for j,k in [(2,-8),(15,16),(16,-9),(19,1)]:
        rhs[21,j]+=k
    gap(rhs,21,21,19,3)
    assert cleaned(raw)==cleaned(rhs)
    expected16={0:-8,1:16,2:-9,15:1-EPS}
    expected19={1:-8,2:16,15:-9,16:1}
    for j,expected in ((16,expected16),(19,expected19)):
        assert {i:v for (i,b),v in edges.items() if b==j}==expected
    required={(0,16),(16,7),(2,15),(15,16),(16,19),(19,7),
              (17,18),(20,18),(17,22),(20,22),(22,21),(19,21)}
    assert required<=rel
    hasse=sorted((i,j) for i,j in rel if not any((i,k) in rel and (k,j) in rel for k in range(23)))
    sensor=[(i,j) for i,j in hasse if 22 in (i,j)]
    assert sensor==[(1,22),(17,22),(20,22),(22,7),(22,21)]
    return {'Hasse_Links':len(hasse),'Sondenlinks':sensor,
            'Beitrag_zur_Bilanz_pro_Zusatzkoeffizient':[
                {'Link':[i,j],'Faktor_von_wj_DeltaY':0 if j in ZERO else weights(i)-weights(j)}
                for i,j in sensor],
            'Anzahl_nichtverschwindender_Monome':len(cleaned(raw))}
