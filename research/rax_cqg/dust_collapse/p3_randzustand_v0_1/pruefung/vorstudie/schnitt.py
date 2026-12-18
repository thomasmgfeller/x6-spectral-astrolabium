# SPDX-License-Identifier: Apache-2.0
"""Frühe Präparation aus lokalen Gewichtszeilen. Die spätere Kette fehlt hier."""
import sys, json, hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
V=ROOT/'vorstudie'
sys.path.insert(0,str(V))
import feder as f
from feder import num,Q,B,I,read,sq,total,enc,h
from itertools import product
plan=f.load(ROOT/'Plan.json')
assert hashlib.sha256((ROOT/'Plan.json').read_bytes()).hexdigest()==(ROOT/'Vorgabe.sha256').read_text().split()[0]
assert num(plan['I']).a==num(f.load(V/'Zusatz.json')['Pruefwert']).a
# Quellen relativ zu p3_federausloeser_v0_1/pruefung (#560).
# V^j bedeutet j-mal vorstudie/. V^13/leser/struktur.json enthält K, Z, tau,
# S und die Tabellen 25 und 26 mit identischen C auf P. V^17/basis/old/modell.py
# definiert K, TAU inkl. tau_22 sowie die Korrekturen in graph(). Die sechs
# Korrekturen reduzieren sich in P auf fünf, da 21 nicht zu P gehört.
# V^17/basis/old/Nachweis.md §2 nennt die Last W-2048, die Sollzeit 19/6
# und das Potential K(t3-19/6)^2/2 - (W-2048)(t3-19/6) sowie den Sollwert 7.
# Hier verwenden wir die unbelastete Stellerlage plus (W−2048)/K ab
# W=2048, ohne Rückwirkung. W=2048 ist der neutrale Wert, keine gelöste Zeit.
# V^10/strom.py und Nachweis.md §3 (#550) beschreiben den Trägertest mit
# M=3/4 bei 2, halben Ansprüchen und Seitenquote 0. Die q-Werte unten folgen
# genau dieser Aufteilung, nicht der stationären 13-Wege-Optimierung.
# V^9/Nachweis.md §2 (#551) gibt die frühe Gewichtszeile mit g=2^-38 an.
K=2**21
TAU={15:Q(196609,65536),17:Q(39,8),20:Q(39,8),
     22:Q(3103509814784168160466873,604462909807314587353088)}
P=(0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22)
parents={0:(),1:(0,),2:(1,),3:(2,),4:(3,),5:(3,),6:(3,),7:(14,18,19,22),
         11:(4,5),12:(6,11),13:(4,5,6),14:(12,13),15:(2,),16:(15,),
         17:(0,),18:(16,17,20),19:(16,),20:(0,),22:(1,17,20)}
E={(i,j) for j in P for i in parents[j]}
for k in P:
    E|={(i,j) for i,r in E for s,j in E if r==s==k}
corr={(i,j):-Q(1,10**11) for i,j in ((15,16),(16,18),(17,18),(18,7))}
corr[22,7]=-Q(89,8)
C={(i,j):(1,-9,16,-8,0)[min(4,sum((i,k) in E and (k,j) in E for k in P))]
      +corr.get((i,j),Q(0)) for i,j in sorted(E)}
C={p:v for p,v in C.items() if v}
M=Q(3,4)
g=Q(1,2**38)
q={(2,15):M,(15,16):M,(16,18):M/2,(16,19):M/2,(18,7):M/2,(19,7):M/2}
active=[(p,sum((p,j) in E for j in P)) for p in P]
active=[(p,n) for p,n in active if n<=3]
def early(W):
    times={0:num(0),1:num(1),2:num(2+Q(32,K)),3:num(Q(19,6)+Q(W-2048,K)),7:num(7),
           **{i:num(x) for i,x in TAU.items()}}
    roots={}
    for j in (4,5,6,11,12,13,14,16,18,19):
        coef={i:c+g*q.get((i,j),0) for (i,r),c in C.items() if r==j}
        a=num(sum(coef.values()))
        b=-2*total(num(c)*times[i] for i,c in coef.items())
        z=19+total(num(c)*sq(times[i]) for i,c in coef.items())
        if a.zero():
            assert a.norm()==0 and not b.zero()
            xs=[-z/b]
        else:
            D=sq(b)-4*a*z
            assert D.a>0
            xs=sorted([(-b+s*D.sqrt())/(2*a) for s in (-1,1)],key=lambda x:x.a)
            assert xs[0].b<xs[1].a
        ok=[]
        for x in xs:
            residual=19+total(num(c)*sq(x-times[i]) for i,c in coef.items())
            assert residual.zero()
            if all(x.a>times[i].b for i in parents[j]):ok.append(x)
            else:assert any(x.b<=times[i].a for i in parents[j])
        times[j]=ok[0]
        roots[str(j)]=dict(alle=xs,kausal=ok)
    assert set(times)==set(P) and all(times[i].b<times[j].a for i,j in E)
    assert {k for k,r in roots.items() if len(r['kausal'])==2}=={'18','19'}
    return {str(i):h.bit(times[i]) for i in P},enc(roots,72)

def state(times,k,H,u):
    assert set(map(int,times))==set(P)
    return dict(k=h.bit(k),H=h.bit(H),u=h.bit(u),loads=[],active=[[str(i),times[str(i)],d]for i,d in active])
def preparations():
    times,roots=early(plan['W'])
    out={}
    for i,(u,b)in enumerate(product(plan['U7'],plan['B'])):
        out['ABCD'[i]]=(state(times,num(plan['k']),num(plan['H']),num(u)),num(b))
    assert plan['Hauptfall']==[plan['U7'][0],plan['B'][0]]
    return out,dict(Zeiten=times,Wurzeln=roots,Kontakte=active)
def station(inputs):
    s=inputs['start']
    return state(s['zeit'],read(s['k']),read(s['H']),read(s['A'])/read(s['H'])),read(inputs['endkraft'])

def provenance():
    # Nachträglicher Strukturabgleich, keine Erzeugung von Zuständen.
    data=f.load(next(V.rglob('leser/struktur.json')))
    assert data['K']==K and dict(zip(data['Z'],map(Q,data['tau'])))==TAU
    assert h.bit(h.a.S)==h.bit(num(data['s'])) and h.bit(h.a.gM)==h.bit(num(g*M))
    for n in (25,26):
        assert C=={(i,j):Q(c)for i,j,c in data[str(n)]if i in P and j in P}
        _,edges,allpairs,_=h.a.graph0(n)
        assert E=={(i,j)for i,j in allpairs if j in P}
        assert {(i,j) for i,j in edges if j in P}=={(i,j) for j in P for i in parents[j]}
    assert all(sum(x for (i,j),x in q.items()if j==a)==sum(x for (i,j),x in q.items()if i==a)for a in P if a not in (2,7))
if __name__=='__main__':
    out,proof=preparations()
    print([(p,read(t))for p,t in proof['Zeiten'].items()])
    print(active)
    provenance()
