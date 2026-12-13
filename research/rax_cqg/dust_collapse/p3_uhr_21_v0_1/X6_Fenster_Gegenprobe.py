"""Zusatzprüfung zum X6-Nullknotenpaket. Python 3.12, Standardbibliothek.
Aufruf im Ordner mit dem Original-ZIP
    python3 -B X6_Fenster_Gegenprobe.py
Optional als erstes Argument den Pfad zum unveränderten ZIP angeben.
Die gekreuzten Eingaben testen nur die Fensterformel. Es werden keine
stationären Historien erzeugt und keine kausalen Eingriffe simuliert.
"""
import csv, hashlib, io, json, sys, zipfile
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path

def read_inputs(path):
    data=path.read_bytes()
    if hashlib.sha256(data).hexdigest()!='70ae58db210cb50e1f7a4df2729a910010b5610720e29f86030b7cd2a4c5e509':
        raise ValueError('Unerwartete SHA-256 des Originalpakets')
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        def rows(name):
            return z.read('X6_Nullknoten_und_NQK/Eingaben/'+name).decode('utf-8').splitlines()
        states={}
        for v in map(json.loads,rows('Bereiche.jsonl')):
            key=v['fall'],v['id']
            assert key not in states
            states[key]={}
            for k in [3,7,21]:
                c,h=F(v['zentrum'][k]),F(v['radius'][k])
                assert h>=0
                states[key][k]=(c-h,c+h)
        pairs=[(r['Fall'],'A'+r['i'],'A'+r['j']) for r in csv.DictReader(rows('Paare_96.csv'))]
        pairs.extend((r['Fall'],'H-','H+') for r in csv.DictReader(rows('Kontrolle_32.csv')))
    assert len(pairs)==128 and len(states)==256
    assert {(k,m) for k,i,j in pairs for m in (i,j)}==set(states)
    return states,pairs

def window(x,y,z):
    # x=y3, y=y7, z=y21. Die Grenzen sind über der ganzen Box gültig.
    assert x[1]<y[0]
    lower=z[0]-(17*x[1]+15*y[1])/32
    inside=(15*x[0]+17*y[0])/32-z[1]
    outside=z[0]-(15*x[1]+17*y[1])/32
    assert lower>0 and max(inside,outside)>0
    return int(inside>0),min(lower,max(inside,outside))

def main():
    if not __debug__:raise SystemExit('Bitte ohne -O starten')
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().with_name('X6_Nullknoten_und_NQK_Pruefpaket.zip')
    states,pairs=read_inputs(path)
    counts=Counter()
    margins=[]
    for k,i,j in pairs:
        pair=[states[k,i],states[k,j]]
        original=[window(p[3],p[7],p[21])[0] for p in pair]
        counts[i[0],*original]+=1
        for s,t,u in product((0,1),repeat=3):
            label,gap=window(pair[s][3],pair[t][7],pair[u][21])
            assert label==original[s],(k,i,j,s,t,u)
            margins.append(gap)
    assert counts==Counter({('A',0,1):66,('A',0,0):11,('A',1,1):19,('H',0,1):32})
    assert len(margins)==1024 and min(margins)>F('1.5198e-7')
    print('PASS | 128 Paare, je 8 formale Kombinationen, 98 Wechsel und 30 konstante Paare.')
    print('Das Urteil stimmt jeweils mit dem des Feldes überein, aus dem y3 stammt.')
    print('Untergrenze des kleinsten Abstands zu einer Fenstergrenze als Bruch',min(margins))
    print('Keine Aussage über stationäre Zulässigkeit der Mischungen oder frühe Messbarkeit.')
if __name__=='__main__':main()
