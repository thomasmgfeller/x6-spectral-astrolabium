# SPDX-License-Identifier: Apache-2.0
"""Gegenprüfung an den Originalmatrizen, python3 -IBS rang.py [Paketwurzel].

P=diag(p)>0. Der Effekt von X ist P^(-1/2) X P^(-1/2). Kongruenz erhält
Rang und Positivität. Im idealen Einphotonenmodell trägt jede einzeln
destruktiv ausgelesene Mode einen Effekt vom Rang höchstens eins bei.
Bei deterministischer Gruppierung braucht man pro Ergebnis mindestens
dessen Rang an Moden. Spektralzerlegung und Stapeln der Zeilen liefern
die Isometrie mit dieser Gesamtzahl, da alle Effekte zusammen I ergeben.

Selbst zwei beliebig gekoppelte binäre Marginalen helfen hier nicht.
Bei Rang(A)=1 ist der gemeinsame Ausgang (ja,nein) gleich uA, 0<=u<=1.
Die anderen drei sind (1-u)A, B-A+uA, P-B-uA. Für u=0 gilt die verschachtelte
Rangsumme. Bei Nullphase erzwingt der Einsvektor u=0. Sonst sind B-A und
P-B positiv definit. u=1 scheitert bereits am Eintrag 00 von P-B-A. Bei
0<u<1 erfordern die vier Ausgänge somit mindestens 1+1+3+2=7 Moden.
Den zweiten Gleichheitsfall findet man über die affine Determinante
von P-B-uA. Bei inneren Punkten des zulässigen Intervalls braucht man 8.

Mit klassischer Zufallszuordnung reichen vier Moden. A erhält eine Mode.
Auf dem Träger von N=P-A diagonalisiert man N^(-1/2)(B-A)N^(-1/2),
benutzt die bis zu drei Eigenrichtungen nach Rückskalierung für N und
ihre Eigenwerte als Akzeptanzchancen für B-A. Bei nur drei Moden wäre
die Isometrie unitär, die beiden normierten Effekte müssten kommutieren.

Dies gilt für eine feste Messung auf dem ganzen dreidimensionalen Raum.
Einzelne Wahrscheinlichkeiten eines Zustands, umschaltbare Messungen,
verdeckte Moden, Verluste oder nachgeschaltete Wiederverwendung bedürfen
einer eigenen Ressourcenrechnung. Der Test rekonstruiert keine Dynamik.
"""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from itertools import combinations, product
import json
import sys

if not __debug__:
    raise SystemExit("Ohne Optimierung starten.")
ROOT=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
BASE=ROOT/'modell'
I=range(3)
Z=(Q(0),Q(0))

def add(*xs):
    return tuple(map(sum,zip(*xs))) if xs else Z

def mul(a,b):
    (x,y),(v,w)=a,b
    return x*v-y*w,x*w+y*v

def scale(x,u):
    return x[0]*u,x[1]*u

def mat(f):
    return [[f(i,j) for j in I] for i in I]

def diff(X,Y,u=1):
    return mat(lambda i,j:add(X[i][j],scale(Y[i][j],-u)))

def read(X):
    return mat(lambda i,j:(Q(X[i][j]['re']),Q(X[i][j]['im'])))

def determinant(X):
    d=[X[i][i][0] for i in I]
    a,b,c=X[1][2],X[2][0],X[0][1]
    return (d[0]*d[1]*d[2]+2*mul(mul(a,b),c)[0]
            -sum(z*(x*x+y*y) for z,(x,y) in zip(d,(a,b,c))))

def rang(X):
    """Alle sieben Hauptminoren als Brüche. Hermitesche Matrizen der Grösse 3."""
    assert all(X[i][j]==(X[j][i][0],-X[j][i][1]) for i,j in product(I,repeat=2))
    d=[X[i][i][0] for i in I]
    z=[d[i]*d[j]-sum(t*t for t in X[i][j]) for i,j in combinations(I,2)]
    h=determinant(X)
    assert min(*d,*z,h)>=0
    return 3 if h else 2 if any(z) else int(any(d))

sets=[tuple(i for i in I if b&(1<<i)) for b in range(8)]
def D(X,S=I,T=I):
    return add(*(X[i][j] for i,j in product(S,T)))

def audit(row):
    p=list(map(Q,row['past_event_probabilities_before_readout']))
    assert min(p)>0 and sum(p)==1
    P=mat(lambda i,j:(p[i],Q(0)) if i==j else Z)
    by={r['readout']:r for r in row['readouts']}
    A,B=(read(by[tag]['success_atoms']) for tag in ('all_numbers','number_channels'))
    N,C,H=diff(P,A),diff(P,B),diff(B,A)
    for tag,X,Y in [('all_numbers',A,N),('number_channels',B,C)]:
        assert read(by[tag]['complement_atoms'])==Y
        for key,M in [('success',X),('complement',Y)]:
            info=by[tag][key+'_audit']
            v=Q(info['total_mass'])
            assert D(M)==(v,0) and v==sum(M[i][i][0] for i in I)+2*sum(M[i][j][0] for i,j in combinations(I,2))
            assert bool(info['medium_decoherent'])==all(M[i][j]==Z for i,j in combinations(I,2))
            if v:
                assert read(info['normalized_atoms'])==mat(lambda i,j:scale(M[i][j],1/v))
            else:
                assert info['normalized_atoms'] is None
    for S,T in product(sets,repeat=2):
        # Alle komplexen Kreuzterme einschliesslich überlappender Teilmengen.
        assert add(D(A,S,T),D(H,S,T))==D(B,S,T)
        assert add(D(B,S,T),D(C,S,T))==(sum(p[i] for i in set(S)&set(T)),0)
    def ab(X,Y,i,j):
        return add(*(scale(mul(X[i][k],Y[k][j]),1/p[k]) for k in I))
    kommutiert=all(ab(A,B,i,j)==ab(B,A,i,j) for i,j in product(I,repeat=2))
    r=[rang(M) for M in (A,N,B,C,H)]
    a,n,b,c,h=r
    alpha=row['alpha']
    g,d=row['phase_indices']
    null=(g,d)==(0,0)
    assert kommutiert==null and r==([1,2,3,2,2] if null else [1,3,3,3,3])
    assert diff(C,A)[0][0][0]<0
    if null:
        assert D(C)==D(H)==Z and D(A)==(1,0)
    else:
        det=determinant(C)
        u=det/(det-determinant(diff(C,A)))
        assert 0<u<1 and rang(diff(C,A,u))==2 and rang(diff(H,A,-u))==3
    def encoded(X):
        return mat(lambda i,j:list(map(str,X[i][j])))
    return dict(alpha=alpha,kg=g,kd=d,p=list(map(str,p)),A=encoded(A),B=encoded(B),
                P_A=str(D(A)[0]),P_B=str(D(B)[0]),P_middle=str(D(H)[0]),
                ranks_A_PA_B_PB_BA=r,ports_A_B_joint_random=[a+n,b+c,a+h+c,3 if kommutiert else 4])

def main():
    raw=(BASE/'original/event_functionals.json').read_bytes()
    assert sha256(raw).hexdigest()=='d1bb1b4af9aedb4992a3db5250661b3d2cacd3439b757fe6f3a837fe1b3d1bd2'
    cases=[audit(x) for x in json.loads(raw)['cases']]
    assert len(cases)==len({(r['alpha'],r['kg'],r['kd']) for r in cases})==12
    assert cases==json.loads((BASE/'Soll.json').read_bytes())
    print('PASS | 12 Originalfälle und Soll.json | 420 Hauptminoren | 12 Kommutatortests.')
    print('PASS | 768 Ereignispaare mit Kreuztermen | A, B, gemeinsam, mit Zufallszuordnung.')
    print('Nullphase 3 5 5 3 | sonst 4 6 7 4 | freie deterministische Marginalen ebenfalls 5 bzw. 7.')

if __name__=='__main__':
    main()
