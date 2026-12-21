"""Interne Gegenprüfung der Integrationsvorschläge. Python >=3.11 ohne Zusatzpakete.
python3 -IBS verify.py /pfad/zum/repo   oder   python3 -IBS verify.py --online
Es werden nur JSON-Dateien eingelesen. Der Code führt keine Downloads als Programm aus.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
from urllib.request import urlopen

if not __debug__:
    raise RuntimeError("Mit aktiven Prüfanweisungen starten.")
SHA = "82aba6315f1efe80142fc8fdce946612312449a5"
BASE = "research/rax_cqg/dust_collapse/"
URL = "https://raw.githubusercontent.com/thomasmgfeller/x6-spectral-astrolabium/" + SHA + "/"
FILES = {
    "Modell": "785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3",
    "Zertifikate": "3db94800f4db7176ad4349fab336831e2a3601f6183eaeb8a0509d888075a44c",
    "Zeugen": "2047293cea1892d5f41bfb3bb67708f594993819d59d12d0f99ee2269cc78ce0",
    "Streifen": "d1b06bdb8a5db2c50d9c13d67e4f2abe1e1e372d902579f21a2c6e94aa4c2d43",
}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("repo", nargs="?", type=Path)
parser.add_argument("--online", action="store_true")
args = parser.parse_args()
if bool(args.repo) == args.online:
    parser.error("Genau ein Repo-Verzeichnis oder --online angeben.")

def read(name):
    study = "p3_anfangsreaktionen" if name in ("Modell","Zertifikate") else "p3_autonomie_7"
    path = BASE + study + "_v0_1/pruefung/" + name + ".json"
    if args.online:
        with urlopen(URL + path, timeout=60) as response:
            raw = response.read(6000000)
    else:
        raw = (args.repo / path).read_bytes()
    if sha256(raw).hexdigest() != FILES[name]:
        raise ValueError("SHA-256 " + path)
    return json.loads(raw)

model, table = read("Modell")
cells, witnesses, strips = (read(k) for k in ("Zertifikate","Zeugen","Streifen"))
assert len(cells) == 1408 and len(witnesses) == 22
EPS = Q(1,10**11)
Z = (15,17,20,22)
extra = {(15,16):-EPS, (16,18):-EPS, (17,18):-EPS, (18,7):-EPS,
         (22,7):-Q(89,8), (22,21):Q(19969,256)}
report = {"commit": SHA, "sha256": FILES}
assert sum(map(len, table.values())) == 76
for row in table.values():
    for v in row.values():
        assert Q(v[1]) == Q(v[2])
        assert Q(v[3]) - Q(5,10**7 * 2**21) > 5

graphs = {}
def graph(n):
    V = set(range(n))
    E = set(map(tuple,model[str(n)]["E"]))
    past = {j:{i for i,b in E if j==b} for j in V}
    future = {i:{j for a,j in E if a==i} for i in V}
    assert all(i in V and j in V and past[i] < past[j] for i,j in E)
    links = {(i,j) for i,j in E if not future[i] & past[j]}
    assert (len(E),len(links)) == {25:(190,40),26:(205,45)}[n]
    assert extra.keys() <= links
    c = {(i,j):(1,-9,16,-8,0)[min(4,len(future[i]&past[j]))] + extra.get((i,j),0)
         for i,j in E}
    def swap(i):
        return 37-i if i in {17,20} else i
    assert {(swap(i),swap(j)) for i,j in E} == E
    assert c[17,18]-c[20,18] == -EPS
    assert {i for i,j in links if j==18} == {16,17,20}
    assert {i for i,j in links if j==21} == {19,22}
    assert past[21] == {0,1,2,15,16,17,19,20,22}
    assert 18 not in past[21] | future[21]
    assert past[16] == {0,1,2,15} and past[19] == past[16] | {16}
    assert past[17] == past[20] == {0}
    assert all((i,j) not in E and (j,i) not in E for i in [16,19] for j in [3,17,20,22])
    assert [c[i,15] for i in sorted(past[15])] == [16,-9,1]
    assert [c[i,22] for i in sorted(past[22])] == [-8,1,1,1]
    assert not future[10] and past[1] == {0} and not past[0]
    assert {(i,a) for (i,j),a in c.items() if j==10 and a} == {
        (7,16),(8,-9),(9,1),(14,-8),(18,-8),(19,-8),(22,-8)}
    assert {14,18,19,22} <= past[7] and {(7,8),(8,9),(9,10)} <= E
    assert all(past[i] <= set(range(24)) for i in range(24))
    maxima = {i:len(E)-len(past[i]) for i in V if not future[i]}
    if n==26:
        assert maxima=={10:184,25:189} and 190 not in maxima.values()
    report[str(n)] = {"Relationen":len(E),"Links":len(links),
                      "Relationen_nach_Entfernung_eines_Maximums":maxima}
    return c

graphs = {n:graph(n) for n in (25,26)}
assert {k:v for k,v in graphs[25].items() if max(k)<24} == {
    k:v for k,v in graphs[26].items() if max(k)<24}

# Zweites Vorzeichen. Maximale Hülle der veröffentlichten Zeitschranken.
# Bei den Ausgängen werden nur untere Grenzen benutzt. Ihre Steigungen sind >=0.
Y = (1,1,0,0,0,-7,-3,0,0,0,0,-3,-3,1,-1,-3,-5,5,0,-10,0,10,10,0,0,0)
def cut(n):
    T = n-1
    B = (8,9,10,T)
    y = Y[:n]
    assert all(y[i]==0 for i in (*B,3,7))
    times = [row["t"+str(n)] for row in cells]
    low = [Q(min(t[i][0] for t in times),10**18) for i in range(n)]
    high = [Q(max(t[i][1] for t in times),10**18) for i in range(n)]
    fixed = {0:Q(1,8),1:Q(1,8),2:Q(1,8),3:Q(1,8),
             7:Q(786361718748578919257229775609,2*10**32),T:Q(1,2**20)}
    cols = [[0]*n for _ in range(n)]
    for (i,j),c in graphs[n].items():
        a = c*(y[i]-y[j])
        cols[j][j] += a
        cols[j][i] -= a
    assert all(row[b]>=0 for row in cols for b in B)
    assert [cols[b][b] for b in B] == [1,0,8,0]
    mins = [sum(a*(l if a>=0 else u) for a,l,u in zip(row,low,high)) for row in cols]
    free = min(mins[j] for j in range(n) if j not in fixed and j not in Z)
    total = sum(v*mins[j] for j,v in fixed.items())
    bound = total - Q(sum(abs(y[i]) for i in Z),10**7)
    assert free>Q(".024") and bound>Q("1.045")
    report[str(n)].update({"min_D_frei":str(free),"fest_unten":str(total),
                           "J0_plus_J1_unten":str(bound)})
for n in graphs:
    cut(n)


# Genaue Tests an den 22 gerundeten Zentren. Der Existenzbeweis selbst
# läuft gesondert mit dem im README verlinkten Originalprogramm.
keys = sorted((r["n"], Q(r["d"])) for r in witnesses)
assert len(set(keys))==22
h = EPS*Q(1901,10**6)/(2**22)
assert h == Q("4.532337188720703125e-21")
errors = []
for row in witnesses:
    n,d = row["n"],Q(row["d"])
    assert (row["k"],row["g"],row["K"],row["W"]) == (32,"H",2**22,2049)
    t = [Q(v,10**72) for v in row["center"][:n]]
    w = [Q(v,10**72) for v in row["center"][n:]]
    assert len(t)==len(w)==n
    assert t[20]-t[17]==EPS*d/row["K"]>=h
    F,J = [Q(19)]*n,[Q(0)]*n
    for (i,j),c in graphs[n].items():
        diff = t[j]-t[i]
        assert diff>0
        F[j] += c*diff**2
        f = c*w[j]*diff
        J[i] += f
        J[j] -= f
    assert sum(J)==0 and sum(a*b for a,b in zip(t,J))==sum(b*(19-a) for a,b in zip(F,w))
    assert J[10]>15*w[10]*(t[10]-t[7])>0 and J[0]+J[1]>Q("1.045")
    assert F[15]>0 and F[17]>0 and F[20]>0 and F[22]<0
    targets = {17:-EPS*d/2,20:EPS*d/2,3:2**21*(t[3]-Q(19,6))-1,7:2**21*(t[7]-7)}
    errors.extend(abs(F[j]) for j in [4,5,6,11,12,13,14,16,18,19,21,*range(23,n-1)])
    errors.extend(abs(J[i]-targets.get(i,0)) for i in range(3,n-1) if i not in (8,9,10))
assert max(errors) < Q("1.01e-66")
report["Maximalrest_Zentren"] = str(max(errors))

# Trennung gegebener affiner Gewichtsbänder, keine Neuberechnung ihrer Herleitung.
for W in ([0,4096],[2048,2049]):
    def limit(key, x, sign):
        n,d = key
        z, = (v for v in strips if v["n"]==n and v["W"]==W and v["b"]==sign*10**18)
        return (z["L"]-z["a"]*x-z["m"]*d)/z["b"]
    gaps = [limit(b,x,1)-limit(a,x,-1) for a,b in combinations(keys,2) for x in (Q(0),Q(1,10))]
    assert len(gaps)==462 and min(gaps)>Q("6.4486e-7")
    report["min_Abstand_"+str(W)] = str(min(gaps))

# S2. σ und φ sind hier nur die Antworten bei vorgegebenem x.
def reader(x,width):
    s = min(1,max(-1,x/width))
    return s,x*s+width*(1-s*s)/2
for n,d in keys:
    x=EPS*d/2**22
    assert reader(x,h)==reader(x,h/3)==(1,x)
x = h/2
s,phi = reader(x,h)
assert s==Q(1,2) and (1+s)/2==Q(3,4)
assert phi-x*s==3*h/8 and reader(x,h/3)==(1,x)
assert Q(1901,2*10**6)<Q("0.0016596")
report["h_Stern"] = str(h)
report["fehlender_Term_in_Einheiten_Dh"] = str((phi-x*s)/h)

# Reeller Zweiwegtest, Zustand |0>, Q=diag(1,1,2).
# Die beiden Rotationen sind unten mit ihrem Faktor sqrt(2) dargestellt.
# Zweigvektoren sind Produkte zweier Matrixelemente, geteilt durch 2.
U = ((1,-1,0),(1,1,0),(0,0,1))
assert all(U[i][2]==U[2][i]==0 for i in range(2))
assert all(sum(U[i][k]*U[j][k] for k in range(2))==2*(i==j) for i in range(2) for j in range(2))
vec = [tuple(Q(U[a][b]*U[a][0],2)*(b==k) for k in range(2))
       for b in range(2) for a in range(2)]
D = [[sum(p*q for p,q in zip(v,w)) for w in vec] for v in vec]
assert sum(map(sum,D))==1
assert D[0][1]==Q(1,4) and D[2][3]==-Q(1,4)
assert all(sum(D[i][k]*D[k][j] for k in range(4))==D[i][j]/2 for i in range(4) for j in range(4))
assert sum(D[i][j] for i in (0,1) for j in (0,1))==1
assert D[0][0]+D[1][1]==Q(1,2)
report["4D_bei_Phase_null"] = [[int(4*z) for z in row] for row in D]
report["Status"]="PASS"
print(json.dumps(report,sort_keys=True,ensure_ascii=False,indent=2))

