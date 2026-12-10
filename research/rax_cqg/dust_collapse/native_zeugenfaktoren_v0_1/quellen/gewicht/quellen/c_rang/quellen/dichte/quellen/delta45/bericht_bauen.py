#!/usr/bin/env python3
"""Deterministic German report from archived records; no scientific recalculation."""
from __future__ import annotations
import argparse
from datetime import datetime
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
HTML_NAME = 'CST_DUST_Stationaere_Differenzgleichung.html'
README_NAME = 'README.md'
CASE_ORDER = [f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in range(20,28)]
PROCESSES = [
    ('Hauptsymbolik', 'Erstlaeufe/Haupt_Symbolik.json'),
    ('Unabhängige Symbolik', 'Erstlaeufe/Unabhaengige_Symbolik.json'),
    ('Vollständiger Symbolvergleich', 'Erstlaeufe/Symbolvergleich.json'),
    ('Hauptintervalle', 'Erstlaeufe/Haupt_Intervalle.json'),
    ('Unabhängige Intervalle', 'Erstlaeufe/Unabhaengige_Intervalle.json'),
    ('Vollvergleich und Schlussregeln', 'Erstlaeufe/Intervallvergleich.json'),
]
SEALS = [
    ('Plan und Codes vor der Symbolik', 'Planversiegelung.json'),
    ('Beide Symbolergebnisse vor ihrem Vergleich', 'Symbol_Erstversiegelung.json'),
    ('Identitäten vor der ersten neuen Boxbewertung', 'Symbolversiegelung.json'),
    ('Beide Intervallergebnisse vor ihrem Vergleich', 'Intervall_Erstversiegelung.json'),
]
STAGES = [
    'Quelleninventar, Originalregister und unveränderte Archivboxen',
    'Vollständige übernommene Faktorzeugen-Studie einschliesslich ihrer Vorstudien',
    'Synthetische Kontrollen der Hauptarithmetik',
    'Synthetische Kontrollen der unabhängigen Arithmetik',
    'Synthetische positive und negative Kontrollen der Schlussregeln',
    'Hauptkonstruktion der beiden registrierten Restidentitäten',
    'Unabhängige monische Division und vollständige Identitätsprüfungen',
    'Vergleich sämtlicher gespeicherter Polynomkoeffizienten',
    'Hauptbewertung von A und R auf genau den 32 Archivboxen',
    'Unabhängige Bewertung derselben A/R-Polynome und Boxen',
    'Vollvergleich aller Intervallspuren und wissenschaftliche Klassifikation',
    'Deterministische Berichtserzeugung und Prüfung lokaler Links und Anker',
]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def approx(value):
    """Display rounding of an already archived endpoint; not an interval bound."""
    rational = Fraction(value)
    with localcontext() as ctx:
        ctx.prec = 40
        value = Decimal(rational.numerator)/Decimal(rational.denominator)
        return format(value, '.7E')


def shown_interval(pair):
    return '['+approx(pair[0])+'; '+approx(pair[1])+']'


def variable(name):
    if name == 'tau':
        return 'τ'
    match = re.fullmatch(r'([wy])(\d+)',name)
    return (escape(match.group(1))+'<sub>'+match.group(2)+'</sub>') if match else escape(name)


def shown_polynomial(terms, names):
    """Print the stored expanded monomials, preserving their recorded order."""
    if not terms:
        return '0'
    fragments=[]
    for index,term in enumerate(terms):
        coefficient=Fraction(term['coefficient'])
        require(coefficient!=0,'stored polynomial contains zero coefficient')
        exponents=term['exponents']
        require(len(exponents)==len(names),'polynomial dimension mismatch')
        factors=[]
        for name,power in zip(names,exponents):
            if power:
                factors.append(variable(name)+(f'<sup>{power}</sup>' if power!=1 else ''))
        magnitude=abs(coefficient)
        body=(' · '.join(factors))
        if magnitude != 1 or not factors:
            body=escape(str(magnitude))+(' · '+body if body else '')
        sign=('− ' if coefficient<0 else '') if index==0 else (' − ' if coefficient<0 else ' + ')
        fragments.append(sign+body)
    return ''.join(fragments)


def zurich_time(value):
    return datetime.fromisoformat(value).astimezone(ZoneInfo('Europe/Zurich')).strftime('%H:%M:%S')


def load_records():
    symbols=read('Symbolregister.json')
    integration=read('Integrationsregister.json')
    processes=[(label,path,read(path)) for label,path in PROCESSES]
    seals=[(label,path,read(path)) for label,path in SEALS]
    require(symbols['execution_status']==integration['execution_status']=='PASS','failed source record')
    require(integration['case_order']==CASE_ORDER,'unexpected case order')
    require(integration['summary']=={'DELTA_NONZERO_ON_STATIONARY_SET':0,'DELTA_ZERO_ON_STATIONARY_SET':0,'UNDECIDED':32},'unexpected scientific result')
    require(integration['differences']==0,'stored implementation disagreement')
    require(integration['compared_polynomial_interval_evaluations']==64,'unexpected comparison count')
    require(integration['compared_term_records']==464,'unexpected monomial count')
    require(integration['compared_interval_field_occurrences']==4336,'unexpected interval field count')
    require(integration['compared_endpoint_occurrences']==8672,'unexpected endpoint count')
    require(integration['source_pr']==470,'wrong source PR')
    require(integration['source_commit']=='def792efef5c3beec985bde72b56cfb244fdf294','wrong source commit')
    require(len(seals[0][2]['files'])==334,'unexpected sealed plan membership')
    for family,size,aterms in [('N25',46,6),('N26',48,7)]:
        item=symbols['families'][family]
        require(len(item['variable_order'])==size,'unexpected active variable count')
        require(len(item['polynomials']['A'])==aterms and len(item['polynomials']['R'])==8,'unexpected stored polynomial term counts')
    require(sum(len(poly) for fam in symbols['families'].values() for poly in fam['polynomials'].values())==194,'unexpected coefficient count')
    for case in CASE_ORDER:
        item=integration['cases'][case]
        require(Fraction(item['A_interval'][0])>0,'A enclosure not strictly positive')
        require(Fraction(item['R_interval'][0])<0<Fraction(item['R_interval'][1]),'R enclosure does not strictly contain zero')
        require(item['delta_conclusion']=='UNDECIDED' and item['rank_status']=='OPEN','wrong stored case classification')
    for label,path,record in processes:
        require(record['exit_code']==0 and not record['timed_out'],'failed observed first run')
    return symbols,integration,processes,seals


CSS='''
:root{color-scheme:light;--ink:#152f36;--muted:#52676d;--paper:#f4f7f7;--line:#ccdadd;--accent:#076473;--accentbg:#e5f1f3;--amber:#805018;--amberbg:#fff1d9}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.68 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1180px;margin:auto;padding:32px 28px 76px}header{padding:24px 0 30px;border-bottom:3px solid var(--accent)}
h1{font-size:clamp(2.1rem,5.2vw,3.35rem);line-height:1.12;letter-spacing:-.025em;max-width:24ch;margin:.4em 0}
h2{font-size:1.65rem;line-height:1.25;margin:2.5em 0 .8em}h3{font-size:1.17rem;margin:1.6em 0 .5em}p{max-width:91ch;margin:.85em 0}
a{color:var(--accent);text-underline-offset:.18em}a:focus-visible,summary:focus-visible{outline:3px solid var(--accent);outline-offset:4px}
.eyebrow{font-size:.82rem;text-transform:uppercase;font-weight:750;letter-spacing:.07em;color:var(--accent)}.lead{font-size:1.2rem;max-width:82ch}
nav{display:flex;flex-wrap:wrap;gap:10px 22px;margin:24px 0;padding:16px 0;border-bottom:1px solid var(--line);font-weight:600}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:25px 0}.card{padding:17px 19px;border:1px solid var(--line);border-radius:7px;background:white}.card strong{display:block;font-size:1.85rem;line-height:1.2}.card span{display:block;color:var(--muted);font-size:.92rem;margin-top:.5em}
.status{display:inline-block;font-size:.86em;font-weight:750;letter-spacing:.025em;color:var(--amber);background:var(--amberbg);border-radius:4px;padding:2px 8px;white-space:nowrap}
.note,.finding{padding:18px 22px;background:white;border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:5px;margin:23px 0}.finding{background:var(--accentbg)}
.formula{padding:18px 21px;border:1px solid var(--line);background:white;border-radius:6px;font:1.12rem/1.9 Georgia,"Times New Roman",serif;overflow-wrap:anywhere;margin:16px 0}.formula strong{font-weight:700}.formula .name{white-space:nowrap}
.tablewrap{overflow:auto;background:white;border:1px solid var(--line);border-radius:6px;margin:20px 0}table{border-collapse:collapse;width:100%;font-size:.94rem}caption{text-align:left;padding:12px 14px;font-weight:650;background:#edf3f4}th,td{padding:11px 14px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}thead{background:#e6eef0}tbody tr:last-child>*{border-bottom:0}th{font-weight:650}.results{min-width:910px}.numeric{font-variant-numeric:tabular-nums;font: .83rem/1.5 ui-monospace,SFMono-Regular,Consolas,monospace;white-space:nowrap}.small{font-size:.89rem;color:var(--muted)}
code,pre{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}code{font-size:.87em}pre{background:#e7eff1;padding:17px;border-radius:6px;overflow:auto;line-height:1.6}.exact{display:block;background:#f3f6f6;padding:9px 12px;overflow-wrap:anywhere;white-space:normal;font-size:.8rem;line-height:1.55}
details{background:white;border:1px solid var(--line);border-radius:5px;margin:10px 0;padding:12px 16px}summary{cursor:pointer;font-weight:650}details p{margin:.75em 0 .35em}.tag{color:var(--muted);font-weight:400;font-size:.88rem}.exactgrid{display:grid;grid-template-columns:1fr 1fr;gap:15px}li{margin:7px 0}.links{columns:2;column-gap:40px}.links li{break-inside:avoid}.sectionintro{font-size:1.08rem}.skip{position:absolute;left:-10000px}.skip:focus{position:static;padding:10px;background:white}footer{margin-top:48px;padding-top:22px;border-top:1px solid var(--line);font-size:.88rem;color:var(--muted)}
@media(max-width:700px){main{padding:18px 16px 48px}.cards{grid-template-columns:repeat(2,minmax(0,1fr))}.card{padding:14px}.card strong{font-size:1.5rem}.lead{font-size:1.1rem}.exactgrid{grid-template-columns:1fr}.links{columns:1}th,td{padding:9px 11px}.formula{font-size:1rem;padding:15px}}
@media print{body{background:white;font-size:10.5pt}main{max-width:none;padding:0}nav,.skip{display:none}h1{font-size:26pt}h2{break-after:avoid;margin-top:1.8em}.cards{break-inside:avoid}.tablewrap{overflow:visible}.results{min-width:0;font-size:8pt}.numeric{font-size:7.4pt}th,td{padding:6px}a{color:inherit}details{break-inside:avoid}details>*{display:block!important}summary{display:list-item!important}.exact{font-size:7pt}.links{columns:1}footer{font-size:9pt}}
'''


def render_html(symbols,integration,processes,seals):
    formulas=[]
    for name in ('N25','N26'):
        item=symbols['families'][name]
        for poly in ('A','R'):
            formulas.append('<div class="formula"><strong class="name">'+poly+'<sub>'+name[1:]+'</sub> = </strong>'+shown_polynomial(item['polynomials'][poly],item['variable_order'])+'</div>')
    table=[]; exact=[]
    for case in CASE_ORDER:
        item=integration['cases'][case]
        table.append('<tr><th scope="row"><a href="#exact-'+case+'">'+case+'</a></th><td class="numeric">'+escape(shown_interval(item['A_interval']))+'</td><td class="numeric">'+escape(shown_interval(item['R_interval']))+'</td><td>UNDECIDED</td><td><span class="status">OPEN</span></td></tr>')
        exact.append('<details id="exact-'+case+'"><summary>'+case+' <span class="tag">· exakte rationale Endpunkte</span></summary><div class="exactgrid">'+''.join('<div><h3>'+key+'-Intervall</h3><p>Untere Grenze</p><code class="exact">'+escape(item[key+'_interval'][0])+'</code><p>Obere Grenze</p><code class="exact">'+escape(item[key+'_interval'][1])+'</code></div>' for key in ('A','R'))+'</div><p>SHA-256 des unveränderten ursprünglichen <code>final_state</code></p><code class="exact">'+escape(item['source_final_state_sha256'])+'</code><p>Gespeicherter Schluss: δ45 <strong>UNDECIDED</strong>; fester Minor auf der stationären Lösungsmenge <strong>UNDECIDED</strong>; Rangstatus <strong>OPEN</strong>.</p></details>')
    first_rows=''.join('<tr><th scope="row"><a href="'+path+'">'+label+'</a></th><td>'+zurich_time(rec['start_utc'])+'</td><td>'+zurich_time(rec['finish_utc'])+'</td><td class="numeric">'+format(Decimal(str(rec['elapsed_seconds'])),'.6f')+' s</td><td>0 · kein Timeout</td></tr>' for label,path,rec in processes)
    seal_rows=''.join('<tr><th scope="row"><a href="'+path+'">'+label+'</a></th><td>'+zurich_time(rec['sealed_utc'])+'</td><td>'+str(len(rec['files']))+'</td></tr>' for label,path,rec in seals)
    stage_list=''.join('<li>'+escape(stage)+'.</li>' for stage in STAGES)
    return '''<!doctype html>
<html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="CST-DUST: stationäre Differenzgleichung für y4−y5, unabhängige exakte Gegenrechnung und 32 unveränderte Archivboxen. Alle Entscheidungen bleiben offen.">
<title>CST-DUST · Stationäre Differenzgleichung · 9. Dezember 2026</title><style>'''+CSS+'''</style></head><body>
<a class="skip" href="#ergebnis">Zum Ergebnis</a><main>
<header><div class="eyebrow">CST-DUST · native_delta45_stationaer_v0_1 · 9. Dezember 2026</div>
<h1>Die Differenzgleichung ist geprüft.<br>Die Entscheidung bleibt offen.</h1>
<p class="lead">Der Anschlussauftrag der Faktorzeugen-Studie ist ausgeführt: Die ursprünglichen stationären Gleichungen liefern eine exakt geprüfte Identität für <strong>δ45 = y<sub>4</sub> − y<sub>5</sub></strong>. Ihr Koeffizient A ist auf allen 32 Archivboxen strikt positiv. Der verbleibende Rest lässt sich durch die festgelegte Auswertung jedoch weder als null noch als nullfrei zertifizieren.</p>
<p>Ausführung und Gegenrechnung: <strong>PASS</strong>. Wissenschaftliche Entscheidung: <span class="status">32 × UNDECIDED</span>. Rangstatus: <span class="status">32 × OPEN</span>. <strong>P3 bleibt HOLD.</strong></p></header>
<nav aria-label="Berichtsabschnitte"><a href="#ergebnis">Ergebnis</a><a href="#auftrag">Fester Auftrag</a><a href="#identitaet">Vollständige Formeln</a><a href="#schluss">Schlussregeln</a><a href="#faelle">32 Fälle</a><a href="#pruefung">Gegenrechnung</a><a href="#siegel">Siegel &amp; Erstläufe</a><a href="#weiter">Nächster Vertrag</a><a href="#reproduktion">Reproduktion</a><a href="#belege">Belege</a></nav>

<section id="ergebnis"><h2>1. Was jetzt feststeht</h2>
<div class="cards"><div class="card"><strong>32 / 32</strong><span>A-Intervalle strikt positiv</span></div><div class="card"><strong>32 / 32</strong><span>Restintervalle enthalten null im Innern</span></div><div class="card"><strong>8 + 8</strong><span>nichtverschwindende Restterme, N25 / N26</span></div><div class="card"><strong>64</strong><span>A/R-Bewertungen je Implementierung</span></div><div class="card"><strong>194</strong><span>verglichene Koeffizientenzellen</span></div><div class="card"><strong>0</strong><span>Abweichungen im vollständigen Vergleich</span></div></div>
<p>Die Vorstudie hatte den festen Rangzeugen vollständig faktorisiert. Auf jeder der 32 vollständigen kartesischen Boxen war ausschliesslich y<sub>4</sub> − y<sub>5</sub> nullhaltig. Die übrigen fünf Faktoren waren dort nullfrei. Die damals berechneten Produktintervalle waren exakte Ganzbox-Wertebereiche; eine andere Darstellung desselben Minors konnte deshalb die Null auf diesen unveränderten Boxen nicht ausschliessen.</p>
<p>Der neue Versuch richtet die Frage auf die zusätzliche Information der stationären Gleichungen. Er entscheidet, ob eine festgelegte Gleichungskombination die kritische Differenz an den bereits zertifizierten Lösungen bestimmt. Der Versuch liefert dafür eine exakte algebraische Identität und gültige rationale Einschliessungen ihrer Bestandteile. Die vorgesehenen Kriterien bleiben in sämtlichen Fällen unerfüllt.</p>
<div class="finding"><strong>Der Engpass ist präziser bestimmt:</strong> Der Koeffizient A ist überall in den Archivboxen positiv. Offen bleibt der Rest R auf der stationären Lösungsmenge. Das nichtverschwindende formale Restpolynom beweist keinen dort nichtverschwindenden Restwert.</div>
</section>

<section id="auftrag"><h2>2. Der unveränderte Auftrag und seine Quellen</h2>
<p>Untersucht werden genau N25 und N26, jeweils die Familien <code>heavy</code> und <code>light</code> sowie m = 20,…,27. Die 310 Dateien des übernommenen Faktorzeugen-Pakets bleiben unter <code>quellen/faktorzeugen/</code> erhalten. Die ursprünglichen vollständigen <code>final_state</code>-Boxen, gehaltenen Daten, Slotabbildungen und Nullgewichte w<sub>15</sub>, w<sub>17</sub>, w<sub>20</sub>, w<sub>22</sub> werden unverändert verwendet.</p>
<p>Aus dem ursprünglichen G werden ausschliesslich <code>flow_y4</code> und <code>flow_y5</code> gelesen: in N25 die nullbasierten Zeilen 12 und 13, in N26 die Zeilen 13 und 14. Die Quelllabels werden zusätzlich geprüft. Die aktive Variablenliste umfasst 46 beziehungsweise 48 Namen in lexikographischer Reihenfolge; jedes gespeicherte Monom enthält den vollständigen Exponentenvektor. Die ausgewählten Zeilen und alle abgeleiteten Polynome sind frei von pbar.</p>
<p>Die Quelle ist <a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/470">PR #470</a>, inzwischen auf <code>main</code> zusammengeführt, mit dem gebundenen Commit <a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/def792efef5c3beec985bde72b56cfb244fdf294"><code>def792efef5c3beec985bde72b56cfb244fdf294</code></a>. Dieser Herkunftsbeleg bestätigt die Veröffentlichung der Vorstudie. Eine Veröffentlichung der hier vorliegenden neuen Studie ist ein gesonderter Vorgang.</p>
</section>

<section id="identitaet"><h2>3. Die vollständige stationäre Restidentität</h2>
<p>Die beiden gelesenen Gleichungszeilen heissen F4 und F5. Festgelegt sind S = F4 + F5 und H = F4 − F5. Ihre Rückgewinnung durch F4 = (S + H)/2 und F5 = (S − H)/2 erhält beide ursprünglichen Gleichungen genau. Diese Zeilenkombination setzt keine Austausch-Symmetrie des gesamten Modells oder seiner Randdaten voraus.</p>
<div class="formula"><strong>H<sub>N</sub> = A<sub>N</sub> · (y<sub>4</sub> − y<sub>5</sub>) + R<sub>N</sub></strong><br>R<sub>N</sub> ist unabhängig von y<sub>4</sub>; R<sub>N</sub> = H<sub>N</sub>|<sub>y4=y5</sub>.</div>
<p>Die monische Polynomdivision erfolgt ausschliesslich im Variablenplatz y4 über rationalen Koeffizienten. Die Hauptrechnung verwendet die festgelegte Monomregel; die unabhängige Gegenrechnung verwendet eine eigene sparse Langdivision. Die Restsubstitution ist eine algebraische Definition. Sie setzt weder y4 = y5 in die Archivboxen ein noch behauptet sie diese Gleichheit an einer stationären Lösung.</p>
<p>Es folgen sämtliche gespeicherten A- und R-Terme in ihrer kanonischen Reihenfolge. Die Darstellung übernimmt die expandierten Monomlisten; sie führt keine weitere Restfaktorisierung aus. W bezeichnet das jeweilige Terminalgewicht, in N25 w<sub>24</sub> und in N26 w<sub>25</sub>.</p>
'''+''.join(formulas)+'''
<p>A besitzt sechs beziehungsweise sieben Terme; R besitzt in beiden Ordnungen acht Terme. Die vollständigen F4-, F5-, S-, H-, A- und R-Listen stehen im <a href="Symbolregister.json">Symbolregister</a> und im <a href="audit_unabhaengig/Symbolregister.json">unabhängigen Symbolregister</a>. Die sechs Identitätsprüfungen umfassen auch beide Rückidentitäten, die vollständige Restidentität und die symbolische Restsubstitution.</p>
</section>

<section id="schluss"><h2>4. Was die vorab festgelegten Schlussregeln erlauben</h2>
<p>Sei Σ die Menge der übernommenen stationären Lösungen innerhalb einer Archivbox B. Dort gilt H = 0 und folglich A·δ45 + R = 0. Die neue Intervallrechnung bewertet A und R jeweils auf der vollständigen ursprünglichen Box. Diese Ergebnisse sind gültige Einschliessungen; für sie wird kein exakter Ganzbox-Wertebereich behauptet.</p>
<div class="tablewrap"><table><thead><tr><th>Geprüfte Bedingung</th><th>Zulässiger Schluss auf Σ</th><th>Beobachtung</th></tr></thead><tbody>
<tr><td>A nullfrei und R-Intervall genau [0,0]</td><td>δ45 = 0; der feste Minor verschwindet, Gesamtrang weiterhin offen</td><td>A positiv in 32 Fällen; R=[0,0] in keinem</td></tr>
<tr><td>R nullfrei, ohne Widerspruch zur übernommenen Existenz</td><td>δ45 ≠ 0; derselbe feste Minor beweist Rang sechs</td><td>In keinem Fall erfüllt</td></tr>
<tr><td>Keine der beiden Bedingungen erfüllt</td><td>δ45 UNDECIDED; Rang OPEN</td><td>32 von 32 Fällen</td></tr>
<tr><td>Siegel-, Identitäts- oder Zertifikatswiderspruch</td><td>NOT_CERTIFIED; kein wissenschaftlicher Befund</td><td>Kein solcher Widerspruch festgestellt</td></tr>
</tbody></table></div>
<div class="note"><strong>Die Unterscheidung ist entscheidend:</strong> R ≢ 0 als formales Polynom bedeutet nicht R ≠ 0 auf Σ. Umgekehrt beweist ein nullhaltiges R-Intervall keinen Nullpunkt auf Σ. Auch das Verschwinden eines einzelnen Minors würde keinen Abfall des gesamten Matrixrangs beweisen. Die bisherige generische Rangsechs-Aussage bleibt eine getrennte Aussage.</div>
<p>Die zertifizierte Regularität von M = ∂G/∂u bleibt ebenfalls ein eigener Befund. Unter dieser Voraussetzung überträgt sich der Rang von C = ∂G/∂q auf die implizite Antwort D<sub>q</sub>u. Dieser Versuch stellt aber in keinem der 32 stationären Fälle einen neuen Rangsechsbeweis aus.</p>
</section>

<section id="faelle"><h2>5. Alle 32 Fälle und ihre exakten Endpunkte</h2>
<p>Die Tabelle zeigt nur gerundete Darstellungswerte der archivierten rationalen Grenzen. Sie ist kein neuer Intervallnachweis. Für jede Box ist A strikt positiv und die Null liegt strikt zwischen den beiden R-Grenzen. Ein Klick auf den Fall führt zum entsprechenden aufklappbaren Abschnitt mit den unveränderten exakten Brüchen und dem Hash der ursprünglichen Zustandsbox.</p>
<div class="tablewrap"><table class="results"><caption>Archivierte Einschliessungen; Dezimalwerte nur zur Orientierung</caption><thead><tr><th>Fall</th><th>A(B), ungefähr</th><th>R(B), ungefähr</th><th>δ45</th><th>Rang</th></tr></thead><tbody>'''+''.join(table)+'''</tbody></table></div>
'''+''.join(exact)+'''
</section>

<section id="pruefung"><h2>6. Unabhängige Rechnung und vollständiger Vergleich</h2>
<p>Die Haupt- und Gegenarithmetik arbeiten mit exakten rationalen Zahlen. Die Gegenrechnung verwendet ausschliesslich die Python-Standardbibliothek und importiert keinen Hauptrechenkern. Beide Implementierungen lesen dieselben unveränderten Rohquellen; sie erhalten getrennte Ergebnisregister vor dem Vergleich. Die fachliche Trennung ist intern. Eine externe Replikation, ein externer Review oder ein Beweisassistenz-System wird nicht behauptet.</p>
<p>Je Implementierung entstehen genau 64 A/R-Polynomintervallbewertungen, 464 Monomdatensätze und 720 gespeicherte Variablenpotenzschritte. Die Auswertung verwendet die festgelegte Variablenfolge, aufsteigende Monomfolge und rationale Intervallpotenzen. Gerade Potenzen eines nullhaltigen Intervalls erhalten die Untergrenze null. Alle Produkt- und Summenzwischenstände werden gespeichert.</p>
<p>Der Vollvergleich bestätigt 194 nichtverschwindende Koeffizientenzellen sowie 4336 Intervallfeld-Vorkommen mit 8672 Endpunktvorkommen ohne Abweichung. Diese Vorkommen enthalten Wiederholungen innerhalb der Rechenspuren; sie sind keine zusätzlichen wissenschaftlichen Fälle. Der <a href="audit_unabhaengig/NACHAUDIT.md">unabhängige Ergebnis-Nachaudit</a> zählt die gespeicherten Records nach und bestätigt die 32 offenen Entscheidungen, ohne weitere symbolische Konstruktion oder Boxbewertung.</p>
<p>Das Budget beträgt 240 Sekunden pro Ordnung und 200000 Monome pro explizitem Ergebnis-Dictionary. Die Hauptrechnung beobachtet maximal 26 beziehungsweise 29 Einträge. Die Beobachtung erfolgt nach Monombeiträgen; sie ist kein allocatorweiter Speicherhöchstwert. Neue Wurzeln, Parameterpunkte, Teilboxen, Bildschnitte und Quotientenintervalle wurden nicht erzeugt.</p>
</section>

<section id="siegel"><h2>7. Siegel und tatsächlich beobachtete Erstläufe</h2>
<p>Vor der ersten wissenschaftlichen Konstruktion bindet das Plansiegel 334 Dateien, darunter Plan, Quellenliste, Codes, Kontrollen und Umgebung. Danach werden die beiden Symbolergebnisse vor ihrem Vergleich versiegelt, die geprüften Identitäten vor den neuen Boxbewertungen gebunden und beide Intervallergebnisse vor ihrem Vergleich versiegelt. Die vier Siegel und ihre Reihenfolge sind geprüft.</p>
<div class="tablewrap"><table><caption>Siegel am 9. Dezember 2026 · Europe/Zurich (UTC+1)</caption><thead><tr><th>Siegel</th><th>Uhrzeit</th><th>Gebundene Dateien</th></tr></thead><tbody>'''+seal_rows+'''</tbody></table></div>
<p>Die folgende Tabelle übernimmt die tatsächlich gemessenen Prozesszeiten der sechs Erstläufe. Diese Beobachtungen sind getrennt von den deterministischen wissenschaftlichen Registern gespeichert. Die Originalprotokolle enthalten Befehle, Start und Ende, stdout/stderr, Hashes, Exitcodes und Timeoutstatus.</p>
<div class="tablewrap"><table><caption>Tatsächliche Erstläufe · lokale Uhrzeit Europe/Zurich</caption><thead><tr><th>Prozessbeleg</th><th>Start</th><th>Ende</th><th>Beobachtete Dauer</th><th>Exit</th></tr></thead><tbody>'''+first_rows+'''</tbody></table></div>
<p>Alle sechs Prozesse endeten erfolgreich. Die unabhängigen Aufrufe verwenden den gebundenen Defaultpfad des Symbolregisters. Interne UTC-Zeitstempel dokumentieren die Reihenfolge; sie sind keine externe Präregistrierung. Die <a href="audit_paket/AUSFUEHRUNGSAUDIT.md">Ausführungsprüfung</a> und die <a href="audit_theorie/HERLEITUNG.md">gesonderte Theorieprüfung</a> erläutern ihre jeweiligen Prüfgrenzen.</p>
</section>

<section id="weiter"><h2>8. Der nächste eng begrenzte Vertrag</h2>
<p>Der vorbereitete <a href="Anschlussvertrag.md">Anschlussvertrag</a> richtet die nächste Untersuchung auf die ursprünglichen Gleichungszeilen <code>density_w4</code> und <code>density_w5</code>. In beiden Ordnungen sind dies die nullbasierten G-Zeilen 0 und 1. Auch dieser Anschluss hält dieselben 32 Archivfälle, Quellen und physikalischen Grenzen fest.</p>
<p>Sein Status lautet <strong>NEXT_CONTRACT_NOT_RUN</strong>. Der vorliegende Abschluss führt keine seiner zusätzlichen symbolischen Konstruktionen oder Bewertungen aus. Die sichtbare Struktur des achtgliedrigen Rests ist deshalb kein nachträglich ausgeführter Faktorisierungsversuch. Ein weiterer Schluss muss aus den ursprünglichen Gleichungen mit einem eigenen vorab gebundenen Prüfplan folgen.</p>
<p>Die Wirkung, die physikalische Anfangspräparation und die gehaltenen Daten werden durch den abgeschlossenen mathematischen Test nicht verändert. Seine Ergebnisse zählen weder physikalische noch eichreduzierte Freiheitsgrade und leiten keine Materietransfer- oder retardierte Dynamikregel her.</p>
<div class="note"><strong>Physikalischer Status:</strong> P3 HOLD. Acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung NOT_PROVED.</div>
</section>

<section id="reproduktion"><h2>9. Reproduktion und getrennte Ausführungsbelege</h2>
<p>Nach dem Entpacken wird im Studienverzeichnis der vollständige lesende Prüfer gestartet. Die Umgebung ist in <a href="Laufumgebung.json">Laufumgebung.json</a> dokumentiert. Die neue rationale Arithmetik benötigt nur die Python-Standardbibliothek; die unverändert mitgeprüften Vorstudien behalten ihre dokumentierten Abhängigkeiten. Assertions müssen aktiv sein; <code>python -O</code> ist nicht unterstützt.</p>
<pre><code>cd native_delta45_stationaer_v0_1
python -B alles_pruefen.py</code></pre>
<p>Der Prüfer führt diese zwölf Stufen aus:</p><ol>'''+stage_list+'''</ol>
<p>Vor und nach dem Lauf werden Dateimitgliedschaft, Bytes, Änderungszeiten und Dateimodi verglichen. Schreibende Ergebnisaktualisierungen gehören nicht zum Replay. Dieser Bericht behauptet noch keinen Erfolg der abschliessenden Gesamtreplays: Deren tatsächliche Durchführung am Originalpaket und an einer frisch aus dem finalen ZIP extrahierten Kopie wird separat mit vollständigen Prozessbelegen und Snapshots dokumentiert.</p>
<p>Ein fertig versiegeltes Paket kann anschliessend deterministisch archiviert werden. Das Ziel muss neu sein und ausserhalb des Studienverzeichnisses liegen:</p>
<pre><code>python -B paket_bauen.py --output ../CST_DUST_Stationaere_Differenzgleichung_Reproduktion.zip</code></pre>
<p>Der Archivbau prüft Manifest, Mitgliedschaft und enthaltene Bytes. Er ersetzt keinen wissenschaftlichen Replay. Der Berichtsaufbau liest ausschliesslich gespeicherte Ergebnisse; <code>python -B bericht_bauen.py --check</code> vergleicht beide erzeugten Berichtstexte bytegenau und prüft ihre lokalen Verweise.</p>
</section>

<section id="belege"><h2>10. Direkte Belege</h2>
<ul class="links"><li><a href="Pruefplan.md">Vorab gebundener Prüfplan</a></li><li><a href="Planversiegelung.json">Plansiegel mit 334 Dateien</a></li><li><a href="Symbolregister.json">Vollständige Hauptsymbolik</a></li><li><a href="audit_unabhaengig/Symbolregister.json">Unabhängige Symbolik und Identitätszellen</a></li><li><a href="Symbolvergleich.json">Vollständiger Koeffizientenvergleich</a></li><li><a href="Intervallregister.json">Hauptintervalle mit Rechenspuren</a></li><li><a href="audit_unabhaengig/Intervallregister.json">Unabhängige Intervallspuren</a></li><li><a href="Integrationsregister.json">Vollvergleich und 32 Schlussentscheidungen</a></li><li><a href="audit_unabhaengig/NACHAUDIT.json">Maschinenlesbarer Ergebnis-Nachaudit</a></li><li><a href="audit_theorie/HERLEITUNG.md">Theoretische Herleitung und Reichweite</a></li><li><a href="audit_paket/AUSFUEHRUNGSAUDIT.md">Audit der tatsächlichen Erstläufe</a></li><li><a href="quellen/faktorzeugen/README.md">Unveränderte Faktorzeugen-Vorstudie</a></li><li><a href="Anschlussvertrag.md">Nächster, noch nicht ausgeführter Vertrag</a></li><li><a href="alles_pruefen.py">Lesender Prüfer mit zwölf Stufen</a></li><li><a href="paket_bauen.py">Deterministischer Archivbau</a></li><li><a href="README.md">Kompakte Paketübersicht</a></li></ul>
</section>
<footer>Studienstand: 9. Dezember 2026, Europe/Zurich. Der Bericht ist vollständig offline lesbar und enthält keine externen Schriftarten oder Skripte. Sämtliche wissenschaftlichen Dezimaldarstellungen dienen nur der Orientierung; die Nachweise verwenden die archivierten exakten rationalen Daten. Publikationsstatus der neuen Studie und tatsächliche abschliessende Gesamtreplays werden separat belegt.</footer>
</main></body></html>
'''


def render_readme(symbols,integration,processes,seals):
    return '''# CST-DUST: stationäre Differenzgleichung für δ45

**Der Anschlussauftrag der Faktorzeugen-Studie ist ausgeführt. Beide exakten
Restidentitäten, die unabhängige Gegenrechnung und der vollständige Vergleich
bestehen. Alle 32 δ45-Entscheidungen bleiben `UNDECIDED`; ihr Rangstatus bleibt
`OPEN`. P3 bleibt `HOLD`.**

Der vollständige [deutsche HTML-Bericht](CST_DUST_Stationaere_Differenzgleichung.html)
ist offline auf Tablet und Desktop lesbar. Er enthält die vollständigen
A-/R-Formeln, alle 32 Fälle, exakte rationale Endpunkte, die tatsächlichen
Erstlaufzeiten und direkte Beleglinks.

## Ergebnis und Reichweite

Aus den ursprünglichen G-Zeilen `flow_y4` und `flow_y5` werden S = F4 + F5
und H = F4 − F5 gebildet. Die eindeutige monische Division im Variablenplatz
y4 liefert für N25 und N26 exakt

```
H_N = A_N (y4 − y5) + R_N,
R_N unabhängig von y4,
R_N = H_N|y4=y5.
```

Die Hauptrechnung verwendet die festgelegte Monomregel, die unabhängige
Fraction-Implementierung eine eigene sparse Langdivision. Sechs vollständige
Koeffizientenidentitätsprüfungen erhalten auch F4 = (S+H)/2 und F5 = (S−H)/2.
Es wird keine Austausch-Symmetrie des Modells vorausgesetzt.

A besitzt sechs beziehungsweise sieben Terme; die Reste besitzen jeweils
acht nichtverschwindende Terme. Auf allen 32 vollständigen Archivboxen ist
die A-Untergrenze strikt positiv. Alle R-Intervalle enthalten null strikt
im Innern; keines ist [0,0]. Damit greift keine der registrierten Regeln für
δ45 = 0 oder δ45 ≠ 0 auf der stationären Lösungsmenge.

R ≢ 0 als formales Polynom beweist keinen dort nichtverschwindenden
Restwert. Die neuen A/R-Intervalle sind gültige Einschliessungen;
exakte Ganzboxbilder werden nicht behauptet. Ein verschwindender einzelner
Minor würde auch keinen Abfall des Gesamtrangs beweisen.

## Unveränderte Auswahl und Quellen

Genau N25/N26 × heavy/light × m=20,…,27; ursprüngliche `final_state`-Boxen,
gehaltene Daten, Slotabbildungen und Nullgewichte w15, w17, w20, w22.
Die aktiven Variablenlisten enthalten 46 beziehungsweise 48 Namen.
Die ausgewählten G-Zeilen sind 12/13 für N25 und 13/14 für N26,
jeweils zusätzlich an den Labels geprüft. Alle Polynome sind pbar-frei.

Die 310 Dateien der unveränderten Vorstudie liegen unter `quellen/faktorzeugen/`.
Quelle ist der auf main zusammengeführte
[PR #470](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/470),
Commit [def792efef5c3beec985bde72b56cfb244fdf294](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/def792efef5c3beec985bde72b56cfb244fdf294).
Eine Veröffentlichung dieses neuen Pakets wird dadurch nicht vorweggenommen.

## Nachweise

| Umfang | Ergebnis |
| --- | ---: |
| Verglichene Koeffizientenzellen | 194 |
| A/R-Polynomintervallbewertungen je Implementierung | 64 |
| Monomdatensätze je Implementierung | 464 |
| Gespeicherte Variablenpotenzschritte | 720 |
| Vergleichene Intervallfelder / Endpunktvorkommen | 4336 / 8672 |
| Abweichungen | 0 |
| Wissenschaftlicher Status | 32 UNDECIDED; 32 OPEN |

Die Feldzähler enthalten Wiederholungen in den Rechenspuren und sind keine
zusätzlichen wissenschaftlichen Fälle. Das Plansiegel bindet 334 Dateien
vor der ersten Konstruktion. Beide Symbolergebnisse und beide
Intervallergebnisse werden jeweils vor ihrem Vergleich versiegelt;
die vollständigen Identitäten sind vor der ersten neuen Boxbewertung gebunden.

Tatsächliche Erstlaufbelege liegen unter `Erstlaeufe/`, getrennt von den
deterministischen Ergebnisregistern. Alle sechs Prozesse endeten mit
Exitcode 0. Interne Zeitstempel sind keine externe Präregistrierung;
die interne Gegenimplementation ist keine externe Replikation oder
formale Beweisassistenz.

Das Ressourcenbudget beträgt 240 Sekunden je Ordnung und 200000 Monome
je explizitem Ergebnis-Dictionary. Die Hauptrechnung beobachtet höchstens
26 beziehungsweise 29 Einträge. Dies ist kein allocatorweiter Speicherbeweis.
Es gab keine neuen Wurzeln, Teilboxen, Kontraktionen, Parameterpunkte,
Quotientenintervalle, Restfaktorisierungen oder Minoren.

## Reproduktion

Die Umgebung und Abhängigkeiten stehen in [Laufumgebung.json](Laufumgebung.json).
Nach Entpacken im Studienverzeichnis:

```bash
python -B alles_pruefen.py
```

Der lesende Prüfer führt zwölf Stufen aus: Quellenprüfung, vollständige
Vorstudie, drei synthetische Kontrollgruppen, beide Symbolreplays,
Koeffizientenvergleich, beide Intervallreplays, Vollvergleich mit
Schlussregeln sowie deterministische Berichtserzeugung mit Linkprüfung.
Dateimitgliedschaft, Inhalt, Änderungszeiten und Modi müssen unverändert
bleiben. Assertions müssen aktiv sein; `python -O` ist nicht unterstützt.

Dieser Bericht behauptet noch keinen Erfolg der abschliessenden
Gesamtreplays. Deren tatsächliche Ausführung am Original und an einer
frisch aus dem finalen ZIP extrahierten Kopie wird separat mit echten
Prozessrecords und vollständigen Snapshots belegt.

Ein fertig versiegeltes Paket lässt sich deterministisch archivieren:

```bash
python -B paket_bauen.py --output ../CST_DUST_Stationaere_Differenzgleichung_Reproduktion.zip
```

Das Ziel muss neu sein und ausserhalb des Studienverzeichnisses liegen.
Der Archivbau ist kein wissenschaftlicher Replay. Der Bericht allein
kann schreibfrei reproduziert werden:

```bash
python -B bericht_bauen.py --check
```

## Direkte Belege

- [Prüfplan](Pruefplan.md) und [Plansiegel](Planversiegelung.json).
- [Hauptsymbolik](Symbolregister.json), [unabhängige Symbolik](audit_unabhaengig/Symbolregister.json) und [Vollvergleich](Symbolvergleich.json).
- [Hauptintervalle](Intervallregister.json), [unabhängige Intervalle](audit_unabhaengig/Intervallregister.json) und [Schlussregister](Integrationsregister.json).
- [Theorieherleitung](audit_theorie/HERLEITUNG.md), [Ausführungsaudit](audit_paket/AUSFUEHRUNGSAUDIT.md) und [unabhängiger Ergebnis-Nachaudit](audit_unabhaengig/NACHAUDIT.md).

## Anschluss und physikalischer Status

Der [nächste Vertrag](Anschlussvertrag.md) untersucht die ursprünglichen
G-Zeilen `density_w4` und `density_w5`, Indizes 0/1 in beiden Ordnungen,
auf denselben 32 Fällen. Er ist `NEXT_CONTRACT_NOT_RUN`.
Keine seiner zusätzlichen Konstruktionen oder Bewertungen gehört zu diesem Abschluss.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED.
Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben NOT_PROVED.
'''


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
        self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            require(attrs['id'] not in self.ids,'duplicate report anchor')
            self.ids.add(attrs['id'])
        if tag=='a' and 'href' in attrs:
            self.links.append(attrs['href'])
        require(tag not in ('script','iframe'),'offline report must not contain script or iframe')


def check_links(html,readme):
    parsed=Links();parsed.feed(html);parsed.close()
    hrefs=parsed.links+re.findall(r'\[[^\]]+\]\(([^)]+)\)',readme)
    local=0;external=0
    generated={HTML_NAME,README_NAME}
    for href in hrefs:
        value=urlsplit(href)
        if value.scheme or value.netloc:
            require(value.scheme=='https','unsupported external scheme')
            external+=1
            continue
        path=unquote(value.path)
        require(not Path(path).is_absolute() and '..' not in Path(path).parts,'unsafe local link')
        require(not value.query,'local query string unsupported')
        if not path or path==HTML_NAME:
            if value.fragment:
                require(unquote(value.fragment) in parsed.ids,'missing local report anchor: '+href)
        else:
            require(path in generated or (ROOT/path).is_file(),'missing local report link: '+href)
            require(not value.fragment,'non-HTML document fragment unsupported')
        local+=1
    require(len([x for x in parsed.ids if x.startswith('exact-')])==32,'missing exact endpoint sections')
    return {'local_links_and_anchors':local,'external_links':external,'exact_case_sections':32}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    symbols,integration,processes,seals=load_records()
    html=render_html(symbols,integration,processes,seals)
    readme=render_readme(symbols,integration,processes,seals)
    link_checks=check_links(html,readme)
    outputs={HTML_NAME:html.encode('utf-8'),README_NAME:readme.encode('utf-8')}
    if args.check:
        for name,data in outputs.items():
            require((ROOT/name).read_bytes()==data,'stored report differs: '+name)
    else:
        require(all(not (ROOT/name).exists() for name in outputs),'report output exists; refuse overwrite')
        for name,data in outputs.items():
            with (ROOT/name).open('xb') as handle:
                handle.write(data)
    print(json.dumps({'execution_status':'PASS','check':args.check,'new_scientific_computations':0,
                      'outputs':{name:{'sha256':sha(data),'bytes':len(data)} for name,data in outputs.items()},
                      'link_checks':link_checks},sort_keys=True,ensure_ascii=False))


if __name__=='__main__':
    main()
