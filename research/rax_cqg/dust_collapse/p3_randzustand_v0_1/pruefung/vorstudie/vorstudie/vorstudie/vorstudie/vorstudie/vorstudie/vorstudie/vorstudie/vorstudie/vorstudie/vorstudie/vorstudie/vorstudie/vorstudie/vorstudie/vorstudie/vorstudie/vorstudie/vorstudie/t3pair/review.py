# SPDX-License-Identifier: Apache-2.0
"""Zuordnung zu den 66 ursprünglichen Suchboxen und Anwendung des #542-Lesers."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from t3 import *
from reader import answer

def vector(q,p,X):
    return [x[i]-(X[0][i] if j else 0) for j,x in enumerate(X) for i in q.idx]+zparam(p)

def run():
    charts=json.loads((ROOT/'boxen.json').read_text())
    assert len(charts)==66
    cases={}
    for file in ('t3.json','tight.json','edge.json'):
        cases.update(json.loads((HERE/file).read_text()))
    assert len(cases)==12
    out={}
    for key,r in cases.items():
        n=r['n']; q=Model(n)
        p=list(map(Q,r['p']))
        X=[list(map(Q,x)) for x in r['X'][:3]]
        d=X[2][n+9]-X[2][n+8]
        assert Q(r['D_center'])==d
        v=vector(q,p,X)
        delta=[RAD]*len(q.idx)+[2*RAD]*(2*len(q.idx))+[RAD]*5
        found=[]
        for b in charts:
            if b['n']!=n:continue
            z=vector(q,list(map(Q,b['p'])),[list(map(Q,x))for x in b['X']])
            if all(abs(a-t)+e<=Q(u,U) for a,t,e,u in zip(v,z,delta,radius(q),strict=True)):
                assert 'skipped' not in b
                found.append(b['key'])
        assert 'N'+str(n) in found
        P=controls(X[0])+controls(X[1])
        assert all(abs(a-Q(b,10**13))+2*K*RAD<Q('5e-14') for a,b in zip(P,P13[n]))
        y=[Q(a,10**13)for a in P13[n]]
        w=Q(r['w4_12'],10**12)
        assert (w*10**9).denominator==1
        assert abs(w-X[0][n+4])+RAD+ERR<Q('5e-11')
        path=[answer(y,w,9,13),answer(y,w,10,13)]
        for i in (3,7):
            y[i]=Q(round(P[i]*10**14),10**14)
            assert abs(P[i]-y[i])+2*K*RAD<Q('5e-15')
        path.append(answer(y,w,10,14))
        assert path[:2]==['W4','P22']
        if key[0] in 'UV':assert path[-1]=='OPEN'
        f=round(P[0]*10**15)
        assert abs(P[0]-Q(f,10**15))+2*K*RAD<Q('5e-16')
        out[key]=dict(boxes=found,path=path,P15_minus_15=f,P22_14=[num(y[i])for i in (3,7)])
    for n in (25,26):
        six=[k for k in cases if cases[k]['n']==n]
        assert len({out[k]['P15_minus_15']for k in six})==5
        assert len({tuple(cases[k]['t3_exact'])for k in six})==1
        assert len({cases[k]['w4_12']for k in six})==1
    return out

if __name__=='__main__':
    if not __debug__:raise SystemExit("Optimierung deaktivieren.")
    data=run()
    print([(k,d['boxes'],d['path'])for k,d in data.items()])
    out=HERE/'review.json'
    if '--generate' in sys.argv:out.write_text(raw(data))
    else:assert raw(data).encode()==out.read_bytes()
    print("PASS 12 histories in #542 boxes")
