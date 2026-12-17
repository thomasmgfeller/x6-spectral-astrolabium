# SPDX-License-Identifier: Apache-2.0
"""Nachträgliche Trennung kompatibler Zustände, keine Eingabe für die Eichung."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from versuch import Q,raw,kette,references,project,TIMES,WEIGHTS,UNIT,ceil
from path import K,controls,Z
from eichung import lesen as L
from multiprocessing import Pool
def one(spec):
    dt,dw,df=spec
    count=decided=narrow=0;width=Q(0)
    for k,n,X,ka,r,kr in references():
        x=list(map(Q,X[1]))
        v=dict(zeiten={str(i):str(x[i])for i in TIMES},zeitfehler=str(r+Q(1,10**dt)),
               gewichte={str(i):str(x[n+i])for i in WEIGHTS},gewichtsfehler=str(r+Q(1,10**dw)))
        if df:
            v.update(kraefte={str(i):str(a)for i,a in zip(Z,controls(x))if i!=20},
                     kraftfehler=str(2*K*r+Q(1,10**df)))
        I,tests=L.read(v)
        assert I and I.a<=ka-kr<=ka+kr<=I.b
        assert tests[str(n)]=='Kandidat' and tests[str(51-n)]=='Ordnung'
        count+=1;width=max(width,I.width());narrow+=int(I.width()<=Q('1e-15'))
        y=list(map(Q,X[3]))
        t=[kette.cell(y[i],r+Q('1e-19'))for i in kette.mask()[1]]
        decision=project(t,I.a,I.b,y[n+9]-y[n+8],r)
        decided+=int(decision!='?')
    return dict(d_time=dt,d_weight=dw,d_force=df,max_width_1e_minus37=ceil(width*UNIT),
                separated=decided,narrow=narrow,total=count)
def run(jobs):
    tests=[(i,i,0)for i in (29,30,31)]+[(i,i,i) for i in (25,26,27)]
    tests+=[(31,i,0)for i in (24,25,26,27,28)]+[(27,27,i)for i in (19,20,21,22,23,24)]
    with Pool(jobs)as pool:rows=pool.map(one,tests)
    for a in rows:
        print(*(a[k] for k in ['d_time','d_weight','d_force','narrow','separated']),a['max_width_1e_minus37']/UNIT)
        assert a['total']==63
    return rows
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions erforderlich')
    f=ROOT/'Spielraum.json';s=raw(run(int(sys.argv[1])))
    if '--generate'in sys.argv:f.write_text(s)
    assert s.encode()==f.read_bytes()
    print('PASS nachträgliche Trennung · doppelte Fehlerbudgets')
