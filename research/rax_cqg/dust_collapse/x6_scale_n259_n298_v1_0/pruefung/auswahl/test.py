# SPDX-License-Identifier: Apache-2.0
"""N294–297. Vollständige kleine Ensembles, statische und gerichtete Kontrollen."""
from pathlib import Path
from itertools import product, permutations
from math import factorial
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'grad'))
from kern import Q,Order,band,D,L,A
if not __debug__:raise SystemExit('Ohne -O starten')
for k in range(2,9):
    counts=Counter(1+max(Counter(code).values(),default=0)
                   for code in product(range(k),repeat=k-2))
    assert sum(counts.values())==k**(k-2)
    assert sum(n for d,n in counts.items() if d<=2)==factorial(k)//2
    print("N294 K",k,sorted(counts.items()),'zulässig',factorial(k)//2,'von',k**(k-2))
# Eindeutige Marke je Stamm und vollständige Eingabe. Alle Ordnungen K=6.
def rankpath(labels):
    assert len(set(labels.values()))==len(labels)
    seq=sorted(labels,key=labels.get)
    return tuple(sorted(tuple(sorted(e)) for e in zip(seq,seq[1:])))
graphs=Counter()
for order in permutations(range(6)):
    labels=dict(enumerate(order))
    edges=rankpath(labels)
    graphs[edges]+=1
    # Umbenennung aller sechs Stämme mit ihren Marken.
    perm={i:order[i] for i in range(6)}
    assert rankpath({perm[i]:x for i,x in labels.items()})==tuple(sorted(tuple(sorted((perm[i],perm[j]))) for i,j in edges))
assert len(graphs)==360 and set(graphs.values())=={2}
print("N295 720 Ranglisten, 360 Pfade, je zwei Orientierungen")
# Scharfer Gleichstandsfall: erschöpfend alle 6^6 endlichen Markenlisten.
distinct=sum(len(set(z))==6 for z in product(range(6),repeat=6))
assert distinct==720
print('N295 eindeutige Sechsermarken',distinct,'von',6**6)
# Je Gruppe sind alle vier Zeiten als Frequenz-freies Zeitwort präpariert.
# Der Leser erhält die zeitlich markierten Eltern, ohne Kenntnis fremder Kinder.
step=Q('0.1')
origin=Q('4.706')
err=Q('0.0001')
gap=Q('0.004')
def gather(bits):
    k=len(bits)
    g=Order()
    packs=[]
    def packet(parents,t,bit,count):
        return [g.add("send",band(t+gap*bit,err),parents,late=True,bridge=True) for _ in range(count)]
    for i,bit in enumerate(bits):
        g.stem(6)
        packs.append(packet(g.pins[i],origin,bit,4))
    level=0
    while len(packs)>1:
        nxt=[]
        ref=origin+level*step
        for i in range(0,len(packs),2):
            p=packs[i]+packs[i+1]
            assert len(set(p))==8
            # Jede mögliche beobachtete Zeit des Intervalls hat dasselbe Symbol.
            word=[g.t[x]-ref for x in p]
            assert all(t.b<gap*D/2 or t.a>gap*D/2 for t in word)
            out=int(any(t.a>gap*D/2 for t in word))
            nxt.append(packet(p,ref+step,out,1 if len(packs)==2 else 4))
        packs=nxt
        level+=1
    final=packs[0][0]
    assert out==max(bits)
    assert all(i in g.past[final] for i in g.targets)
    assert sum(i not in g.past[final] for i in g.held)==40*k
    assert len(g.t)==107*k-7
    g.check()
    assert g.peak()[1].mag()<25000*D
    return (g.peak()[1].mag()+D-1)//D
for k in (2,4,8):
    result=[gather(x) for x in product((0,1),repeat=k)] if k<=4 else [gather([1]+[0]*7),gather([0]*8)]
    print('N296 K',k,'geprüfte Wörter',len(result),'Obergrenze',max(result))
# Ortsrollen unabhängig von der Tiefe. Hülle beider Zeitwörter lokal.
g=Order()
g.stem(6)
js=[g.finish([0],origin+gap/2,gap/2+err) for i in range(4)]
g.check()
high=step+gap+2*err
assert A+8*high*high<69 and 12*high*69<87
for i,z in enumerate(g.R):
    assert z.mag()+(4*high*69*D if i in js else 0)<25000*D
print('N296 lokale Grenze vor Ausgängen', (g.peak()[1].mag()+D-1)//D,'Reaktionsbetrag neuer Sammler <87')
for depth in range(1,9):
    k=2**depth
    # 16 strikte ganzzahlige lokale Kantenbeiträge. Vier Einheiten je Blattträger.
    load=4
    for j in range(depth):
        count=4 if j<depth-1 else 1
        assert load%count==0 and load>=count
        load=8*(load//count)
    end=origin+depth*step+gap+err
    assert load==k*16 and (end<Q('5.50'))==(depth<=7)
    print('N297 K',k,'Endbestand',load,'Endzeit in Zehntausendsteln',end*10000)
print('PASS N294–297')
