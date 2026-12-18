# SPDX-License-Identifier: Apache-2.0
"""Zwei nachgiebige Anfangsuhren mit bekannter Rückstellkonstante."""
from pathlib import Path
import sys,json
from multiprocessing import Pool
ROOT=Path(__file__).resolve().parent
BASE=ROOT/'vorstudie'
sys.path.insert(0,str(BASE))
from versuch import references,ref,raw
from path import Model,Q,D,K,Z,dec,op,norm,controls,basic,mv,inv,defect
LOAD=2042
SPRING=2**56
RAD=Q('1e-53')
class Feder(Model):
    def __init__(self,n):
        super().__init__(n)
        self.idx=[1,2]+self.idx
    def eq(self,x,p,W,cal=False):
        assert not cal
        g,M,J=super().eq(x,p,W)
        for i,rest in ((1,1),(2,2+(Q(32,K)if isinstance(x[0],Q)else D(32)/K))):
            g[i-1]-=SPRING*(x[i]-rest)
            M[i-1][i-1]-=SPRING
        return g,M,J
def task(args):
    k,n,seed,ps,kind=args
    q=Feder(n)
    result,_=q.solve(list(map(dec,ps)),LOAD,list(map(dec,seed)))
    x=list(map(Q,result));p=list(map(Q,ps))
    if kind=='Z':
        g,M,B=basic(q,x,p,LOAD)
    else:
        g,M,B=q.eq(x,p,LOAD)
        B=[row[2:]for row in B]if kind=='C'else None
    R=[[round(Q(v),78)for v in row]for row in inv([list(map(dec,row))for row in M])]
    # Bei z=(κ,κm,κma,κmb,κmc) ist der Gradient affin in z.
    # Für C variieren nur die drei Quellen. In den anderen Fällen sind alle Parameter fest.
    e=Q('1e-62')if B is not None else Q(0)
    assert q.L<640 and op(R)<60000
    alpha=defect(R,M)+op(R)*(q.L*RAD+10**6*e)
    beta=norm(mv(R,g))+(op(R)*op(B)*e if B else 0)
    assert alpha<Q('1e-35')and beta+alpha*RAD<RAD,(k,float(alpha),float(beta))
    assert all(x[i]==Q(v)for i,v in enumerate(q.seed())if i not in q.idx)
    assert min(x[j]-x[i]for i,j in q.E)>2*RAD
    assert all(RAD<x[n+j]<1-RAD for j in range(n)if j not in Z)
    assert norm(controls(x))+2*K*RAD<Q('1e-7')
    assert max(abs(x[i]-Q(seed[i]))for i in (1,2))>RAD
    return k,dict(X=list(map(str,result)),n=n,radius=str(RAD))
def run(jobs):
    params={k:v[0]['params']for k,v in ref().items()}
    for f in (BASE/'zusatz.json',BASE/'vorstudie/gegenprobe/contrast.json'):
        params.update({k:i['p']for k,i in json.loads(f.read_text()).items()})
    tasks=[]
    for k,n,X,kap,r,kr in references():
        assert Q(params[k][0])==kap
        tasks.append((k,n,X[1],params[k],'Z' if kr else 'C' if k.startswith('C') else 'fest'))
    assert len(tasks)==63
    with Pool(jobs)as pool:result=dict(pool.map(task,tasks))
    return raw(result)
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    s=run(int(sys.argv[1]));f=ROOT/'Federn.json'
    if '--generate'in sys.argv:f.write_text(s)
    assert f.read_bytes()==s.encode()
    print('PASS 63 neue Gleichgewichte mit zwei bekannten Federn bei W = 2042')
