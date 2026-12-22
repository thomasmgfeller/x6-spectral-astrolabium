# SPDX-License-Identifier: Apache-2.0
"""I1.8 · Inverse Endverknüpfung bei unveränderten inneren Feldern.
Rationale Nachweise ohne Diskretisierung der Gewichte oder Endzeiten.
"""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
from collections import Counter
from itertools import combinations_with_replacement
from functools import cache
import sys
ROOT=Path(__file__).resolve().parent
if not __debug__: raise SystemExit('Bitte ohne -O aufrufen.')
sys.path.insert(0,str(ROOT/'ref'))
from teilung import alt,spalten,RATEN
from wachstum import TAU,A,S
from intervalle import I
from unveraendert import feld

# Toleranz für normierte Differenzen in den Reaktionszeilen pro Anteil.
K=Q(1,50)
W=Q(1,2**20)
R=Q('7e-21')
def nah(x,rad):
    return x+I(-rad,rad)
def norm(x):return max(abs(x.l),abs(x.h))
def aussen(x):return x.l>0 or x.h<0

@cache
def zeiten(n):
    # Aussengerundete gemeinsame Hüllen, einschliesslich der exakten I1.6-Lösung.
    s=2*n-51
    h={}
    for m in 'LBU':
        v=feld(m,s)
        for i in (3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,21,22,23,24,n-1):
            p=v['t'+str(i)]
            d=sum(abs(a)for k,a in p.items() if k)+Q('6e-20')
            x=nah(I(p[0]),d).raster(10**6)
            if i in h:x=I(min(h[i].l,x.l),max(h[i].h,x.h))
            h[i]=x
        assert v['t4']==v['t5']==v['t6']
        if n==26:assert v['t23']==v['t24']
    assert (h[n-1]-h[23]).l>Q('1.9')
    assert (h[23]-h[21]).l>Q('1.22')
    assert (h[23]-h[6]).l>Q('2.5')
    assert (h[23]-h[18]).l>Q('1.4')
    assert (h[23]-h[11]).l>Q('1.7')
    return h

@cache
def daten(n):
    e=alt(n)
    P={i:frozenset(a for a,k in e if k==i)for i in range(n)}
    assert all(P[i]<P[j]for i,j in e)
    I0=[frozenset()]
    for j in sorted(range(n-1),key=lambda i:len(P[i])):
        I0.extend([x|{j}for x in I0 if P[j]<=x])
    assert len(I0)==len(set(I0))=={25:452,26:488}[n]
    C=frozenset(range(23,n-1))
    assert all(P[j]==P[23] for j in C)
    assert {k for i,k in e if i==21}==C|{n-1}
    assert all({k for i,k in e if i==j}=={n-1} for j in C)
    def col(x):
        return tuple((1,-9,16,-8,0)[min(4,sum(i in P[j] for j in x))]
                     if i in x else 0 for i in range(n-1))
    sp={x:col(x) for x in I0}
    for x,c in sp.items():
        assert all(c[j]==int(j in x) for j in C)
        assert c[21]==((1,-9,16)[len(x&C)] if 21 in x else 0)
    out={j:col(P[j]) for j in (8,9,10)}
    for i in (4,5,6,21,*C): assert all(not a[i] for a in out.values())
    for i in (11,16,17): assert tuple(a[i]for a in out.values())==(-8,0,0)
    for i in (18,19,22): assert tuple(a[i]for a in out.values())==(-9,16,-8)
    target=P[n-1]
    assert target==P[23]|C|({11,13} if n==26 else set())
    assert (sp[target][4],sp[target][6])==((-9,-9)if n==25 else(0,-8))
    return C,P,sp,target

def gewichte(t,i,j,k):
    # Nullsumme und verschwindendes erstes Moment. Kein Intervallteiler durch null.
    return {i:I(1),j:(t[k]-t[i])/(t[j]-t[k]),k:(t[i]-t[j])/(t[j]-t[k])}

def mischtest(t,b,a,c):
    # N26. Nur A enthält beide Kinder. B enthält 21, kein Kind.
    # μ ist der Anteil von B. Für jede benutzte Zeile bleibt
    # |alpha+μ beta| <= μ*fehler, 0 < μ < 1.
    hin=I(0,1)
    reihen=[{i:I(1)} for i in (6,4)]
    reihen+=[gewichte(t,11,16,17)]
    for y in reihen:
        alpha=I(0);beta=I(0);fehler=Q()
        for i,v in y.items():
            alpha+=v*(a[i]-b[i])*(t[25]-t[i])
            beta+=v*((c[i]-a[i])*(t[23]-t[i])+15*c[i]*(t[23]-t[21]))
            fehler+=norm(v)*(1+abs(a[i])+17*abs(c[i]))*K
        den=nah(beta,fehler)
        if aussen(alpha+hin*den):return next(iter(y))
        if aussen(den):
            z=-alpha/den
            l=max(z.l,hin.l);h=min(z.h,hin.h)
            if h<=0 or l>=1 or l>h:return next(iter(y))
            hin=I(l,h)
    return 0

def gemeinsam(n,t,C,P,sp,target):
    # Wenn alle Kinder beide Enden erreichen, fixiert ein Kind die mittlere Zeit.
    b=sp[target]
    gruppen=[x for x in sp if C<=x]
    assert len(gruppen)==18
    for i,richtung in ([(4,1)]if n==25 else [(6,1),(4,-1)]):
        assert all(richtung*(sp[x][i]-b[i])>=0 for x in gruppen)
        assert (t[23]-t[i]).l>(1+abs(b[i]))*K
        gruppen=[x for x in gruppen if sp[x][i]==b[i]]
    v=target if n==25 else (target-{13})|{12}
    assert set(gruppen)=={target,target|{18},v,v|{18}}
    if n==26:
        y=gewichte(t,11,16,17)
        assert b[11]==1 and b[16]==b[17]==0
        assert all(sp[x][16]==sp[x][17]==0 and sp[x][11]==(1 if 13 in x else -9)
                   for x in gruppen)
        assert 10*(t[23]-t[11]).l>(1+sum(map(norm,y.values())))*K
        gruppen=[x for x in gruppen if 13 in x]
    y=gewichte(t,18,19,22)
    assert all(sp[x][18]==int(18 in x) and all(sp[x][i]==b[i] for i in (19,22))
               for x in gruppen)
    assert not b[18] and b[19]==b[22]
    assert (t[23]-t[18]).l>(sum(map(norm,y.values()))+
            abs(b[19])*(norm(y[19])+norm(y[22])))*K
    assert [x for x in gruppen if 18 not in x]==[target]
    return set(gruppen)

def kontrolliere(n):
    C,P,sp,target=daten(n)
    b=sp[target]; t=zeiten(n)
    H=t[n-1]-t[23]; d=t[23]-t[21]
    assert H.l>K and (n==25 or 16*(H+d).l>K)
    # Kinder, die ausschliesslich an ein Ende melden. Die beiden N26-Kinder
    # sind zeitgleich. Jeder dort neu auftretende Fluss ist strikt positiv.
    if n==25:
        assert 9*d.l>10*K
    else:
        assert 25*d.l>17*K and 16*d.l>17*K
    rest=gemeinsam(n,t,C,P,sp,target)
    z=Counter(); mix=Counter()
    for x,y in combinations_with_replacement(sp,2):
        X=x&C; Y=y&C
        if X|Y!=C:
            z['Kind fehlt']+=1
        elif X==Y==C:
            if x==y==target:z['identische Eltern']+=1
            elif x in rest and y in rest:z['18']+=1
            elif sp[x][6]!=b[6] or sp[y][6]!=b[6]:
                if n==26:z['6']+=1
                else:
                    assert sp[x][4]!=b[4] or sp[y][4]!=b[4]
                    z['4']+=1
            elif sp[x][4]!=b[4] or sp[y][4]!=b[4]:z['4']+=1
            else:
                assert n==26 and (13 not in x or 13 not in y)
                z['11']+=1
        elif n==25:
            assert sorted([sp[x][21],sp[y][21]]) in ([-9,0],[-9,1])
            z['nur ein Ende']+=1
        elif X!=C and Y!=C:
            assert sp[x][21]==sp[y][21]==-9
            z['Kinder getrennt']+=1
        else:
            a,c=(sp[x],sp[y])if X==C else (sp[y],sp[x])
            assert a[21]==16
            if c[21]==-9:
                assert len(X&Y)==1
                z['nur ein Kind doppelt']+=1
            elif c[21]==0:
                assert not X&Y
                z['zweites Ende ohne 21']+=1
            else:
                assert c[21]==1 and not X&Y
                row=mischtest(t,b,a,c)
                assert row in (6,4,11)
                mix[row]+=1
                z['nur 21 ohne Kinder']+=1
    assert sum(z.values())==len(sp)*(len(sp)+1)//2
    assert z['identische Eltern']==1
    if n==26:assert mix=={6:552,4:80,11:16}
    print('N',n,len(sp),'Ideale,',sum(z.values()),'Paare mit Wiederholung.',dict(z))
    if mix:print('Davon 648 Sonderfälle, getrennt durch',dict(mix))
    return sum(z.values())

def haupt():
    assert sha256((ROOT/'ref'/'SHA256SUMS').read_bytes()).hexdigest()=='01b1481b0be365c0efcab946ad54d348365e1e5126b8a9959992bd5ef7691f5c'
    assert sum(kontrolliere(n) for n in (25,26))==221694
    assert 2*R/(K*W)==Q('7.340032e-13')
    assert K*W/2-R>Q('9.5367e-9')
    print('PASS | 221694 Paare. Bei festen inneren Feldern je Stamm nur die doppelte Referenz.')
    print('Ordnungsverträgliche Endzeiten. Freie Randdaten 8, 9, 10. Normierter Abstand > min(Anteile)/50 bei geänderter Elternwahl.')
if __name__=='__main__':haupt()
