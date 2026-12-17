# SPDX-License-Identifier: Apache-2.0
"""Unabhängiger Kontrollversuch mit freier Vorgeschichte. Nur die Lastzeile ist neu."""
from pathlib import Path
import sys,json
from fractions import Fraction as Q
from concurrent.futures import ProcessPoolExecutor
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'vorstudie'/'vorstudie'/'vorstudie'))
import kopplung as k
class Sonde(k.Joint):
    def eq(self,v,g,eta,load):
        dx,J,T,grad=super().eq(v,g,eta,0)
        dx[self.at[8]]+=load
        return dx,J,T,grad
def study(tag):
    n,W=map(int,tag.split('_'))
    t=Sonde(f'V{n}-',2054 if W==2054 else 2042)
    t.q.W=W
    g=Q(1,2**38)
    assert k.RAD==Q('1e-48')
    rows={}
    for key,L in [('frei',0),('-',Q('-1e-6')),('+',Q('1e-6'))]:
        v=t.approximate(g,0,L)
        z=rows[key]=t.certify(v,g,0,L)
        if L:
            z['aenderung']={name:z['x'][i]-rows['frei']['x'][i]for name,i in
                        [('t7',7),('t8',8),('t16',16),('w16',n+16),('U10',2*n+2)]}
    return rows
if __name__=='__main__':
    if not __debug__:raise SystemExit('Ohne Optimierung starten')
    tags=[f'{n}_{w}'for n in (25,26) for w in (2042,2045,2051,2054)]
    with ProcessPoolExecutor(max_workers=int(sys.argv[1]))as pool:
        print(json.dumps(dict(zip(tags,pool.map(study,tags),strict=True)),default=str,sort_keys=True,indent=2))
