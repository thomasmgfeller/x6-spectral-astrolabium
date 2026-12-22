# SPDX-License-Identifier: Apache-2.0
"""Sieben Stellstufen für W. Kein Gewicht und keine Ausgangszeit als Eingabe."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schalter import GRENZEN,schalte
# Beträge der Korrekturen in Einheiten von 10^-7. Je Zeile drei Stufen.
STUFEN={
'L-1':[(11777,19702,25082),(11816,19767,25165),(11855,19832,25248),(11894,19898,25332)],
'L1': [(11938,20059,25571),(11979,20126,25657),(12019,20194,25744),(12060,20263,25832)],
'B-1':[(12226,20454,26039),(12257,20506,26105),(12288,20558,26171),(12319,20610,26238)],
'B1': [(12400,20835,26560),(12433,20889,26630),(12465,20944,26699),(12498,20999,26770)],
'U-1':[(11813,19764,25160)], 'U1':[(11977,20123,25653)]}
GRENZE=(0,166,440,626,750)
def quelle(a):
    """Liefert Vorzeichenbit b für die Gewichte und Stufe j für Ereignis 2."""
    if type(a) not in (int,Q) or abs(a)>Q('1.5e-9'): raise ValueError('Quellbereich')
    b=1 if a>=0 else -1
    r=a*10**12-750*b
    j=sum(abs(r)>c for c in GRENZE[1:-1])
    return b, (j if r>=0 else -j)
def regle(mode,D,s,variante,j):
    if type(j) is not int or abs(j)>3:raise ValueError('Stufe')
    W=schalte(mode,D,s,variante)[-1]
    T=STUFEN[mode+str(s)]
    lo,hi=GRENZEN[mode]
    i=0 if mode=='U' else min(3,(4*(D-lo))//(hi-lo))
    return W if j==0 else W-(1 if j>0 else -1)*Q(T[i][abs(j)-1],10**7)
def empfang(b):
    if b not in (-1,1):raise ValueError('Vorzeichen')
    return b*Q('7.5e-10')
if __name__=='__main__':
    from feld import punkt,decimal
    import argparse
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('modus',choices=list('LBU'))
    p.add_argument('D',type=Q)
    p.add_argument('s',type=int,choices=(-1,1))
    p.add_argument('a',type=Q)
    p.add_argument('--variante',type=int,default=0,choices=(0,1))
    m=p.parse_args()
    b,j=quelle(m.a)
    vals=m.modus,m.D,m.s,m.variante
    W=regle(*vals,j)
    print('Bit als Vorzeichen',b,'Stufe',j,'W',decimal(W,14))
    w0,vor=punkt(*vals,empfang(b))
    _,ist=punkt(*vals,m.a,stellwert=W)
    for i,(x,f),(y,g),tol in zip((16,19),vor,ist,(Q('2.2e-9'),Q('5.3e-11')),strict=True):
        assert abs(x-y)+f+g<tol
        print('w%d  Prognose'%i,decimal(x,16),'Ziel',decimal(y,16),'|Fehler| <',(abs(x-y)+f+g)*10**18//1+1,'* 10^-18')
