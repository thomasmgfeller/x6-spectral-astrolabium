# SPDX-License-Identifier: Apache-2.0
"""Exakte Gegenprüfung der Orientierungen in der Tabellenzeile H, k=32.

    python3 -IBS streifen.py X6_Anfangsreaktionen Streifen.json

Aus dem Originalverzeichnis wird nur Modell.json gelesen. zeiten.py aus
Autonomie 6 muss neben diesem Prüfer liegen. W wird im angegebenen Intervall
geprüft, jeder Impuls in [-10^-7,10^-7] und alpha=d/K in [0,1/(5*2^21)].
a, b, m und L sind bereits mit Vorzeichen angegeben. Die Behauptung je
Eintrag ist a*w16 + b*w19 + m*d > L für jede zulässige Lösung.
"""
import argparse
import json
import sys
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from pathlib import Path

if not __debug__:
    raise RuntimeError('Prüfer ohne -O oder -OO starten.')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import zeiten

MODEL = '785552f24efe425bea60fc159e3a3c70e9a8b6fb46916f0ce32041d465006ea3'
S = 2**21
Z = (15,17,20,22)
D = 10**18                 # y, m, a, b, L und gespeicherte Zeitgrenzen
C = 10**11                 # Kopplungen
T = 24*D                   # Zeiten einschliesslich 19/6, alpha, W, p
A = 2*10**32               # vorgegebene Gewichte
SP = C*D*T                 # freie Spalten
FIX = A*SP                 # Konstante
assert T%6 == T%(5*S) == T%10**7 == A%2**20 == C%256 == 0
assert zeiten.S == S and zeiten.C == C and zeiten.SCALE == D and zeiten.Z == Z

def modell(n, daten):
    e = set(map(tuple,daten['E']))
    assert len(e) == len(daten['E']) == {25:190,26:205}[n]
    assert all(0 <= i < n and 0 <= j < n and i != j for i,j in e)
    assert all((i,j) in e for i,h in e for k,j in e if k == h)
    zusatz = {(15,16):-1,(16,18):-1,(17,18):-1,(18,7):-1,
              (22,7):-89*C//8,(22,21):19969*C//256}
    assert set(zusatz) <= e
    c = {}
    for i,j in e:
        r = sum((i,k) in e and (k,j) in e for k in range(n))
        c[i,j] = (1,-9,16,-8,0)[min(4,r)]*C + zusatz.get((i,j),0)
    assert all(c.get((20,j),0) - c.get((17,j),0) == int(j == 18) for j in range(n))
    assert sum(abs(c.get((20,j),0)) for j in range(n)) <= 67*C
    fest = dict.fromkeys(range(4),A//8)
    fest[7] = 786361718748578919257229775609
    for i in (*fest,*Z):
        assert Fraction(daten['fixed'][str(n+i)])*A == fest.get(i,0)
    fest[n-1] = A//2**20
    aus = (8,9,10,n-1)
    assert all(i not in aus or j in aus for i,j in e)
    return c,fest,aus

def minimum(linear,grenzen):
    # Affiner Ausdruck, ein zusammengefasster Koeffizient je Koordinate.
    return sum(v*grenzen[i][int(v < 0)] for i,v in linear.items())

def pruefe(d,graph):
    n = d['n']
    c,fest,aus = graph
    y = d['y']
    assert len(y)==n and all(type(v) is int for v in y)
    assert all(y[i]==0 for i in (0,1,2,*aus))
    a,b,m,L = (d[key] for key in ('a','b','m','L'))
    assert all(type(v) is int for v in (a,b,m,L))
    assert len(d['t'])==n and all(type(l) is type(h) is int and l<=h for l,h in d['t'])
    assert all(d['t'][i][0]==d['t'][i][1] for i in aus)
    wl,wh = d['W']
    assert type(wl) is type(wh) is int and 0<=wl<=wh<=4096
    grenzen = {i:(24*l,24*h) for i,(l,h) in enumerate(d['t'])}
    grenzen['alpha'] = (0,T//(5*S))
    grenzen['W'] = (wl*T,wh*T)
    for i in Z:
        grenzen['p',i] = (-T//10**7,T//10**7)
    # Summe y_i*J_i über alle Kanten. Subtraktion der Steller und
    # Impulszeilen ergibt null. Ergänze a*w16, b*w19 und m*d über
    # d=w18*(t18-t17)-alpha*Summe_j c20,j*w_j.
    zeilen = [defaultdict(int) for _ in range(n)]
    for (i,j),wert in c.items():
        f = (y[i]-y[j])*wert
        zeilen[j][j] += f
        zeilen[j][i] -= f
        if i==20:
            zeilen[j]['alpha'] -= wert*m
    zeilen[18][18] += C*m
    zeilen[18][17] -= C*m
    # Da keine Ausgangszeit in einer anderen Spalte mit nichtverschwindendem
    # Koeffizienten auftritt, genügen die unteren Hilfszeiten bei diesen
    # Steigungen, einschliesslich der festen positiven Spalte am Endpunkt.
    assert all(not zeilen[j].get(i,0) for i in aus for j in range(n) if i!=j)
    steig = {i:zeilen[i][i] for i in aus}
    assert min(steig.values()) > 0, ('Ausgangssteigungen',steig)
    variable = {16:a,19:b}
    frei = {j:minimum(z,grenzen) + variable.get(j,0)*C*T
            for j,z in enumerate(zeilen) if j not in fest and j not in Z}
    assert len(frei)==n-10
    assert min(frei.values()) > 0, ('Gewichtsspalten',{i:v for i,v in frei.items() if v<=0})
    # Gemeinsame Variablen der festen Spalten, einschliesslich der Steller,
    # erst nach Summieren aller zugehörigen Beiträge minimieren.
    u = defaultdict(int)
    for j,w in fest.items():
        for i,v in zeilen[j].items():
            u[i] += w*v
    u[3] -= A*C*S*y[3]
    u[7] -= A*C*S*y[7]
    u['W'] += A*C*y[3]
    for i in Z:
        u['p',i] -= A*C*y[i]
    konstant = A*C*(y[3]*(S*19*T//6 - 2048*T)+y[7]*7*S*T)
    untergrenze = konstant + minimum(u,grenzen)
    # Die freien positiven Gewichte machen die Endungleichung strikt,
    # selbst wenn L genau die berechnete untere Schranke ist.
    abstand = untergrenze-L*(FIX//D)
    assert 0 <= abstand < FIX//D, ('ungerundetes oder falsches L',L,'abgerundet',untergrenze*D//FIX)
    return untergrenze*D//FIX, min(frei.values())*D//SP, min(steig.values())//C

def lauf(original,datei):
    roh = (Path(original)/'Modell.json').read_bytes()
    assert sha256(roh).hexdigest()==MODEL
    daten,tau = json.loads(roh)
    graph = {n:modell(n,daten[str(n)]) for n in (25,26)}
    graphzeit = {n:zeiten.graph(n,daten) for n in (25,26)}
    for n in graph:
        zeiten.struktur(n,*graphzeit[n])
        assert all(graph[n][0].get((i,j),0)==graphzeit[n][1][j].get(i,0)
                   for i in range(n) for j in range(n))
    assert all(graphzeit[25][j][i]==graphzeit[26][j][i]
               for j in (0,1) for i in (*zeiten.INNER,3,16,18,19,21))
    P,F,_ = graphzeit[25]
    v,rr = zeiten.vorlauf('H',32,tau['H']['32'],P,F)
    zeiten.grob(v,rr,P,F)
    liste = json.loads(Path(datei).read_bytes())
    assert type(liste) is list and len(liste)==16
    erwartet = {(n,w,i,z) for n in (25,26) for w in ((0,4096),(2048,2049))
                for i in (16,19) for z in (D,-D)}
    kontrolliert = set()
    teile = 0
    werte = []
    for nr,d in enumerate(liste,1):
        n = d['n']
        assert type(n) is int and n in graph
        assert d.get('g','H')=='H' and d.get('k',32)==32
        try:
            Cmin,Dmin,Steigung = pruefe(d,graph[n])
            i,z = (19,d['b']) if d['b'] else (16,d['a'])
            typ = (n,tuple(d['W']),i,z)
            assert typ in erwartet, ('Orientierung fehlt oder doppelt',typ)
            erwartet.remove(typ)
            key = (n,tuple(d['W']),tuple(map(tuple,d['t'])))
            if key not in kontrolliert:
                box = {'g':'H','k':32,'W':d['W'],'t'+str(n):d['t']}
                teile += zeiten.zelle(box,n,v,rr,*graphzeit[n][:2])
                kontrolliert.add(key)
        except AssertionError as exc:
            raise AssertionError(('Zeile',nr,'N',n,'W',d['W'],str(exc))) from exc
        werte.append((Cmin,Dmin,Steigung))
        print('Zeile',nr,'N',n,'W',d['W'],'L',d['L'],'C_min',Cmin,
              'D_min',Dmin,'Steigung_min',Steigung)
    assert not erwartet and len(kontrolliert)==4
    print('PASS | 248 freie Spalten und 64 Ausgangssteigungen, Minima in 10^-18',
          min(z[1] for z in werte),min(z[2] for z in werte))
    print('PASS | H, k=32,',len(werte),'strikte Ungleichungen,',len(kontrolliert),
          'Zeitquader,',teile,'Teilintervalle. Untergrenzen in Einheiten 10^-18.')
    return werte

if __name__=='__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('original',type=Path)
    cli.add_argument('datei',type=Path)
    args = cli.parse_args()
    lauf(args.original,args.datei)

