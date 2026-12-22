# SPDX-License-Identifier: Apache-2.0
"""I1.10 · Anzeige mit Node.js und den lokalen Staubtermen prüfen.
Optional mit --zeugen die vier Existenznachweise für die angezeigten Intervalle wiederholen.
"""
from html.parser import HTMLParser
from itertools import product
from pathlib import Path
import json
import re
import subprocess
import sys

if not __debug__:
    raise SystemExit('Bitte ohne -O starten.')
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import antwort as a
import zeugen as z
from fractions import Fraction as Q


class Seite(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = {}

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        assert not d.keys() & {'src', 'href', 'action', 'srcset'}
        if 'id' in d:
            assert d['id'] not in self.ids
            self.ids[d['id']] = tag
        if tag == 'input':
            assert (d['type'], d['min'], d['max'], d['step']) == ('range', '0', '100', '1')


html = (ROOT/'X6_SCALE_I1_Kausale_Erhaltung.html').read_text(encoding='utf-8')
seite = Seite()
seite.feed(html)
assert 'name="viewport"' in html and 'P3 · HOLD' in html
assert 'Formales Experiment' in html and '−23/128' in html and 'w₁₆*' in html
code, = re.findall('<script>(.*?)</script>', html, re.S)
before = """
const check=require('node:assert/strict');
const el={};
for(const k of """+json.dumps(list(seite.ids))+""")
  el[k]={style:{},setAttribute(k,v){this[k]=v}};
const document={getElementById(k){check(el[k],k);return el[k]}};
"""
after = r"""
const snap=()=>JSON.stringify(el);
const start=snap();
function visible(group,current){
  for(const k of group)check.equal(el[k]['aria-pressed'],String(k===current));
  check(!/undefined|Infinity|NaN/.test(snap()));
}
const answers=[];
check.equal(selected,0);check.equal(other,1);check.equal(position,0);
check.deepEqual(reverse,[-184,-184]);
check.deepEqual(ids,['ref','v0','v1']);
check.deepEqual(steps,['minus','zero','plus']);
check.equal(el.percent.textContent,'25 %');
for(const i of [0,1,2]){
  el[ids[i]].onclick();
  visible(ids,ids[i]);
  check.equal(el.result['data-other'],String(i!==0));
  check.equal(el.flag.textContent,cases[i][0]+' · Exakt stationär');
  check.equal(el.title.textContent.includes('ausgeschlossen'),i!==0);
  const figs=el.diagram.innerHTML.match(/<figure>.*?<\/figure>/g);
  check.equal(figs.length,2);
  for(const j of [1,2]){
    const p=cases[i][j],row=figs[j-1];
    check(row.includes('<b>'+p.join(', ')+'</b>'));
    check.deepEqual([...row.matchAll(/<text [^>]*>(\d+)<\/text>/g)].map(m=>Number(m[1])),p);
    check.equal((row.match(/<path /g)||[]).length,p.length);
    check(row.includes(p.includes(13)?'13 direkt':p.includes(14)?'13 über 14':'ohne 13'));
  }
  const values=()=>['clock','weight','r3','r19'].map(k=>el[k].textContent);
  const r=values(),samples=[];
  for(const k of steps){
    el[k].onclick();visible(steps,k);
    check.deepEqual(values(),r);
    check(el.probeCase.textContent.startsWith(cases[i][0]));
    samples.push(['u1','u2','a3','a19'].map(x=>el[x].textContent));
  }
  answers.push([r,samples]);
}
for(const j of [0,1]){
  const id='mix'+j;
  el[id].onclick();visible(['mix0','mix1'],id);
  for(let p=0;p<=100;p++){
    el.amount.value=String(p);el.amount.oninput();
    check.equal(el.percent.textContent,p+' %');
    check.equal(el.refMass.textContent,'Referenz '+(100-p)+' %');
    check.equal(el.otherMass.textContent,'V'+j+' '+p+' %');
    check.equal(el.share.style.width,p+'%');
    check.equal(el.distance.textContent,'Totalvariationsabstand '+(p/100).toFixed(2).replace('.',','));
    check.equal(el.distance['data-other'],String(p>0));
    check.equal(el.meaning.textContent.includes('scheidet'),p>0);
  }
}
el.minus.onclick();el.v0.onclick();visible(steps,'minus');visible(['mix0','mix1'],'mix0');
check.equal(el.a3.textContent,answers[1][1][0][2]);
for(const k of ['past','terms','tv'])el[k].open=true;
el.reset.onclick();check.equal(start,snap());
console.log(JSON.stringify([cases,answers]));
"""
raw = subprocess.check_output(['node', '-'], input=(before+code+after).encode())
cases, answers = json.loads(raw)
p = [11, 13, 23, 24]
assert cases == [['Referenz', p, p, 0, 0],
                 ['V0', [12, 23, 24], [14, 23, 24], *z.GRENZEN[0]],
                 ['V1', [12, 13, 23, 24], [14, 23, 24], *z.GRENZEN[1]]]


def ausgabe(x):
    q = Q(x)*10**17
    assert abs(q-round(q)) < Q(1, 2)
    n = round(q)
    sign = '−' if n < 0 else '+' if n > 0 else ''
    return sign+str(abs(n)//10**5)+','+str(abs(n) % 10**5).zfill(5)


# Volle Staubterme aus antwort.py an den Intervallgrenzen. Die Differenz für
# Ort 3 ist quadratisch in d3 und streng steigend. Die bei 19 ist linear in
# d19 und nach Abzug der unveränderten Nullstellung auch linear in t19.
ref = z.referenz()
b = ref[4]
for i, floor in ((3, 3166665284525263609), (19, 4999283103206055120)):
    assert floor < (b[i]-z.RHO)*10**18 < (b[i]+z.RHO)*10**18 < floor+1
for i, (_, _, _, n3, n19) in enumerate(cases):
    values, samples = answers[i]
    for d, e, f, g in product((0, int(i != 0)), (0, int(i != 0)), (-1, 1), (-1, 1)):
        dt, dw = Q(n3+d, 10**24), Q(n19+e, 10**24)
        F = {k: (b[k], b[z.N+k]) for k in set(a.P3) | set(a.P19)}
        F[3] = b[3]+f*z.RHO, Q(1, 8)
        F[19] = b[19]+g*z.RHO, b[z.N+19]
        V = F | {3: (F[3][0]-dt, F[3][1]), 19: (F[19][0], F[19][1]-dw)}
        def delta(kette, u):
            return (a.arbeit(kette, {k: V[k] for k in kette}, u)
                    -a.arbeit(kette, {k: F[k] for k in kette}, u))
        z19 = delta(a.P19, Q())
        def A3(u):
            return delta(a.P3, u)
        def A19(u):
            # In der exakten Lösung verschwinden F16 und F19 bei u=0.
            return delta(a.P19, u)-z19
        r3 = A3(a.H)-A3(-a.H)
        r19 = A19(a.H)+A19(-a.H)-2*A19(Q())
        assert r3 == a.LAMBDA*dt and r19 == a.LAMBDA*dw
        assert values == list(map(ausgabe, (-dt, -dw, r3, r19)))
        for row, u in zip(samples, (-a.H, Q(), a.H), strict=True):
            assert 16*(F[3][0]-dt)+18*(1+3*u)-2*(a.B+4*u) > 0
            assert Q(row[0].split(' = ')[1].replace(',', '.')) == 1+3*u
            assert Q(row[1].split(' = ')[1].replace(',', '.')) == a.B+4*u
            assert row[2:] == [ausgabe(A3(u)), ausgabe(A19(u))]
if '--zeugen' in sys.argv:
    z.main()
print('PASS I1.10 | 3 Ordnungen, 9 Stellungen, 202 Mischungen, beide Wirkungsantworten und Rücksetzen.')
