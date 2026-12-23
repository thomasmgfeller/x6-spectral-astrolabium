# SPDX-License-Identifier: Apache-2.0
"""Nur das ursprüngliche Schaltergesetz und eine zusätzliche Teilungsvorschrift."""
from fractions import Fraction as Q
from pathlib import Path
from typing import NamedTuple
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.joinpath(*(['ref']*15))))
from schalter import schalte, GRENZEN

class Auftrag(NamedTuple):
    z: object
    M: object
    delta: object
    paar: object
    einzeln: object

def abzweig(j2,p15):
    """Zwei frühe Eingaben, keine Messung von Reaktionen an späteren Orten."""
    r=(j2-p15)/2
    M=Q(1,8)
    return Auftrag(Q(19,6),M,r,(M+r)/3,(M-2*r)/3)

def erzeuge(modus,D,s):
    j=schalte(modus,D,s,0)
    a=abzweig(j[2],j[3])
    if not (s*a.delta>0 and 0<a.paar<1 and 0<a.einzeln<1 and
            2*a.paar+a.einzeln==a.M and a.paar-a.einzeln==a.delta):
        raise ArithmeticError('Ungültige Aufteilung')
    return a

if __name__=='__main__':
    from argparse import ArgumentParser
    p=ArgumentParser(description='Nur die lokale Zusatzregel. Es wird kein Abschluss eingelesen.')
    p.add_argument('modus',choices=list(GRENZEN))
    p.add_argument('D',type=Q,help='Zahl mit Dezimalpunkt oder Bruch')
    p.add_argument('s',type=int,choices=(-1,1))
    x=p.parse_args()
    a=erzeuge(x.modus,x.D,x.s)
    print('Ungeordnete Ausgabe P, P, E. Jeweils exakter Wert und gerundete Anzeige.')
    for k,v in a._asdict().items():print(k,v,f'{float(v):.12f}')
