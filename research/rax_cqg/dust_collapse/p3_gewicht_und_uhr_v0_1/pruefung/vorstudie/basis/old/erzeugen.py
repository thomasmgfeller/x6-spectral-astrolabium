# SPDX-License-Identifier: Apache-2.0
"""Getrennte Erzeugung der Messpakete und der zurückgehaltenen Referenzen."""
from modell import *
from grenze import make
from decimal import ROUND_HALF_EVEN
def raw(a):return json.dumps(a,ensure_ascii=False,indent=2,sort_keys=True)+'\n'
def build(folder):
    plan=json.loads((HERE/'Plan.json').read_text())
    ref=json.loads((HERE/'quellen/Lastprognose.json').read_text())
    packets={};truth={}
    for n in plan['topologies']:
        q=Model(n)
        P=[]
        for k in plan['reference_k']:
            P.append(('Archiv',[D(k),D(4)]+list(map(dec,ref[f'{n}_{k}']['coefficients']))))
        for k,m,*t in plan['new_k_m_abc_shifts_in_1e-9']:
            x,p=q.solve([k,m],cal=True)
            tail=[(v+D('1e-9')*d).quantize(D('1e-50')) for v,d in zip(p[2:],t)]
            P.append(('Transfer',p[:2]+tail))
        P.extend(('Grenze',s[0]) for s in make(n)[-1])
        for group,p in P:
            key=hashlib.sha256(raw([n,list(map(str,p))]).encode()).hexdigest()[:14]
            X=[q.solve(p,w)[0] for w in [2048]+plan['W']]
            forces=controls(X[1])+controls(X[2])
            target=X[3][n+9]-X[3][n+8]
            assert max(norm(controls(x)) for x in X)<D('1e-7')
            truth[key]=dict(n=n,group=group,params=list(map(str,p)),D=str(target),
                     X=[list(map(str,x)) for x in X])
            for digits in plan['digits']:
                v=[str(z.quantize(D(1).scaleb(-digits),rounding=ROUND_HALF_EVEN)) for z in forces]
                assert all(abs(z-D(a))<D('0.5').scaleb(-digits)-D('1e-55') for z,a in zip(forces,v))
                packets.setdefault(str(digits),{})[key]=v
    (folder/'Messung.json').write_text(raw(packets))
    (folder/'Referenz.json').write_text(raw(truth))
