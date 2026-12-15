# SPDX-License-Identifier: Apache-2.0
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from io import BytesIO
from zipfile import ZipFile
import json
BASE=Path(__file__).resolve().parent
ARC=BASE/'X6_Metrik_Pruefpaket.zip'
SHA='1ac12a642cf58666b1b904c15a2a3078ae2e0af56dd6b30fb56c802847250b24'
Z=(15,17,20,22)
E=Q(1,10**11)
K=2**21
P=dict(zip(Z,(Q(0),-E/1000,E/1000,Q(0))))
ADJ={(15,16):-E,(16,18):-E,(17,18):-E,(18,7):-E,(22,7):-Q(89,8),(22,21):Q(19969,256)}
rad=Q(1,10**28)
def layer(k):return (1,-9,16,-8,0)[min(4,k)]
def row(n):
    raw=ARC.read_bytes()
    assert sha256(raw).hexdigest()==SHA and n in (25,26)
    with ZipFile(BytesIO(raw)) as z:
        raw=z.read('X6_Metrik/X6_Autonomie_Schritt_5_Pruefpaket.zip')
    for k in (5,4):
        a=f'X6_Autonomie_Schritt_{k}/'
        with ZipFile(BytesIO(raw)) as z:
            if k==5:wit=json.loads(z.read(a+'Zeugen.json'))[n-25]
            raw=z.read(a+f'X6_Autonomie_Schritt_{k-1}_Pruefpaket.zip')
    with ZipFile(BytesIO(raw)) as z:
        model,tau=json.loads(z.read('X6_Autonomie_Schritt_3/Vorstudie/Eingaben/Modell.json'))
    assert wit['N']==n
    model=model[str(n)]
    edges={tuple(p)for p in model['E']}
    mid={(i,j):{l for l in range(n) if (i,l) in edges and (l,j) in edges}for i,j in sorted(edges)}
    assert all((i,i) not in edges for i in range(n)) and all((i,k)in edges for i,j in edges for h,k in edges if j==h)
    c={e:Q(layer(len(s)))+ADJ.get(e,0) for e,s in mid.items()}
    assert set(ADJ)<=set(c)
    x={0:Q(0),1:Q(1),2:2+Q(32,K),2*n-1:Q(1,2**20)}
    for i in (*range(4),7,*Z):x[n+i]=Q(model['fixed'][str(n+i)])
    for i,v in zip(Z,tau['H']['32'],strict=True):x[i]=Q(v)+P[i]/K
    assert sorted(set(range(2*n))-set(x))==wit['variables']
    x.update({i:Q(v,10**72)for i,v in zip(wit['variables'],wit['center72'],strict=True)})
    assert all(isinstance(v,Q) for v in x.values())
    assert min(x[j]-x[i]for i,j in edges)>Q(9,100)+2*rad
    return [x[i] for i in range(2*n)],c,mid,list(map(Q,wit['J']))
