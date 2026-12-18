# SPDX-License-Identifier: Apache-2.0
"""Nachträgliche Folgerung für H, k=32 aus den geprüften Streifen.

Python 3.11+. Prüft alle d in [1941,2021]*10^-6. Bei zwei d in
derselben Ordnung wird ein Unterschied von mindestens 10^-5 verlangt.
Eine gemeinsame W-Vorgabe ist für die Ungleichungen nicht erforderlich.
Die Rechnung sagt nichts über die Existenz von Lösungen aus.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys,json
if not __debug__:
    raise RuntimeError('Ohne Optimierung starten.')
sys.path.insert(0,str(Path(__file__).resolve().parent))
import streifen

def pruefe(rows,w):
    def zeile(n,j,sg):
        k='a' if j==16 else 'b'
        z,=[r for r in rows if r['n']==n and r['W']==w and r[k]==sg*10**18
            and (j==19 or r['b']==0)]
        # Zielkoordinate > f bei sg=1 bzw. < f bei sg=-1.
        assert (j==16 or abs(Q(z['a'],z[k])) < Q('0.025'))
        def f(u,d):
            v=Q(z['L']) - z['m']*d
            if j==19:
                v-=z['a']*u
            return v/z[k]
        return f
    u0,u1=Q(0),Q('0.1')
    d0,d1=Q('0.001941'),Q('0.002021')
    dstep=Q('0.00001')
    # Die Extremwerte einer affinen Funktion auf einem Intervall
    # treten an dessen Enden auf.
    for n in (25,26):
        for d in (d0,d1):
            assert u0 < zeile(n,16,1)(0,d) < zeile(n,16,-1)(0,d) < u1
    def luecke(u,n,m,d,e):
        return zeile(m,19,1)(u,e)-zeile(n,19,-1)(u,d)
    def minimum(us,abstand):
        # Verschiedene Ordnungen. Affine Funktion auf dem Quader in u,d,e.
        werte=[luecke(u,25,26,d,e) for u,d,e in product(us,(d0,d1),(d0,d1))]
        # Gleiche Ordnung. d0<=d, d+abstand<=e<=d1 definiert ein
        # Dreieck in (d,e), im Grenzfall nur einen Punkt.
        ecken=[(d0,d0+abstand),(d0,d1),(d1-abstand,d1)]
        werte.extend(luecke(u,n,n,d,e) for u,n,(d,e) in product(us,(25,26),ecken))
        return min(werte)
    g=minimum([u0,u1],dstep)
    gfix=minimum([Q('0.048')],dstep)
    gend=minimum([u0,u1],d1-d0)
    # Bei verschiedenen u folgen |Delta v|+0.025|Delta u| > g
    # und somit ||Delta(u,v)||_infty > g/1.025.
    assert g>Q('6.4486e-7') and gfix>Q('6.7341e-7')
    assert g/Q('1.025')>Q('6.2913e-7')
    assert gend/(2*Q('1.025'))>Q('3.7616e-6')
    print('PASS | W',w,'Untergrenzen in 10^-18 für gemeinsames w16, w16=0.048,',
          'Paarnorm, halbe Paarnorm an den äusseren d',
          *(x*10**18//1 for x in (g,gfix,g/Q('1.025'),gend/(2*Q('1.025')))))
if __name__=='__main__':
    original,datei=map(Path,sys.argv[1:])
    streifen.lauf(original,datei)
    rows=json.loads(datei.read_bytes())
    for w in ([0,4096],[2048,2049]):
        pruefe(rows,w)
