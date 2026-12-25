# SPDX-License-Identifier: Apache-2.0
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys,json

p=Path(__file__).resolve().parent
for file in ['Prognosesiegel.txt','commitment.txt']:
    for line in (p/file).read_text().splitlines():
        digest,name=line.split()
        assert sha256((p/name).read_bytes()).hexdigest()==digest
assert check_output([sys.executable,'-IBS',str(p/'predict.py')])==(p/'forecast.json').read_bytes()
def data(stem):
    return json.loads((p/(stem+'.json')).read_bytes())
initial={k:a for k,a,b,c in data('inputs')}
targets={k:(F(m),r) for k,m,*r in data('targets')}
assert set(targets)==set(initial) and len(targets)==13
assert sum(m==0 for m,r in targets.values())==1
print('ID k R_target_ticks absolute_errors(hold line quad) relative_errors_percent')
results={}
for key,k,*est in data('forecast'):
    mass,r=targets[key]
    actual=r[k//2-2]
    errors=[abs(x-actual) for x in est]
    if mass==0:
        assert errors==[0]*3 and actual==initial[key]
        print(key,k,actual,*errors,'vacuum')
        continue
    delta=initial[key]-actual
    assert delta>0
    rel=[F(x,delta) for x in errors]
    ok=errors[-1]+100<min(errors[:2]) and rel[2]<=F(1,1000)
    results.setdefault(key,[]).append((rel,ok))
    print(key,k,actual,*errors,*('%.7f'%float(100*x) for x in rel),ok)
assert len(results)==12
worst=[]
for key,rows in results.items():
    assert len(rows)==3
    w=[max(r[j] for r,o in rows) for j in range(3)]
    worst.append(w)
    print('max %',key,*('%.7f'%float(100*x) for x in w))
print('success',sum(all(o for r,o in rows) for rows in results.values()),'of 12 + vacuum')
print('overall max %',*('%.7f'%float(100*max(t)) for t in zip(*worst)))
