# SPDX-License-Identifier: Apache-2.0
"""216 Vorbereitungen. Nur Eingabefelder für die Offline-Ansicht, kein Feld von 21."""
from pathlib import Path
import json,sys
from fractions import Fraction as Q
from itertools import product
if not __debug__:raise SystemExit('Ohne -O starten.')
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from vorwaerts import schalte,feld,FENSTER,wert,VOR
from ort21 import lese
def daten(check=False):
    out={}
    for typ,s in product('LBU',(-1,1)):
        lo,hi=FENSTER[typ]
        stamm=feld(typ,s)
        ein=[]
        for d,a,W in product([Q(1941),lo,(lo+hi)/2,hi],[Q(),Q('-1.5e-9'),Q('1.5e-9')],[Q(2049),Q('2048.99'),Q('2049.01')]):
            def val(key):return wert(stamm[key],d,a,W,lo,hi)
            t={j:val('t'+str(j)) if j else Q(0) for j in sorted(VOR)}
            x,y=val('w16'),val('w19')
            j0,j1=schalte(typ,d,s,0)[:2]
            def frac(z):return [str(z.numerator),str(z.denominator)]
            row=dict(t={str(i):frac(z) for i,z in t.items()},a=list(map(frac,[x,y,j0,j1])),d=str(float(d)))
            if check:
                result=lese(t,x,y,j0,j1,s)
                assert abs(result['w21']-val('w21'))<Q('2.15e-28')
            ein.append(row)
        out[typ+str(25+(s+1)//2)]=ein
    return out
if __name__=='__main__':
    html=(ROOT/'X6_SCALE_I1_14.html').read_text(encoding='utf-8')
    erwartet=json.loads(html.split('<script type="application/json" id="pakete">')[1].split('</script>')[0])
    assert daten(True)==erwartet
    print('PASS | 216 Eingabepakete der Ansicht, getrennte Neuberechnung mit Python.')
