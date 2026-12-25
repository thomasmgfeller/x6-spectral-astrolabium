#!/usr/bin/env python3
"""Gegenproben zum vorgeschlagenen reinen Ordnungsmodell, 25.12.2026.
Python >=3.10, keine Pakete, kein Internet. Aufruf python3 X6_SCALE_Ordnungsprobe.py
Basis https://github.com/thomasmgfeller/x6-spectral-astrolabium
Commit 41a80711225001fc3fcaef4713e744079c5bf102, research/rax_cqg/dust_collapse/
* x6_scale_i1_40_v1_0/pruefung/a36/ (Hasse-Kanten aus dem dort referenzierten
  system, Endpunkte aus Lauf.txt, feste Werte und Schranken aus test.py).
* x6_scale_n1_n6_v1_0/pruefung/n6/ (sechs Profile, Kantenprüfsummen und
  Endanzeigen aus praeparieren.py für n=16 und 32).
* N5: eigene Zählung nach der Definition in n5/Herleitung.md ohne Feldselektion.
Das Programm verwendet Prüfwerte, beweist die I1.36-Intervalle nicht erneut
und modelliert keine neue Gravitationsdynamik.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, combinations
from hashlib import sha256
from math import sqrt
import json
if not __debug__:
    raise SystemExit('Bitte ohne -O starten.')

# Extrakt der direkten Kanten, einschliesslich der je zwei Hilfsenden.
LINKS = {'25': [[0, 1], [0, 17], [0, 20], [1, 2], [1, 22], [2, 3], [2, 15], [2, 25], [2, 26], [3, 4],
        [3, 5], [3, 6], [4, 11], [4, 13], [4, 23], [5, 11], [5, 13], [5, 23], [6, 12], [6, 13],
        [6, 23], [7, 8], [8, 9], [9, 10], [11, 12], [12, 14], [13, 14], [14, 7], [15, 16], [16, 18],
        [16, 19], [17, 18], [17, 22], [17, 25], [18, 7], [19, 7], [19, 21], [20, 18], [20, 22],
        [20, 26], [21, 23], [22, 7], [22, 21], [23, 24]],
 '26': [[0, 1], [0, 17], [0, 20], [1, 2], [1, 22], [2, 3], [2, 15], [2, 26], [2, 27], [3, 4],
        [3, 5], [3, 6], [4, 11], [4, 13], [4, 23], [4, 24], [5, 11], [5, 13], [5, 23], [5, 24],
        [6, 12], [6, 13], [6, 23], [6, 24], [7, 8], [8, 9], [9, 10], [11, 12], [12, 14], [13, 14],
        [14, 7], [15, 16], [16, 18], [16, 19], [17, 18], [17, 22], [17, 26], [18, 7], [19, 7],
        [19, 21], [20, 18], [20, 22], [20, 27], [21, 23], [21, 24], [22, 7], [22, 21], [23, 25],
        [24, 25]]}

def closure(n,edges):
    a=[set() for i in range(n)]
    for i,j in edges:
        a[i].add(j)
    for k in range(n):
        for y in a:
            if k in y:
                y.update(a[k])
    assert all(i not in a[i] for i in range(n))
    return {(i,j) for i,row in enumerate(a) for j in row}

def benchmark():
    ends={25:(4885666722782259446,4885751439379189580),
          26:(4087952254319317011,4088037990338753634)}
    for key,raw in LINKS.items():
        n=int(key)
        V=range(n+2)
        E=set(map(tuple,raw))
        C=closure(n+2,E)
        assert len(C)=={25:198,26:213}[n]
        past=[{i for i,j in C if j==k} for k in V]
        fut=[{j for i,j in C if i==k} for k in V]
        assert E=={(i,j) for i,j in C if not fut[i]&past[j]}
        def chain(S):
            return all((i,j) in C or (j,i) in C for i,j in combinations(S,2))
        assert past[3]==past[15]=={0,1,2} and chain(past[3])
        assert F(196609,65536)<F(19,6)-F(32,2**21)
        four={i for i in V if len(past[i])==4 and chain(past[i])}
        marked={j for i,j in E if j in four and sum(x==i for x,y in E)==1}
        assert four=={4,5,6,16} and marked=={16}
        def swap(d):
            return {(d.get(i,i),d.get(j,j)) for i,j in C}
        assert swap({17:20,20:17,n:n+1,n+1:n})==C
        if n==26:
            assert swap({23:24,24:23})==C
        assert {i for i,j in E if j==16}=={15}
        P=set(V)-{15,17,20,22}
        assert {i for i in past[16]&P if not (fut[i]&past[16]&P)}=={2}
        # Jeder feste Schätzer hat einen Fehler >= halber Zielabstand.
        low,high=ends[n]
        err=F(high-low,2*10**20)
        assert err>F(1,10**11)
        print(f'N{n} + 2 | {len(E)} Links, {len(C)} Paare | 16 eindeutig | Mindestfehler w16 (untere Schranke gerundet) {float(err):.12g}')
    # N5, stationärer k=1-Zweig mit derselben Ordnung, u=1/8.
    x=(sqrt(161)-9)/8
    def w(m):
        return (9*m*(2-x)-(1-x)/8)/(9+8*x)
    assert 0<w(.01)<w(.25)<1
    print('N5 k=1, w4 für m=0.01 und 0.25',w(.01),w(.25))

def radial():
    # Profilparameter A und b, exakter Vergleich mit den Originalanzeigen
    # an der Spur n. Bei A=0 existiert keine materielle Oberfläche.
    profiles=[(0,0),(1,0),(F(112859,32768),F(46955,131072)),
              (F(106349,32768),F(118147,262144)),(F(29419,8192),F(119617,262144)),
              (F(125843,32768),F(111337,262144))]
    ticks=[171798691840,167935354934,165422334143,165835326601,165537497912,165236999145]
    digests={16:'6226da88d17e2abdaed9327693cfde2f3f73211ce85a33eab11874d3303103fc',
             32:'e2fa50b25bb4dab67aec14d9a7db1446f1303cb1bfabb2e9589054314b950f35'}
    for n in (16,32):
        count=9*(n+13)
        E={(i,i+1) for i in range(count) if i%9!=8}
        for track in range(n+12):
            for k in (0,1):
                j=9*track+k
                E.update({(j,j+16),(j+9,j+7)})
        assert sha256(json.dumps(sorted(E)).encode()).hexdigest()==digests[n]
        def mirror(i):
            return 9*(n+12-i//9)+i%9
        assert {(mirror(i),mirror(j)) for i,j in E}==E and mirror(9*n)==9*12
        assert mirror(9*n)!=9*n
        C=closure(count,E)
        # Jede gesetzte Kante ist eine Überdeckung der vollen Ordnung.
        succ=[set() for i in range(count)]
        for i,j in C:
            succ[i].add(j)
        assert all(not any(j in succ[k] for k in succ[i]) for i,j in E)
        for (A,b),z in zip(profiles,ticks,strict=True):
            # Bei R0=10 und tau=1 ergibt sich X=2M=3A/2*(1/3-b/5).
            X=F(3,2)*A*(F(1,3)-F(b,5))
            def below(u):
                r=F(u,2**34)
                rem=1000-r**3-F(9,4)*X
                return rem>=0 and rem**2>=9*r**3*X
            assert below(z) and not below(z+1)
        print(f'N6 n={n} | {count} Orte, {len(E)} Links, {len(C)} vergleichbare Paare | Spiegelung {n} -> 12')
    # Gleicher Graph und dieselbe markierte Randspur bei den fünf positiven Fällen.
    hi=max(ticks[1:]); lo=min(ticks[1:])+1
    lower=F(hi**2-lo**2,hi**2+lo**2)
    print('N6 Mindestfehler Fläche in %',float(lower*100),'(mindestens ein positiver Fall)')
    assert lower>F(16,1000)

def n5_measure():
    # N5 als drei unmarkierte Ordnungsformen. Bei beliebigen Nummerierungen
    # bzw. natürlichen Nummerierungen werden identische Relationen nur einmal gezählt.
    lookup={}
    exact={}
    for k in (1,2,3):
        edges={(0,i) for i in (1,2,3)}|{(i,4) for i in range(1,k+1)}
        edges|={(4,5),(5,6)}|{(i,6) for i in range(k+1,4)}
        C=closure(7,edges)
        assert len(edges)==8 and 21-len(C)==9-2*k
        h=[1]*7
        for j in range(7):
            h[j]=1+max((h[i] for i,z in C if z==j),default=0)
        assert max(h)==5
        labeled=set()
        natural=set()
        extensions=0
        for p in permutations(range(7)):
            image=frozenset((p[i],p[j]) for i,j in C)
            labeled.add(image)
            if all(i<j for i,j in image):
                natural.add(image)
                extensions+=1
        exact[k]=(len(labeled),extensions,len(natural))
        for rel in natural:
            past=tuple(sum(1<<i for i,t in rel if t==j) for j in range(7))
            assert past not in lookup
            lookup[past]=k
        print(f'N5 k={k} | Höhe 5 | beliebige Beschriftungen, lineare Erweiterungen, natürliche Beschriftungen',exact[k])
    assert exact=={1:(2520,20,10),2:(2520,10,5),3:(840,6,1)}
    # Unabhängige Kontrolle durch alle 2^21 möglichen Vorwärtskantenauswahlen.
    # In transitiver Perkolation p=1/2 sind diese gleich wahrscheinlich.
    counts=Counter()
    def grow(past):
        j=len(past)
        if j==7:
            counts[lookup.get(past,0)]+=1
            return
        for raw in range(1<<j):
            cover=raw
            x=raw
            while x:
                b=x&(-x)
                cover|=past[b.bit_length()-1]
                x-=b
            grow(past+(cover,))
    grow(())
    assert sum(counts.values())==2**21
    assert all(counts[k]==exact[k][2]*2**(12+2*k-8) for k in (1,2,3))
    print('Alle Vorwärtsauswahlen',sum(counts.values()),'davon k=1,2,3',*[counts[k] for k in (1,2,3)])
    for p in (F(1,4),F(1,2)):
        ratio=10*(1-p)**4
        print('Unmarkierte N5-Formen ohne feste Geburtsrollen, p =',p,'P(k=1)/P(k=3) =',ratio)
    print('Bei festem Geburtspräfix 0,1,2,3 und festen Rollen 4,5,6 hingegen 3*(1-p)^4.')


def growth_probe():
    """Nachträglicher Kontrollversuch. Keine X6-Flächen- oder Zeitgleichung.
    L zählt eingehende Überdeckungen beim jeweils nächsten neuen Element.
    Bei p=1/2 sind alle 2^(7+8+9) rohen Auswahlen gleich gewichtet.
    """
    from functools import lru_cache
    @lru_cache(None)
    def choices(past):
        counts=Counter()
        for raw in range(1<<len(past)):
            older=0
            for j,bits in enumerate(past):
                if raw>>j&1:
                    older|=bits
            # Alle gewählten Eltern unterhalb eines weiteren gewählten
            # Elements sind nach der transitiven Reduktion keine Links.
            counts[(raw|older,(raw&~older).bit_count())]+=1
        return counts
    def expand(past,history,weight):
        for (ancestors,links),ways in choices(past).items():
            h=history+(links,)
            if len(h)==3:
                joint[h]+=weight*ways
            else:
                expand(past+(ancestors,),h,weight*ways)
    # Zweite Rechnung nur für den Mittelwert, ohne Pfadzählung.
    # Ein altes Element mit d strikten Nachfolgern hat mit Wahrscheinlichkeit
    # q^(d+1) keinen neuen Nachfolger. Sonst erhöht sich d um eins.
    def gain(d,steps,p):
        q=1-p
        if steps==0:
            return p*q**d
        stay=q**(d+1)
        return stay*gain(d,steps-1,p)+(1-stay)*gain(d+1,steps-1,p)
    for k in (1,3):
        edges={(0,i) for i in (1,2,3)}|{(i,4) for i in range(1,k+1)}
        edges|={(4,5),(5,6)}|{(i,6) for i in range(1,4)}
        order=closure(7,edges)
        old=tuple(sum(1<<i for i,t in order if t==j) for j in range(7))
        joint=Counter()
        expand(old,(),1)
        B=2**24
        assert sum(joint.values())==B
        links=[F(sum(h[t]*weight for h,weight in joint.items()),B) for t in range(3)]
        successors=[sum(i==j for i,_ in order) for j in range(7)]
        check=[sum(gain(d,t,F(1,2)) for d in successors)+
               sum(gain(0,j,F(1,2)) for j in range(t)) for t in range(3)]
        assert links==check
        d2=links[0]-2*links[1]+links[2]
        assert links[0]<links[1]<links[2] and (d2<0)==(k==3)
        falling=sum(w for (a,b,c),w in joint.items() if a>b>c>0)
        zero=sum(w for (a,b,c),w in joint.items() if a==0)
        assert zero==B//128
        print('Wachstumsprobe k =',k,'exakte Mittelwerte',*links)
        print('Mittelwerte dezimal',list(map(float,links)),'zweite Differenz',float(d2))
        print('L1>L2>L3>0',falling,'von',B,'| P(L1=0)',F(zero,B))

if __name__=='__main__':
    benchmark()
    radial()
    n5_measure()
    growth_probe()
