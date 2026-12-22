# SPDX-License-Identifier: Apache-2.0
"""Optionaler Logiktest der Offline-Ansicht mit Node.js und simulierten Bedienelementen."""
from html.parser import HTMLParser
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import json
import re
import subprocess

if not __debug__:
    raise RuntimeError('Prüfungen ohne -O starten.')
ROOT = Path(__file__).resolve().parent
html = (ROOT/'X6_SCALE_I1_Endverknuepfung.html').read_text(encoding='utf-8')
src = ROOT/'Beispiele.json'
if not src.is_file():
    src = ROOT.parent/'i15'/'Beispiele.json'
rows = json.loads(src.read_text(encoding='utf-8'))
assert len(rows) == 12
data = html.split('id="examples">')[1].split('</script>')[0]
assert rows == json.loads(data)
assert not re.search(r'\b(?:href|src)\s*=', html, re.I)
assert all(r['N'] == 26 and r['D'] == '1941' and r['W'] == '2049' and r['a'] == '0' for r in rows)
assert all(re.fullmatch(r'-?\d+\.\d{24}', r[k]) for r in rows for k in ('x','y','R16','R19'))
assert [{**r,'Modus':'U'} for r in rows if r['Modus']=='L'] == [r for r in rows if r['Modus']=='U']


class Elemente(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids[a['id']] = ''
        if tag == 'select':
            self.select = a['id']
        if tag == 'option' and 'selected' in a:
            self.ids[self.select] = a['value']


p = Elemente()
p.feed(html)
assert p.ids['a'] == '1' and p.ids['b'] == '3'
script = html.split('<script>')[1].split('</script>')[0]
start = """
const assert = require('node:assert/strict');
const doc={};
for (const [id,value] of Object.entries(IDS)) {
 doc[id]={value,style:{},dataset:{},textContent:'',innerHTML:'',focus(){},setAttribute(k,v){this[k]=v}};
}
doc.examples.textContent=JSON.stringify(DATA);
const document={getElementById:id=>doc[id]};
""".replace('IDS',json.dumps(p.ids)).replace('DATA',data)
end = """
function state(){
 return [mode,el('a').value,el('b').value,el('answer').dataset.block,
         el('cx').dataset.stop,el('cy').dataset.stop,el('values').innerHTML,
         el('gA').innerHTML,el('gB').innerHTML,el('sA').textContent,el('sB').textContent,
         el('bx').style.width,el('by').style.width];
}
const initial = state();
for (const m of 'LBU'){
 el('m'+m).onclick();
 for (const c of 'LBU')assert.equal(el('m'+c)['aria-pressed'],String(m===c));
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
   el('a').value=String(i);el('b').value=String(j);el('a').onchange();
   const before=state();
   el('swap').onclick();const rev=state();
   assert.equal(rev[1],before[2]);assert.equal(rev[2],before[1]);
   assert.equal(rev[3],before[3]);assert.equal(rev[7],before[8]);assert.equal(rev[8],before[7]);
   el('swap').onclick();assert.deepEqual(state(),before);
   console.log(JSON.stringify(before));
 }
}
el('reset').onclick();assert.deepEqual(state(),initial);
assert.equal(passes(4400000000000000n,0n),false);
assert.equal(passes(0n,-106000000000000n),false);
assert.equal(passes(-4399999999999999n,105999999999999n),true);
"""
result = subprocess.run(['node','-'], input=(start+script+end).encode('utf-8'),
                        check=True, stdout=subprocess.PIPE).stdout.decode('utf-8').splitlines()
assert len(result) == 48
variants = [[], [11], [11,13], [13]]
def txt(v, digits, sign=False):
    n = v.quantize(Decimal(1).scaleb(-digits), rounding=ROUND_HALF_UP)
    return ('+' if sign and n>0 else '')+format(n, 'f').replace('.',',').replace('-','−')
def boolean(v):
    return str(v).lower()


for line in result:
    m, a, b, stop, sx, sy, table, ga, gb, sa, sb, wx, wy = json.loads(line)
    varA, varB = variants[int(a)], variants[int(b)]
    u, v = [next(r for r in rows if r['Modus']==m and r['extra']==add) for add in (varA,varB)]
    cells = []
    delta = {}
    for k in ('x','y','R16','R19'):
        x, y = Decimal(u[k]), Decimal(v[k])
        delta[k] = abs(y-x)
        cells += [txt(x,15),txt(y,15),txt((y-x)*10**9,6,True)]
    assert re.findall(r'<td[^>]*>([^<]*)</td>',table) == cells
    xlim, ylim = Decimal('4.4e-9'), Decimal('1.06e-10')
    assert sx == boolean(delta['x'] >= xlim) and sy == boolean(delta['y'] >= ylim)
    assert stop == boolean(sx=='true' or sy=='true') == boolean((a=='3') != (b=='3'))
    for k, lim, width in (('x',xlim,wx),('y',ylim,wy)):
        assert width.endswith('%') and Decimal(0) <= Decimal(width[:-1]) <= Decimal(100)
        assert abs(Decimal(width[:-1])-40*delta[k]/lim) < Decimal('1e-7')
    for svg, stats, var in ((ga,sa,varA),(gb,sb,varB)):
        assert svg.count('<path ') == 2+len(var)
        assert stats == f'{205+len(var)} Relationen · {2+len(var)} direkte Vorgänger'
        for event in (11,13):
            assert ('class="muted">'+str(event)+'</text>' in svg) == (event not in var)
print('PASS 12 Datensätze, 48 Vergleiche, 96 Tauschvorgänge, Rücksetzen und strikte Fehlergrenzen.')
