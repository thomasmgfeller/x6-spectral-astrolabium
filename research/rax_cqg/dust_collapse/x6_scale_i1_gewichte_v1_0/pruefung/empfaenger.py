# SPDX-License-Identifier: Apache-2.0
"""Reine Empfängerfunktion. Benötigt nur die im Voraus erzeugte Tafel.json.
Beispiel python3 -IBS empfaenger.py L 0.001941 0.388394
Eingaben sind der feste Betriebsmodus, d und P(2→15), kein Ordnungsindex.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
if not __debug__:raise RuntimeError('Ohne -O starten')
TAFEL=json.loads(Path(__file__).with_name('Tafel.json').read_text())
def signal(typ,d):
    k=10**6*d
    if typ=='B':
        h=(k-1901)/149
        return Q('.13682104')-Q('.40090710')*h,Q('.02987304')+Q('.00038926')*h
    u=k-1941 if typ=='L' else Q(0)
    return Q('.3585245')+Q('.00635995')*u,Q('.0298695')+Q('.00004045')*u

def antwort(typ,d,nach15):
    if typ not in ('L','B','U') or type(d) is not Q or type(nach15) is not Q:
        raise ValueError('Modus L, B oder U, exakte Eingaben d und P(2→15) nötig.')
    regeln=TAFEL['regeln'][typ]
    l,r=map(Q,regeln['D'])
    u=(2*10**6*d-l-r)/(r-l)
    if abs(u)>1:raise ValueError('d ausserhalb des zertifizierten Bereichs')
    mu,delta=signal(typ,d)
    s=(mu-nach15)/delta
    if s not in (-1,1):raise ValueError('Keiner der beiden zugelassenen Impulse')
    def auswerten(j):
        tab=regeln[str(s)][str(j)]
        v=Q(0)
        for c in reversed(tab['c']):v=v*u+c
        v/=TAFEL['skala']
        e=Q(tab['fehler'])
        return v-e,v+e
    return auswerten(16),auswerten(19)
def ausgabe(lo,hi,stellen=44):
    # Stets nach aussen gerundete Dezimaleinschliessungen.
    def dec(i):
        a=str(i).rjust(stellen+1,'0')
        return a[:-stellen]+'.'+a[-stellen:]
    assert 0<lo<=hi<1
    return '['+dec(lo*10**stellen//1)+', '+dec(-(-hi*10**stellen//1))+']'
if __name__=='__main__':
    if len(sys.argv)!=4:raise SystemExit('Beispiel: python3 -IBS empfaenger.py L 0.001941 0.388394')
    typ,d,p=sys.argv[1:]
    for i,box in zip((16,19),antwort(typ,Q(d),Q(p)),strict=True):
        print('w'+str(i),ausgabe(*box))

