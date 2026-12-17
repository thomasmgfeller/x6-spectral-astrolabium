# SPDX-License-Identifier: Apache-2.0
"""Fit der Stellerdaten ohne Sollparameter, Ordnung oder Zielwerte."""
from inverse import *
import sys
def fit(task):
    d,key,v=task
    data=list(map(D,v))
    rows=[]
    for n in (25,26):
        try:
            p,c,r,it,X,y=identify(n,data)
        except (ValueError, ArithmeticError, AssertionError):
            return d,key,dict(selected=None,why="Newton")
        good=all(norm(controls(x))<D('1e-7') and all(x[i]<x[j] for i,j in begin(n)[0].E)
            and all(0<x[n+j]<1 for j in range(n) if j not in Z) for x in X+[y])
        assert norm([r[i]for i in ABS])<D('1e-52')
        rows.append(dict(n=n,params=[str(a)for a in p],D=str(c),it=it,
                     valid=good,err=str(norm([r[i] for i in (2,4,6)])),residual=list(map(str,r))))
    rows.sort(key=lambda r:D(r['err']))
    step=D(1).scaleb(-int(d))
    take=rows[0]['valid'] and D(rows[0]['err'])<=3*step<D(rows[1]['err'])
    return d,key,dict(selected=rows[0]['n'] if take else None,rows=rows)
def run(workers=1):
    from multiprocessing import Pool
    packets=json.loads((HERE/'Messung.json').read_text())
    tasks=[(d,i,v) for d,L in packets.items() for i,v in L.items()]
    with Pool(workers) as pool:result=pool.map(fit,tasks)
    f={}
    for d,key,r in result:f.setdefault(d,{})[key]=r
    (HERE/'Prognose.json').write_text(json.dumps(f,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 1)
