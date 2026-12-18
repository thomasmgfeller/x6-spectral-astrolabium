# SPDX-License-Identifier: Apache-2.0
"""Unabhängige Eckprüfung der Trennung in Autonomie 5.

python3 -IBS ecken.py [Modell.json oder X6_Autonomie_Schritt_5_Pruefpaket.zip] [Zertifikate.json] [--getrennt]

Nur Modell.json und die zu prüfenden Datensätze werden ausgewertet.
Die Zeitquader, ihre unteren Grenzen an den vier Ausgängen und 0<d≤0,2
werden vorausgesetzt. Alle Rechnungen mit den Kanten sind ganzzahlig.
Die Steigungen an den Ausgängen, jede freie Gewichtsspalte und die gesamte
konstante Summe müssen strikt positiv sein. Der gemeinsame Parameter d/K,
das gemeinsame W und die vier gemeinsamen p werden für die Konstanten erst
nach Addition beider Ordnungen variiert. Die Zeitkoordinaten innerhalb einer
Ordnung sind je Ereignis zusammengefasst. Für affine Funktionen ist das
Minimum auf dem Quader die Summe der Minima über disjunkte Variablenblöcke
zuzüglich der Konstanten. Für jeden Block werden alle Ecken durchlaufen.

Optional erlaubt --getrennt für beide Ordnungen getrennte p und K sowie
getrennte W im selben Teilintervall. Die linke Seite ist dann
y·(J25−J26) + m*(d25−d26) mit den ersten drei Komponenten von y25.
Die strikte Positivität aller freien Gewichtsspalten liefert für jede
Zelle eine strikte Untergrenze durch deren konstanten Anteil. Division
durch die Einsnorm von y bei gleichem d bzw. durch |m| bei gleichem J
liefert die zwei zusätzlichen Grenzen. Das ist eine notwendige Bedingung
für vorhandene Lösungen. Es wird keine Existenz behauptet.
"""
from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import argparse
import json

if not __debug__:
    raise RuntimeError("Prüfungen aktivieren. Ohne -O oder -OO ausführen.")

BASIS = Path(__file__).resolve().parent
SHA3 = '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
SHA5 = '57f1d9012a455ae76d4f388b545ddce9df6380bbebcfa3face5ef60589c87ae0'
NENNER = 10**18
C = 10**11                      # Kantenkoeffizienten einschliesslich epsilon
T = 24*NENNER                   # Zeiten, p, W, d/K und 19/6
A = 2*10**32                    # Festgehaltene Gewichte
K = 2**21
Z = (15,17,20,22)
ALPHA = T//(5*K)
assert ALPHA*5*K == T and T%6 == 0 and T%10**7 == 0 and A%2**20 == 0
SPALTE = C*NENNER*T
FEST = SPALTE*A
STEIGUNG = C*NENNER


def lesen(archiv):
    data = Path(archiv).read_bytes()
    if sha256(data).hexdigest() == SHA3:
        return json.loads(data)
    assert sha256(data).hexdigest() == SHA5
    for stufe in (5,4,3):
        with ZipFile(BytesIO(data)) as z:
            pfad = f"X6_Autonomie_Schritt_{stufe}/"
            if stufe == 3:
                raw = z.read(pfad+'Vorstudie/Eingaben/Modell.json')
                assert sha256(raw).hexdigest() == SHA3
                return json.loads(raw)
            data = z.read(pfad+f'X6_Autonomie_Schritt_{stufe-1}_Pruefpaket.zip')


def kanten(n, modell):
    daten = modell[str(n)]
    E = set(map(tuple,daten['E']))
    assert len(E) == len(daten['E']) == {25:190,26:205}[n]
    assert all(0<=i<n and 0<=j<n and i!=j for i,j in E)
    assert all((i,l) in E for i,j in E for h,l in E if h==j)
    zusatz = {e:-1 for e in [(15,16),(16,18),(17,18),(18,7)]}
    zusatz[22,7] = -89*C//8
    zusatz[22,21] = 19969*C//256
    assert zusatz.keys() <= E
    # Konvention aus Autonomie 5, § 2. Die Kanten werden am Ziel gesammelt.
    ein = [[] for _ in range(n)]
    for i,j in sorted(E):
        r = sum((i,k) in E and (k,j) in E for k in range(n))
        c = C*(1,-9,16,-8,0)[min(r,4)]+zusatz.get((i,j),0)
        if c:
            ein[j].append((i,c))
    assert all(dict(ein[j]).get(20,0)-dict(ein[j]).get(17,0)==int(j==18)
               for j in range(n))
    # Bei 17 und 20 ist das Gewicht null. Die Differenz der Reaktionen
    # liefert daher w18*(t18-t17) - (d/K)*sum(c20,j*w_j) = d.
    fest = {i:A//8 for i in range(4)}
    fest[7] = 786361718748578919257229775609
    fest[n-1] = A//2**20
    for i in (*range(4),7,*Z):
        f = daten['fixed'][str(n+i)].split('/')
        assert A*int(f[0]) == fest.get(i,0)*(int(f[1]) if len(f)>1 else 1)
    return ein,fest


def ecken(spruenge):
    # Wahl je Variable zwischen linkem und rechtem Ende. Ein Sprung ist
    # stets die gesamte Änderung der jeweiligen Variablen im Ausdruck.
    # Die Blöcke enthalten disjunkte Variablen. Die Minimierung ist exakt.
    aktiv = [x for x in spruenge if x]
    minimum = anzahl = 0
    for start in range(0,len(aktiv),9):
        werte = [0]
        for h in aktiv[start:start+9]:
            werte += [wert+h for wert in werte]
        minimum += min(werte)
        anzahl += len(werte)
    return minimum,anzahl


def pruefe(d,graph,getrennt=False):
    links,rechts = d['W']
    assert type(links) is type(rechts) is int and 0<=links<=rechts<=4096
    assert type(d['m']) is int and type(d['k']) is int
    assert all(d['y25'][i]+d['y26'][i]==0 for i in range(3))
    grund = 0
    schritt = defaultdict(int)
    steigungen = []
    freie = []
    eckzahl = 0
    for n,m in ((25,d['m']),(26,-d['m'])):
        ein,fest = graph[n]
        gruppe = n if getrennt else 0
        y = d[f'y{n}']
        t = d[f't{n}']
        assert len(y)==len(t)==n and all(type(v) is int for v in y)
        assert all(type(a) is type(b) is int and a<=b for a,b in t)
        lo = [24*a for a,b in t]
        delta = [24*(b-a) for a,b in t]
        aus = (8,9,10,n-1)
        assert all(y[j]==0 and delta[j]==0 for j in aus)
        assert all(y[j]==0 for j in range(n) for i,c in ein[j] if i in aus)
        # Für jede frei variierbare Auslaufzeit gibt es deshalb nur den
        # Beitrag der Kanten an ihrem Ziel. Ihre Steigung wird unten geprüft.
        for j in range(n):
            if j in Z:
                continue
            wert = 0
            steigung = 0
            schub = defaultdict(int)
            for i,c in ein[j]:
                # Beitrag eines Flusses zu y_i J_i und y_j J_j.
                faktor = c*(y[i]-y[j])
                wert += faktor*(lo[j]-lo[i])
                steigung += faktor
                schub[n,j] += faktor*delta[j]
                schub[n,i] -= faktor*delta[i]
                if i==20:
                    schub['alpha',gruppe] -= c*m*ALPHA
            if j==18:
                wert += m*C*(lo[18]-lo[17])
                schub[n,18] += m*C*delta[18]
                schub[n,17] -= m*C*delta[17]
            if j in aus:
                steigungen.append(steigung)
            if j in fest:
                grund += fest[j]*wert
                for idx,beitrag in schub.items():
                    schritt[idx] += fest[j]*beitrag
            else:
                minimum,zahl = ecken(schub.values())
                freie.append(wert+minimum)
                eckzahl += zahl
        # Stellergleichungen. Die Multiplikatoren stehen in End-Einheiten.
        faktor3 = A*C*y[3]
        faktor7 = A*C*y[7]
        grund -= faktor3*(K*(lo[3]-19*T//6)-(links-2048)*T)
        grund -= faktor7*K*(lo[7]-7*T)
        schritt[n,3] -= faktor3*K*delta[3]
        schritt[n,7] -= faktor7*K*delta[7]
        schritt['W',gruppe] += faktor3*T*(rechts-links)
        # J_i=p_i, untere Ecke p_i=-10^(-7).
        for i in Z:
            wert = A*C*y[i]*(T//10**7)
            grund += wert
            schritt['p',gruppe,i] -= 2*wert
    minimum,zahl = ecken(schritt.values())
    konstante = grund+minimum
    assert len(freie)==31 and len(steigungen)==8
    assert min(freie)>0 and min(steigungen)>0 and konstante>0, (
        d['g'],d['k'],d['W'],min(freie),min(steigungen),konstante)
    return min(freie),min(steigungen),konstante,eckzahl+zahl


def kontrolle(archiv,datei,getrennt=False):
    modell,tau = lesen(archiv)
    graph = {n:kanten(n,modell) for n in (25,26)}
    daten = json.loads(Path(datei).read_bytes())
    assert type(daten) is list and daten
    bereiche = defaultdict(list)
    ergebnisse = []
    jgrenzen = []
    dgrenzen = []
    for d in daten:
        ergebnisse.append(pruefe(d,graph,getrennt))
        konst = ergebnisse[-1][2]
        norm = sum(abs(y) for y in d['y25'][:3])
        assert norm and d['m']>0
        jgrenzen.append(konst*NENNER**2//(FEST*norm))
        dgrenzen.append(konst*NENNER**2//(FEST*abs(d['m'])))
        bereiche[d['g'],d['k']].append(d['W'])
    alle = {(g,k) for g,b in [('H',32),('G',6)] for k in range(-b,b+1) if k}
    assert set(bereiche) == alle == {(g,int(k)) for g in tau for k in tau[g]}
    for grenzen in bereiche.values():
        grenze = 0
        for l,r in sorted(grenzen):
            assert l<=grenze
            grenze = max(grenze,r)
        assert grenze==4096
    dmin,smin,cmin,zahlen = zip(*ergebnisse,strict=True)
    print('Getrennte p, K und W in derselben Zelle.' if getrennt else 'Gemeinsame p, K und W.')
    print('PASS |',len(bereiche),'Paare aus Reihe und k,',len(daten),'Zellen,',
          sum(zahlen),'Blockecken.')
    print('PASS | je Zelle 31 freie Spalten, 8 Steigungen und eine Konstante.')
    print('Abgerundete Minima in Einheiten 10^-18',
          min(dmin)*NENNER//SPALTE,min(smin)*NENNER//STEIGUNG,min(cmin)*NENNER//FEST)
    print('Untergrenze der Maximumsnorm von ΔJ bei gleichem d in 10^-18',min(jgrenzen))
    if getrennt:
        print('Untergrenze für Δd bei gleichem J in 10^-18',min(dgrenzen))
    return (min(dmin)*NENNER//SPALTE,min(smin)*NENNER//STEIGUNG,min(cmin)*NENNER//FEST,
            min(jgrenzen), min(dgrenzen), sum(zahlen))


if __name__=='__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('archiv',type=Path,nargs='?',default=BASIS/'Modell.json')
    cli.add_argument('datei',type=Path,nargs='?',default=BASIS/'Zertifikate.json')
    cli.add_argument('--getrennt',action='store_true')
    args = cli.parse_args()
    kontrolle(args.archiv,args.datei,args.getrennt)
