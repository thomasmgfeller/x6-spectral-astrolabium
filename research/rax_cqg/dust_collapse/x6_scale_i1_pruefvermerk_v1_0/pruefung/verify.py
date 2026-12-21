# SPDX-License-Identifier: Apache-2.0
"""X6-SCALE I1. Interne Nachrechnung von #596 und Ergänzungen, offline."""
import sys, json, hashlib, subprocess, contextlib, io
from pathlib import Path
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Bitte ohne Optimierung starten.")
root = Path(__file__).resolve().parent
base = root / 'research/rax_cqg/dust_collapse'
a, b, c, s, i = [
    base / n / 'pruefung' for n in ('p3_anfangsreaktionen_v0_1',
    'p3_autonomie_6_v0_1', 'p3_autonomie_7_v0_1', 'x6_scale_s2_v1_0',
    'x6_scale_integrationspruefung_v1_0')]
for p, h in json.loads((root / 'Quellen.json').read_bytes()).items():
    if hashlib.sha256((root / p).read_bytes()).hexdigest() != h:
        raise ValueError('SHA-256 ' + p)
for exe, ref in [('verify.py','Ergebnisse.json'),('kontrolllauf.py','Kontrolllauf.txt')]:
    out = subprocess.check_output([sys.executable,'-IBS',str(i/exe),str(root)])
    assert out.replace(b'\r\n',b'\n') == (i/ref).read_bytes()
    print('PASS | #596',ref,flush=True)

# Autonomie 6. Zwei Kontrollen der Zeitboxen, ausschliesslich ganzzahlig bzw. rational.
sys.path.insert(0,str(b))
import zeiten as t
import praefix_kontrolle as pk
data,tau,_ = t.lese(a)
graph = {n:t.graph(n,data) for n in (25,26)}
for n in graph:
    t.struktur(n,*graph[n])
assert all(graph[25][j][v] == graph[26][j][v]
           for j in (0,1) for v in (*t.INNER,3,16,18,19,21))
P,F,_ = graph[25]
count = 0
for row in json.loads((b/'Praefix.json').read_bytes()):
    g,k = row['g'],row['k']
    v,rr = t.vorlauf(g,k,tau[g][str(k)],P,F)
    t.grob(v,rr,P,F)
    for n in (25,26):
        count += t.zelle(row,n,v,rr,*graph[n][:2])
assert count == 2432
with contextlib.redirect_stdout(io.StringIO()):
    rows = pk.run(a/'Modell.json', b/'Praefix.json', True)
assert len(rows) == 76
delta = Q('0.000006135')
for g,k,u,h,total,*_ in rows:
    slope = Q('0.0252') if g=='H' else Q('0.0368')
    assert total == u+h and total/(1+slope) > 2*delta
print('PASS | 152 weite Zeitquader, 2432 Teilintervalle. Abstand > 2 x 0,000006135.')

# Prüfe die Konstruktion für beliebige innere Divergenzen an positiven und
# negativen Basisvektoren. Diese erzeugen mit nichtnegativen Faktoren den Raum.
model,_ = json.loads((a/'Modell.json').read_bytes())
for n in (25,26):
    E = set(map(tuple,model[str(n)]['E']))
    V = set(range(n)) - {0,1,2,8,9,10,n-1}
    past = {j:{i for i,k in E if j==k} for j in range(n)}
    assert past[16]=={0,1,2,15} and past[19]==past[16]|{16}
    assert past[21]=={0,1,2,15,16,17,19,20,22}
    assert past[21]-set().union(*(past[j] for j in past[21]))=={19,22}
    assert all(i<24 for i,j in E if j<24)
    small = {(i,j) for i,j in E if j<24}
    if n==25:
        shared = small
    else:
        assert shared==small
    for v in V:
        for sign in (-1,1):
            dest = next(j for j in (10,n-1) if (v,j) in E)
            f = {(0,v):max(0,-sign), (v,dest):max(0,sign)}
            assert f.keys()<=E and min(f.values())>=0
            div = [0]*n
            for (x,y),amount in f.items():
                div[x] += amount
                div[y] -= amount
            assert sum(div)==0 and all(div[j]==sign*(j==v) for j in V)
    print('PASS | N%d. %d gerichtete Basisfälle bei freien Rändern.'%(n,2*len(V)))

# Breitenvergleich. Die Kontrollrechnung oben prüft die Kontraktion auf dem
# Gesamtintervall und die scharfe Grenze. Hier folgen die rationalen Teilgrenzen.
s2 = json.loads((s/'Ergebnisse.json').read_bytes())
d0 = Q('0.001901')
lo,hi = Q(2,5),Q(3,5)
assert (lo*d0,hi*d0) == (Q('0.0007604'),Q('0.0011406'))
assert Q(1,3)<lo<=hi<1 and ((1+lo)/2,(1+hi)/2)==(Q(7,10),Q(4,5))
for r in s2['sharp_exclusion']:
    assert hi*d0 <= Q('0.0016596') < Q(r['strict_lower_abs_d'])
assert {z['N'] for z in s2['finite_width']}=={25,26}
for r in s2['finite_width']:
    assert Q(r['w16']) == Q('0.036') and Q(r['t10']) == 35
    assert Q(r['t9']) == Q({25:'21.51060938',26:'21.28410561'}[r['N']])
    assert Q(r['newton_upper'])+Q(r['q_upper'])*Q(r['radius']) < Q(r['radius'])
print('PASS | S2. Vergleich auf 0,4 bis 0,6 des Referenzwerts, Anteil 70 bis 80 Prozent.')

# Archivfälle. Die 22 disjunkten Gewichtsbereiche sind in #596 überprüft.
# 1/22 ist eine bedingte Folgerung für unabhängige gleichverteilte Vorgaben.
w = json.loads((c/'Zeugen.json').read_bytes())
ds = {Q(r['d']) for r in w}
assert len(ds)==11 and {(r['n'],Q(r['d'])) for r in w} == {(n,d) for n in (25,26) for d in ds}
result = json.loads((i/'Ergebnisse.json').read_bytes())
assert Q(result['min_Abstand_[0, 4096]']) > Q('6.4486e-7')
# Die Steigungskontrolle macht aus der Lücke bei identischem x einen
# robusten Paarabstand auch bei zwei verschiedenen x.
strips = json.loads((c/'Streifen.json').read_bytes())
for r in strips:
    if r['b']:
        assert abs(Q(r['a'],r['b'])) < Q('0.025')
    elif r['a']<0:
        for d in ds:
            assert (r['L']-r['m']*d)/r['a'] < Q('0.1')
assert Q('6.4486e-7')/Q('1.025') > 2*Q('3.1456e-7')
print('PASS | 11 Präparationen in je 2 Ordnungen. Alle 231 Bandvergleiche bestanden.')
print('Interne mathematische Nachrechnung. P3 bleibt HOLD.')

