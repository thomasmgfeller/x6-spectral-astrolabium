# SPDX-License-Identifier: Apache-2.0
"""Universelle Schranken für J0+0,674445 J1, Variante A.

Aufruf mit python3 -IBS streng.py PFAD, PFAD enthält modell.py und seine
Eingaben aus A5. Die Herleitung der dortigen Zeitboxen ist Voraussetzung.
"""
from pathlib import Path
import json
import sys
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Ohne -O ausführen.")
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
from modell import graph,boxes,w7,S,Z,SCALE
assert S==2**21 and Z==(15,17,20,22) and SCALE==10**18
Y=json.loads(Path(__file__).with_name('eng.json').read_bytes())
beta=Q('0.674445')
da,db=Q(1901,10**6),Q(2099,10**6)

def check(n,tag,sign,d):
    *y,m=map(lambda x:Q(x,10**12),Y[tag])
    assert len(y)==n
    if tag[0]=='s':
        assert (y[0],y[1],y[7])==(0,0,sign)
    else:
        assert (y[0],y[1],y[7])==(sign,sign*beta,0)
    src,c,out=graph(n)
    B=(8,9,10,n-1)
    assert all(y[i]==0 for i in [2,3,*B])
    assert all(set(out[i])<=set(B)for i in B)
    t=[(Q(l,SCALE),Q(u,SCALE))for l,u in boxes('H',32,n,[2048,2049])]
    if tag[0]=='b':
        t[7]=(7-Q(2,S),7+Q(2,S))
    fixed={0:Q(1,8),1:Q(1,8),2:Q(1,8),3:Q(1,8),7:w7,n-1:Q(1,2**20)}
    cols=[[Q(0)for i in range(n)]for j in range(n)]
    for j in range(n):
        for i,v in c[j].items():
            a=v*(y[i]-y[j])
            cols[j][i]-=a
            cols[j][j]+=a
    cols[18][18]+=m
    cols[18][17]-=m
    def minimum(row):
        return sum(a*(l if a>=0 else h) for a,(l,h) in zip(row,t,strict=True))
    assert all(cols[j][i]==0 for i in B for j in range(n)if i!=j)
    slopes=[cols[i][i]for i in B]
    # d = w18 (t18-t17) - alpha sum c20,j wj. K=2^22.
    alpha=d/(2*S)
    offset=[-m*alpha*c[j].get(20,0)for j in range(n)]
    free=[minimum(cols[j])+offset[j]for j in range(n)if j not in Z and j not in fixed]
    assert len(free)==n-10 and min(free)>0 and min(slopes)>0,(n,tag,sign,min(free),min(slopes))
    coeff=[sum(w*cols[j][i]for j,w in fixed.items())for i in range(n)]
    # A7 p15=p22=0, p20=-p17=epsilon*d/2.
    return minimum(coeff)+sum(w*offset[j]for j,w in fixed.items())-m*d+(y[17]-y[20])*d/(2*10**11)


for n in [25,26]:
    for sign in (-1,1):
        bound=min(check(n,f's{n}_{sign}',sign,d) for d in (da,db))
        print(n,sign,'J7',float(bound))
        assert bound>-2
# Aus -2<J7<2 folgt t7 in [7-2/S,7+2/S].
for i in (0,1):
    for n,sign in [(25,1),(26,-1)]:
        left=check(n,f'b{i}_{n}',sign,da)
        right=check(n,f'b{i}_{n}',sign,db)
        assert sign*(left-right)>0

def delta(i,d1,d2):
    assert da<=d1<=db and da<=d2<=db
    return check(25,f'b{i}_25',1,d1)+check(26,f'b{i}_26',-1,d2)

# Gleiche d, unterschiedliche Ordnungen. Alle verwendeten Untergrenzen
# sind affin in d, ebenso die Gewichts- und Ausgangsschranken.
threshold=Q(2068,10**6)
assert min(delta(1,d,d) for d in (threshold,db))>Q('0.0000037')
assert delta(1,db,db)>Q('0.00089')
print('Gleiches d, Untergrenzen bei 2068 und 2099',float(delta(1,threshold,threshold)),float(delta(1,db,db)))

# Für d2>=d1+h wächst die untere Schranke für -L26 mit d2.
# Prüfen der beiden Enden je Teilbereich suffiziert.
h=Q('9.962e-6')
cut=Q(2005,10**6)
for i,interval in [(0,(da,cut)),(1,(cut,db-h))]:
    lower=min(delta(i,d,d+h)for d in interval)
    print('Breite',i,float(lower))
    assert lower>Q('0.00000015')
endgap=delta(0,da,db)
print('Unterschied zwischen den Intervallenden, 25 gegen 26',float(endgap))
assert endgap>Q('0.034')
