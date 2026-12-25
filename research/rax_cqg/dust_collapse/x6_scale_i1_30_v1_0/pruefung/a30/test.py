# SPDX-License-Identifier: Apache-2.0
"""I1.30 · Verzweigung, Erreichbarkeit und zusätzliche Übertragung."""
import sys
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
from itertools import product

if not __debug__:
    raise SystemExit("Ohne Optimierung starten")
ref = Path(__file__).resolve().parents[1]/'ref'
sys.path[:0] = [str(ref/'ref/ref/bestand22'), str(ref/'ref/ref/ref'), str(ref/'a26')]
import kanal
import test as code
import bestand as model

def reach(edges, source):
    seen = {source}
    while True:
        new = seen | {j for i,j in edges if i in seen}
        if new == seen:
            return seen
        seen = new

def route_test(s):
    e,c,_,t,w,_,_,sign = model.system(s,[0,0,0],model.sym(-1),model.sym(-2),2049,model.sym(-3))
    n = len(t)
    assert n == e+3 and set(t)==set(range(n))
    pred = {j:{i for i,k in c if k==j} for j in t}
    links = {(i,j) for j in t for i in pred[j] if not any(i in pred[k] for k in pred[j])}
    assert all(c[edge] for edge in links)
    assert all(reach(links,i)-{i}=={j for j in t if i in pred[j]} for i in t)
    assert sign[21] == s and pred[2]=={0,1}
    assert {i for i,j in links if j==e}==set(range(23,e))
    assert e-23==(3+s)//2
    assert all({i for i,j in links if j==k}=={4,5,6,21} for k in range(23,e))
    null = {i for i in w if not w[i]}
    assert null=={15,17,20,22}
    goals = {j for j in t if 2 in pred[j]} - null
    active = {(i,j) for i,j in links if i not in null and j not in null}
    missing = goals - reach(active,2)
    assert missing=={16,18,19,21}
    path = {(2,15),(15,16),(16,19),(19,21)}
    assert path<=links and all(21 not in reach(links-{edge},2) for edge in path)
    assert 21 in reach(links,2) and 21 not in reach(active,2)
    # Every single non-cover coupling with two non-null ends is tested.
    long = {(i,j) for (i,j),v in c.items() if v and i not in null and j not in null} - links
    repair = {a for a in long if goals<=reach(active|{a},2)}
    to21 = {a for a in long if 21 in reach(active|{a},2)}
    assert repair=={(2,16)} and c[2,16]==-9
    assert to21=={(2,16),(2,19),(2,21)} and c[2,21]==-8
    assert reach(active|repair,2)==goals|{2}
    # Relabel, in particular exchange the addresses 3 and 15.
    pi = {j:(15 if j==3 else 3 if j==15 else j) for j in t}
    perm = lambda g: {(pi[i],pi[j]) for i,j in g}
    assert {pi[j] for j in goals}==reach(perm(active|repair),pi[2])-{pi[2]}
    # DP over all ideals. Propagate a single post-choice bit by OR of arrivals.
    masks = [sum(1<<i for i in pred[j]) for j in range(n)]
    incoming = [sum(1<<i for i,k in active|repair if k==j) for j in range(n)]
    all_nodes = (1<<n)-1
    wanted = sum(1<<i for i in goals|{2})
    @cache
    def count(done, seen):
        assert seen==done & wanted
        if done==all_nodes:
            return 1
        total = 0
        for j,before in enumerate(masks):
            bit = 1<<j
            if not done & bit and before & done == before:
                arrival = (j==2 or incoming[j] & seen)
                total += count(done|bit,seen|bit if arrival else seen)
        assert total
        return total
    ways = count(0,0)
    size = count.cache_info().currsize
    print(f'N{e+1} | {n} Orte | {len(links)} Links | {len(long)} weitere Paare | {size} Ideale | {ways} Folgen')
    print('PASS | Ausfall 16,18,19,21 | für 21 allein',sorted(to21),'| alle Ziele',sorted(repair))
    return (ways,size), ([t[i] for i in (0,1,2,17,20,22)], [w[i] for i in (0,1,2,17,20,22)],
                         {k:v for k,v in c.items() if k[1] in (0,1,2,17,20,22)})

def j(s,d):
    return Q('.3585245')+Q('.00635995')*d+s*(Q('.0298695')+Q('.00004045')*d)

def branch_test():
    width=Q(7,4)
    assert all(j(s,0)<j(s,width) for s in (-1,1))
    gap=j(1,0)-j(-1,width)
    middle=(j(1,0)+j(-1,width))/2
    error=(j(1,width)-j(-1,width))/2
    assert gap>0 and error==Q('.0299402875')
    print('Trennung j2 | Abstand',gap,'| Schwelle',middle,'| Minimax ohne s',error)
    # Guaranteed 49-bit bounds for the entire parameter square, not just the grid.
    err = code.bounds()
    B=Q(2)+Q(1,65536)
    u=Q(1,8)
    assert max(err.values())/(kanal.S+1)/8<Q('6e-19')
    assert gap/2>Q('1e-11')
    runs=0
    for x,v in product([Q(i,8) for i in range(-8,9)], repeat=2):
        d=Q(7,8)*(1+x)
        msg=kanal.sende0(1941+d,kanal.A*v)
        assert kanal.relais1(msg)==msg
        send=code.send49(x,v)
        xq,vq=code.get49(send)
        for s in (-1,1):
            plan=kanal.schalter2(msg,s)
            assert plan.j2==j(s,d)==model.schalte('L',1941+d,s,0)[2]
            assert (plan.j2-j(-s,d))*s/2>=Q('.0298695')
            a,t,_=kanal.vorhersage3(plan)
            jq=code.J(s,xq)
            assert (1 if jq>middle else -1)==s
            assert abs(jq-plan.j2)<Q('1e-11')
            aq=code.H(s,xq,vq)
            tq=Q(19,6)+(aq+1-Q(19,6)-(9-B)/8)/(kanal.S+1)
            total=u*(t-B)-u
            forecast=u*(tq-B)-u
            assert abs(aq-a)+code.eps<=err[s]
            assert abs(forecast-total)+code.eps/(8*(kanal.S+1))<Q('6e-19')
            assert (tq-B>B-1) and not (B+1-B>B-1)
            runs+=1
    print('PASS |',runs,'Zweigprüfungen | Fehler Gesamtbedarf < 6e-19 | Prognose, kein Geber')

if __name__=='__main__':
    m1,p1=route_test(-1)
    m2,p2=route_test(1)
    assert p1==p2
    assert (m1,m2)==((807683506104,1402),(4930101576576,1546))
    branch_test()
    print('PASS I1.30 | bedingte Übertragung | P3 HOLD')
