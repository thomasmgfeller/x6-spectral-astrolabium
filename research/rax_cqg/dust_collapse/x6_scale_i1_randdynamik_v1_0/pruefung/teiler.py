# SPDX-License-Identifier: Apache-2.0
"""I1.11. Überprüft die Phasenraumdrehung, die offene Reaktion und den Vorwärtsversuch."""
from pathlib import Path
import sys
from fractions import Fraction as Q
from itertools import product
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT/'ref')]
from antwortkanal import graph,sk,U
from versuch import raster,anfang,wachse,pruefe
from starre import zeiten
L=Q(1,2**20)
D=(-1,Q(-1,128),0,Q(1,128),1)
def matrix():
    def mul(m,n):return tuple(tuple(sk(a,b)for b in zip(*n))for a in m)
    def tr(m):return tuple(zip(*m))
    def mal(k,m):return tuple(tuple(k*x for x in a)for a in m)
    I=tuple(tuple(int(i==j)for j in range(4))for i in range(4))
    # Reihenfolge q1,q2,p1,p2. J erzeugt die Oszillatordrehung, K die Modendrehung.
    J=((0,0,1,0),(0,0,0,1),(-1,0,0,0),(0,-1,0,0))
    K=((0,-1,0,0),(1,0,0,0),(0,0,0,-1),(0,0,1,0))
    assert mul(J,J)==mul(K,K)==mal(-1,I)
    assert mul(J,K)==mul(K,J)
    assert tr(K)==mal(-1,K) and tr(J)==mal(-1,J)
    # M = sqrt(2) R = I+K. R ist die Endabbildung nach einer Periode bei g/omega = 1/8.
    M=tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(I,K))
    assert mul(tr(M),M)==mal(2,I)
    assert mul(mul(tr(M),J),M)==mal(2,J)
    assert M==((1,-1,0,0),(1,1,0,0),(0,0,1,-1),(0,0,1,1))
    print('PASS | Generatoren kommutieren. Drehung orthogonal und symplektisch.')
def neu(n):
    P,sp,Z=graph(n)
    u=zeiten(n)
    assert all((u[n-1]-u[i]).l>Q('1.9') for i in Z if i in u)
    assert Z-set(u)<={0,1,2}
    assert u[n-1].l>4
    # Alle Kandidaten werden ausschliesslich aus dem Kalibriersignal gewählt.
    a={p:sum(c[i]for i in U)for p,c in sp.items()}
    ziel=a[Z]
    richtig=[p for p,r in a.items() if r==ziel]
    assert richtig==[Z]
    return richtig[0],sp[richtig[0]]
def lauf():
    matrix()
    test={n:neu(n)for n in (25,26)}
    anzahl=gesamt=0
    for k,info in enumerate(raster()):
        n=(51+info[3])//2
        feld,antwort=anfang(info,[15,3,16,19])
        past,f,signale=wachse(*info,seed=11100+k)
        assert all(f[i]==feld[i] for i in feld)
        Z,c=test[n]
        # Keine Wahl vor dem Anlegen beider Aufzeichnungen.
        order=list(past)
        for j in range(23,n-1):
            assert {3,19}<past[j] and j in Z and max(order.index(i) for i in (3,19))<order.index(j)<order.index('T')
        assert past['T']==Z
        t,w=f['T']
        assert w==L and t-max(f[i][0]for i in Z)>Q('1.9')
        C=sum(c)
        assert C==(-27 if n==25 else -4)
        def pi(v,weight):
            return -weight*sum(c[i]*(v-f[i][0]) for i in Z)
        alt=pruefe(info,past,f,None)
        anzahl+=1; nr=sum(map(len,alt)); gesamt+=nr
        p=pi(t,w)
        # Ein Beispiel einer eingangsunabhängigen normierten Verteilung.
        gew=(Q(1,10),Q(2,10),Q(4,10),Q(2,10),Q(1,10))
        assert sum(gew)==1
        for d in D:
            pa,pb=pi(t-d,w/2),pi(t+d,w/2)
            aux=-w*C*d
            assert 2*pa==p-aux and 2*pb==p+aux
            assert (pa**2+pb**2)/(w/2)==(p**2+aux**2)/w
            assert w*((t-d)**2+(t+d)**2)/2==w*(t*t+d*d)
            # Vollständige Neuauswertung der F- und J-Reste.
            r=pruefe(info,{**past,'T':Z},f,d)
            assert r==alt
            anzahl+=1;gesamt+=sum(map(len,r))
    assert (anzahl,gesamt)==(1008,34272)
    print('PASS | 168 Eingaben. 168 Einzelabschlüsse und 840 Teilungen. 34 272 Gleichungsprüfungen.')
    print('PASS | Alle Reste unverändert. Offene Randimpulse stimmen. Kein Lauf verworfen.')
if __name__=='__main__':lauf()
