# SPDX-License-Identifier: Apache-2.0
"""Erstellt die offline lesbare Vergleichsansicht aus Transfer.json."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
HTML = ROOT/'X6_SCALE_I1_Transfer.html'
if not __debug__:
    raise SystemExit('Ohne -O starten.')


def seite():
    roh = (ROOT/'Transfer.json').read_text(encoding='utf-8').strip()
    assert '<' not in roh and '>' not in roh
    daten = json.loads(roh)
    tab = {(r['N'],r['m'],r['k'],r['j']):r for r in daten}
    assert len(daten)==len(tab)==1176
    for n,m,k in product((25,26),'LBU',range(28)):
        a = tab[n,m,k,1 if n==25 else 2]
        b = tab[n,m,k,4]
        assert a['ok']
        for j in range(1,8):
            r = tab[n,m,k,j]
            assert all(r[u]==a[u] for u in ('D','a','W','x','y'))
            assert type(r['ok']) is bool
            for f,t in (('dx',Q('2.2')),('dy',Q('.053'))):
                if r['ok']:
                    delta = Q(r[f])
                    assert (delta*10**8).denominator==1 and abs(abs(delta)-t)>Q('5.01e-9')
                    if b['ok']:
                        assert abs(abs(Q(a[f])-Q(b[f]))-2*t)>Q('1.002e-8')
                else:
                    assert r[f] is None
    return VORLAGE.replace('@@DATEN@@',roh)


VORLAGE = r'''<!doctype html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#102f43">
<title>X6-SCALE I1.7 · Übertragbarkeit der Wachstumsregel</title>
<style>
:root{--ink:#102f43;--soft:#44616f;--line:#cddcdd;--bg:#f3f7f6;--a:#00685d;--b:#36599b;--mint:#def4ec;--rust:#943c1e;--peach:#ffebda}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);background:var(--bg);font:16px/1.45 system-ui,-apple-system,sans-serif;font-variant-numeric:tabular-nums}
main{width:min(96%,960px);margin:auto;padding:14px 8px 32px}
header,.line,.brand,.group,.choice,.pilot,.tools,.key,.rowHead{display:flex;align-items:center;gap:8px}
header,.line,.tools,.rowHead{justify-content:space-between;flex-wrap:wrap}
header{border-bottom:1px solid #b5cbca;padding-bottom:12px}
.brand{font-size:.76rem;letter-spacing:.105em;font-weight:800;color:var(--a);flex-wrap:wrap;gap:12px}
.hold,.status{font-weight:740;letter-spacing:.02em;border-radius:6px;padding:4px 9px;font-size:.83rem}
.hold,.bad{color:var(--rust);background:var(--peach)}.good{color:var(--a);background:var(--mint)}.off{color:#455965;background:#e6edef}
h1,h2,h3,p,figure,dd,dl{margin:0}h1{font:normal clamp(2rem,4.85vw,3.15rem)/1.1 Georgia,serif;letter-spacing:-.035em;margin:17px 0 8px}
h2{font-size:clamp(1.2rem,3.1vw,1.48rem);line-height:1.24;letter-spacing:-.022em}
.lead{font-size:1.02rem;color:var(--soft);max-width:87ch}
button,select{font:inherit;font-weight:680;color:var(--ink);background:white;border:1px solid #adc3c5;border-radius:8px;min-height:44px;cursor:pointer;touch-action:manipulation;padding:6px 12px}
button:hover,select:hover{background:#e6f4f0}button[aria-pressed=true]{background:var(--ink);color:white;border-color:var(--ink)}
button:disabled{opacity:.37;cursor:default}button:focus-visible,summary:focus-visible,select:focus-visible{outline:3px solid #bd551b;outline-offset:3px}
#reset{font-size:.89rem}.tools{gap:12px 18px;margin:20px 0 10px;align-items:flex-end}
.group{display:grid;gap:5px}.group>span,.group>label{font-size:.84rem;color:var(--soft);font-weight:690}
.choice,.pilot{gap:4px}.choice button,.pilot button{min-width:44px}.pilot button{font-size:1.25rem;padding:0}
select{flex:1;min-width:0;padding:5px 6px}#pointGroup{flex:1 1 225px;min-width:0;max-width:330px}
.values{color:var(--soft);font-size:.94rem;display:flex;gap:6px 20px;flex-wrap:wrap;margin:9px 0 14px}
.values strong{color:var(--ink);font-weight:710}
.panel{border:1px solid var(--line);background:white;border-radius:15px;padding:clamp(14px,2.45vw,24px)}
#verdict{margin-top:6px;max-width:78ch}
#meter{font-weight:720;font-size:.95rem;padding:5px 9px;border-radius:6px}
.chart{margin:21px 0 8px;border-top:1px solid #dbe6e5;padding-top:14px}
.chart-title{font-size:.92rem;display:flex;gap:4px 12px;justify-content:space-between;flex-wrap:wrap}
.chart-title b{color:var(--ink)}.chart-title span{color:var(--soft)}
.plot{position:relative;margin:9px 10px 0 47px;height:176px}
.rail,.bar,.shade,.zero,.axis,.tick,.label,.empty{position:absolute}
.rail{left:0;right:0;height:1px;background:#c6d4d8}
.label{left:-47px;line-height:20px;font-weight:800;font-size:.95rem}
.toneA{color:var(--a)}.toneB{color:var(--b)}
.bar{height:8px;background:currentColor;border-radius:4px;box-shadow:0 0 0 2px #fff}
.bar::before,.bar::after,.point{position:absolute;box-sizing:border-box;top:50%;transform:translate(-50%,-50%);width:13px;height:13px;content:"";background:white;border:2px solid currentColor;border-radius:50%}
.bar::before{left:0}.bar::after{left:100%}
.point{left:50%;width:17px;height:17px;background:currentColor;border:2px solid white;box-shadow:0 0 0 1px currentColor}
.bound{position:absolute;bottom:14px;font-size:.83rem;font-weight:690;color:inherit;line-height:1.3;background:#ffffffeb;border-radius:4px;padding:0 2px}
.left{left:-6px}.right{right:-6px}
.shade{top:22px;bottom:19px;background:repeating-linear-gradient(135deg,#ffeddc 0 4px,#ffd2ac 4px 6px);border-inline:1px solid #bd551b}
.shade.shared{background:#dbf3ea;border-inline:1px solid #72b3a4}
.zero{top:21px;bottom:20px;border-left:2px dashed var(--ink)}
.zero b{position:absolute;top:-21px;transform:translateX(-50%);background:var(--ink);color:white;border-radius:4px;padding:0 7px;line-height:21px;font-size:.84rem}
.axis{left:0;right:0;bottom:19px;border-top:1px solid #90aaaf;height:0}
.tick{transform:translateX(-50%);font-size:.78rem;line-height:1.2;color:var(--soft);top:5px}
.tick::before{content:"";position:absolute;top:-6px;left:50%;width:1px;height:4px;background:#90aaaf}
.empty{top:108px;left:0;right:0;text-align:center;font-size:.88rem;color:var(--soft);background:white}
.key{gap:6px 18px;justify-content:center;flex-wrap:wrap;color:var(--soft);font-size:.82rem;margin:12px 0}
.key span{display:flex;align-items:center;gap:6px}.symbol{display:inline-block;border:2px solid var(--ink);width:11px;height:11px;border-radius:50%}
.full{background:var(--ink)}.pin{display:inline-block;border-left:2px dashed var(--ink);height:14px}
.twins{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.sample{border-radius:9px;padding:12px 14px;min-width:0;background:#edf7f4;border-top:3px solid var(--a)}
.sample+div{background:#eff4fa;border-color:var(--b)}.sample h3{font-size:1rem}
.sample .line{margin-top:9px;align-items:baseline;font-size:.91rem}.sample b{font-size:1.14rem;font-weight:730}
.sample p{font-size:.89rem;color:var(--soft);margin-top:6px}
.hint,footer{font-size:.89rem;color:var(--soft)}
.hint{margin-top:13px}.hint b{color:var(--ink)}
.jump{font-size:.92rem;color:var(--a);border-color:#90b5ad;margin-top:12px}
details{margin-top:14px}summary{cursor:pointer;color:var(--a);font-weight:730;font-size:1rem;padding:9px 0}
details.panel{padding-block:8px}details[open].panel{padding-bottom:17px}
details p+p{margin-top:7px}
table{width:100%;font-size:.94rem;border-collapse:collapse;margin-top:12px}
td,th{text-align:right;border-bottom:1px solid #d5e2e2;padding:9px 5px}
thead th{font-size:.82rem;color:var(--soft)}td:first-child,th:first-child,td:nth-child(2),th:nth-child(2){text-align:left}
footer{padding:14px 2px 0}footer p+p{margin-top:7px}
@media(max-width:780px){.tools{gap:10px 12px}.choice button{padding-inline:9px}#pointGroup{max-width:none}.sample{padding:11px}}
@media(max-width:655px){
main{max-width:540px;padding-inline:3px}.tools{margin-top:15px;gap:9px 7px}
.brand{letter-spacing:.06em;font-size:.69rem;gap:6px}.hold{font-size:.69rem;padding:4px 6px}
#reset{font-size:.81rem;padding-inline:8px}.lead{font-size:.94rem}
.choice{gap:3px}.choice button{padding:5px 8px;min-width:35px}.pilot{gap:7px}
#pointGroup{flex-basis:100%}#pointGroup label{display:none}
.values{font-size:.86rem;gap:4px 12px}.group>span{font-size:.8rem}
.twins{grid-template-columns:1fr;gap:10px}.rowHead{gap:6px}
.sample .line{margin-top:6px}.panel{padding-inline:13px}
.plot{margin-left:33px;margin-right:6px}.label{left:-33px;font-size:.85rem}
.bound{font-size:.77rem}.key{font-size:.79rem;gap:5px 11px}
.chart-title,.hint,footer{font-size:.88rem}#meter{font-size:.87rem}
table,tbody{display:block}thead{position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden}
tbody tr{display:grid;grid-template-columns:2.6rem 1fr auto;align-items:center;border-top:1px solid var(--line);padding:9px 0;gap:6px 3px}
td,th{border:0;padding:0;font-size:.88rem}td:nth-child(3){grid-area:2/1/3/3;text-align:left}
td:nth-child(4){grid-area:2/3/3/4}
td[data-label]::before{content:attr(data-label)" ";color:var(--soft);font-size:.82rem}
td[data-label]{font-size:.82rem}.status{font-size:.79rem}}
@media(max-width:368px){.choice button{padding:5px;min-width:32px}.brand{letter-spacing:.02em}#reset{padding-inline:5px}h1{font-size:1.83rem}.values{gap:4px 9px}.bound{font-size:.7rem}.panel{padding-inline:10px}td[data-label]{font-size:.76rem}}
@media print{body{background:white}.panel,.chart,.twins,tr{break-inside:avoid}button[aria-pressed="false"],.pilot button,#reset,.jump{display:none}*{print-color-adjust:exact}}
</style>
</head>
<body>
<main>
<header><div class="brand"><span>X6-SCALE · I1.7</span><span class="hold">P3 HOLD</span></div><button id="reset">Zurücksetzen</button></header>
<h1>Passt eine Prognose zu beiden Endvarianten?</h1>
<p class="lead">Der Ausgang teilt sich in T und U. In der zweiten Variante erhält U zusätzlich Ereignis 13 als direkten Elternteil. Die Vorbereitung bleibt gleich. Was ändert das am frühen Gewicht?</p>
<noscript><p>Diese lokale Ansicht benötigt JavaScript.</p></noscript>
<section aria-label="Vergleich einstellen">
<div class="tools">
<div class="group"><span id="stemLabel">Stamm</span><div class="choice" role="group" aria-labelledby="stemLabel"><button id="n26" aria-pressed="true">N26</button><button id="n25" aria-pressed="false">N25</button></div></div>
<div class="group"><span id="weightLabel">Gewicht</span><div class="choice" role="group" aria-labelledby="weightLabel"><button id="x" aria-pressed="true">w₁₆</button><button id="y" aria-pressed="false">w₁₉</button></div></div>
<div class="group"><span id="modeLabel">Modus</span><div class="choice" role="group" aria-labelledby="modeLabel"><button id="L" aria-pressed="true">L</button><button id="B" aria-pressed="false">B</button><button id="U" aria-pressed="false">U</button></div></div>
<div class="group" id="pointGroup"><label for="point">Eingabe</label><div class="pilot">
<button id="prev" aria-label="Vorherige Eingabe">‹</button><select id="point" aria-label="Referenz oder Rasterpunkt"></select><button id="next" aria-label="Nächste Eingabe">›</button>
</div></div></div>
<div class="values" id="params"></div>
</section>
<section class="panel" aria-labelledby="result">
<div aria-live="polite" aria-atomic="true">
<div class="rowHead"><h2 id="result"></h2><span id="meter"></span></div>
<p id="verdict"></p></div>
<figure class="chart" aria-label="Toleranzintervalle für die beiden Varianten">
<div class="chart-title"><b id="forecast"></b><span>Abweichungen in 10⁻⁹</span></div>
<div class="plot" id="plot" role="img"></div>
<figcaption class="key">
<span><i class="pin"></i>Prognose bei 0</span><span><i class="symbol full"></i>Stationärer Wert</span><span><i class="symbol"></i>Offene Grenze</span>
</figcaption>
</figure>
<div id="pair" class="twins"></div>
<p class="hint" id="rule"></p>
<button class="jump" id="jump" hidden></button>
</section>
<details class="panel" id="all">
<summary>Alle sieben Varianten bei dieser Eingabe</summary>
<p class="hint">Die Differenzen sind stationärer Wert minus Prognose in 10⁻⁹. Für «bestanden» müssen beide Gewichte innerhalb ihrer Grenzen liegen. Ein Strich bedeutet, dass keine zulässige Lösung zum Vergleich vorliegt.</p>
<table aria-label="Gewichtsabweichungen nach Endvariante">
<thead><tr><th>Fall</th><th>Eltern von U</th><th>Δw₁₆</th><th>Δw₁₉</th><th>Gemeinsam</th></tr></thead>
<tbody id="rows"></tbody>
</table>
<p class="hint" id="duplicates"></p>
</details>
<details class="panel" id="method">
<summary>Was wurde vorgegeben und was wurde berechnet?</summary>
<p>Die Zusatzprobe D kam nach Beginn der Versuche A bis C hinzu. Sie übernimmt alle Prognosen aus I1.6 ohne Anpassung. Die Wahl der Endvariante geht in diese Prognosen nicht ein.</p>
<p id="split"></p>
<p>T und U sind unvergleichbar. Beide erhalten das Gewicht 2⁻²¹ und dieselbe freie Endzeit, die aus den Gleichungen neu bestimmt wird. Das Gesamtgewicht bleibt 2⁻²⁰. Die Ausgänge 8, 9 und 10 bleiben offen.</p>
<p>Die Referenz verwendet D = 1941, a = 0 und W = 2049. Die weiteren 27 Punkte pro Modus kombinieren jeweils untere Grenze, Mitte und obere Grenze der drei Parameter. Die Ansicht liest die separat geprüften Ergebnisse aus eingebetteten Daten. Die angezeigten Zahlen sind gerundet.</p>
<p>Die Prognose liegt auf der Achse bei null. Ein Balken enthält genau die Prognosen, die für diese Variante die gewählte Toleranz einhalten würden. Die äusseren Kreise gehören nicht zum Balken. Wo sich beide Balken überdecken, könnte eine einzige Prognose für dieses Gewicht beide Varianten treffen.</p>
</details>
<footer><p><strong>P3 HOLD.</strong> Die Probe testet ein stationäres Modell mit vorgegebenen Endbedingungen. Sie liefert keinen Beweis für eine physikalische Rückwirkung späterer Ereignisse.</p>
<p>X6-SCALE · I1.7 · Zusatzprobe D · 168 Eingaben · Offline-Ansicht</p></footer>
</main>
<script type="application/json" id="daten">@@DATEN@@</script>
<script>
'use strict';
const el=id=>document.getElementById(id);
const data=JSON.parse(el('daten').textContent);
const index=new Map(data.map(r=>[[r.N,r.m,r.k,r.j].join('.'),r]));
const BASIS=100000000;
const tol={x:220000000,y:5300000};
const nameOf={x:'w₁₆',y:'w₁₉'};
const dec=s=>String(s).replace('.',',').replace(/^-/, '−');
const num=(v,p=5)=>dec((v/BASIS).toFixed(p));
const diff=(r,key)=>r.ok?Math.round(Number(r['d'+key])*BASIS):null;
const pass=(r,key)=>r.ok&&Math.abs(diff(r,key))<tol[key];
let n=26,mode='L',k=0,key='x';
function row(j,point=k){return index.get([n,mode,point,j].join('.'))}
function parents(j){
  const kids=n===26?'23, 24':'23';
  return ['',n===26?'11, 13, 23, 24':'23',kids,'11, '+kids,'13, '+kids,'23','21','16'][j];
}
function status(r,col){
  if(!r.ok)return '<span class="status off">Unzulässig</span>';
  const yes=col?pass(r,col):pass(r,'x')&&pass(r,'y');
  return yes?'<span class="status good">Bestanden</span>':'<span class="status bad">Verfehlt</span>';
}
function card(r,css){
  const v=diff(r,key);
  const line=r.ok?'<div class="line"><span>Stationär − Prognose</span><b>'+num(v,8)+'</b></div>':
      '<p>Keine zulässige Lösung. Die Prognose wird hier nicht gewertet.</p>';
  return '<div class="sample"><div class="line"><h3 class="'+css+'">D'+r.j+' · Eltern von U</h3>'+status(r,key)+'</div><p>'+parents(r.j)+'</p>'+line+'</div>';
}
function zeichne(a,b,t,sep){
  const u=diff(a,key),v=diff(b,key);
  const lo=(b.ok?Math.min(u,v):u)-t;
  const hi=(b.ok?Math.max(u,v):u)+t;
  const pad=(hi-lo)*.055;
  const pos=x=>(x-lo+pad)/(hi-lo+2*pad)*100;
  const range=(l,h)=>'left:'+pos(l)+'%;width:'+(pos(h)-pos(l))+'%';
  const idx=key==='x'?3:4;
  let g='',desc='0 ist die eingefrorene Prognose. Einheit 10 hoch minus neun. ';
  if(b.ok){
    const r=Math.min(u,v)+t,l=Math.max(u,v)-t;
    g+='<div class="shade'+(sep<0?' shared':'')+'" style="'+range(Math.min(l,r),Math.max(l,r))+'"></div>';
  }
  g+='<div class="zero" style="left:'+pos(0)+'%"><b>0</b></div>';
  for(const [r,y,tone] of [[a,57,'toneA'],[b,122,'toneB']]){
    g+='<div class="label '+tone+'" style="top:'+(y-10)+'px">D'+r.j+'</div>';
    desc+='D'+r.j+' ';
    if(!r.ok){
      g+='<div class="empty">Kein zulässiger Vergleichswert</div>';
      desc+='unzulässig. ';
      continue;
    }
    const d=diff(r,key);
    desc+='stationär '+num(d,8)+', offenes Intervall von '+num(d-t,8)+' bis '+num(d+t,8)+'. ';
    g+='<div class="rail" style="top:'+y+'px"></div>';
    g+='<div class="bar '+tone+'" style="top:'+(y-4)+'px;'+range(d-t,d+t)+'">'+
      '<span class="point"></span><span class="bound left">'+num(d-t,idx)+'</span><span class="bound right">'+num(d+t,idx)+'</span></div>';
  }
  let step=(key==='x'?(hi-lo>10*BASIS?3:2):.05)*BASIS;
  g+='<div class="axis">';
  for(let i=Math.ceil(lo/step);i<=Math.floor(hi/step);i++){
    const x=pos(i*step);
    if(x>4&&x<96)g+='<span class="tick" style="left:'+x+'%">'+(i===0?'0':num(i*step,key==='x'?0:2))+'</span>';
  }
  el('plot').innerHTML=g+'</div>';
  el('plot').setAttribute('aria-label',desc);
}
function draw(){
  for(const [id,val] of [['n26',n===26],['n25',n===25],['x',key==='x'],['y',key==='y'],...Array.from('LBU',m=>[m,m===mode])]){
    el(id).setAttribute('aria-pressed',String(val));
  }
  el('point').value=String(k);
  el('prev').disabled=k===0;
  el('next').disabled=k===27;
  const a=row(n===26?2:1),b=row(4),t=tol[key],w=nameOf[key];
  const sep=b.ok?Math.abs(diff(a,key)-diff(b,key))-2*t:null;
  const label='D'+a.j+' und D4';
  const val=z=>z==='a'&&a.a!=='0'?dec(Number(a.a)*1e9)+' · 10⁻⁹':dec(a[z]);
  el('params').innerHTML='<span>s = <strong>'+(n===26?'+1':'−1')+'</strong></span>'+['D','a','W'].map(z=>'<span>'+z+' = <strong>'+val(z)+'</strong></span>').join('');
  el('forecast').textContent='Prognose '+w+' = '+dec(a[key]);
  el('meter').className=b.ok?(sep>0?'bad':'good'):'off';
  el('jump').hidden=b.ok;
  if(!b.ok){
    el('result').textContent='D4 ist unzulässig';
    el('meter').textContent='Kein Vergleich';
    el('verdict').textContent='Bei dieser Eingabe gibt es für D4 keinen zulässigen stationären Wert. Nur D'+a.j+' lässt sich prüfen.';
    el('jump').textContent=n===25?'Zum zulässigen Fall in U · Punkt 23':'Zur Referenz in L';
  }else{
    const overlap=sep<0, both=pass(a,key)&&pass(b,key);
    el('result').textContent=overlap?'Die Bereiche überlappen sich':'Keine gemeinsame Prognose';
    el('meter').textContent=(overlap?'Überlappung ':'Lücke ')+num(Math.abs(sep),5)+' · 10⁻⁹';
    el('verdict').textContent=overlap?
      (both?'Die eingefrorene Prognose für '+w+' trifft '+label+'.':
      'Für '+w+' gäbe es einen Wert für beide Varianten. Die eingefrorene Prognose trifft nur D'+a.j+'.'):
      'Die Prognose für '+w+' trifft D'+a.j+' und verfehlt D4. Auch ein anderer gemeinsamer Wert könnte die Toleranz für '+label+' nicht einhalten.';
  }
  zeichne(a,b,t,sep);
  el('pair').innerHTML=card(a,'toneA')+card(b,'toneB');
  el('rule').innerHTML='Jeder Balken reicht vom stationären Wert um die Toleranz nach links und rechts. Der Fehler für <b>'+w+'</b> muss strikt kleiner als <b>'+(key==='x'?'2,2':'0,053')+' · 10⁻⁹</b> sein.';
  if(b.ok){
    const abstand=num(Math.abs(diff(a,key)-diff(b,key)),5);
    const grenze=key==='x'?'4,4':'0,106';
    el('rule').innerHTML+=' Der Abstand beider Werte ist mit <b>'+abstand+' · 10⁻⁹</b> '+(sep>0?'grösser':'kleiner')+' als die doppelte Toleranz von '+grenze+' · 10⁻⁹.';
  }
  let all='';
  for(let j=1;j<=7;j++){
    const r=row(j);
    all+='<tr><th scope="row">D'+j+'</th><td>'+parents(j)+'</td>'+
      ['x','y'].map(z=>'<td data-label="Δ'+nameOf[z]+'">'+(r.ok?num(diff(r,z),8):'–')+'</td>').join('')+
      '<td>'+status(r,null)+'</td></tr>';
  }
  el('rows').innerHTML=all;
  el('duplicates').textContent=n===25?'In N25 haben D1, D2 und D5 denselben Elternsatz.':'D1 ist die Kontrolle. T und U haben dort dieselben Eltern.';
  el('split').textContent='N'+n+' bezeichnet den Stamm vor der Teilung. Danach umfasst das Modell '+(n+1)+' Ereignisse. T behält als direkte Eltern '+parents(1)+'. Die Eltern von U wechseln je nach Variante.';
}
function setPoint(z){k=Math.min(27,Math.max(0,z));draw()}
el('point').innerHTML=Array.from({length:28},(_,i)=>'<option value="'+i+'">'+(i===0?'Referenz · k = 0':'Rasterpunkt '+i+' von 27')+'</option>').join('');
el('point').onchange=()=>setPoint(Number(el('point').value));
el('prev').onclick=()=>setPoint(k-1);
el('next').onclick=()=>setPoint(k+1);
for(const m of 'LBU')el(m).onclick=()=>{mode=m;draw()};
for(const v of [25,26])el('n'+v).onclick=()=>{n=v;draw()};
for(const z of 'xy')el(z).onclick=()=>{key=z;draw()};
el('jump').onclick=()=>{mode=n===25?'U':'L';setPoint(n===25?23:0)};
el('reset').onclick=()=>{n=26;mode='L';key='x';el('all').open=false;el('method').open=false;setPoint(0)};
draw();
</script>
</body>
</html>
'''

if __name__=='__main__':
    HTML.write_text(seite(),encoding='utf-8')
    print('PASS',HTML.name)
