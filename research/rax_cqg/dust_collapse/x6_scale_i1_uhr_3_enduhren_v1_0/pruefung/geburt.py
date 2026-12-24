# SPDX-License-Identifier: Apache-2.0
"""Isolierte Zusatzregel C in L für W=2049. Keine Modelleingaben aus der Zukunft."""
from fractions import Fraction as Q

def uhr(s,j2):
    """Eingaben: s und Sollreaktion j2 des frühen Schalters. Rückgabe (D,Z,t3)."""
    if type(s)!=int or s not in (-1,1) or type(j2) not in (Q,int,str):
        raise ValueError('Schalter ±1 und rationales j2 erforderlich.')
    D=1941+(Q(j2)-Q('.3585245')-s*Q('.0298695'))/(Q('.00635995')+s*Q('.00004045'))
    if not 1941<=D<=Q('1942.75'):
        raise ValueError('Ausserhalb des zertifizierten D-Intervalls der Regel C.')
    Z=(-Q(141,50)-Q(4,525)*(D-1941) if s<0 else -Q(29,10)-(D-1941)/105)
    return D,Z,Q(19,6)+Z/2**21

if __name__=='__main__':
    import sys
    if len(sys.argv)!=3:raise SystemExit('python3 -IBS geburt.py 1 0.388394')
    D,Z,t=uhr(int(sys.argv[1]),sys.argv[2])
    print('L, W=2049, D =',D,'Z =',Z,'t3 =',t,'≈',format(float(t),'.15f'))
