# SPDX-License-Identifier: Apache-2.0
"""Zusätzliche Referenzen mit anderen Materialwerten nach der Festlegung des Lesers."""
import sys,json,hashlib
from pathlib import Path
from multiprocessing import Pool
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'vorstudie/vorstudie/basis/old'))
from modell import *
from zertifikat import defect
def task(spec):
    n,key,k,m,a,b,c=spec
    q=Model(n)
    _,p=q.solve([k,m],cal=True)
    p=p[:2]+[(t+D('1e-9')*j).quantize(D('1e-50'))for t,j in zip(p[2:],(a,b,c))]
    X=[];r=Q('1e-70')
    for u in [2048,2042,2054,2051]:
        x=q.solve(p,u)[0]
        y=list(map(Q,x))
        g,M,_=q.eq(y,list(map(Q,p)),u)
        R=[list(map(Q,v))for v in inv([list(map(dec,row))for row in M])]
        alpha=defect(R,M)+op(R)*q.L*r
        assert alpha<Q('1e-35') and norm(mv(R,g))+alpha*r<r
        assert all(y[i]==Q(t)for i,t in enumerate(q.seed())if i not in q.idx)
        assert min(y[j]-y[i]for i,j in q.E)>2*r
        assert all(r<y[n+i]<1-r for i in range(n)if i not in Z)
        assert norm(controls(y))+2*K*r<Q('1e-7')
        X.append(list(map(str,x)))
    return key,dict(n=n,p=list(map(str,p)),X=X,radius=str(r))
def run(jobs):
    plan=json.loads((ROOT/'Plan.json').read_text())
    tasks=[(n,'H'+str(n)+chr(97+i),*args)for n in (25,26)for i,args in enumerate(plan['new_materials_and_shifts_in_1e-9'])]
    with Pool(jobs)as pool:r=dict(pool.map(task,tasks))
    return json.dumps(r,ensure_ascii=False,indent=2,sort_keys=True)+'\n'
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich.')
    t=run(int(sys.argv[1]));f=ROOT/'zusatz.json'
    if '--generate'in sys.argv:f.write_text(t)
    assert f.read_bytes()==t.encode()
    print('PASS 8 Zusatzfälle · 32 Gleichgewichte')
