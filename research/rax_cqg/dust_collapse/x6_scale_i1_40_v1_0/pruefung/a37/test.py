# SPDX-License-Identifier: Apache-2.0
"""I1.37. Grenzen aus dem separat ausgeführten Beweis I1.36."""
from fractions import Fraction as Q
from math import ceil
from pathlib import Path
import json
if not __debug__: raise SystemExit("Prüfung benötigt Assertions")
bounds=json.loads((Path(__file__).resolve().parents[1]/'a36/bounds.json').read_text())
eps=Q(1,10**11)
for branch in ('25','26'):
    (l,u),(b,c)=[tuple(map(Q,bounds[branch][str(j)])) for j in (16,19)]
    assert 0<b<c<l<u and c/l<Q(1,40)
    for j,L,U,bits in [(16,l,u,16),(19,b,c,11)]:
        assert L/2**(bits-1)>eps and U/2**bits<eps
        print('N'+branch, j, 'Niveaus mindestens',ceil(L/eps),'hinreichend',ceil(U/eps),
              'Bit',bits,'Restbudget bei binaerer Teilung >',eps-U/2**bits)
    assert u/65536 < Q('6.55e-12') and c/65536 < Q('1.62e-13')
    # encoder of eta in [-1,1], last endpoint included
    for k in range(65536):
        x=Q(k,32768)-1
        y=x+Q(1,32768)
        center=(x+y)/2
        assert max(center-x,y-center)==Q(1,65536)
        assert min(int((center+1)*32768),65535)==k
    assert y==1 and min(int((y+1)*32768),65535)==65535
print('PASS I1.37 | 131072 Zellen | bekannte fruehe Parameter | P3 HOLD')
