"""Rational cross-check of the branch and boundary claims, conditional on certified solution boxes."""
if not __debug__: raise SystemExit('Ohne Optimierung starten.')
from zipfile import ZipFile
from io import BytesIO, StringIO
from hashlib import sha256
from fractions import Fraction as Q
from collections import defaultdict, Counter
from functools import lru_cache
import json, csv, sys
from pathlib import Path
z=Path(sys.argv[1] if len(sys.argv)>1 else 'X6_Retardierte_Uhr_21_Pruefpaket.zip').read_bytes()
assert sha256(z).hexdigest()=='6e2aaea0969724c0014f1c9be5c8b5a0b61d1ec351ad3c16a4ebe1130788b172'
zip1=ZipFile(BytesIO(z))
def read(k):return zip1.read('X6_Retardierte_Uhr_21/'+k)
zip2=ZipFile(BytesIO(read('Eingaben/Vorarbeit.zip')))
def old(k):return zip2.read('X6_Praeparation_und_Empfang/'+k)
def data(k):return read('Ergebnisse/'+k)
def records(k):return map(json.loads,data(k+'.jsonl').splitlines())
M=json.loads(old('Eingaben/Modelle.json'))
R=json.loads(old('Eingaben/Wurzeln.json'))
L=json.loads(old('Frueh/Kopplung.json'))
Z=[15,17,20,22]
r=Q(1,10**49)
eps=Q(1,10**11)
@lru_cache(None)
def coeff(n,lam):
 e=set(map(tuple,M['ordnungen'][str(n)]))
 add={(15,16):-eps,(16,18):-eps,(17,18):-eps,(18,7):-eps,(22,21):lam,(22,7):-Q(89,8)}
 c={(i,j):Q([1,-9,16,-8,0][min(4,sum((i,a) in e and (a,j) in e for a in range(n)))])+add.get((i,j),0) for i,j in e}
 assert {j:v for (i,j),v in c.items() if i==21}==({23:1,24:-9} if n==25 else {23:1,24:1,25:16})
 return c
def state(row,held=False):
 f,s=row['f'],row['s'];n=M['faelle'][f]['n']
 lam=Q(R[f]['cut_lambda']) if s=='zero' else 62+Q(2*L[f]+1,256)
 x=list(map(Q,R[f]['roots'][s]['center']))
 x[n-1]+=Q(row['t'],2**14)
 v=[i for i in range(n-1) if i not in [0,1,2,3,7,8,9,10] and not (held and i in Z)]
 free=v+[n+i for i in v if i not in Z]+[3,7]
 for k,a in zip(free,row['coords'],strict=True): x[k]=Q(a,10**68)
 if held:
  for i,t in zip(Z,marks[f,s][2:6],strict=True):x[i]=t-5
 return n,lam,x,set(free),coeff(n,lam)
marks={tuple(key):list(map(Q,arr)) for key,arr in zip(json.loads(data('Zuordnung.json')),records('Vorgaben'),strict=True)}
assert len(marks)==96
for a in records('neutral'):
 n,lam,x,free,c=state(a)
 assert marks[a['f'],a['s']]==[x[2]+5,lam,*[Q(round((x[i]+5)*2**80),2**80) for i in Z],(1 if n==26 else -1)]
for i in range(6):
 d=defaultdict(set)
 for q in marks.values():d[q[i]].add(q[-1])
 print('column, distinct values, ambiguous bit',i,len(d),sum(len(u)>1 for u in d.values()))
csvdata={(a['Fall'],a['Start'],int(a['Wort3']),int(a['Endschritt'])):a for a in csv.DictReader(StringIO(data('Reaktionen.csv').decode()))}
assert len(csvdata)==1152
group=defaultdict(list)
for mode,rows in [('old',map(json.loads,old('Ergebnisse/Felder.jsonl').splitlines())), ('original',records('original')),('fest',records('fest'))]:
 branch=Counter()
 for row in rows:
  n,lam,x,free,c=state(row,mode=='fest')
  assert row['status']=='OK'
  assert all(x[i]+2*r<x[j] for i,j in c)
  assert all(x[n+j]>r for j in range(n) if j not in Z)
  assert all(x[n+j]==0 for j in Z)
  coef={i:a for (i,j),a in c.items() if j==21}
  A=sum(coef.values()); assert A==lam-17 and A>0
  B=sum(a*(x[21]-x[i]) for i,a in coef.items())
  delta=2*r*sum(map(abs,coef.values()))
  s=1 if n==26 else -1
  assert s*B>delta
  if n==25:assert x[n+23]+r<9*(x[n+24]-r)
  # By Vieta, the other root is t_21 - 2B/A, with a linear enclosure.
  y=x[21]-2*B/A
  assert max(x[i] for i in coef)+2*r+2*delta/A<y<min(x[j] for i,j in c if i==21)-2*r-2*delta/A
  branch[n,s]+=1
  if mode=='fest':
   f,st=row['f'],row['s'];word=2048+256*Q(row['m']);t=row['t']
   rx=csvdata.pop((f,st,word,t))
   for k in Z:
    val=err=0
    for (i,j),a in c.items():
     if i!=k or a==0:continue
     dx=x[j]-x[i];w=x[n+j]
     u=r if j in free else 0
     v=r if n+j in free else 0
     val+=a*w*dx
     err+=abs(a)*(abs(w)*u+abs(dx)*v+u*v)
    lo,hi=val-err,val+err
    assert lo==Q(rx['R%d_lo'%k]) and hi==Q(rx['R%d_hi'%k]) and lo*hi>0
    group[k,f,st].append((lo,hi))
 print(mode,branch)
assert not csvdata and len(group)==4*96
assert all(len(g)==12 for g in group.values())
gaps=[c-b for g in group.values() for (a,b),(c,d) in zip(sorted(g),sorted(g)[1:])]
assert min(gaps)>Q(113,10**11)
print('minimum gap',float(min(gaps)),len(gaps),'adjacent pairs',len(group),'blocks')
