# SPDX-License-Identifier: Apache-2.0
"""I1.11. Vollständige Antwortprüfung und reduzierter Versuch. Keine Feldwerte."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement
from pathlib import Path
import sys
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'ref'/'ref'/'ref'))
from starre import daten
from entscheidung import FEST

U=(4,5,6,11,13,18)
def sk(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def maxel(p,P):return tuple(sorted(p-frozenset().union(*(P[j] for j in p))))
def graph(n):
    C,P,sp,Z=daten(n)
    assert not any(j>=n-1 for i,j in FEST)
    # Zweite Auswertung über die Intervalle im Stamm.
    for p,c in sp.items():
        a=tuple((1,-9,16,-8,0)[min(4,len({j for j in p if i in P[j]}))]
                if i in p else 0 for i in range(n-1))
        assert a==c and all(P[i]<=p for i in p)
    assert maxel(Z,P)==((23,) if n==25 else (11,13,23,24))
    return P,sp,Z

def kanal(n):
    P,sp,Z=graph(n)
    I=tuple(i for i in range(n-1) if i not in {0,1,2,3,8,9,10,15,17,19,20,22})
    A={p:tuple(c[i] for i in I) for p,c in sp.items()}
    x=A[Z]; z=sk(x,x)
    ok=[]; schweigen=0; rest=[]
    for p,y in A.items():
        m=sk(y,y)
        if m==0:
            schweigen+=1
            continue
        d=z*m-sk(x,y)**2
        # Gram-Determinante als Summe der Quadrate sämtlicher Minoren.
        assert d==sum((x[j]*y[k]-x[k]*y[j])**2 for j,k in combinations(range(len(I)),2))
        if d==0:ok.append(p)
        else:rest.append((Q(d,z*m),maxel(p,P)))
    assert ok==[Z] and schweigen==30
    vor={25:(389,Q(21189,126814),(18,23),-27,53,102378),
         26:(324,Q(1,325),(11,13,18,23,24),-6,1,119316)}
    norm,delta,keys,r,sprung,anz=vor[n]
    assert (z,*min(rest))==(norm,delta,keys)
    print(f'N{n} | {len(sp)} Ideale. {schweigen} stumm, {len(rest)} unpassend, 1 passend. Norm² {z}.')
    print(f'N{n} | Kleinste relative Fehlerleistung {delta}, erreicht bei {keys}.')
    # Separat: Test der Gesamtintensität für einen gemeinsamen Impuls.
    response={p:sum(c[i] for i in U) for p,c in sp.items()}
    assert response[Z]==r
    paar=[]; errors=Counter()
    for a,b in combinations_with_replacement(sp,2):
        e=response[a]**2+response[b]**2-2*r*r
        errors[abs(e)]+=1
        if not e:paar.append((a,b))
    assert paar==[(Z,Z)] and sum(errors.values())==anz
    assert sorted(errors)[:2]==[0,sprung]
    print(f'N{n} | Kollektiver Impuls {r}. 1 von {anz} Paaren. Kleinste Abweichung {sprung}/{2*r*r}.')
    # Kontrollen für den Demonstrator.
    def rwert(par):
        p=frozenset(par).union(*(P[i] for i in par))
        assert maxel(p,P)==par
        return response[p]
    if n==26:
        assert tuple(map(rwert,[(12,23,24),(12,13,23,24),(14,23,24),(23,24)]))==(-17,-8,7,48)
    else:assert rwert((18,23))==-26
    # Ein Gegenbeispiel nur gegen eine schwächere Testregel (keine Stationaritätsaussage).
    assert any(0<e*e<r*r for e in response.values())
    return sp,Z

def minimal(data):
    # Gleiche Auswahl für beide Stämme ohne die wechselnden Hauptorte.
    pool=(4,5,6,7,11,12,13,14,16,18,21)
    antworten=[]; count=0
    for k in range(7):
        for U0 in combinations(pool,k):
            if (4 in U0)!=(5 in U0): continue
            count+=1
            for sp,Z in data:
                s=Counter(sum(c[i] for i in U0)**2 for c in sp.values())
                r=sum(sp[Z][i] for i in U0)**2
                # Eins geordnet genau dann, wenn einzig das Referenz-Diagonalpaar passt.
                if not r or sum(s[x]*s[2*r-x] for x in s)!=1:break
            else:antworten.append(U0)
    assert antworten==[U,(4,5,11,13,18,21)]
    print('PASS | Geprüfte symmetrische Auswahlen bis Grösse sechs',count,'| Minimal',antworten)

if __name__=='__main__':
    minimal([kanal(n)for n in (25,26)])
    print('PASS | Antworttest ohne Vorgabe der frühen Feldwerte oder der zwei neuen Elternmengen.')
