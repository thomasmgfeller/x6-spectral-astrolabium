# SPDX-License-Identifier: Apache-2.0
"""Optionale Logikprüfung aller Ansichten mit Node.js und vereinfachten Bedienelementen."""
import json
import re
import subprocess
import sys
from fractions import Fraction as Q
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parent))
from interaktiv import HTML, ROOT, seite


class Elemente(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
    def handle_starttag(self,tag,attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids[a['id']] = a


seite0 = HTML.read_text(encoding='utf-8')
assert seite0==seite() and not re.search(r'\b(?:href|src)\s*=|\bfetch\s*\(|\bXMLHttpRequest\b|@import',seite0,re.I)
roh = (ROOT/'Transfer.json').read_text(encoding='utf-8').strip()
assert seite0.split('id="daten">')[1].split('</script>')[0]==roh
p = Elemente()
p.feed(seite0)
code = seite0.split('<script>')[1].split('</script>')[0]
start = """
const assert=require('node:assert/strict');
const items={};
for(const [id,a] of Object.entries(IDS)){
  items[id]={...a,textContent:'',innerHTML:'',setAttribute(k,v){this[k]=v}};
}
items.daten.textContent=JSON.stringify(DATA);
const document={getElementById:id=>items[id]};
""".replace('IDS',json.dumps(p.ids)).replace('DATA',roh)
end = r"""
function state(){
  return [n,mode,k,key,el('forecast').textContent,el('result').textContent,
    el('plot').innerHTML,el('meter').textContent,el('rows').innerHTML,el('pair').innerHTML];
}
const initial=state();
assert.deepEqual(initial.slice(0,4),[26,'L',0,'x']);
assert.equal(initial[7],'Lücke 0,13015 · 10⁻⁹');
assert.equal((el('point').innerHTML.match(/<option /g)||[]).length,28);
for(const nn of [25,26])for(const m of 'LBU')for(const z of 'xy'){
  el('n'+nn).onclick();el(m).onclick();el(z).onclick();
  for(let q=0;q<28;q++){
    el('point').value=''+q;el('point').onchange();
    assert.deepEqual(state().slice(0,4),[nn,m,q,z]);
    assert.equal(el('n'+nn)['aria-pressed'],'true');
    assert.equal(el(z)['aria-pressed'],'true');
    for(const c of 'LBU')assert.equal(el(c)['aria-pressed'],String(c===m));
    assert.equal(el('prev').disabled,q===0);
    assert.equal(el('next').disabled,q===27);
    const g=state()[6];
    assert(!/NaN|Infinity|undefined/.test(JSON.stringify(state())));
    assert.equal((g.match(/class="zero"/g)||[]).length,1);
    const bars=[...g.matchAll(/class="bar [^"]+" style="top:[^;]*;left:([\d.]+)%;width:([\d.]+)%"/g)].map(o=>[+o[1],+o[2]]);
    const zero=+g.match(/class="zero" style="left:([\d.]+)%/)[1];
    const labels=html=>[...html.matchAll(/class="status \w+">([^<]+)/g)].map(o=>o[1]);
    console.log(JSON.stringify([nn,m,q,z,el('forecast').textContent,el('result').textContent,
       el('jump').hidden,el('meter').className,labels(el('pair').innerHTML),labels(el('rows').innerHTML),bars,zero]));
    const before=state();
    el('next').onclick();assert.equal(k,Math.min(27,q+1));
    if(q<27)el('prev').onclick();
    assert.deepEqual(state(),before);
    if(!el('jump').hidden){
      el('jump').onclick();
      assert(el('jump').hidden);
      assert.equal(k,nn===25?23:0);assert.equal(mode,nn===25?'U':'L');
      el(m).onclick();
    }
  }
}
el('reset').onclick();assert.deepEqual(initial,state());
"""
run = subprocess.run(['node','-'],input=(start+code+end).encode('utf-8'),stdout=subprocess.PIPE,check=True)
daten = {(r['N'],r['m'],r['k'],r['j']):r for r in json.loads(roh)}
T = {'x':Q('2.2'),'y':Q('.053')}


def status(r,keys):
    if not r['ok']:
        return 'Unzulässig'
    return 'Bestanden' if all(abs(Q(r['d'+z]))<T[z] for z in keys) else 'Verfehlt'


seen = set()
for line in run.stdout.decode('utf-8').splitlines():
    n,m,k,z,f,h,jump,css,pair,allrows,bars,zero = json.loads(line)
    seen.add((n,m,k,z))
    rows = [daten[n,m,k,j] for j in range(1,8)]
    a,b = rows[n-25],rows[3]
    assert f.endswith(a[z].replace('.',','))
    assert pair==[status(r,z) for r in (a,b)]
    assert allrows==[status(r,'xy') for r in rows]
    assert jump==b['ok'] and len(bars)==1+int(b['ok'])
    if b['ok']:
        overlap = abs(Q(a['d'+z])-Q(b['d'+z]))<2*T[z]
        assert h==('Die Bereiche überlappen sich' if overlap else 'Keine gemeinsame Prognose')
        assert css==('good' if overlap else 'bad')
    else:
        assert h=='D4 ist unzulässig' and css=='off'
    for (l,w),r in zip(bars,(a,b)):
        assert 0<l<l+w<100 and 0<zero<100
        assert abs((l+w/2-zero)*2*float(T[z])/w-float(r['d'+z]))<1e-10
        assert (l<zero<l+w)==(status(r,z)=='Bestanden')
assert len(seen)==336
print('PASS I1.7 | 336 Ansichten, 1176 Tabellenfälle, Balken, Grenzen, Sprünge und Rücksetzen.')
