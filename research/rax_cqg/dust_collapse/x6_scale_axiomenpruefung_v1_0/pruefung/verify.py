"""X6-SCALE. Neue Kontrollrechnung zur Begutachtung vom 19.12.2026.
Benötigt Python 3.12 mit Standardbibliothek. Standardlauf ohne Import aus Archiven. Option --originale führt die Referenzprüfer separat aus.
Die allgemeinen analytischen Schlüsse stehen im Bericht, nicht in den Stichproben.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from decimal import Decimal as D, getcontext
from pathlib import Path
from hashlib import sha256
from io import BytesIO, StringIO
from zipfile import ZipFile
from functools import lru_cache
from itertools import product, combinations
from math import factorial as fac
import csv, json, sys

if not __debug__:
    raise SystemExit("Ohne -O oder -OO ausführen.")
getcontext().prec = 82
ROOT = Path(__file__).resolve().parent
HASHES = {
    1:"3518c2ac8af60a24ff6b7ab437f92137a4d7d844bc946514a6b03b30d2883206",
    2:"607086f17af33d1f4b932c64d0d356497bd9a6164554669da82ad70b012e8bd7",
    3:"ccdcd92f7e5d30b9b79dcaa5942565fc2c265cf9bf148a07f4cd9e711005d8d2",
    4:"43612b534b80287992dc6fe28a70eda55f90406eda41be45778395c8e83270f8"}
def data(s, name):
    return archives[s].read('X6_SCALE_S%d/' % s + name)
def table(s, name):
    return list(csv.DictReader(StringIO(data(s,name).decode())))
def dec(q):
    return D(q.numerator)/D(q.denominator)

archives = {}
for i in (4,3,2,1):
    b = (ROOT/'originale'/f'X6_SCALE_S{i}_Pruefpaket.zip').read_bytes() if i>1 else data(2,'X6_SCALE_S1_Pruefpaket.zip')
    assert sha256(b).hexdigest()==HASHES[i]
    archives[i] = ZipFile(BytesIO(b))
    assert archives[i].testzip() is None
    for line in data(i,'SHA256SUMS').decode().splitlines():
        digest, name = line.split(maxsplit=1)
        assert sha256(data(i,name.lstrip('*'))).hexdigest()==digest
print('OK 01 | S1 bis S4, Archiv- und Dateipruefsummen')
m, times = json.loads(data(4,'quellen/Modell.json'))
assert sum(len(v) for v in times.values())==76
assert all(Q(row[1])==Q(row[2]) for v in times.values() for row in v.values())
assert Q(times['H']['32'][1])==Q(39,8)
edges = json.loads(data(3,'Daten.json'))
graphs = {}
for n in [25,26]:
    V = set(range(n))
    links = set(map(tuple,edges[str(n)]))
    rel = set(links)
    for k in sorted(V):
        rel |= {(i,j) for i in V if (i,k) in rel for j in V if (k,j) in rel}
    assert rel == set(map(tuple,m[str(n)]['E']))
    assert all((v,v) not in rel for v in V)
    past = {v:{a for a,b in rel if b==v} for v in V}
    fut = {v:{b for a,b in rel if a==v} for v in V}
    par = {v:{a for a,b in links if b==v} for v in V}
    counts = {(i,j):len(fut[i] & past[j]) for i,j in rel}
    assert {p for p,v in counts.items() if v==0}==links
    assert past[17]==past[20]=={0} and fut[17]==fut[20]
    assert past[18]|{18}=={0,1,2,15,16,17,18,20}
    assert all({v for a,v in links if a==u}=={18,22} for u in [17,20])
    swap = lambda v:{17:20,20:17}.get(v,v)
    assert {(swap(a),swap(b)) for a,b in rel}==rel
    for u,v,f in [(1,17,{0:0,1:17}),(3,15,{0:0,1:1,2:2,3:15}),
                  (4,16,{0:0,1:1,2:2,3:15,4:16})]:
        assert set(f)==past[u]|{u} and set(f.values())==past[v]|{v}
        assert all(((a,b) in rel)==((f[a],f[b]) in rel) for a in f for b in f)
    B = [1,-9,16,-8,0]
    base = {(i,j):B[min(k,4)] for (i,j),k in counts.items()}
    for u in (17,20):
        row = {j:b for (i,j),b in base.items() if i==u and b}
        assert row=={7:16,8:-8,18:1,21:-9,22:1,23:16,24:-8 if n==25 else 16}
    assert n-sum(base.values())=={25:46,26:-48}[n]
    graphs[n] = par
    print('OK 02 |',n,len(rel),'Relationen,',len(links),'Links, B =',n-sum(base.values()),'Zukunft 17/20',sorted(fut[17]))

# Die Ausgabeklassen kommen aus der S3-Vorgabe. Die Klassifikation nutzt
# weder deren Isomorphieklassen noch den Konfliktindikator noch die Ereignisnamen.
tasks = ['knoten','links','a7']
targets = [r for r in table(3,'Klassen.csv') if r['Maske']=='0']
assert Counter(r['Aufgabe'] for r in targets)==dict(knoten=51,links=85,a7=85)
def solve(mask):
    marked = {i for bit,i in enumerate([0,1,2,3,7]) if mask&(1<<bit)}
    @lru_cache(None)
    def sig(n,v):
        return (v in marked, tuple(sorted(sig(n,i) for i in graphs[n][v])))
    cant = {t:defaultdict(set) for t in tasks}
    for r in targets:
        n,j,t=int(r['N']),int(r['Ziel']),r['Aufgabe']
        key = sig(n,j) if t=='knoten' else (sig(n,int(r['Eingang'])),sig(n,j))
        cant[t][key].add(r['Soll'])
    return {t:all(len(vals)==1 for vals in cant[t].values()) for t in tasks}
ok = [solve(k) for k in range(32)]
s3 = table(3,'Masken.csv')
assert len(s3)==32
for k,r in enumerate(s3):
    assert int(r['Maske'])==k
    assert ok[k]==dict(knoten=k&10==10,links=k&8==8,a7=False)
    assert all(ok[k][t]==int(r[t+'_OK']) for t in tasks)
print('OK 03 | 96 Urteile, erfolgreiche Masken:', {t:[i for i in range(32) if ok[i][t]] for t in tasks})

# Alle Konstanten im Widerspruch ab der analytischen Schranke g'' <= 6
# sind rational. Der Beweis der Ableitung steht im Bericht.
eps = Q(1,10**11)
w7 = Q(786361718748578919257229775609,2*10**32)
assert 16*w7>8*Q(1,2**20)
assert 1-3*eps/2>0
rows = table(1,'Randdaten.csv')
dp = [eps*Q(int(r['d_in_Millionsteln']),10**6) for r in rows]
assert len(rows)==22 and min(dp)==Q('1.901e-14') and max(dp)==Q('2.099e-14')
assert { (int(r['N']),int(r['d_in_Millionsteln'])) for r in rows }=={(int(r['N']),int(r['d_Millionstel'])) for r in table(4,'Pruefungen.csv')}
bounds = [v*(1-Q(17,2**21))/2 for v in dp]
assert all(q>Q('9.5049e-15') for q in bounds)
print('OK 04 | 22 Faelle, h* =', dec(min(dp)/2**22),'untere Grenze fuer max |R| =',dec(min(bounds)))
def tanh(x):
    y=(2*x).exp()
    return (y-1)/(y+1)
for s,dx in product(map(D,['0.001','0.8','10','24']),map(D,['1e-18','0.45','3'])):
    u,v=(-2*s).exp(),(-2*(s+dx)).exp()
    d=-(u-v)/((1+u)*(1+v))
    assert D('-0.5')<d<0
    assert abs(d+(tanh(s+dx)-tanh(s))/2)<D('1e-77')
print('OK 05 | 12 Dezimalproben der exakten tanh-Differenz')

# Endliche Tests fuer den Multiplikator. Alle Teilmengen moeglicher vorwaerts
# gerichteter Kanten auf vier nummerierten Knoten, einschliesslich transitiver.
sgn=lambda x:int(x>0)-int(x<0)
choices=list(combinations(range(4),2))
tests=0
for bits in range(64):
    A=[e for h,e in enumerate(choices) if bits>>h & 1]
    for phi in product([-1,0,1],repeat=4):
        s=[sgn(sum(phi[i] for i,k in A if k==j)) for j in range(4)]
        Z=sum(p*(p-t) for p,t in zip(phi,s))
        assert (Z==0)==(not any(phi))
        tests+=1
assert 0*(0-1)==0 and (0-1)**2==1
print('OK 06 |',tests,'Nullfeldproben mit Einheitsgewichten; Gegenbeispiel am Rand 1 -> 0')
N=10**24; mpos=N//2; mneg=mpos-1
e=Q(5,10**23)
assert e**2*(N-1)<Q('5e-11')**2
h=lambda f,g: mpos*(1-e*f)-mneg*(1-e*g)
assert h(Q('0.9'),Q('0.6')) < -6 and h(Q('0.6'),Q('0.9')) > 0
print('OK 07 | Mehrheit +1, gewichtete Summe',dec(h(Q('0.9'),Q('0.6'))))
G=lambda n:fac(n-1)
chi=lambda k: Q((G(5)//2)**(k-1)*G(2)*G(4),k*G(2*k)*G(2*(k+1)))
assert chi(2)==Q(1,20) and fac(2)*chi(2)==Q(1,10) and fac(3)*chi(3)==Q(1,350)
for q in [D('0.05'),D('0.10')]:
    p=(1-(1-2*q).sqrt())/2
    assert abs(2*p*(1-p)-q)<D('1e-79')
print('OK 08 | 4D, bedingte Anteile der Zweier- und Dreierketten 1/10 und 1/350')
for a,b,c in product((1,-1,1j,-1j),repeat=3):
    mass=lambda z:z.real**2+z.imag**2
    assert mass(a+b+c)-mass(a+b)-mass(a+c)-mass(b+c)+mass(a)+mass(b)+mass(c)==0
print('OK 09 | 64 Proben der I3-Identitaet')
H=D('67400')/D('3.0856775814913673e22')
nbar=(D(299792458)/(H*D('1.616255e-35')))**4
assert D('5.19e243')<nbar<D('5.21e243')
print('OK 10 | Hubble-Beispiel %.5E / %.5E' % (nbar,1/nbar.sqrt()))
assert eps*Q(5,10**15)==Q('5e-26')
for d in [eps,eps/2,eps/10,Q('0.2')]:
    r=1-d
    assert 1-2*r/(1+r*r)==d*d/(2-2*d+d*d)
print('OK 11 | epsilon(10^30)=5e-26; reiner Amplitudenverlust bei delta=1e-11 =',format(dec(eps**2/(2-2*eps+eps**2)),'.12E'))
print('ENDE | Alle Kontrollen erfuellt. Keine Bestätigung des Gesamtmodells.')

if '--originale' in sys.argv[1:]:
    import subprocess
    import tempfile
    for i in [2,3,4]:
        with tempfile.TemporaryDirectory() as td:
            # Nur die zuvor gegen konstante SHA-256-Werte geprüften Archive.
            archives[i].extractall(td)
            base=Path(td)/f'X6_SCALE_S{i}'
            out=subprocess.run([sys.executable,'-IBS','verify.py'],cwd=base,check=True,stdout=subprocess.PIPE).stdout
            assert b'PASS' in out
            print(f'S{i} | Originalpruefung ohne Fehler. Ergebnisprotokoll bytegleich:',out==(ROOT/'protokolle'/f'S{i}.txt').read_bytes())
            print(out.decode().splitlines()[-1])
