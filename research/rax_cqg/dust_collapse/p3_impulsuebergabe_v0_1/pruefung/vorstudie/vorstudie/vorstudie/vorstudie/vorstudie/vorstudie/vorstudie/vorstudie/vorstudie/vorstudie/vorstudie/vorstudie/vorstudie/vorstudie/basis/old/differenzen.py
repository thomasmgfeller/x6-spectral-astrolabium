# SPDX-License-Identifier: Apache-2.0
"""Exakte symmetrische Differenzen. Jede einzelne Variable tritt höchstens quadratisch auf."""
from zertifikat import *
def run(out):
    r=json.loads((out/'Referenz.json').read_text())
    totals={}
    for n in (25,26):
        case=next(s for s in r.values() if s['n']==n and s['group']=='Archiv' and s['params'][0]=='128')
        q=Model(n);x=list(map(Q,case['X'][1]));p=list(map(Q,case['params']))
        g,A,B=q.eq(x,p,2042)
        assert (4,7) in q.E
        J=trans([u+v for u,v in zip(A,B)])
        h=Q(1,10**7)
        for index,col in zip(q.idx+list(range(-5,0)),J,strict=True):
            def step(d):
                z=x[:];t=p[:]
                if index<0:t[index]+=d
                else:z[index]+=d
                return q.eq(z,t,2042)[0]
            assert [(a-b)/(2*h) for a,b in zip(step(h),step(-h))]==col
        totals[str(n)]=dict(rows=len(A),columns=len(J),comparisons=len(A)*len(J))
    (out/'Ableitungen.json').write_text(raw(totals))
