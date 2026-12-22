# SPDX-License-Identifier: Apache-2.0
"""I1.8. Erzeugt die eigenständige Vergleichsansicht ohne Änderung der Referenz."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
HTML = ROOT / 'X6_SCALE_I1_Endentscheidung.html'
HASH = 'e99c54958403e1dcb6c56237daecc801545634837633c27642400ecc1d680765'
if not __debug__:
    raise SystemExit('Ohne Optimierung starten.')


def daten():
    raw = (ROOT/'ref'/'Transfer.json').read_bytes()
    assert sha256(raw).hexdigest() == HASH
    source = json.loads(raw)
    t = {(r['N'],r['m'],r['k'],r['j']):r for r in source}
    assert len(source)==len(t)==1176
    result = {}
    early = {(a['s'],a['m'],a['k']):a for a in json.loads((ROOT/'Entscheidungen.json').read_bytes())}
    assert len(early)==168
    # Die Abweichungen sind hier in Einheiten von 10^-9 angegeben.
    # Die letzte Dezimalstelle der Differenzen ist in I1.7 separat abgesichert.
    err = Q('5.01e-9')
    for n,m,k in product((25,26),'LBU',range(28)):
        rows = [t[n,m,k,j] for j in (1,2,3,4)]
        first,second,_,fourth = rows
        assert first['ok'] and second['ok']
        r = {key:first[key] for key in ('D','a','W','x','y')}
        for item in rows:
            assert all(item[key]==r[key] for key in r)
            if not item['ok']:
                assert item['dx'] is item['dy'] is None
                continue
            for key,limit in [('dx',Q('2.2')),('dy',Q('.053'))]:
                dist = abs(Q(item[key]))
                assert abs(dist-limit)>err
                if item['j'] in (1,2):
                    assert dist+err<limit
                if item['j']==1:
                    assert dist==0
        if n==25:
            assert all(first[u]==second[u] for u in ('ok','dx','dy'))
        if fourth['ok']:
            assert abs(Q(fourth['dx'])-Q(second['dx']))-2*err > Q('4.50')
        fr=early[2*n-51,m,k]
        assert all(Q(fr[v])==Q(r[v])for v in ['D','a','W'])
        assert 19*Q(fr['C19'])-Q(fr['C16'])==Q(fr['R'])
        assert (Q(fr['R'])>Q('0.2059'))==fr['dreiermeldung']==(n==26)
        r['betrage']=[fr['C16'],fr['C19']]
        r['werte'] = [[w['dx'],w['dy']] if w['ok'] else None for w in rows]
        result[f'{n}{m}{k}'] = r
    return result


def seite():
    d = json.dumps(daten(),separators=(',',':'),ensure_ascii=False)
    assert '<' not in d
    return VORLAGE.replace('@@DATA@@',d).replace('@@HASH@@',HASH)


VORLAGE = r'''<!doctype html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#102f43">
<title>X6-SCALE I1.8 · Die Verbindung von 13 zum zweiten Ausgang</title>
<style>
:root{--ink:#102f43;--teal:#006a5d;--muted:#46606f;--line:#c9d9dc;--soft:#f1f6f5;--mint:#dff3ed;--blue:#31599a;--rust:#963613;--peach:#ffebda}
*{box-sizing:border-box}
body{margin:0;background:var(--soft);color:var(--ink);font:16px/1.45 system-ui,-apple-system,sans-serif;font-variant-numeric:tabular-nums}
main{width:min(100%,1000px);margin:0 auto;padding:15px clamp(10px,3vw,26px) 36px}
h1,h2,h3,p,figure{margin:0}
h1{font:normal clamp(2rem,4.6vw,3rem)/1.08 Georgia,serif;letter-spacing:-.03em;margin:18px 0 10px}
h2{font-size:clamp(1.24rem,2.5vw,1.55rem);line-height:1.2;letter-spacing:-.018em}
h3{font-size:1rem;margin-top:13px}
p{margin-top:6px}small,.note,footer{color:var(--muted);font-size:.9rem}
header,.brand,.head,.line,.row,.switch,.pair,.key,.points,.inputs{display:flex;align-items:center;gap:7px}
header,.brand,.head,.row,.line,.key,.inputs{flex-wrap:wrap}
header,.head,.row,.line,.inputs{justify-content:space-between}
header{padding-bottom:12px;border-bottom:1px solid var(--line)}
.brand,.tag{font-weight:760;font-size:.79rem;letter-spacing:.07em;color:var(--teal)}
.hold{background:var(--peach);color:var(--rust);letter-spacing:.025em;border-radius:6px;padding:3px 7px}
.intro{color:var(--muted);max-width:87ch}
button,select,summary{cursor:pointer;touch-action:manipulation}
button,select{font:inherit;font-weight:650;background:white;color:var(--ink);border:1px solid #a8bfc2;border-radius:8px;min-height:44px;min-width:44px;line-height:1.25;padding:8px 12px}
button:hover,select:hover{background:#e2f2ef}
button[aria-pressed="true"]{background:var(--ink);color:white;border-color:var(--ink)}
button:disabled{opacity:.45;cursor:default}
button:focus-visible,select:focus-visible,summary:focus-visible{outline:3px solid #c45d25;outline-offset:3px}
#reset{font-size:.9rem}
.panel{background:white;border:1px solid var(--line);border-radius:15px;margin:17px 0;padding:clamp(13px,2.3vw,23px);min-width:0}
.inputs{gap:12px 20px;align-items:flex-end;margin:18px 0 8px}
.picker{display:grid;gap:5px;min-width:0}
.picker>span,.picker>label{font-weight:690;font-size:.85rem;color:var(--muted)}
#pointPicker{flex:1 1 230px;max-width:320px}
select{min-width:0;flex:1;padding-right:2px}
.points button{font-size:1.2rem;padding:3px}
.conditions{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;margin:0 0 13px}
.conditions button{font-size:.95rem}
#context,#params{display:flex;flex-wrap:wrap;gap:4px 18px;font-size:.9rem;color:var(--muted)}
#params b,#context b{color:var(--ink);font-weight:720}
.verdict{border-radius:10px;padding:13px 16px;background:var(--mint);color:var(--teal);margin:12px 0;box-shadow:inset 4px 0 0 var(--teal)}
.verdict.open{background:var(--peach);color:var(--rust);box-shadow:inset 4px 0 0 var(--rust)}
.verdict p{color:var(--ink)}
.row{align-items:flex-start;gap:9px}
.choiceLabel{color:var(--muted);font-weight:670;font-size:.86rem;margin-bottom:6px}
.grid{display:grid;grid-template-columns:.62fr 1.46fr .85fr 1.12fr 1.12fr 1.36fr;align-items:center;gap:7px;padding:9px 2px;border-bottom:1px solid #d6e3e3;font-size:.94rem}
.col{color:var(--muted);font-size:.81rem;line-height:1.3;font-weight:670}
.grid em{font-style:normal;color:var(--muted)}
.grid span>small{display:none}
.grid .badge{justify-self:start;font-size:.83rem;font-weight:730;border-radius:5px;background:#edf2f3;color:var(--muted);padding:4px 8px}
.grid .badge.yes{color:var(--teal);background:var(--mint)}
.grid .badge.miss,.grid .miss{color:var(--rust)}
.grid .badge.miss{background:var(--peach)}
.grid .miss{font-weight:720}
.topnote{margin:12px 0 4px}
#guide{margin-top:12px}
#jump{margin-top:10px;border-color:var(--blue);color:var(--blue)}
#jump[hidden]{display:none}
#context{padding:8px 0 2px}
#contrast{margin-top:9px;font-weight:740}
.plot{position:relative;margin:21px 15px 6px 55px;height:140px}
.rail,.bar,.pin,.name,.shade,.marker,.missing,.val{position:absolute}
.rail{height:1px;background:var(--line);left:0;right:0}
.bar{height:7px;background:currentColor;border-radius:9px}
.bar.a,.name.a,.val.a{color:var(--teal)}.bar.b,.name.b,.val.b{color:var(--blue)}
.bar::before,.bar::after,.pin{position:absolute;box-sizing:border-box;content:"";height:13px;width:13px;border:2px solid currentColor;border-radius:50%;background:white;top:50%;transform:translate(-50%,-50%)}
.bar::before{left:0}.bar::after{left:100%}
.pin{left:50%;height:15px;width:15px;background:currentColor;border:2px solid white;box-shadow:0 0 0 1px currentColor}
.name{left:-47px;font-weight:780;line-height:18px}
.val{font-size:.85rem;white-space:nowrap;line-height:1.2;transform:translateX(-50%);padding:1px 4px;border-radius:4px;background:white;font-weight:660}
.shade{top:19px;bottom:4px;background:var(--mint);border-inline:1px solid #6cb7a8}
.shade.gap{background:repeating-linear-gradient(135deg,#fff0e4 0 4px,#ffd6b9 4px 7px);border-color:var(--rust)}
.marker{height:calc(100% - 23px);top:19px;border-left:2px dashed var(--ink)}
.marker b{position:absolute;transform:translateX(-50%);background:var(--ink);color:white;top:-20px;border-radius:5px;padding:1px 6px;font-weight:710;font-size:.81rem}
.missing{top:88px;font-size:.91rem;left:0;right:0;text-align:center;color:var(--muted)}
.key{font-size:.84rem;color:var(--muted);gap:5px 17px}
.key span{display:flex;align-items:center;gap:6px}
.key i{display:block;width:11px;height:11px;border:2px solid var(--ink);border-radius:50%}
.key .dot{background:var(--ink)}.key .dash{height:16px;border:0;border-left:2px dashed var(--ink);width:1px}
.key .zone{border:0;background:var(--mint);border-radius:0;width:16px;height:14px}
.key .zone.gap{background:#ffdabf}
[hidden]{display:none!important}
#readout{margin-top:12px;padding:11px 14px;background:#f2f6f8;border-radius:9px}
#readout b{display:block;margin-bottom:4px}
details{margin:14px 0 0;padding:10px 0;border-top:1px solid var(--line)}
summary{color:var(--teal);font-weight:720;padding:6px 0}
footer{margin-top:12px}code{overflow-wrap:anywhere;font-size:.84rem}
@media(max-width:760px){
 .grid{grid-template-columns:1fr 2fr auto;gap:6px 8px;padding:12px 0}
 .grid .badge{justify-self:end;grid-row:1;grid-column:3}
 .grid .k{grid-row:2;grid-column:1 / span 2}
 .grid span>small{display:inline;font-size:.79rem}
 .grid span.miss>small{color:inherit}
 .grid .when{grid-row:2;grid-column:3;justify-self:end}
 .grid .error{grid-column:span 3}
 .col{display:none}
 .conditions{grid-template-columns:1fr 1fr}
}
@media(max-width:520px){
 .inputs{gap:12px}
 #pointPicker{max-width:none;flex-basis:100%}
 .switch,.pair{gap:4px}
 button{padding:7px 10px}
 .conditions button{font-size:.88rem;padding:7px 4px}
 .pair{width:100%}.pair button{flex:1;padding:6px;font-size:.92rem}
 .brand{font-size:.7rem}
 .hold{padding:3px 5px}
 #reset{padding:6px 8px;font-size:.83rem}
 .grid{font-size:.9rem}
 .verdict{padding:12px}
}
@media print{body{background:white}main{padding:0}.panel,details{break-inside:avoid}#reset,.points button,#jump{display:none}*{print-color-adjust:exact}}
</style>
</head>
<body>
<main>
<header><div class="brand">X6-SCALE · I1.8 <span class="hold">P3 HOLD</span></div><button id="reset">Zurücksetzen</button></header>
<h1>Wird 13 mit dem zweiten Ausgang verbunden?</h1>
<p class="intro">Was lässt sich schon vor der Geburt von 16 entscheiden? Probiere aus, welche Möglichkeiten bei denselben frühen Daten bleiben. Vergleiche den Fall einer freien Endverknüpfung mit einer vorgegebenen Regel.</p>
<noscript>Für den interaktiven Vergleich ist JavaScript erforderlich. Alle Daten sind in dieser Datei enthalten.</noscript>
<div class="inputs">
 <div class="picker"><span id="slabel">Schalter bei 2</span><div class="switch" role="group" aria-labelledby="slabel"><button id="n25">−1 · N25</button><button id="n26">+1 · N26</button></div></div>
 <div class="picker"><span id="mlabel">Modus</span><div class="switch" role="group" aria-labelledby="mlabel"><button id="L">L</button><button id="B">B</button><button id="U">U</button></div></div>
 <div class="picker" id="pointPicker"><label for="point">Präparation</label><div class="points"><button id="prev" aria-label="Vorige Eingabe">←</button><select id="point"></select><button id="next" aria-label="Nächste Eingabe">→</button></div></div>
</div>
<div id="params"></div>
<section class="panel" aria-labelledby="frueh">
<div class="tag">VOR DER GEBURT VON 16</div>
<h2 id="frueh">Was lässt sich am Ort 15 schon ablesen?</h2>
<p id="lesen" style="font-weight:700;color:var(--teal)" aria-live="polite"></p>
<p id="vorhersage"></p>
<details><summary>Warum vier Nachkommastellen?</summary>
<p>15 erhält zwei Beträge aus der alten I1.6-Regel. Aus den alten Koeffizienten folgt für R = 19 C₁₉ − C₁₆ vor der Rundung eine obere Grenze von 0,204884 für −1 und eine untere von 0,206985 für +1. Vier Nachkommastellen je Betrag verändern R um höchstens 0,001. Die Grenze 0,2059 trennt die beiden Fälle weiterhin.</p>
<p>Bei drei Nachkommastellen können beide Schalterstellungen als (0,040 und 0,013) ankommen. Die Rundung dient nur zur frühen Entscheidung. Für das Setzen der Gewichte bleiben die ungerundeten Werte massgeblich.</p></details>
</section>
<section class="panel" aria-labelledby="testLabel">
<div class="choiceLabel" id="testLabel">Was wird verlangt?</div>
<div class="conditions" role="group" aria-labelledby="testLabel">
<button id="station">Stationarität</button><button id="weights">Beide Gewichte</button><button id="fields">Alle Felder</button><button id="rule">Paarregel</button>
</div>
<div class="verdict" id="verdict" aria-live="polite" aria-atomic="true"><h2 id="result"></h2><p id="reason"></p></div>
<p id="guide"></p>
<p id="context"></p>
<div class="note topnote">Die Tabelle zeigt die Eltern des zweiten Ausgangs und die Abweichungen vom I1.6-Wert in Einheiten von 10⁻⁹. Der erste Ausgang behält seine Eltern.</div>
<div class="grid col"><span>Fall</span><span>Eltern</span><span>13 dabei?</span><span>Δ bei 16</span><span>Δ bei 19</span><span>Auswahl</span></div>
<div id="rows"></div>
<p class="note" id="hint"></p>
<button id="jump" hidden></button>
</section>
<section class="panel" aria-labelledby="compareTitle">
<div class="head"><h2 id="compareTitle">Was zeigt Gewicht 16?</h2><div class="pair" role="group" aria-label="Vergleich zweier Enden"><button id="pair12">D1 und D2</button><button id="pair24">D2 und D4</button></div></div>
<p class="note">Hier zählen nur die stationär zulässigen Lösungen, unabhängig von der Auswahl oben. Null ist die Prognose aus I1.6. Die Abweichungen sind in 10⁻⁹ angegeben.</p>
<p id="contrast"></p>
<figure aria-label="Erlaubte Schätzungen für Gewicht 16">
<div id="plot" class="plot" role="img"></div>
<figcaption class="key">
<span><i class="dash"></i>Prognose</span><span><i class="dot"></i>Stationäres Ziel</span><span><i></i>Offene Grenze</span><span id="zoneLabel"><i class="zone" id="zone"></i><span id="zoneText"></span></span>
</figcaption>
</figure>
<p id="readout"></p>
</section>
<section class="panel" aria-labelledby="logicTitle">
<div class="tag">I1.8 · EINORDNUNG</div>
<h2 id="logicTitle">Was weiss die Regel vor 16?</h2>
<p>Die strikte Vergangenheit von 16 besteht aus 0, 1, 2 und 15. Der Schalter bei 2 ist bekannt. Ereignis 13 ist kein Vorgänger von 16. Die stationäre Nachrechnung eines fertigen Zweigs ist keine frühe Beobachtung.</p>
<h3>Freie Endverknüpfung</h3>
<p>In N26 tragen D1 und D2 dieselben frühen Vorgaben. Bei beiden stimmen die Gewichte bei 16 und 19 innerhalb der Toleranzen, doch nur D1 enthält 13 als direkten Elternteil des zweiten Ausgangs. Daran ändert auch die Kenntnis aller frühen Eingaben nichts.</p>
<h3>Feste innere Felder</h3>
<p>Der zusätzliche Nachweis in I1.8 umfasst 221 694 Paare von Vorgängermengen. Für die hälftige Teilung bleibt je Stamm nur ein Paar möglich, wenn alle inneren Zeiten und Gewichte wie in I1.6 erhalten bleiben. Die Endzeiten dürfen dabei verschieden sein und die Randdaten bei 8, 9 und 10 dürfen sich ändern. Die Tabelle oben zeigt den engeren Vergleich D1 bis D4 aus I1.7.</p>
<h3>Bindung beider Ausgänge an dieselbe Paarregel</h3>
<p>Bei −1 genügt eine Hauptmeldung. Bei +1 verlangt das Paar der Hauptmeldungen zusätzlich eine reine Meldung zu jeder Gruppengrösse 2 und 3. Die Dreiermeldung kommt von 13. Die Nummer dient nur zur Bezeichnung dieses Ortes. Die Regel verwendet die Struktur. Diese Vorschrift erzeugt genau die Elternmengen, die bei unveränderten inneren Feldern erforderlich sind.</p>
<details>
<summary>Modellgrenzen, Daten und Lesebeispiel</summary>
<p>Der erste Ausgang T und der zweite Ausgang T′ sind unvergleichbar. Jeder erhält das Gewicht 2⁻²¹. Beide haben dieselbe Uhr. N25 und N26 bezeichnen den Stamm vor der Teilung. Diese Randannahmen und die extern vorgegebenen Verknüpfungen stammen aus der Zusatzprobe D in I1.7. Die Ansicht betrachtet D1 bis D4. Der Buchstabe U bezeichnet hier ausschliesslich den Modus.</p>
<p>Jeder Modus umfasst die Referenz und 27 Kombinationen aus Untergrenze, Mitte und Obergrenze von D, a und W. Die Abweichung ist der stationäre Zielwert minus die unveränderte Prognose aus I1.6. Eine Trefferprüfung verlangt Beträge unter 2,2 für 16 und unter 0,053 für 19 in Einheiten von 10⁻⁹. Ein Strich bedeutet, dass der Zielwert fehlt. Die Anzeige rundet, die Nachweise verwenden rationale Grenzen.</p>
<p>Bei N26 im Modus L an der Referenz liefern D2 und D4 zwei getrennte Bereiche für das Gewicht bei 16. In N25, Modus U, Rasterpunkt 23, sind D2 und D4 ebenfalls zulässig. Hier scheitert der alte Prognosewert bei D4 für beide Gewichte. Der Versuch liefert keine Evidenz für Signale aus der Zukunft. Die physikalische Herkunft der Paarregel bleibt offen.</p>
<p>Die Offline-Ansicht enthält die 672 Datensätze zu D1 bis D4 aus <code>ref/Transfer.json</code> im Prüfpaket zu I1.8. Die Einordnung des unveränderten Feldsatzes folgt aus <code>ref/unveraendert.py</code>, die Paarregel aus <code>ref/ref/abschluss.py</code>. Die Bedienelemente verändern die Auswahl. Es findet keine Neukalibrierung statt.</p>
<p>SHA-256 von <code>ref/Transfer.json</code><br><code>@@HASH@@</code></p>
</details>
</section>
<footer>X6-SCALE · I1.8 · Interner mathematischer Modelltest · 168 Eingaben · Offline-Ansicht</footer>
</main>
<script type="application/json" id="daten">@@DATA@@</script>
<script>
'use strict';
const get=id=>document.getElementById(id);
const data=JSON.parse(get('daten').textContent);
const tests=['station','weights','fields','rule'];
const fmt=(x,k=5)=>x.toFixed(k).replace(/^-/,'−').replace('.',',');
const display=s=>s.replace(/^-/,'−').replace('.',',');
const err=x=>(+x>0?'+':'')+display(x);
const units=' · 10⁻⁹';
function decide(s){
  if(s!==-1 && s!==1) throw new Error('Ungültiger Schalter');
  const haupt=(3+s)/2;
  return {haupt,zusatz:haupt===2?[2,3]:[],mit13:haupt===2};
}
let n=26,mode='L',k=0,test='weights',pair=12;
const categories={station:'Zulässig',weights:'Treffer',fields:'Erhalten',rule:'Gewählt'};
function active(id,on){get(id).setAttribute('aria-pressed',String(on))}
function draw(rows){
  const ab=pair===12?[rows[0],rows[1]]:[rows[1],rows[3]];
  const [a,b]=ab,valid=ab.filter(r=>r.ok);
  const l=Math.min(...valid.map(r=>r.dx))-2.6;
  const h=Math.max(...valid.map(r=>r.dx))+2.6;
  const p=x=>100*(x-l)/(h-l);
  const zero=p(0);
  const d=b.ok?Math.abs(b.dx-a.dx):null;
  const first=b.ok?Math.max(a.dx,b.dx)-2.2:0;
  const last=b.ok?Math.min(a.dx,b.dx)+2.2:0;
  let html='',alt='Prognose bei 0. Einheit 10 hoch minus neun. ';
  if(b.ok){
    html+='<div class="shade'+(first>last?' gap':'')+'" style="left:'+p(Math.min(first,last))+'%;width:'+(100*Math.abs(first-last)/(h-l))+'%"></div>';
  }
  html+='<div class="marker" style="left:'+zero+'%"><b>0</b></div>';
  ab.forEach((r,i)=>{
    const tone=i?'b':'a',y=i?111:51;
    html+='<div class="name '+tone+'" style="top:'+(y-9)+'px">D'+r.j+'</div>';
    if(!r.ok){
      html+='<div class="missing">Kein zulässiges Ziel</div>';
      alt+='D'+r.j+' unzulässig. ';
      return;
    }
    const centre=p(r.dx);
    html+='<div class="rail" style="top:'+y+'px"></div>';
    html+='<div class="bar '+tone+'" style="left:'+p(r.dx-2.2)+'%;width:'+(440/(h-l))+'%;top:'+(y-3.5)+'px"><i class="pin"></i></div>';
    html+='<span class="val '+tone+'" style="top:'+(y-29)+'px;left:'+Math.max(17,Math.min(83,centre))+'%">'+fmt(r.dx)+'</span>';
    alt+='D'+r.j+' Ziel '+fmt(r.dx,8)+', offenes Intervall von '+fmt(r.dx-2.2,8)+' bis '+fmt(r.dx+2.2,8)+'. ';
  });
  get('plot').innerHTML=html;get('plot').setAttribute('aria-label',alt);
  get('zoneLabel').hidden=!b.ok;
  get('zone').className='zone'+(d>4.4?' gap':'');
  get('zoneText').textContent=d>4.4?'Lücke':'Überlappung';
  get('contrast').textContent=b.ok?'Abstand der Ziele '+fmt(d)+units+' · Doppelte Toleranz 4,4'+units:'Für D4 fehlt der Vergleichswert.';
  const result=pair===12?
    (n===25?['Ein und dieselbe Elternmenge','D1 und D2 bezeichnen hier denselben Abschluss. Bei beiden ist nur 23 direkter Elternteil.']:
     ['Die gleiche Prognose trifft beide Ziele','Beide Balken enthalten die Null. Auch das Gewicht bei 19 trifft beide Ziele. Die beiden Treffer entscheiden die Beteiligung von 13 nicht.']):
    (b.ok?['Keine gemeinsame Schätzung','Zwischen den offenen Intervallen bleibt eine Lücke von '+fmt(d-4.4)+units+'. Selbst der Mittelpunkt verfehlt die Ziele um je '+fmt(d/2)+units+'. Erlaubt sind weniger als 2,2'+units+'.']:
      ['Keine Aussage über den Abstand','Ohne zulässige Lösung für D4 lässt sich kein Gewichtsfehler für D4 bestimmen.']);
  get('readout').innerHTML='<b>'+result[0]+'</b>'+result[1];
}
function render(){
  const s=n===26?1:-1;
  const [c16,c19]=data[n+mode+k].betrage.map(x=>Number(x.replace('.','')));
  const score=19*c19-c16;
  const signal=score>2059?1:-1;
  const form=x=>(x/10000).toFixed(4).replace('.',',');
  get('lesen').textContent='19 × '+form(c19)+' − '+form(c16)+' = '+form(score)+(signal===1?' > 0,2059  →  +1':' < 0,2059  →  −1');
  get('vorhersage').textContent='Bei unveränderten inneren Feldern '+(signal===1?'muss 13 an beide Ausgänge anschliessen.':'hat keiner der Ausgänge 13 als direkten Elternteil.')+' Das Vorzeichen allein legt einen frei wählbaren Abschluss nicht fest.';
  const plan=decide(signal);
  const primary=plan.haupt===2?[23,24]:[23];
  const requested=plan.zusatz.map(size=>size===2?11:13).concat(primary);
  const r=data[n+mode+k];
  const options=[requested,primary,[11,...primary],[13,...primary]];
  const rows=r.werte.map((v,i)=>{
    const parents=options[i],ok=v!==null;
    const [dx,dy]=ok?v.map(Number):[null,null];
    const same=parents.join()===requested.join();
    const passed=ok&&Math.abs(dx)<2.2&&Math.abs(dy)<.053;
    const chosen={station:ok,weights:passed,fields:same,rule:same}[test];
    return {j:i+1,parents,ok,same,chosen,dx,dy,v};
  });
  const chosen=rows.filter(a=>a.chosen);
  const yes=chosen.some(a=>a.parents.includes(13));
  const no=chosen.some(a=>!a.parents.includes(13));
  const open=yes&&no;
  const parentLabel=requested.join(', ');
  const defaultNo='Für diese Eingabe bleibt unter D1 bis D4 nur der Abschluss mit 23. D1 und D2 bezeichnen hier denselben Fall.';
  const title=open?'Beides ist möglich':yes?'13 gehört dazu':'13 bleibt ausserhalb';
  let guide,reason;
  if(test==='rule'){
    guide='Diese Entscheidung verwendet nur den Schalter und die Annahme, dass die I1.6-Paarregel für beide Ausgänge gilt. Dieselbe Elternmenge erscheint als D1.';
    reason='Das Signal '+(s===1?'+1 verlangt zwei Hauptmeldungen und die reinen Meldungen der Grössen 2 und 3. Die Dreiermeldung stammt von 13.':'−1 verlangt nur eine Hauptmeldung. Diese stammt von 23. Reine Meldungen sind nicht erforderlich.');
  }else if(test==='fields'){
    guide='Alle I1.6-Felder einschliesslich der Endzeit bleiben erhalten. Nur das Endgewicht wird halbiert. Jede echte Änderung der Endspalte in D1 bis D4 verletzt mindestens eine vorgeschriebene Gleichung.';
    reason='Die beiden Ausgänge brauchen hier dieselben Eltern. Das ergibt am zweiten Ausgang '+(s===1?'11, 13, 23 und 24.':'nur 23. D1 und D2 fallen zusammen.');
  }else if(test==='weights'){
    guide='Für jede zulässige Lösung prüfen wir die Gewichte bei 16 und 19. Die beiden Fehlerbeträge müssen unter 2,2 und 0,053 liegen, jeweils in Einheiten von 10⁻⁹. Die übrigen Felder dürfen sich anpassen.';
    reason=open?'D1 und D2 treffen beide Toleranzen. Bei D1 ist 13 beteiligt, bei D2 fehlt 13. Derselbe frühe Eingang lässt beide Antworten zu.':defaultNo;
  }else{
    guide='Die Nachrechnung verlangt die vorgeschriebenen Gleichungen, zulässige Gewichte und die strikte Zeitordnung. Alle freien Felder werden nach der Wahl der Verbindungen neu bestimmt.';
    reason=open?(n===26?'D1 und D2 erfüllen die stationären Bedingungen bei denselben frühen Vorgaben. Die Elternmengen unterscheiden sich bei 11 und 13.':'D2 und D4 sind hier beide zulässig. Nur D4 enthält die zusätzliche Verbindung von 13.'):defaultNo;
  }
  get('verdict').className='verdict'+(open?' open':'');
  get('result').textContent=title;get('reason').textContent=reason;get('guide').textContent=guide;
  get('context').innerHTML='<span>Eltern von T <b>'+parentLabel+'</b></span><span>Auswahl für T′ <b>'+chosen.map(a=>'D'+a.j).join(', ')+'</b></span>';
  get('rows').innerHTML=rows.map(a=>{
    const state=a.chosen?'yes':a.ok?'miss':'off';
    const caption=a.chosen?categories[test]:!a.ok?'Unzulässig':test==='weights'?'Verfehlt':test==='fields'?'Verletzt':'Abweichend';
    function cell(i){
      const bad=a.ok&&Math.abs(a.v[i])>=(i ? .053 : 2.2);
      return '<span class="error'+(bad?' miss':'')+'"><small>Δ bei '+(i?19:16)+' </small>'+(a.ok?err(a.v[i]):'–')+'</span>';
    }
    return '<div class="grid" data-case="'+a.j+'"><strong>D'+a.j+'</strong><span class="k"><small>Eltern </small>'+a.parents.join(', ')+'</span><span class="when"><small>13 dabei? </small>'+(a.parents.includes(13)?'Ja':'Nein')+'</span>'+cell(0)+cell(1)+'<span class="badge '+state+'">'+caption+'</span></div>';
  }).join('');
  get('hint').textContent=(n===25?'D1 und D2 sind identisch. ':'')+'Ein Strich steht für einen fehlenden Zielwert. Braun und fett gesetzte Abweichungen überschreiten die jeweilige Toleranz.';
  get('params').innerHTML=['D','a','W'].map(c=>'<span>'+c+' <b>'+display(r[c])+'</b></span>').join('');
  get('jump').hidden=rows[3].ok;
  get('jump').textContent=n===25?'D4 in U bei Punkt 23 ansehen':'D4 in L an der Referenz ansehen';
  for(const id of tests)active(id,test===id);
  for(const nn of [25,26])active('n'+nn,nn===n);
  for(const m of 'LBU')active(m,mode===m);
  for(const p of [12,24])active('pair'+p,p===pair);
  get('point').value=String(k);
  get('prev').disabled=k===0;get('next').disabled=k===27;
  draw(rows);
}
get('point').innerHTML=Array.from({length:28},(_,i)=>'<option value="'+i+'">'+(i?'Punkt '+i+' von 27':'Referenz')+'</option>').join('');
for(const nn of [25,26])get('n'+nn).onclick=()=>{n=nn;render()};
for(const m of 'LBU')get(m).onclick=()=>{mode=m;render()};
for(const id of tests)get(id).onclick=()=>{test=id;render()};
for(const p of [12,24])get('pair'+p).onclick=()=>{pair=p;render()};
get('point').onchange=()=>{k=Number(get('point').value);render()};
get('prev').onclick=()=>{k=Math.max(0,k-1);render()};
get('next').onclick=()=>{k=Math.min(27,k+1);render()};
get('jump').onclick=()=>{mode=n===25?'U':'L';k=n===25?23:0;pair=24;render()};
get('reset').onclick=()=>{n=26;mode='L';k=0;test='weights';pair=12;render()};
render();
</script>
</body>
</html>
'''


if __name__ == '__main__':
    HTML.write_text(seite(),encoding='utf-8')
    print('PASS',HTML.name)
