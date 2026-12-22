# SPDX-License-Identifier: Apache-2.0
"""Optionaler Abgleich der Anzeige mit den nachgerechneten Spalten. Benötigt Node.js."""
from pathlib import Path
from itertools import product
from collections import Counter
import json,re,sys,subprocess
if not __debug__:raise SystemExit('Ohne -O starten.')
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from vier import daten,sk
page=(D/'X6_SCALE_I1_Randdynamik.html').read_text(encoding='utf-8')
code,=re.findall(r'<script>(.*?)</script>',page,re.S)
js=r'''
const db={};
const document={getElementById(id){
 if(!db[id])db[id]={style:{},value:0,setAttribute(k,v){this[k]=v},addEventListener(k,f){this[k]=f}};
 return db[id];
}};
''' +code+ r'''
const display=[];
for(const k of ["kal","drei","gleich"]){
 by(k).click();display.push([by("n25").textContent,by("n26").textContent]);
}
const tests=[];
for(let a=0;a<=6;a++)for(let b=0;b<=6;b++)for(let c=0;c<=6;c++)for(let d=0;d<=6;d++){
 const v=[a,b,c,d];
 ids.forEach((j,i)=>by("a"+j).value=v[i]);by("a6").input();
 tests.push([25,26].map(n=>teste(n,v)));
}
console.log(JSON.stringify({daten,tests,display}));
'''
a=json.loads(subprocess.run(['node','-'],input=js.encode(),capture_output=True,check=True).stdout)
assert a['display']==[[f'{x} von 102’378',f'{y} von 119’316'] for x,y in ((1,1),(3,3),(21,28))]
for i,n in enumerate((25,26)):
    h,x=daten(n)
    d=a['daten'][str(n)]
    assert tuple(d['x'])==x and Counter({tuple(x):k for x,k in d['h']})==h
    for v,werte in zip(product(range(7),repeat=4),a['tests'],strict=True):
        r=sk(x,v)
        hist=Counter()
        for p,k in h.items():hist[sk(p,v)**2]+=k
        t=2*r*r
        ch=(hist[r*r]+sum(hist[j]*hist[t-j]for j in hist))//2
        gap=None if not t else 0 if ch>1 else min(abs(j+k-t)for j in hist for k in hist if j+k!=t)
        assert werte[i]==[r,ch,gap],(n,v)
print('PASS | Alle 4802 Vergleiche und drei Schaltflächen. JavaScript mit simulierten Bedienelementen.')
