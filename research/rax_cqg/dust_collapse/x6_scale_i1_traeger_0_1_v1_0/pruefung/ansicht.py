# SPDX-License-Identifier: Apache-2.0
"""Optionaler Abgleich des eingebetteten Rechners mit der Bruchrechnung. Benötigt Node.js."""
import json
from pathlib import Path
import re
from subprocess import check_output
import sys

if not __debug__:
    raise SystemExit("Ohne Optimierung starten.")
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from traeger import Q,W,MU,hub,richtung

html=(ROOT/'X6_SCALE_I1_22.html').read_text(encoding='utf-8')
script,=re.findall(r'<script>(.*?)</script>',html,re.S)
ids=re.findall(r'\bid="([^"]+)"',html)
assert len(ids)==len(set(ids))
inputs={}
for line in re.findall(r'<input [^>]*>',html):
    el=dict(re.findall(r'(\w+)="([^"]+)"',line))
    inputs[el['id']]=[int(el[k]) for k in ('min','max','value')]
assert inputs=={'quelle':[-100,100,50],'zeit':[0,128,128],'dauer':[-15,15,0]}
setup='''"use strict";
const boxes={},document={getElementById:id=>boxes[id]};
for(const id of %s)boxes[id]={style:{},setAttribute(k,v){this[k]=String(v)}};
for(const [id,row] of Object.entries(%s))boxes[id].value=String(row[2]);
'''%(json.dumps(ids),json.dumps(inputs))
test="""
function set(id,v){boxes[id].value=String(v);boxes[id].oninput()}
function shot(){
 return ['sign','zeitwert','y1','y2','beweg','topf','summe','gemeldet'].map(id=>boxes[id].textContent)
  .concat([boxes.punkt.cx,boxes.punkt.cy,boxes.arm.x2,boxes.arm.y2,boxes.stab1.style.width,boxes.stab2.style.width]);
}
function end(){return ['endwert','j0','j1','wirk','ziel'].map(id=>boxes[id].textContent)}
const before=[shot(),end()],path=[],last=[];
for(let q=-100;q<=100;q++){
 set('quelle',q);
 for(let t=0;t<=128;t++){set('zeit',t);path.push(shot())}
}
for(let n=-15;n<=15;n++){set('dauer',n);last.push(end())}
boxes.mitte.onclick();const half=shot();
boxes.fertig.onclick();const done=shot();
boxes.reset.onclick();
process.stdout.write(JSON.stringify([before,path,last,half,done,[shot(),end()]]));
"""
before,path,last,half,done,reset=json.loads(check_output(['node','-e',setup+script+test]))
assert len(path)==201*129 and len(last)==31
assert reset==before==[path[150*129+128],last[15]]
assert half==path[-65] and done==path[-1]

def number(s,expected,k):
    assert re.fullmatch(r'−?\d+,\d{'+str(k)+'}',s),s
    got=Q(s.replace('−','-').replace(',','.'))
    assert abs(got-expected)<=Q(1,2*10**k)+Q(1,10**12),(s,expected)
profile=[hub(Q(t,128))[:2] for t in range(129)]
for i in range(201):
    x=Q(i-100,100)
    a=3*x/2
    d1,d2=richtung(x)
    for t,(f,v) in enumerate(profile):
        row=path[i*129+t]
        y1,y2=f*d1,f*d2
        kinetic=W*MU*v*v/2
        for value,exact,k in zip(row[:7],(a,Q(t,128),y1,y2,kinetic,W/2-kinetic,W),(3,5,6,6,8,8,8),strict=True):
            number(value,exact,k)
        if t<124:assert row[7]=='Noch gekoppelt'
        else:
            assert row[7].endswith(' · 10⁻⁹')
            number(row[7].split()[0],a,3)
        assert row[8:10]==row[10:12]
        for text,exact in zip(row[8:10]+row[12:],(160+120*y1,147-120*y2,800*kinetic,50-800*kinetic),strict=True):
            assert abs(float(text.rstrip('%'))-float(exact))<1e-10
for n,row in enumerate(last,-15):
    delta=Q(n,1000)
    for value,exact,k in zip(row[:4],(1+delta,-W*delta,W*delta,W*delta**2/2),(3,8,8,10),strict=True):
        number(value,exact,k)
    assert row[4]==('Erste Ableitungen stimmen überein' if n==0 else 'Nachricht korrekt, Randreaktionen verändert')
print('PASS | 25 929 Kombinationen aus Quelle und Zeit, 31 Dauern, 3 Tasten')
