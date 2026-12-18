# SPDX-License-Identifier: Apache-2.0
"""Zusätzlicher Offline-Test für das Paket Anfangsreaktionen.

python3 -IBS kontrolle.py X6_Anfangsreaktionen_Pruefpaket.zip
Als Argument ist auch das entpackte Studienverzeichnis möglich. Benötigt
zeiten.py neben dieser Datei. Keine Bibliotheken oder Programme des geprüften
Pakets werden ausgeführt. Die Zertifikate und das Modell sind Eingabedaten.

Nach der Zeitprüfung wird J als lineare Abbildung der Gewichte für feste
Zeiten ausgewertet. Zur Bestimmung der Extrema des gewichteten Ausdrucks
wird nacheinander genau eine Koordinate von der unteren zur oberen Grenze
bewegt. Die Änderungen addieren sich, da der Ausdruck in Zeiten, Stellwort,
Impulsen und alpha=d/K gemeinsam affin ist. Für gemeinsame Variablen werden
erst beide Ordnungen addiert. Jede gespeicherte Spalte der Grenzen.csv wird
mit dem rational nachgerechneten und nach unten gerundeten Wert verglichen.

Das Programm prüft die Implikation für vorhandene Lösungen. Weder Anker und
Nichtleere noch eine Interpretation der Parameter als Messwerte sind Teil
dieser Prüfung. Die Herleitung der analytischen Ungleichungen ist zusätzlich
zum Code erforderlich.
"""
from collections import defaultdict
from pathlib import Path
from zipfile import ZipFile
import argparse
import csv
import io
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from zeiten import C,S,Z,SCALE,graph,lese,pruefe

if not __debug__:
    raise RuntimeError('Ohne -O oder -OO starten.')

U=24*SCALE                         # Zeiten, W, p, alpha
A=2*10**32                         # Gewichte
F=C*SCALE*U                        # Skala der freien Spalten und Steigungen
B=A*F                              # Skala der festen Beiträge
assert U%(5*S)==U%6==U%10**7==A%2**20==0
P=U//10**7
MAX_ALPHA=U//(5*S)


def lokaler_test(d,n,G):
    _,inc,out=G
    t=d['t'+str(n)]
    y=d['y'+str(n)]
    m=d['m'] if n==25 else -d['m']
    aus=(8,9,10,n-1)
    assert len(y)==n and all(type(x) is int for x in y)
    assert all(y[j]==0 for j in aus)
    fest={0:A//8,1:A//8,2:A//8,3:A//8,7:786361718748578919257229775609,n-1:A//2**20}
    frei=sorted(set(range(n))-set(fest)-set(Z))
    anfang=[24*l for l,h in t]
    a,b=d['W']
    def wert(x,alpha=0,w=a,imp=None):
        # Jede Zeile der Originalreaktion ist die Differenz aus der
        # Ausgangssumme und dem mit dem Eigengewicht multiplizierten G_i.
        spalten=[0]*n
        reaktionen=[0]*n
        for i in range(n):
            gi=sum(c*(x[i]-x[j]) for j,c in inc[i].items())
            spalten[i]-=y[i]*gi
            reaktionen[i]-=fest.get(i,0)*gi
            for j,c in out[i].items():
                f=c*(x[j]-x[i])
                spalten[j]+=y[i]*f
                reaktionen[i]+=fest.get(j,0)*f
        assert sum(reaktionen)==0
        fix=sum(v*r for v,r in zip(y,reaktionen,strict=True))
        # Zusatz aus der Differenz J20-J17. Sein rechter Wert ist m*d.
        spalten[18]+=m*C*(x[18]-x[17])
        for j,c in out[20].items():
            spalten[j]-=m*alpha*c
        fix-=m*alpha*sum(fest.get(j,0)*c for j,c in out[20].items())
        assert fix==sum(spalten[j]*v for j,v in fest.items())
        # Die Stellersteifigkeit ist S, auch wenn die Kanalkonstante K>S ist.
        soll=y[3]*(S*(x[3]-19*U//6)-U*(w-2048))+y[7]*S*(x[7]-7*U)
        soll+=sum(y[i]*(P if i==imp else -P) for i in Z)
        return [spalten[j] for j in frei],fix-A*C*soll
    basis,konst=wert(anfang)
    mins=basis[:]
    diff={}
    slopes=[]
    for i,(l,h) in enumerate(t):
        if i in aus:
            assert l==h
            test=anfang[:]
            test[i]+=U
            q,r=wert(test)
            # Der Impuls in einer Ausgangszeit darf ausser deren eigener
            # Gewichtskoordinate keinen anderen Term verändern.
            assert all(v==w for j,v,w in zip(frei,q,basis,strict=True) if j!=i)
            if i==n-1:
                assert (r-konst)%fest[i]==0
                slopes.append((r-konst)//fest[i])
            else:
                assert r==konst
                slopes.append(q[frei.index(i)]-basis[frei.index(i)])
        elif h>l:
            test=anfang[:]
            test[i]=24*h
            q,r=wert(test)
            diff[n,i]=r-konst
            for j,v in enumerate(q):
                mins[j]+=min(0,v-basis[j])
    q,r=wert(anfang,alpha=MAX_ALPHA)
    diff['alpha']=r-konst
    for j,v in enumerate(q):
        mins[j]+=min(0,v-basis[j])
    for i in Z:
        q,r=wert(anfang,imp=i)
        assert q==basis
        diff['p'+str(i)]=r-konst
    q,r=wert(anfang,w=b)
    assert q==basis
    diff['W']=r-konst
    assert len(mins)==n-10 and len(slopes)==4
    return konst,diff,min(mins),min(slopes)


def zeile(d,graphen):
    assert d['y25'][0]==SCALE and all(d['y25'][i]==-d['y26'][i] for i in (0,1,2))
    m=d['m']
    assert type(m) is int and m>0
    f,g,h,j=[[] for _ in range(4)]
    for n in (25,26):
        b,delta,mn,sl=lokaler_test(d,n,graphen[n])
        f.append(b)
        g.append(delta)
        h.append(mn)
        j.append(sl)
    # Referenz ist die untere Ecke aller Koordinaten. Bei gemeinsamem
    # Parameter wird die Ecke gemeinsam, andernfalls einzeln gewechselt.
    def untergrenze(gemeinsam):
        sprung=defaultdict(int)
        for n,schritte in enumerate(g):
            for name,diff in schritte.items():
                key=name if name in gemeinsam else (n,name)
                sprung[key]+=diff
        return sum(f)+sum(min(x,0) for x in sprung.values())
    c=untergrenze({'W','alpha',*('p'+str(i) for i in Z)})
    cp=untergrenze({'W'})
    cpp=untergrenze(set())
    norm=sum(map(abs,d['y25'][:3]))
    assert c>=cp>=cpp>0 and min(h)>0 and min(j)>0
    return [d['g'],d['k'],*d['W'],*d['y25'][:3],c*SCALE//B,c*SCALE**2//(B*norm),
            min(h)*SCALE//F,min(j)*SCALE//F,cp*SCALE**2//(B*norm),cp*SCALE**2//(B*m),m,
            cpp*SCALE**2//(B*m)]


def kontrolliere(p):
    pruefe(p)
    modell,tau,daten=lese(p)
    if p.is_dir():
        expected=(p/'Grenzen.csv').read_bytes()
        stats=json.loads((p/'Bilanz.json').read_bytes())
    else:
        with ZipFile(p) as z:
            expected=z.read('X6_Anfangsreaktionen/Grenzen.csv')
            stats=json.loads(z.read('X6_Anfangsreaktionen/Bilanz.json'))
    graphen={n:graph(n,modell) for n in (25,26)}
    rows=[zeile(d,graphen) for d in daten]
    reader=csv.reader(io.StringIO(expected.decode('utf8')))
    header=next(reader)
    assert header=='Reihe k W_links W_rechts y0 y1 y2 C_min Norm_min D_min Steigung_min Norm_bei_gleichem_d_getrennte_K_p d_Differenz_min Betrag_m'.split()
    for x,y in zip(reader,rows,strict=True):
        assert x==list(map(str,y[:-1])),(x,y)
    assert stats['Nenner']==SCALE
    for key in ('H','G','gesamt'):
        teil=[r for r in rows if key=='gesamt' or r[0]==key]
        assert len(teil)==stats[key]['Zellen']
        for i in range(7,13):
            assert min(r[i] for r in teil)==stats[key][header[i]]
        for i,name in [(7,'C_Zelle'),(8,'Norm_Zelle')]:
            assert min(teil,key=lambda x:x[i])[:4]==stats[key][name]
    h32,=[r for r in rows if r[:4]==['H',32,2048,2304]]
    assert stats['Beispiel_H32']==dict(zip(header,h32[:-1],strict=True))
    print('PASS | 43 648 freie Gewichtsspalten, 11 264 Auslaufsteigungen.')
    print('PASS | 1408 Zeilen von Grenzen.csv und Kennzahlen von Bilanz.json.')
    print('Normgrenze, d-Grenze bei gleichem W und getrennten W, je in 10^-18')
    print(*(min(r[i] for r in rows) for i in (8,12,14)))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paket',type=Path)
    kontrolliere(parser.parse_args().paket)
