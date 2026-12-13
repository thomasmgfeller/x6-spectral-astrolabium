"""Zweiter Leser. Direkte Dekodierung der verschachtelten Rohdaten ohne Import der X6-Programme."""
import zipfile,io,csv,json,collections,hashlib,sys
from fractions import Fraction as F
from math import floor,ceil
from itertools import combinations
from pathlib import Path
if not __debug__:raise RuntimeError("Ohne Optimierung ausführen")
arc=Path(__file__).resolve().parent/'X6_Randbindung_Pruefpaket.zip' 
b=arc.read_bytes()
assert hashlib.sha256(b).hexdigest()=="cdbef31fcc283f9f5bfa4238ed2d2c0bbd6072bb6caed9179d422f6b49c19e55"
def take(b,f):
    with zipfile.ZipFile(io.BytesIO(b)) as z:
        name,=[n for n in z.namelist() if n.endswith('/'+f)]
        return z.read(name)
def data(buf,name):return json.loads(take(buf,name))
def table(buf,name):return list(csv.DictReader(io.StringIO(take(buf,name).decode('utf8'))))
def getcases(b):
    for f in ("X6_Zwei_Wege_Pruefpaket.zip","X6_Zeitkanal_Pruefpaket.zip"):
        b=take(b,f)
    p={w["case"]:w for w in data(b,"Paare.json")}
    for f in ("X6_Enduhren_Pruefpaket.zip","X6_Zeitreferenz_Pruefpaket.zip","vorgaenger.zip","basis.zip","strom.zip"):b=take(b,f)
    for key in ('Transport_und_Traegerzeit','Empfang_und_Traegerfortsetzung','Traegeruhr_2_und_4','Sondenbeschleunigung','Zeitstandard_und_Laenge','Ungleiche_Takte'):
        b=take(b,'CST_DUST_P3_'+key+'_Pruefpaket.zip')
    b=take(b,'CST_DUST_P3_Native_Massenreferenz_Reproduktion.zip')
    b=take(b,'N25_N26_Massenpruefung.zip')
    cs=data(b,'Eingabenregister.json')['cases']
    return cs,p
cs,hist=getcases(b)
rows=[json.loads(t) for t in take(b,'Zusatzfelder.jsonl').splitlines()]
pairtable=table(b,'Achsenpaare.csv')
assert len(rows)==192 and len(cs)==len(hist)==32 and len(pairtable)==96

frozen={15,17,20,22}
def decode(r):
    k=r['k'];case=cs[k]
    n=case['n'];E=set(map(tuple,case['final_state']['order']))
    assert all(i!=j for i,j in E) and {(i,l) for i,j in E for a,l in E if a==j}<=E
    u=sorted(set(range(n-1))-{0,1,2,3,7,8,9,10})
    v=sorted(set(u)-frozen)
    cols=u+[n+j for j in v]+[3,7]
    y=list(map(F,hist[k]["anchor"]));eps=[F(0)]*(2*n)
    assert r["p"]==21 and r["status"]=="OK"
    for j,x in zip(cols,r["coords"],strict=True): y[j]=F(x,10**68);eps[j]=F(1,10**49)
    P={j for j in range(n) if y[n+j]>eps[n+j]}
    assert P==set(range(n))-frozen and all(y[n+j]==eps[n+j]==0 for j in frozen)
    assert all(y[i]+eps[i]<y[j]-eps[j] for i,j in E)
    EP=frozenset((i,j) for i,j in E if i in P and j in P)
    L=32*y[21]-17*y[3]-15*y[7];R=15*y[3]+17*y[7]-32*y[21]
    epsL=32*eps[21]+17*eps[3]+15*eps[7];epsR=32*eps[21]+15*eps[3]+17*eps[7]
    assert abs(L)>epsL and abs(R)>epsR
    W='+' if L>0 and R>0 else '-'
    G=2**27;t=y[21]-y[0];e=eps[21]+eps[0]
    z=round(G*t)
    assert abs(G*t-z)+G*e<F(1,2)
    a=(ceil((G-4)*(t+e)),floor((G+4)*(t-e)))
    assert a==(ceil((G-4)*(t-e)),floor((G+4)*(t+e)))
    f=(ceil(G*(t+e)-2),floor(G*(t-e)+2))
    assert f==(ceil(G*(t-e)-2),floor(G*(t+e)+2))
    return dict(k=k,n=n,E=EP,P=P,y=y,eps=eps,w=y[n:],dw=eps[n:],W=W,z=z,a=a,f=f,margin=R/32)
infos=[decode(r) for r in rows]
def disjoint(l,r):
    return [i for i in sorted(l['P']) if abs(l['w'][i]-r['w'][i])>l['dw'][i]+r['dw'][i]]
def overlap(l,r,t):
    return max(l[t][0],r[t][0])<=min(l[t][1],r[t][1])
cnt=collections.Counter()
changes=collections.Counter()
diffs=collections.defaultdict(list)
for p in pairtable:
    i,j,step=map(lambda k:int(p[k]),('i','j','step'))
    l,r=infos[i],infos[j]
    assert l['k']==r['k']==p['case'] and l['P']==r['P'] and l['E']==r['E']
    assert l['W']==p['left'] and r['W']==p['right']
    assert int(p['left21'])==l['z'] and int(p['right21'])==r['z']
    assert int(p['affine'])==overlap(l,r,'a') and int(p['fixed'])==overlap(l,r,'f')
    assert (l['z']==r['z'])==int(p['same_rounded'])
    op=l['W']!=r['W'];assert op==int(p['opposite'])
    if op:
        cnt[step]+=1
        cnt['affine']+=overlap(l,r,'a');cnt['fixed']+=overlap(l,r,'f');cnt['rounded']+=int(l['z']==r['z'])
    changes[tuple(disjoint(l,r))]+=1
    for idx in disjoint(l,r):diffs[idx].append((abs(l['w'][idx]-r['w'][idx])-l['dw'][idx]-r['dw'][idx],p['case'],step))

assert [cnt[x] for x in (1,2,4,'affine','fixed','rounded')]==[14,20,32,43,22,3]
assert len(diffs[19])==len(diffs[21])==96
print("OK · Direkte Archivlesung · 14 + 20 + 32, 43/22/3, ungleiche Gewichte bei 19 und 21")
def decode_hist(k,h,side):
    n=cs[k]['n'];E=set(map(tuple,cs[k]['final_state']['order']));P=set(range(n))-frozen;EP=frozenset((i,j) for i,j in E if i in P and j in P)
    v=list(map(F,h[side]['center']))
    U={i for i,j in E if j==21}|{21}
    u=sorted(set(range(n-1))-{0,1,2,3,7,8,9,10});cols=u+[n+j for j in u if j not in frozen]
    eps=[F(h['radius']) if j in h['columns'] else F(h['anchor_radius']) if j in cols else F(0) for j in range(2*n)]
    assert all(v[n+i]>eps[n+i] for i in P)
    assert all(v[n+i]==eps[n+i]==0 for i in frozen)
    assert all(v[j]-v[i]>eps[i]+eps[j] for i,j in E)
    L=32*v[21]-17*v[3]-15*v[7];R=15*v[3]+17*v[7]-32*v[21]
    assert abs(L)>32*eps[21]+17*eps[3]+15*eps[7] and abs(R)>32*eps[21]+15*eps[3]+17*eps[7]
    W='+' if L>0 and R>0 else '-'
    return dict(n=n,P=P,w=v[n:],dw=eps[n:],E=EP,all=E,W=W,U=U,y=v)
cnt=collections.Counter()
for k,h in hist.items():
    l,r=[decode_hist(k,h,s) for s in ('minus','plus')]
    assert l['W']!=r['W']
    assert all(l['y'][i]==r['y'][i] for i in range(2*l['n']) if i%l['n'] in l['U'])
    cnt[tuple(disjoint(l,r))]+=1
assert len(hist)==32 and all(set(key).issuperset({4,7}) for key in cnt)
print("OK · 32 historische Gegenpaare mit gleichen lokalen Ankerwerten")
settings=data(b,"Einstellungen.json")+data(b,"Achse.json")
fields=[json.loads(t) for t in take(b,'Felder.jsonl').splitlines()]+rows
summary=table(b,'Pruefung.csv')+table(b,'Achsenpruefung.csv')
out=[]
for i,(r,t) in enumerate(zip(fields,summary,strict=True)):
 if r['status']!='OK' or r['d']<0:continue
 k=r['k'];n=cs[k]['n'];u=sorted(set(range(n-1))-{0,1,2,3,7,8,9,10});v=sorted(set(u)-frozen)
 cols=u+[n+j for j in v]+([] if r['p']=='fix' else [3,7])
 args=settings[r['d']];y=list(map(F,hist[k]["anchor"]));eps=[F(0)]*(2*n)
 y[3]=y[0]+F(args['a']);y[7]=y[0]+F(args['b'])
 for j,x in zip(cols,r["coords"],strict=True): y[j]=F(x,10**68);eps[j]=F(1,10**49)
 L=32*y[21]-17*y[3]-15*y[7];R=15*y[3]+17*y[7]-32*y[21]
 epsL=32*eps[21]+17*eps[3]+15*eps[7];epsR=32*eps[21]+15*eps[3]+17*eps[7]
 assert abs(L)>epsL and abs(R)>epsR
 W='+' if L>0 and R>0 else '-'
 assert W==t['W']
 out.append([W,k,i,y[n+19],y[n+21],y[n+4]])

assert len(out)==1922
for idx,grenze in [(3,F(72898,10**16)),(4,F(37995,10**16))]:
    ordered=sorted(out,key=lambda x:x[idx])
    dist,i,j=min((u[idx]-l[idx]-2*F(1,10**49),l[:3],u[:3]) for l,u in zip(ordered,ordered[1:]) if l[0]!=u[0])
    assert dist>grenze
    print('OK · 1922 Endlösungen · w'+str(19 if idx==3 else 21),dist,i,j)
