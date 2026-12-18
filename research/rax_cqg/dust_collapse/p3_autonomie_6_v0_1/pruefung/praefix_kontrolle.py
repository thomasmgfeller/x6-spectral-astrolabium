# SPDX-License-Identifier: Apache-2.0
"""Unabhängige rationale Vorzeichenprüfung der 76 Präfixzertifikate.

Aufruf: python3 -IBS praefix_kontrolle.py Modell.json Praefix.json
Die Zeitquader und 0<d<1/5 aus dem Modellnachweis sind Voraussetzungen.
Bei --zeiten werden die Quader mit modell.boxes aus demselben Ordner
wie Modell.json verglichen. Ohne diese Option läuft kein externer Code.
"""
import argparse
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from hashlib import sha256
import sys
import json

if not __debug__: raise RuntimeError("Ohne Optimierung starten.")
BASIS=Path(__file__).resolve().parent
S=2**21
D=10**18
EPS=Q(1,10**11)
Z=(15,17,20,22)

def prepare(n,item):
    order=set(map(tuple,item['E']))
    assert len(order)==len(item['E'])=={25:190,26:205}[n]
    assert all(i!=j and i in range(n) and j in range(n) for i,j in order)
    assert all((i,j) in order for i,k in order for v,j in order if k==v)
    extra={(15,16):-EPS,(16,18):-EPS,(17,18):-EPS,(18,7):-EPS,(22,7):Q(-89,8),(22,21):Q(19969,256)}
    assert set(extra)<=order
    edges=[]
    for i,j in order:
        count=sum(1 for k in range(n) if (i,k) in order and (k,j) in order)
        c=Q([1,-9,16,-8,0][min(4,count)])+extra.get((i,j),0)
        if c:edges.append((i,j,c))
    u={(i,j):c for i,j,c in edges}
    assert all(u.get((20,j),0)-u.get((17,j),0)==EPS*(j==18) for j in range(n))
    assert sum(abs(c) for i,j,c in edges if i==20)<=67
    fixed={i:Q(item['fixed'][str(n+i)]) for i in (0,1,2,3,7)}
    assert all(fixed[i]==Q(1,8) for i in range(4))
    assert fixed[7]==Q(786361718748578919257229775609,2*10**32)
    assert all(Q(item['fixed'][str(n+j)])==0 for j in Z)
    fixed[n-1]=Q(1,2**20)
    tail=(8,9,10,n-1)
    assert all(i not in tail or j in tail for i,j in order)
    return edges,fixed,tail

def side(row,n,graph):
    g,k=row['g'],row['k']
    sig=1 if n==25 else -1
    a=Q(63,2500) if g=='H' else Q(23,625)
    m=sig*Q(row['m'],D)
    assert m==(0 if g=='H' else -sig*Q(191,100))
    edges,fixed,tail=graph
    y=row['y'+str(n)]
    times=row['t'+str(n)]
    assert len(y)==len(times)==n and all(type(x) is int for x in y)
    assert all(type(l) is type(h) is int and l<=h for l,h in times)
    assert all(y[i]==0 for i in (0,1,2,*tail))
    assert all(times[i][0]==times[i][1] for i in tail)
    y=[Q(o,D) for o in y]
    # Letzter Eintrag jeder Zeile steht für alpha=d/K.
    center=[Q(l+h,2*D) for l,h in times]+[Q(1,10*S)]
    radius=[Q(h-l,2*D) for l,h in times]+[Q(1,10*S)]
    def lower(v):
        return sum(h*t-abs(h)*r for h,t,r in zip(v,center,radius,strict=True) if h)
    rows=[[Q(0)]*(n+1) for _ in range(n)]
    for i,j,c in edges:
        flow=c*(y[i]-y[j])
        rows[j][i]-=flow
        rows[j][j]+=flow
        if i==20: rows[j][-1]-=m*c
    rows[18][18]+=m
    rows[18][17]-=m
    offsets={16:sig*a,19:-sig}
    slopes={j:rows[j][j] for j in tail}
    free={j:lower(rows[j])+offsets.get(j,0) for j in range(n) if j not in fixed and j not in Z}
    assert set(offsets)<=free.keys() and len(free)==n-10
    assert all(v>0 for v in slopes.values()),(g,k,n,'Steigung',slopes)
    assert all(v>0 for v in free.values()),(g,k,n,'D',{j:v for j,v in free.items() if v<=0})
    # Festgehaltene Zielgewichte gemeinsam innerhalb genau EINER Ordnung.
    coeff=[sum(w*rows[j][i] for j,w in fixed.items()) for i in range(n+1)]
    coeff[3]-=S*y[3]
    coeff[7]-=S*y[7]
    # Komplette unabhängige Intervalle für W, p und alpha in jeder Ordnung.
    C=lower(coeff)+y[3]*S*Q(19,6)+y[7]*S*7-2048*abs(y[3])
    C-=sum(abs(y[i]) for i in Z)*Q(1,10**7)
    return C,min(free.values()),min(slopes.values())

def run(model,cert,zeiten=False):
    contents=model.read_bytes()
    assert sha256(contents).hexdigest()=='785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
    info,tau=json.loads(contents)
    graph={n:prepare(n,info[str(n)]) for n in (25,26)}
    rows=json.loads(cert.read_bytes())
    keys={(g,k) for g,b in [('G',6),('H',32)] for k in range(-b,b+1) if k}
    assert len(rows)==len(keys)==76
    data=[]
    for row in rows:
        g,k=row['g'],row['k']
        assert type(k) is type(row['m']) is int and row['W']==[0,4096]
        keys.remove((g,k))
        assert tau[g][str(k)][1]==tau[g][str(k)][2]
        u,v,w=side(row,25,graph[25])
        h,j,l=side(row,26,graph[26])
        assert u+h>0,(g,k,'Trennung',u+h)
        data.append((g,k,u,h,u+h,min(v,j),min(w,l)))
    assert not keys
    print("PASS | 76 getrennte Rechnungen je Ordnung, 2356 freie D, 608 Steigungen und 76 positive Summen.")
    for g in ('H','G'):
        z=[r for r in data if r[0]==g]
        p=min(z,key=lambda r:r[4])
        threshold=Q('-0.005476') if g=='H' else Q('-0.009059')
        limit=Q('0.00000299') if g=='H' else Q('0.00000192')
        ref25=min(z,key=lambda r:r[2])
        ref26=min(z,key=lambda r:r[3])
        left=ref25[2]-threshold
        right=ref26[3]+threshold
        print(g,'Abstand zur Schwelle N25, N26 in 10^-18',left*D//1,right*D//1, 'bei k =',ref25[1],ref26[1])
        assert min(left,right)>limit
        print(g,'Minimum bei k =',p[1],'| Lücke, D, Steigung abgerundet in 10^-18:',*[min(t[i] for t in z)*D//1 for i in (4,5,6)])
        print(g,'kleinstes C25 und grösstes -C26 in 10^-18, nach aussen gerundet:',min(r[2]for r in z)*D//1,-(min(r[3]for r in z)*D//1))
    if zeiten:
        sys.path.insert(0,str(model.resolve().parent))
        from modell import boxes
        for row in rows:
            for n in (25,26):
                assert row['t'+str(n)]==boxes(row['g'],row['k'],n,[0,4096])
        print('PASS | 152 Zeitquader wie in modell.py.')
    return data
if __name__=='__main__':
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument('modell',type=Path,nargs='?',default=BASIS/'Modell.json')
    arg.add_argument('zertifikat',type=Path,nargs='?',default=BASIS/'Praefix.json')
    arg.add_argument('--zeiten', action='store_true')
    args=arg.parse_args()
    run(args.modell,args.zertifikat,args.zeiten)
