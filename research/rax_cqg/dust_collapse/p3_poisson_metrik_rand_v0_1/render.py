# SPDX-License-Identifier: Apache-2.0
"""Offline reader. Build from the mathematical text and the checked theorem sources."""
from pathlib import Path as P
from html import escape
import re,subprocess
import os
os.chdir(P(__file__).resolve().parent)
doc=subprocess.check_output(['pandoc','--fail-if-warnings','-f','markdown+tex_math_dollars','-t',
        'html5','--mathml','--wrap=none','Herleitung.md'],text=True,encoding='utf8')
title,k,doc=doc.split('\n',2)
k=re.sub(r'</?p>','',k)
doc=re.sub(r'<p>(<math display="block".*?</math>)</p>',r'<div class="eq" tabindex="0">\1</div>',doc,flags=re.S)
doc=doc.replace('<table>','<div class="scroll" tabindex="0"><table>').replace('</table>','</table></div>')
doc=doc.replace('<h2 id=', '</section><section><h2 id=')
anchors=re.findall('<h2 id="(.*?)">',doc)
menu=['Prozess','Vorgänger','Schichtgesetz','Schnittstelle','4D-Kegel','Staubrand','Flacher Fall','Grenzwert','Varianz','Prüfungen','Quellen']
assert len(anchors)==len(menu)
nav=''.join(f'<a href="#{x}">{i+1} · {y}</a>' for i,(x,y) in enumerate(zip(anchors,menu)))+'<a href="#lean">Lean-Beweise</a>'
proofs={}
for folder in ('PPP','X6'):
    for p in sorted(P(folder).glob('*.lean')):
        t=p.read_text()
        n=re.search(r'^namespace (.+)$',t,re.M)[1]
        for m in re.finditer(r'^theorem (\w+).*?(?=\n[^\s]|\Z)',t,re.M|re.S):
            proofs[n+'.'+m[1]]=(str(p),m[0].strip())
axioms={l.split("'")[1]:l for l in P('Axiome.txt').read_text().splitlines()}
assert len(axioms)==len(proofs)==159 and axioms.keys()==proofs.keys()
rows=[]
for name,(p,source) in proofs.items():
    assert ':=' in source
    rows.append(f'<details class="proof" data-file="{p}"><summary><b>{name}</b><span>{p}</span></summary><pre>{escape(source)}</pre><p class="small">{escape(axioms[name])}</p></details>')
calc="""<div class="overview" id="calc" hidden><label for="mass">Referenzmasse M</label><select id="mass">
<option value="0">0</option><option value="0.25">0,25</option><option value="1">1</option><option selected value="4">4</option></select>
<output aria-live="polite" id="read"></output></div>"""
doc=doc.replace('<p><strong>Welche Aussage',calc+'<p><strong>Welche Aussage')
page=f'''<!doctype html>
<html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vom Poisson-Prozess zur Metrik am Staubrand · X6</title>
<style>{P('design.css').read_text()}</style></head>
<body><header id="top"><div><div class="k">{k}</div>{title}
<p class="lead">Wie die Zählung über eine materielle Grenze hinweg den gemessenen Radiusgradienten und die Masse bestimmt.</p>
<nav aria-label="Kapitel">{nav}</nav></div></header><main><section>
<div class="grid"><div><b>80</b>neue Lean-Sätze</div><div><b>4</b>Randvarianten</div><div><b>80 000</b>Punktwolken</div></div>
{doc}<p class="book"><a href="#top">Zur Kapitelübersicht ↑</a></p></section>
<section id="lean"><h2>Formale Beweise</h2>
<p>Alle 159 öffentlichen Sätze mit Quelltext und Axiomen. Zu den zentralen Sätzen gehören <code>layer_mean</code>, <code>mass_limit</code>, <code>coneTT</code> und <code>os_mass</code>. Das Prüfarchiv enthält alle Definitionen, Importe und Hilfssätze.</p>
<div class="search" id="search" hidden><input id="query" type="search" aria-label="Satz oder Modul suchen" placeholder="Satz oder Modul suchen"><button id="reset">Zurücksetzen</button><span id="num"></span></div>
{''.join(rows)}</section></main><footer>X6 · Spectral Astrolabium · Interne Prüfung · Apache-2.0 &nbsp; <a href="#top">Zum Anfang ↑</a></footer>'''
page+="""
<script>
const el=x=>document.getElementById(x);
const items=[...document.querySelectorAll('.proof')];
function filter(){
 const key=el('query').value.toLowerCase().trim();
 let count=0;
 for(const d of items){d.hidden=!d.querySelector('summary').textContent.toLowerCase().includes(key);if(!d.hidden) count++}
 el('num').textContent=count+' / '+items.length
}
el('query').oninput=filter;
el('reset').onclick=()=>{el('query').value='';items.forEach(x=>x.open=false);filter()};
el('search').hidden=false;filter();
function show(){
 const M=Number(el('mass').value),r=10*Math.pow(1-Math.sqrt(M)/8,2/3),z=2*M/r;
 const f=v=>v.toFixed(6).replace('.',',');
 el('read').textContent='Grenzwerte bei Radius '+f(r)+' · Voll ergibt sich RR = '+f(1-z)+' und Masse '+f(M)+'. Getrennt ergibt sich RR = '+f((1-3*z)/2)+' und Masse '+f(r/4+1.5*M)+'.';
}
el('mass').onchange=show;show();el('calc').hidden=false;
for (const row of document.querySelectorAll('.eq,.scroll')){
 if(row.scrollWidth>row.clientWidth+1){row.setAttribute('aria-label','Seitlich verschiebbar')}
}
</script></body></html>"""
P('X6_Poisson.html').write_text(page,encoding='utf8')
print('PASS',len(proofs),'theorems and',doc.count('<math '),'formulae')
