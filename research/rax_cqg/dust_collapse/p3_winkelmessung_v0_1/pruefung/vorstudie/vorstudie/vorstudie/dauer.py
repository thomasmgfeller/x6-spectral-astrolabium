# SPDX-License-Identifier: Apache-2.0
"""Nachgelagerte Sensitivität, keine Eichung der Uhren."""
from pathlib import Path
from fractions import Fraction as Q
import json
def test():
    D=json.loads((Path(__file__).resolve().parent/'daten/Bereiche.json').read_bytes())
    for f in ['1','4']:
        fit=late=0
        for key,obj in D.items():
            if not obj['zulaessig']:continue
            a=obj[f]['Ende']
            lo,hi=[Q(v,10**24)for v in a['Vorratband']]
            l,r=[Q(v,10**24)for v in a['abstand']]
            assert 11<lo<=hi<38 and l>0
            # Ein Winkelhub. Hypothese: 1 Laufzeiteinheit = 1 t-Einheit.
            if 2*lo*l*l>1:
                fit+=1
            elif 2*hi*r*r<1:
                assert key.startswith('25_') and key.endswith('/10-24')
                late+=1
            else:raise ArithmeticError(key)
            d,h=a['Resetverlust']
            assert 125*10**21<d<=h<126*10**21
        assert (fit,late)==(252,24)
        print('PASS Laufzeitvergleich unter 1:1-Annahme, Faktor',f,'· 252 ausreichend, 24 zu kurz')
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    test()
