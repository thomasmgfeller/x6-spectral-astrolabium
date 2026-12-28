# SPDX-License-Identifier: Apache-2.0
"""N232, N235–236: Partnerwahl im zusätzlichen Nachrichtenmodell."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, product
from math import factorial

def free(E, M):
    used = {i for pair in M for i in pair}
    assert len(used) == 2*len(M)
    return tuple((i,j) for i,j in E if i not in used and j not in used)

def choices(E, mode):
    nbr = {}
    for i,j in E:
        nbr.setdefault(i,set()).add(j)
        nbr.setdefault(j,set()).add(i)
    allowed = {}
    for i in sorted(nbr):
        options = nbr[i]
        if mode != 'U':
            d = min(len(nbr[j]) for j in options)
            options = {j for j in options if len(nbr[j]) == d}
            if mode == 'D' and len(options)>1:
                options = {None}
        allowed[i] = sorted(options)
    return allowed

@lru_cache(None)
def one(E, mode):
    # Alle Kombinationen lokaler Wahlen, inklusive Abwarten und Zyklen.
    A = choices(E,mode)
    counts = Counter()
    for a in product(*A.values()):
        pick = dict(zip(A,a))
        M = tuple((i,j) for i,j in E if pick[i]==j and pick[j]==i)
        counts[M] += 1
    return counts

@lru_cache(None)
def finish(E,mode):
    # Verteilung der beendeten Matchings und Zeit bis Ende oder Stillstand.
    # Schlüssel None entspricht einem dauerhaft blockierten Restgraphen.
    if not E:
        return {():F(1)},F(0)
    cnt = one(E,mode)
    leave = sum(cnt.values())-cnt[()]
    if leave==0:
        assert mode=='D'
        return {None:F(1)},F(0)
    out = Counter()
    T = F(sum(cnt.values()),leave)
    for M,n in cnt.items():
        if not M: continue
        p = F(n,leave)
        final,t = finish(free(E,M),mode)
        for N,q in final.items():
            out[None if N is None else tuple(sorted(M+N))] += p*q
        T += p*t
    assert sum(out.values())==1
    return dict(out),T

def summary(E,n,mode):
    law,t = finish(E,mode)
    full = sum((q for k,q in law.items() if k is not None and 2*len(k)==n),F(0))
    blocked = law.get(None,F(0))
    return full,1-full-blocked,blocked,t

def cut(E,n,mode,k):
    # Endzustände bleiben absorbierend. Keine Konditionierung auf Abschluss.
    states = {(E,n):F(1)}
    for _ in range(k):
        new = Counter()
        for (G,left),q in states.items():
            dist = one(G,mode)
            for M,t in dist.items():
                new[free(G,M),left-2*len(M)] += q*F(t,sum(dist.values()))
        states = new
    full = states.get(((),0),F(0))
    running = sum((q for (G,left),q in states.items() if G),F(0))
    assert sum(states.values())==1
    return full,1-full-running,running

def K(n): return tuple(combinations(range(n),2))
def P(n): return tuple((i,i+1) for i in range(n-1))

# K_n: Zahl ungeordneter Matchings mit k Kanten.
def size(n,k): return factorial(n)//(2**k*factorial(k)*factorial(n-2*k))
def counts_k(n):
    # Absteigend von der Zahl der Wahlen mit k ausgezeichneten Paaren
    # die Überzählung der grösseren Ergebnisse abziehen.
    from math import comb
    counts = {}
    for k in range(n//2,-1,-1):
        counts[k] = size(n,k)*(n-1)**(n-2*k)-sum(comb(j,k)*a for j,a in counts.items())
    assert min(counts.values())>=0 and sum(counts.values())==(n-1)**n
    return counts

print('N232 K6 U | 0, 1, 2, 3 gegenseitige Paare')
g=K(6)
c=Counter()
for M,f in one(g,'U').items():
    c[len(M)] += f
assert counts_k(6)==dict(c)
print([c[i] for i in range(4)])
assert finish(g,'U')==finish(g,'H')
assert len(finish(g,'U')[0])==15 and set(finish(g,'U')[0].values())=={F(1,15)}
assert summary(g,6,'D')[2]==1
print('K6 Endverteilung U und H | 15 mal 1/15')
print('N235 K_n | n, Vollerfolg, mittlere Rundenzahl U und H')
T={0:F(0),1:F(0)}
for n in range(2,19):
    a=counts_k(n)
    T[n]=(sum(a.values())+sum(f*T[n-2*k] for k,f in a.items() if k))/(sum(a.values())-a[0])
    print(n,int(n%2==0),T[n])
    if n<=6: assert T[n]==finish(K(n),'U')[1]

# Zwei hohe und vier niedrigere Grade. Die beiden hohen sind unverknüpft.
G=tuple(e for e in K(6) if e not in ((0,5),(1,3),(1,4),(2,3),(2,4)))
assert summary(G,6,'H')==summary(G,6,'D')==(0,1,0,1)
assert summary(G,6,'U')[0]>0
print('Abschluss | Graph, Modus, Vollerfolg, unvollständig, blockiert, E[Runden bis Terminalklasse]')
for name,n,E in [('K6',6,g),('G6',6,G)]+[('P'+str(j),j,P(j)) for j in range(4,11)]:
    for mode in ('D','U','H'):
        print(name,mode,*summary(E,n,mode))
        if name.startswith('P') and n%2==0 and mode=='D':
            assert summary(E,n,mode)[0]==1
print('Frist | Graph, U, Runden, Vollerfolg, unvollständig beendet, aktiv')
for name,n,E in [('K6',6,g),('G6',6,G),('P6',6,P(6))]:
    for k in (1,2,3,6):
        print(name,'U',k,*cut(E,n,'U',k))

# Unabhängige Verarbeitung derselben Rundenwahl für jedes P6-Profil.
# Alle positiven Paarzertifikate inkl. einfacher Wiederholung.
def book(order):
    busy=set()
    result=set()
    for i,j in order:
        if i in busy or j in busy: continue
        busy.update((i,j))
        result.add((i,j))
    return tuple(sorted(result))

number=0
for E in (K(6),P(6),G):
    for mode in ('D','U','H'):
        for M in one(E,mode):
            for order in set(permutations(M+M)):
                assert book(order)==M
                number+=1
print('N236 alle unterschiedlichen Doppelzustellungen je Ergebnis und Modus',number)
# Störung mit unbestätigten statt gegenseitigen Angeboten.
serial=Counter(book(s) for s in permutations(P(4)))
assert serial=={((0,1),(2,3)):4,((1,2),):2}
print('P4 serielle Direktannahme | 4 von 6 vollständig, U synchron 3 von 4')
assert summary(P(4),4,'U')[0]==F(3,4)
# Lokale Sicht nach allen Reihenfolgen der P4-Wahlmeldungen.
# Ein positives Paarzertifikat ist eine eigene Voraussetzung des Modells.
def messages(E,pick):
    return [(i,j,pick[i]==j) for e in E for i,j in (e,e[::-1])]

A = choices(P(4),'U')
seen = 0
for assignment in product(*A.values()):
    pick = dict(zip(A,assignment))
    target = {(i,j) for i,j in P(4) if pick[i]==j and pick[j]==i}
    for order in permutations(messages(P(4),pick)):
        accepted = set()
        pending = Counter(v for edge in P(4) for v in edge)
        for i,j,chosen in order:
            pending[j]-=1
            if chosen and pick[j]==i:
                accepted.add((j,i))
        assert all(x==0 for x in pending.values())
        assert accepted==target.union({(j,i) for i,j in target})
        seen+=1
print('P4 alle Nachrichtenfolgen inkl. Negativantworten',seen)
# Ohne Negativantwort und ohne Zeitgrenze wartet im Vollzyklus jeder.
assert one(K(3),'U')[()]==2
print('K3 ohne Negativantworten | 2 von 8 blockierende Vollzyklen')
# Verzögerte Zustellung bei voreilig wechselnder Wahl.
# Zwei Wahllisten werden gegen denselben, veralteten freien Graphen erzeugt.
def mutual(E,pick):
    return tuple((i,j) for i,j in E if pick[i]==j and pick[j]==i)
chain=P(3)
a=mutual(chain,[1,0,1])
b=mutual(chain,[1,2,1])
assert a==((0,1),) and b==((1,2),)
assert len(a+b)==2 and book(a+b)==a and book(b+a)==b
assert mutual(free(chain,a),[1,2,1])==()
print('P3 falscher Freigabewechsel',a+b,'gesperrt',a)
print('PASS N232 N235 N236')
