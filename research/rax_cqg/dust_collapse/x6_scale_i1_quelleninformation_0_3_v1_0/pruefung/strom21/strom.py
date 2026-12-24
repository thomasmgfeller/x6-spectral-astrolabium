# SPDX-License-Identifier: Apache-2.0
"""I1.21. Originalfluss, frühe Kompensation und Schnittmomente auf 0<1<2<3."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys
if not __debug__: raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent.parent
REF=ROOT/'ref'
sys.path[:0]=[str(REF/'lokal20'),str(REF.joinpath(*(['ref']*5)))]
from auswahl import S,regel
from frueh import regel as lokal
from monoton import schalte

b=2+Q(32,S)
t=(Q(0),Q(1),b)
amp=Q('1.5e-9')
E=tuple(combinations(range(4),2))
# In dieser Reihenfolge lauten die Koeffizienten 1, -9, 16, 1, -9, 1.
c=dict(zip(E,(1,-9,16,1,-9,1),strict=True))
alpha=b/(b-1)
beta=1/(b-1)
assert S==2**21 and 2<b<3 and 1<alpha<2 and alpha-beta==1

def rang(rows):
    A=[list(map(Q,r)) for r in rows]
    h=0
    for k in range(len(E)):
        j=next((i for i in range(h,len(A)) if A[i][k]),None)
        if j is None:continue
        A[h],A[j]=A[j],A[h]
        A[h]=[x/A[h][k] for x in A[h]]
        for i in range(h+1,len(A)):
            A[i]=[x-A[i][k]*y for x,y in zip(A[i],A[h],strict=True)]
        h+=1
    return h

def skalar(r,g):
    return sum(h*g[e] for e,h in zip(E,r,strict=True))

J=[[int(i==k)-int(j==k) for i,j in E] for k in range(4)]
def mom(k,n):
    return [t[i]**n if i<=k<j else Q() for i,j in E]
def ein(k):
    return [int(k==e)for e in E]
def aktion(z,j):
    T=(*t,z)
    return [(T[v]-T[i]) if v==j else Q() for i,v in E]

def gitter(x,r,y):
    """Divergenzfrei mit g01=x, g03=r und g13=y."""
    return dict(zip(E,(x,-x-r,r,x-y,y,-r-y),strict=True))

def pruefe_rang():
    m1,m2,mq=mom(1,1),mom(2,1),mom(2,2)
    assert rang(J)==3 and rang(J+[mom(k,0) for k in range(3)])==3
    assert rang(J+[m2])==4 and rang(J+[m1,m2])==5
    assert rang(J+[m2,mq])==5 and rang(J+[m1,m2,mq])==6
    assert rang(J+[m2,mq]+[ein((i,3)) for i in range(3)])==5
    assert rang(J+[m1,m2,ein((0,3))])==6
    assert rang(J+[ein(e) for e in ((0,2),(0,3),(1,3))])==6
    for x,r,y in [(Q(1),Q(),Q()),(Q(),Q(1),Q()),(Q(),Q(),Q(1))]:
        g=gitter(x,r,y)
        assert all(skalar(row,g)==0 for row in J)
        assert all(skalar(mom(k,0),g)==0 for k in range(3))
        assert skalar(m1,g)==x and skalar(m2,g)==-b*r-(b-1)*y
        assert skalar(mq,g)==(b+1)*skalar(m2,g)+b*r
        # Linear in z. Zwei verschiedene Einsatzwerte prüfen die Identitäten.
        for z in (Q(3),Q(4)):
            L=[aktion(z,j) for j in (1,2,3)]
            assert [skalar(row,g) for row in L]==[x,skalar(m2,g)-x,-skalar(m2,g)]
            assert rang(J+L)==5
    print('PASS | 6 Relationen, Rang J = 3, mit allen linearen Momenten 5, mit letztem quadratischen Moment 6.')

def pruefe_stamm():
    lo,hi=Q(19,6)-Q(32,S),Q(19,6)+Q(34,S)
    for s in (-1,1):
        e,G,f,w=regel(s)
        assert set((i,j) for (i,j) in G if j<=3)==set(E)
        assert all(G[k]==c[k] for k in E)
        assert all(w[k]==Q(1,8) for k in range(4))
        assert all(i not in f for i in range(4))
        for z in (lo,hi):
            T=(*t,z)
            F={(i,j):G[i,j]*w[j]*(T[j]-T[i]) for i,j in E}
            assert F[0,3]==2*z and sum(F[i,3] for i in range(3))==z+(9-b)/8
            assert min(map(abs,F.values()))>2*amp
    # Die Bänder für A3 werden in I1.20/lokal20/fest.py bewiesen.
    gap=2*(Q('.2069')-Q('.1414'))/(S+1)
    assert gap>Q('6.24e-8')
    # Bekannte Stellung, beide äusseren a. Halbe Spanne des A3.
    for v in ('4.84975e-6','5.10551e-6'):
        assert 4*Q(v)/(S+1)>Q('9.24e-12')
    print('PASS | Original f03 = 2t3. I1.20-Bänder ergeben vor der freien s-Wahl eine Trennung > 6.24e-8.')

def relais(F01,F02):
    """Zusatzmodell. Die Relais lesen nur ihren jeweils eigenen eingehenden Wert."""
    x=F01-Q(c[0,1],8)*t[1]
    y=F02-Q(c[0,2],8)*t[2]
    return { (1,2):Q(), (1,3):x, (2,3):y }

def pruefe_uebertragung():
    total=0
    for s in (-1,1):
        for d in range(21):
            D=1941+Q(7*d,80)
            j2=schalte('L',D,s,0)[2]
            for k in range(-10,11):
                a=amp*k/10
                # 0 sendet drei Zusatzwerte. 1 und 2 kopieren ihren eigenen Rest.
                g={(0,1):-alpha*a,(0,2):beta*a,(0,3):a}
                g.update(relais(t[1]/8+g[0,1],-9*t[2]/8+g[0,2]))
                assert g==gitter(-alpha*a,a,-alpha*a)
                assert skalar(mom(2,1),g)==0 and skalar(mom(1,1),g)==-alpha*a
                assert skalar(mom(2,2),g)==b*a and max(map(abs,g.values()))<=2*amp
                # Die abgetrennten konstanten Anteile sind Zusatzdaten des Modells.
                H=[-Q(c[i,3],8)*t[i]+g[i,3] for i in range(3)]
                r=(9*H[0]+16*H[1]-18)/(9-16*alpha)
                assert r==a==H[0]
                assert lokal(s,j2,r)==lokal(s,j2,a)
                # Bei allen linearen Momenten verschwindet das einzige Eingangssignal an 1.
                hidden=gitter(Q(0),a,-alpha*a)
                assert hidden[0,1]==0 and hidden[1,3]==-alpha*a
                assert skalar(mom(2,2),hidden)==b*a
                assert all(skalar(mom(i,1),hidden)==0 for i in range(3))
                total+=1
    assert total==882
    print('PASS | 882 rationale Zusatzfälle, zwei Zweige. Algebraische Weiterleitung, kein physikalischer Nachweis.')

if __name__=='__main__':
    pruefe_rang()
    pruefe_stamm()
    pruefe_uebertragung()
