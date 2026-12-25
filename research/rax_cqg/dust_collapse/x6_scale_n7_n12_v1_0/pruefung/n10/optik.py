# SPDX-License-Identifier: Apache-2.0
"""Post-opening uniform perturbation bound. Radius in geometric units."""
from fractions import Fraction as F
from pathlib import Path
import json
p=Path(__file__).resolve().parents[1]/'n12'
def data(s):
    return json.loads((p/(s+'.json')).read_bytes())
targets={key:(F(m),r) for key,m,*r in data('targets')}
pred={(key,k):v for key,k,_,_,v in data('forecast')}
for bits in [30,40,44,48,52]:
    # 3 < pi < 22/7
    def bound(m):
        return F(440,7*m-44)+F(m,12*2**bits)
    err,m=min((bound(2**j),2**j) for j in range(8,31))
    q=F(1,10**9)
    sign=good=0
    for key,a,b,c in data('inputs'):
        mass,goals=targets[key]
        if not mass: continue
        sign+=((2*b-a-c)*q>4*(err+q/2))
        rel=[]
        for k,r in zip([4,6,8],goals,strict=True):
            weight=1+2*k*(k-2)
            total=abs(pred[key,k]-r)*q+weight*(err+q/2)+q/2
            rel.append(total/((a-r-1)*q))
        good+=max(rel)<F(1,1000)
    print('bits',bits,'m',m,'radius upper %.10g'%err,'sign',sign,'forecast',good)
