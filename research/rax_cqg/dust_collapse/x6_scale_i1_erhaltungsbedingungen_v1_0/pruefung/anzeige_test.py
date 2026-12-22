# SPDX-License-Identifier: Apache-2.0
"""I1.9 · Node.js testet die Anzeigelogik ohne Browser.
Mit --zeiten zusätzlich alle 21 Zeitintervalle aus einzel.py neu berechnen.
"""
from html.parser import HTMLParser
from pathlib import Path
import ast
import json
import re
import subprocess
import sys

if not __debug__:
    raise SystemExit('Ohne -O starten.')
root = Path(__file__).resolve().parent
html = (root/'X6_SCALE_I1_Erhaltungsbedingungen.html').read_text(encoding='utf-8')


class Elemente(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        assert not any(a in d for a in ('src', 'href'))
        if 'id' in d:
            assert d['id'] not in self.ids
            self.ids[d['id']] = tag


tags = Elemente()
tags.feed(html)
assert 'name="viewport"' in html and 'P3 · HOLD' in html
code, = re.findall('<script>(.*?)</script>', html, re.S)
before = """
const check=require('node:assert/strict');
const tags="""+json.dumps(tags.ids)+""";
const el={};
for(const key of Object.keys(tags)){
  el[key]={setAttribute(k,v){this[k]=v}};
}
const document={getElementById(id){check(el[id],id);return el[id]}};
"""
after = r"""
function snapshot(){
  return JSON.stringify(el);
}
function view(id,n,pair){
  for(const key of ['exact','single','loose','strong']){
    check.equal(el[key]['aria-pressed'],String(key===id));
  }
  for(const key of [25,26]) check.equal(el['n'+key]['aria-pressed'],String(key===n));
  check.equal(el.stem.hidden,['single','loose'].includes(id));
  check.equal(el.samples.hidden,id!=='loose');
  check.equal(el.singlePick.hidden,id!=='single');
  check(el.caption.textContent.startsWith('N'+n));
  check.equal(el.original.textContent,'Referenz je Ende · '+(n===25?'23':'11, 13, 23, 24'));
  check(!/undefined|NaN|Infinity/.test(snapshot()));
  const rows=el.diagram.innerHTML.match(/<figure>.*?<\/figure>/g);
  check.equal(rows.length,2);
  for(let j=0;j<2;j++){
    const row=rows[j],p=pair[j];
    check(row.includes('<b>'+p.join(', ')+'</b>'));
    check.deepEqual([...row.matchAll(/<text [^>]*>(\d+)<\/text>/g)].map(m=>Number(m[1])),p);
    check(row.includes(p.includes(13)?'13 direkt':p.includes(14)?'13 über 14':'ohne 13'));
    check.equal((row.match(/<path /g)||[]).length,p.length);
  }
}
const initial=snapshot();
check.equal(mode,'exact');check.equal(stem,26);
const keys=[...el.field.innerHTML.matchAll(/<option value="([tw]\d+)"/g)].map(m=>m[1]);
check.equal(new Set(keys).size,50);
for(const n of [25,26]){
  el['n'+n].onclick();
  for(const id of ['exact','strong']){
    el[id].onclick();
    const p=n===25?[23]:[11,13,23,24];
    view(id,n,[p,p]);
    const text=el.conditions.innerHTML;
    if(id==='strong'){
      for(const s of ['10⁻²²','10⁻¹⁷','10⁻²⁰','7 · 10⁻²¹','|R₂₀ − R₁₇| / ε'])check(text.includes(s));
      check.equal(text.includes('w₂₄'),n===26);
    }else check(text.includes('Δt₃ = 0 und Δw₁₉ = 0'));
  }
}
el.single.onclick();
for(let i=0;i<50;i++){
  const k=(i<25?'t':'w')+(i%25),ii=k==='w14';
  check.equal(keys[i],k);el.field.value=k;el.field.onchange();
  view('single',26,ii?[[23,24],[4,5,6,15]]:[[12,23,24],[14,23,24]]);
  check(el.flag.textContent.endsWith(ii?'Typ II':'Typ I'));
  check.equal(el.back.disabled,i===0);check.equal(el.next.disabled,i===49);
  const state=snapshot();
  if(i<49){el.next.onclick();check.equal(el.field.value,keys[i+1]);el.back.onclick();check.equal(state,snapshot())}
  console.log(JSON.stringify([k,el.diagram.innerHTML]));
}
el.switch.onclick();check.equal(el.field.value,'w14');
el.switch.onclick();check.equal(el.field.value,'t3');
el.loose.onclick();
for(let i=0;i<3;i++){
  el['s'+i].onclick();
  for(let j=0;j<3;j++)check.equal(el['s'+j]['aria-pressed'],String(i===j));
  view('loose',26,examples[i].slice(0,2));
  console.log(JSON.stringify([i,el.diagram.innerHTML,el.conditions.innerHTML]));
}
el.reset.onclick();check.equal(snapshot(),initial);
console.log(JSON.stringify([times,examples]));
"""
run = subprocess.run(['node','-'], input=(before+code+after).encode(), stdout=subprocess.PIPE, check=True)
rows = [json.loads(line) for line in run.stdout.decode().splitlines()]
assert len(rows)==54
times, examples = rows.pop()
assert len(times)==21
tree = ast.parse((root/'paarrest.py').read_text(encoding='utf-8'))
cases, = [ast.literal_eval(x.value) for x in tree.body if isinstance(x,ast.Assign)
          and any(getattr(t,'id',None)=='FAELLE' for t in x.targets)]


def check_times(row, pair, digits):
    for a in pair:
        for q in (a,a+1):
            z = str(q)
            assert z[:-digits]+','+z[-digits:] in row


for k, diagram in rows[:50]:
    check_times(diagram, times.get(k,times['t3']), 8)
for i, diagram, conditions in rows[50:]:
    a,b,_,pair,r = cases[i]
    assert examples[i]==list(map(list,(a,b,pair,r)))
    check_times(diagram,pair,6)
    assert all(str(v) in conditions for v in r)
if '--zeiten' in sys.argv:
    out = subprocess.check_output([sys.executable,'-IBS',str(root/'einzel.py')]).decode()
    actual = {}
    for k,a,b,c,d in re.findall(r'([tw]\d+) \[(\d+),(\d+)\] \[(\d+),(\d+)\]',out):
        assert int(a)+1==int(b) and int(c)+1==int(d)
        actual[k]=[int(a),int(c)]
    assert actual==times
print('PASS I1.9 | 57 Ansichten, 50 Einzelwerte, 3 Restbeispiele, beide Stämme, Auswahl und Rücksetzen.')
