"""Render the descriptive report from the stored and checked comparison only."""
from auswertung import extract,read,sha,display,Q
from pathlib import Path
from html import escape
import sys
v=extract()
assert v==read('Ergebnisse.json')
def fmt(x):
    s=display(x,5)
    if s=='0':return '0'
    a,e=s.split('E')
    return a.replace('.',',').replace('-','−')+' × 10<sup>'+str(int(e)).replace('-','−')+'</sup>'
def inter(z):return '['+fmt(z[0])+' · '+fmt(z[1])+']'
def integer(x):return f'{round(Q(x)):,}'.replace(',',' ')
def pair(interval):
    return '<div class="nums"><b>Untergrenze</b> <code>'+escape(interval[0])+'</code><b>Obergrenze</b> <code>'+escape(interval[1])+'</code></div>'
def card(row):
    n,s,m=row['id'].split('/')
    ranges=''.join('<h4>'+label+'</h4>'+pair(r) for label,r in zip(['Q','y₅ − y₆','y₁₀ − y₁₄','y₁₂ − y₁₃','W','D · Produktform','D · alte Monomsumme'],row['ranges']+[row['after'],row['before']],strict=True))
    return f'''<details data-family="{n}" data-side="{s}" data-m="{m}"><summary><strong>{n} · {s} · {m}</strong><span>{inter(row['ranges'][1])}</span><em>{integer(row['width_old_over_new'])}×</em></summary><div class="detail"><p>Neues Produktintervall ≈ {inter(row['after'])}. Das alte Intervall umfasst es strikt. Der stationäre Rang ist offen.</p><h3>Rationale Grenzen</h3>{ranges}<h4>Exakter Breitenquotient alt / neu</h4><code>{row['width_old_over_new']}</code><h4>SHA-256 des Originalzustands</h4><code>{row['state']}</code></div></details>'''
def table():
    return ''.join(card(r) for r in v['rows'])
def short(x):return str(x).replace('.',',')
def report():
    return '''<!doctype html><html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CST-DUST · Die fünf Faktoren der beiden Rangzeugen</title>
<style>
:root{--ink:#102e38;--muted:#48616b;--line:#d3dedd;--blue:#0b6259;--paper:#faf9f5;--gold:#8f490b}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:var(--paper);font:17px/1.56 system-ui,-apple-system,sans-serif;font-variant-numeric:tabular-nums}header{background:#123540;color:white;padding:30px 0 38px}
.wrap,main{width:min(940px,92%);margin:auto}header small,.eyebrow{font-size:.77rem;text-transform:uppercase;letter-spacing:.13em;font-weight:700}header small{color:#a6ded2}h1,h2,h3,h4,p{margin:0 0 .72em}h1,h2{font:normal clamp(2.1rem,5vw,3.9rem)/1.08 Georgia,serif;letter-spacing:-.03em}h1{margin:.5em 0 .35em;max-width:21ch}h2{font-size:clamp(1.75rem,4vw,2.5rem)}h3{font-size:1.1em;margin-top:1.1em}h4{margin:1em 0 .25em}header p{max-width:66ch;color:#e6f0ef;font-size:1.1em}nav{display:flex;gap:.8em 1.3em;flex-wrap:wrap;margin-top:1.3em}a{color:var(--blue);text-underline-offset:.15em}nav a{font-size:.9rem;color:#c0e9e1}section{padding:2.1rem 0;border-bottom:1px solid var(--line)}p{max-width:78ch}.eyebrow{display:block;color:var(--blue);margin-bottom:.6rem}.stand{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:1.3rem 0}.stand div{border-top:3px solid #257165;background:#edf4f1;padding:.8rem 1rem}.stand div:last-child{border-color:#af6825;background:#fcf0de}.stand strong{display:block;font:1.8rem Georgia,serif}.stand span,small,footer{font-size:.87rem}.note{padding:1rem 1.15rem;background:#ecf4f1;border-left:4px solid var(--blue);margin:1.2rem 0}.equation{background:white;border:1px solid var(--line);padding:1.15rem;font:1.28rem/1.6 Georgia,serif;overflow-wrap:anywhere}.muted{color:var(--muted);font-size:.92em}table{width:100%;border-collapse:collapse;margin:1rem 0;text-align:left}td,th{padding:.55rem .65rem;border-bottom:1px solid var(--line);vertical-align:top}th{background:#e7efed;color:var(--muted);font-size:.81em}.critical{background:#ffefd7;color:#723a09;font-weight:600}
form{display:flex;align-items:center;gap:.8rem;flex-wrap:wrap;margin:1rem 0}label{font-size:.87rem}select,button{min-height:44px;display:block;background:#fff;color:var(--ink);padding:6px 10px;border:1px solid #93b4ad;font:inherit;border-radius:5px}button{cursor:pointer;align-self:end}output{font-size:.9em;font-weight:700;color:var(--blue);align-self:end;padding-bottom:.5rem}
summary,.heads{display:grid;grid-template-columns:1.15fr 2fr .7fr;gap:.5rem;align-items:center;padding:.78rem .85rem;font-size:.91rem}summary{cursor:pointer;background:white}summary strong:before{content:"＋ ";color:var(--blue)}details[open] strong:before{content:"− "}summary em,.heads span:last-child{text-align:right;font-style:normal;color:var(--blue);font-weight:700}.heads{font-size:.78rem;background:#e7efed}details{border-bottom:1px solid var(--line)}details[open] summary{background:#fdf0db}.detail{padding:1.15rem;background:white}code{font: .86rem/1.45 ui-monospace,monospace;overflow-wrap:anywhere;color:#164e50} .nums{display:grid;grid-template-columns:8rem minmax(0,1fr);gap:.3rem;background:#f3f6f5;padding:.75rem}.nums b{font-size:.84rem}footer{padding:2rem 0;color:var(--muted)}:focus-visible{outline:3px solid #d57f21;outline-offset:2px}sup{font-size:.72em}[hidden]{display:none!important}
@media(max-width:690px){body{font-size:16px}.stand{gap:.4rem}.stand div{padding:.6rem .35rem}.stand strong{font-size:1.32rem}.stand span{font-size:.76rem}summary,.heads{grid-template-columns:1fr auto;font-size:.86rem}summary span{grid-column:1/-1;grid-row:2}.heads span:nth-child(2){display:none}.nums{grid-template-columns:minmax(0,1fr)}table{font-size:.85rem}th,td{padding:.45rem .26rem}.equation{font-size:1.12rem}.wrap,main{width:92%}form{gap:.45rem}.detail{padding:.8rem}}
@media print{header{background:white;color:#123540;padding:0}header p,header small{color:#123540}nav,form,button{display:none}summary{break-inside:avoid}body{font-size:11pt}.stand{break-inside:avoid}section{padding:1rem 0}}
</style></head>
<body><header><div class="wrap"><small>CST-DUST &nbsp; / &nbsp; N25 + N26 &nbsp; / &nbsp; 10. Dezember 2026</small>
<h1>Eine Differenz entscheidet über beide Rangzeugen</h1>
<p>In allen 32 Archivfällen hängt das Vorzeichen des festgelegten Minors allein von y₅ − y₆ ab. Der exakte stationäre Rang bleibt offen.</p>
<nav><a href="#zerlegung">Zerlegung</a><a href="#beweis">Beweis</a><a href="#faelle">32 Fälle</a><a href="#pruefung">Prüfung</a><a href="#weiter">Anschluss</a></nav></div></header>
<main><section><span class="eyebrow">Ergebnis des festgelegten Versuchs</span><h2>Vier Faktoren haben ein festes Vorzeichen</h2>
<p>Ein Rangzeuge ist hier die Determinante eines fest gewählten Ausschnitts mit sechs Zeilen und sechs Spalten. Ein Wert ungleich null genügt, um Rang sechs zu beweisen. Verschwindet diese Determinante, können andere Ausschnitte weiterhin Rang sechs belegen.</p>
<div class="stand"><div><strong>128 / 160</strong><span>Faktorintervalle ohne Null</span></div><div><strong>32 / 32</strong><span>engere Produktintervalle</span></div><div><strong>0 / 32</strong><span>Ränge neu entschieden</span></div></div>
<p>Die zweite Implementierung bestätigt sämtliche rationalen Endpunkte. Der Vergleich mit der früheren expandierten Form ergibt pro Fall eine Verringerung der Intervallbreite um den Faktor rund 1 092 bis 4 350. Alle neuen Einschliessungen reichen weiterhin von negativen zu positiven Werten.</p>
<p class="muted">Der Breitenquotient ist eine nachträgliche Beschreibung der gespeicherten Grenzen. Die Rangentscheidung beruht ausschliesslich auf den vorab festgelegten Nulltests.</p></section>
<section id="zerlegung"><span class="eyebrow">01 · Algebra</span><h2>Zwei 48-Term-Polynome, eine gemeinsame Form</h2>
<p>Ausgangspunkt ist die ursprüngliche Matrix C = ∂G/∂q. Die frühere Studie setzte nach der Differentiation y₄ = y₅ ein. Die weitere stationäre Gleichheit w₄ = w₅ verändert keine der 396 ursprünglichen C-Zellen. Beide Zeugen wurden unverändert aus der C-Studie übernommen.</p>
<div class="equation">D<sub>N</sub> = γ<sub>N</sub> Q (y₅ − y₆) (y₁₀ − y₁₄) (y₁₂ − y₁₃) W<br>
γ<sub>25</sub> = −41 472 &nbsp; · &nbsp; γ<sub>26</sub> = −131 072<br>
Q = 9y₈y₉ − 32y₇y₉ + 23y₇y₈ + 23y₁₁y₉ − 32y₁₁y₈ + 9y₁₁y₇</div>
<table><thead><tr><th>Faktor</th><th>Vorzeichen der Einschliessung</th><th>N25</th><th>N26</th></tr></thead><tbody>
<tr><td>Q</td><td>strikt negativ</td><td>16/16</td><td>16/16</td></tr>
<tr class="critical"><td>y₅ − y₆</td><td>beide Vorzeichen</td><td>16/16</td><td>16/16</td></tr>
<tr><td>y₁₀ − y₁₄</td><td>strikt positiv</td><td>16/16</td><td>16/16</td></tr>
<tr><td>y₁₂ − y₁₃</td><td>strikt positiv</td><td>16/16</td><td>16/16</td></tr>
<tr><td>W</td><td>strikt positiv</td><td>16/16</td><td>16/16</td></tr></tbody></table>
<p>Alle fünf Faktoren treten mit Vielfachheit eins auf. Die zwei negativen Grössen γ<sub>N</sub> und Q ergeben zusammen einen positiven Faktor. Mit den drei weiteren positiven Faktoren folgt die exakte Vorzeichenbeziehung.</p>
<div class="note"><strong>Für jeden Punkt der jeweiligen Box gilt</strong><br>sgn D<sub>N</sub> = sgn(y₅ − y₆) &nbsp; und &nbsp; D<sub>N</sub> = 0 ⇔ y₅ = y₆.</div>
<p class="muted">Die Zeilenfolge ist nullbasiert. N25 verwendet 14, 15, 16, 18, 12, 17 und N26 verwendet 15, 16, 17, 19, 13, 18. Die sechs Spalten sind w₇, w₈, w₉, w₁₀, τ und W.</p></section>
<section id="beweis"><span class="eyebrow">02 · Reichweite des Beweises</span><h2>Warum eine genauere Boxrechnung allein nicht genügt</h2>
<p>Die ursprüngliche kartesische Box erlaubt alle Kombinationen ihrer Koordinaten. Die stationären Lösungen erfüllen zusätzlich die Modellgleichungen. Diese Unterscheidung ist für den Rang entscheidend.</p>
<p>Seien [l₅,u₅] und [l₆,u₆] die beiden Koordinatenintervalle. Die Differenz nimmt auf der vollständigen Box genau die Werte im Intervall [l₅ − u₆, u₅ − l₆] an. Die Endpunktpaare (l₅,u₆) und (u₅,l₆) sind zulässig. Die Strecke zwischen ihnen bleibt in der Box und erreicht wegen der Linearität sämtliche Zwischenwerte.</p>
<p>Alle 32 Differenzintervalle enthalten null im Inneren. Damit besitzt das eingeschränkte Zeugenpolynom auf jeder vollständigen Box tatsächlich Nullstellen und beide Vorzeichen. Das folgt aus dem gesonderten Argument für die lineare Differenz. Der genaue Wertebereich des gesamten Produkts bleibt unbestimmt.</p>
<p><strong>Stationär</strong> stimmt der eingeschränkte Minor wegen y₄ = y₅ mit dem ursprünglichen ausgewählten Minor überein. Falls dort y₅ ≠ y₆ gilt, besitzt C an diesem Punkt Rang sechs. Unter der übernommenen M-Regularität gilt dies auch für D<sub>q</sub>u = −M<sup>−1</sup>C. Bei y₅ = y₆ fällt dieser eine Zeuge aus. Eine obere Rangschranke unter sechs ergibt sich daraus nicht.</p></section>
<section id="faelle"><span class="eyebrow">03 · Archivregister</span><h2>Alle 32 Fälle einzeln prüfen</h2>
<p>Jede Zeile lässt sich öffnen und enthält die exakten rationalen Grenzen. Die Kurzansicht zeigt gerundete Werte für y₅ − y₆ und das Verhältnis der alten zur neuen Breite des Zeugenintervalls. Der Punkt trennt die beiden Grenzen.</p>
<form id="wahl" hidden><label>Ordnung<select id="family"><option value="">Beide</option><option>N25</option><option>N26</option></select></label>
<label>Serie<select id="side"><option value="">Beide</option><option>heavy</option><option>light</option></select></label>
<label>Fall<select id="m"><option value="">Alle</option>'''+''.join(f'<option>m{i}</option>' for i in range(20,28))+'''</select></label><button type="reset">Zurücksetzen</button><output id="anzahl" aria-live="polite">32 von 32</output></form>
<div class="heads"><span>Archivfall</span><span>y₅ − y₆ · gerundet</span><span>Alt / neu</span></div>'''+table()+'''</section>
<section id="pruefung"><span class="eyebrow">04 · Nachweis</span><h2>Wie die Rechnung kontrolliert wurde</h2>
<p>Die Prüfung bindet 572 unveränderte Dateien der Gewichtsstudie, ihre gesonderten Abschlussbelege und 14 explizit festgelegte Quellen. Für alle 32 Zustände stimmen die Zuordnung der Boxen, die Existenznachweise, die M-Regularität und die beiden bereits bewiesenen Gleichheiten überein.</p>
<p>Das interne Plansiegel umfasst 587 Dateien. Zwölf tatsächliche Rechen- und Vergleichsprozesse mit eigenen Start- und Abschlussbelegen sowie acht Siegel dokumentieren den Ablauf. Ein einziger rationaler Faktorvorschlag je Ordnung wurde mit SymPy 1.14.0 unter Python 3.12.16 erzeugt. Beide Vorschläge wurden vor den Rückexpansionen gebunden.</p>
<table><thead><tr><th>Prüfschritt</th><th>Geprüfter Umfang</th></tr></thead><tbody>
<tr><td>Rückexpansion</td><td>Je Ordnung 6, 12, 24, 48 und 48 Terme in den aufeinanderfolgenden Produkten</td></tr>
<tr><td>Koeffizienten</td><td>276 gespeicherte Zwischenzellen einschliesslich der Endstufen. 96 Endzellen gegen die Originale bestätigt.</td></tr>
<tr><td>Intervalle pro Rechenweg</td><td>160 Faktorbewertungen, 416 Terme, 608 Variablenpotenzen und 32 Produktfolgen</td></tr>
<tr><td>Vollvergleich</td><td>3 200 neue Intervallfelder mit 6 400 Endpunkten. Keine Abweichungen.</td></tr></tbody></table>
<p>Eine Implementierung rechnet mit Python-Brüchen, die zweite mit gekürzten Ganzzahlpaaren und gesonderter Fallunterscheidung für Vorzeichen. Beide expandieren dieselbe Faktorquelle. Der Nachweis betrifft die Produktidentität. Ein gesonderter Irreduzibilitätsbeweis sowie eine externe Replikation stehen aus.</p>
<p>Das Zeitlimit betrug 240 Sekunden je symbolischem Familienprozess. Jede eigene explizite Polynomtabelle war nach jedem Beitrag auf 200 000 Monome begrenzt. Interne Arbeitstabellen des externen Faktorisierers sind nicht vollständig beobachtbar. Eine globale Speichergrenze wird daher nicht behauptet.</p>
<p>Die beiden abschliessenden lesenden Läufe am Original und an einer frischen ZIP-Entpackung gehören zum separaten Validierungsnachweis. Der Bericht wird vor diesen Läufen in das Paket aufgenommen. Der Befehl <code>python3 -B alles_pruefen.py</code> überprüft nach dem Entpacken die Quellen, Siegel, beide Rückexpansionen und die vollständigen Intervallregister mit den gespeicherten Faktorvorschlägen.</p></section>
<section id="weiter"><span class="eyebrow">05 · Nächste Untersuchung</span><h2>Was erzwingen die Dichtegleichungen 5 und 6?</h2>
<p>Als nächster Versuch ist die Differenz der beiden ursprünglichen Zeilen <code>density_w5</code> und <code>density_w6</code> festgelegt. Nach y₄ → y₅ und w₄ → w₅ wird durch y₅ − y₆ dividiert. Auf der stationären Lösungsmenge lautet die zu prüfende Beziehung</p>
<div class="equation">0 = A<sub>N</sub> (y₅ − y₆) + E<sub>N</sub>.</div>
<p>Schliesst die Einschliessung des Rests null aus, erzwingt die Gleichung y₅ ≠ y₆ und damit Rang sechs. Verschwindet der Rest und ist der Quotient nullfrei, folgt y₅ = y₆. Dann entscheidet dieser Minor den Gesamtrang nicht. Die 64 vorgesehenen Bewertungen je Rechenweg sind noch nicht ausgeführt.</p>
<p><strong>P3 bleibt HOLD.</strong> Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik sind nicht hergeleitet. Eine gemeinsame vollständige Anfangspräparation und eine gemeinsame N25/N26-Bildüberlappung sind nicht bewiesen. Die Ergebnisse gelten für das endliche modifizierte Modell <code>archived_pairs</code>. Sie liefern keine physikalische Freiheitsgradzählung und keinen Nachweis einer Singularitätsauflösung.</p>
</section>
<footer><strong>Quelle und nachvollziehbarer Stand</strong><p><a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/dfcd2b57a24c84988b57c99839eb8de4f42dab60/research/rax_cqg/dust_collapse/native_gewichtsdifferenz_v0_1/Anschlussvertrag.md">Veröffentlichter Prüfauftrag aus PR #475</a> · <a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dfcd2b57a24c84988b57c99839eb8de4f42dab60/research/rax_cqg/dust_collapse/native_c_rang_y4gleichy5_v0_1">C-Rangstudie</a></p><p>Im ZIP liegen alle Quellregister, die acht Siegel, die genauen Intervalle, die Theorieprüfung und der neue Anschlussvertrag.</p>
<p>SHA-256 des Plansiegels<br><code>'''+sha('Siegel/00_Plan.json')+'''</code></p><p>SHA-256 der Ergebnistabelle<br><code>'''+sha('Ergebnisse.json')+'''</code></p></footer></main>
<script>
const form=document.getElementById('wahl'),rows=Array.from(document.querySelectorAll('details[data-family]'));
function filterRows(){let n=0;for(const r of rows){r.hidden=!['family','side','m'].every(k=>{const v=document.getElementById(k).value;return !v||r.dataset[k]===v});if(!r.hidden)n++}
document.getElementById('anzahl').textContent=n+' von '+rows.length}
form.hidden=false;form.addEventListener('change',filterRows);form.addEventListener('reset',()=>setTimeout(filterRows,0));form.addEventListener('submit',e=>e.preventDefault());filterRows();
</script></body></html>'''
if __name__=='__main__':
    html=report().encode()
    p=Path('CST_DUST_Fuenf_Zeugenfaktoren.html')
    if sys.argv[1:]==['--write']:
        with p.open('xb') as fp:fp.write(html)
    assert html==p.read_bytes()
    print(sha(p),len(html))
