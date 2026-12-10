#!/usr/bin/env python3
"""Deterministic density-equation report from saved records; no scientific recalculation."""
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

ROOT=Path(__file__).resolve().parent
HTML_NAME='CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit.html'
README_NAME='README.md'
REFERENCE_NAME='Validierung.json'
CASE_ORDER=[f'N{n}_{side}_{m}' for n in (25,26) for side in ('heavy','light') for m in range(20,28)]
PROCESSES=[('Hauptsymbolik','prozesse/Haupt_Symbol.json'),('Unabhängige Symbolik','prozesse/Unabhaengig_Symbol.json'),('Koeffizientenvergleich','prozesse/Symbolvergleich.json'),('Hauptintervalle','prozesse/Haupt_Intervalle.json'),('Unabhängige Intervalle','prozesse/Unabhaengig_Intervalle.json'),('Vollvergleich und Schlussregeln','prozesse/Intervallvergleich.json')]
SEALS=[('Plan und Codes vor der Symbolik','Planversiegelung.json'),('Beide Symbolergebnisse vor dem Vergleich','Symbol_Erstversiegelung.json'),('Geprüfte Identitäten vor der Intervallphase','Symbolversiegelung.json'),('Beide Intervallergebnisse vor dem Vergleich','Intervall_Erstversiegelung.json')]
STAGES=['Quelleninventar und unveränderte Originaldaten','Vollständige übernommene δ45-Studie einschliesslich ihrer Vorstudien','Synthetische Kontrollen der Hauptarithmetik','Synthetische Kontrollen der unabhängigen Arithmetik','Synthetische Kontrollen der wissenschaftlichen Schlussregeln','Hauptkonstruktion der zwei vorgeschriebenen Dichteidentitäten','Unabhängige monische Langdivision und Identitätsprüfung','Vollständiger Vergleich der Symbolregister','Hauptbewertung von K und E auf den 32 Originalboxen','Unabhängige Bewertung derselben K/E-Polynome und Boxen','Vollvergleich der Intervallspuren und wissenschaftliche Klassifikation','Deterministische Reproduktion der Berichte und Referenz mit Linkprüfung']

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


def load_records():
    names=['Symbolregister.json','audit_unabhaengig/Symbolregister.json',
           'Symbolvergleich.json','Integrationsregister.json',
           'audit_unabhaengig/NACHAUDIT.json','audit_quellen/Phasenabschluss.json',
           'audit_theorie/NACHAUDIT.json',*[p for _,p in PROCESSES],*[p for _,p in SEALS]]
    records={name:read(name) for name in names}
    symbols=records['Symbolregister.json'];independent=records['audit_unabhaengig/Symbolregister.json']
    integration=records['Integrationsregister.json'];audit=records['audit_unabhaengig/NACHAUDIT.json']
    require(integration['execution_status']=='PASS' and integration['differences']==0,'failed stored integration')
    require(integration['summary']=={'DELTA_NONZERO_ON_STATIONARY_SET':0,'DELTA_ZERO_ON_STATIONARY_SET':32,'UNDECIDED':0},'unexpected scientific result')
    require(integration['case_order']==CASE_ORDER,'unexpected case sequence')
    require(integration['source_pr']==471 and integration['source_commit']=='bf51cabad93f304cd58778ef061b40206838c30c','unexpected source publication')
    require(records['Symbolvergleich.json']['compared_nonzero_coefficient_cells']==86,'coefficient count differs')
    require(integration['compared_polynomial_interval_evaluations']==64 and integration['compared_term_records']==128,'evaluation counts differ')
    require(integration['compared_interval_field_occurrences']==960 and integration['compared_endpoint_occurrences']==1920,'field counts differ')
    require(audit['counts']['independent_identity_cell_occurrences']==94 and audit['counts']['stored_power_step_records']==128,'audit counts differ')
    require(len(records['Planversiegelung.json']['files'])==395,'wrong pre-execution membership')
    require(records['audit_quellen/Phasenabschluss.json']['source_members']==369,'wrong preserved source count')
    for name in ('N25','N26'):
        a=symbols['families'][name];b=independent['families'][name]
        require(a['polynomials']==b['polynomials'],'stored symbolic disagreement')
        require(a['polynomials']['E']==[] and len(a['polynomials']['K'])==4,'unexpected K/E records')
        require(a['row_indices']==[0,1] and a['row_labels']==['density_w4','density_w5'],'wrong source rows')
        require(a['monitor']['maximum_explicit_dictionary_monomials']==13 and b['monitor']['maximum_explicit_dictionary_monomials']==13,'unexpected monitor record')
    for name in CASE_ORDER:
        c=integration['cases'][name]
        require(Fraction(c['K_interval'][1])<0 and c['E_interval']==['0','0'],'wrong enclosure signs')
        require(c['delta_conclusion']=='DELTA_ZERO_ON_STATIONARY_SET' and c['fixed_minor_on_stationary_set']=='ZERO' and c['rank_status']=='OPEN','unexpected stationary classification')
        require(c['inherited_R_on_stationary_set']=='ZERO_DERIVED_FROM_INHERITED_IDENTITY','missing inherited logical consequence')
        require(c['equal_weights_claimed'] is False,'unpermitted weight equality claim')
    for _,path in PROCESSES:
        p=records[path]
        require(p['exit_code']==0 and not p['timed_out'] and p['stderr']=='','failed first execution')
    return records


def display_k(family):
    """Present stored monomials in variable-name order; no symbolic operation."""
    names=family['variable_order']
    terms=family['polynomials']['K']
    displayed=sorted(terms,key=lambda term:tuple(names[i] for i,e in enumerate(term['exponents']) if e))
    return shown_polynomial(displayed,names)


def render_reference(records):
    integ=records['Integrationsregister.json']
    return {
        'schema':'CST_DUST_Dichtegleichungen_deterministic_validation_reference_v0_1',
        'record_role':'DETERMINISTIC_REFERENCE_OF_SAVED_PHASES_NOT_FINAL_EXECUTION_PROOF',
        'reference_status':'CONSISTENT_WITH_RECORDED_COMPLETED_PHASES',
        'is_actual_final_execution_evidence':False,
        'final_full_replays_status':'NOT_RUN_AT_REFERENCE_CREATION; OBSERVE_ORIGINAL_AND_FRESH_FINAL_ZIP_SEPARATELY_AFTER_FREEZE',
        'new_study_publication_status':'SCIENTIFIC_PHASE_RECORDS_COMPLETE; NOT_YET_PUBLISHED_TO_GITHUB',
        'scientific_constructions_by_report_builder':0,'box_interval_evaluations_by_report_builder':0,
        'source_publication':{'pr':integ['source_pr'],'commit':integ['source_commit']},
        'source_files_preserved':369,'initial_plan_sealed_files':395,
        'counts':{'cases':32,'polynomial_coefficient_cells':86,'independent_identity_cell_occurrences':94,
                  'polynomial_evaluations_per_implementation':64,'monomial_records_per_implementation':128,
                  'power_step_records_per_implementation':128,'interval_field_occurrences':960,
                  'endpoint_occurrences':1920,'differences':0},
        'scientific_summary':integ['summary'],
        'stationary_conclusions':{'delta45':'ZERO_ON_ALL_32_STATIONARY_SETS',
             'inherited_fixed_minor':'ZERO_ON_ALL_32_STATIONARY_SETS',
             'inherited_R':'ZERO_ON_SAME_STATIONARY_SETS_BY_INHERITED_IDENTITY',
             'full_matrix_rank':'OPEN_ALL_32','weight_equality_w4_w5':'NOT_TESTED'},
        'observed_first_runs':[{'label':label,'record':path,'exit_code':records[path]['exit_code'],
             'start_utc':records[path]['start_utc'],'finish_utc':records[path]['finish_utc'],
             'elapsed_seconds':records[path]['elapsed_seconds'],'timed_out':records[path]['timed_out']}
             for label,path in PROCESSES],
        'input_hashes':{path:sha((ROOT/path).read_bytes()) for path in records},
        'physical_status':{'P3':'HOLD','pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
            'physical_boundary_impulse':'NOT_DERIVED','physical_material_transfer':'NOT_DERIVED',
            'retarded_dynamics':'NOT_DERIVED','common_physical_initial_preparation':'NOT_PROVED',
            'common_image_overlap':'NOT_PROVED'},
        'next_contract_status':'NEXT_CONTRACT_NOT_RUN',
        'next_contract_scope':'Complete original C matrix under the proved stationary relation y4=y5; no weight-equality assumption.',
        'limits':['K/E bounds are enclosures; no additional exact-image-set study.',
                  'Internal independent implementations; no external replication, review or proof assistant.',
                  'Internal timestamps are not external preregistration.',
                  'Report and reference preserve their pre-final-replay creation stage; later actual observations stay external.']}


def render_html(records):
    symbols=records['Symbolregister.json'];g=records['Integrationsregister.json']
    k25=display_k(symbols['families']['N25']);k26=display_k(symbols['families']['N26'])
    require(k25==k26,'stored displayed K expressions differ')
    table=[];details=[]
    for name in CASE_ORDER:
        c=g['cases'][name]
        table.append('<tr><th scope="row"><a href="#exact-'+name+'">'+name+'</a></th><td class="numeric">'+escape(shown_interval(c['K_interval']))+'</td><td class="numeric">[0; 0]</td><td>δ45 = 0</td><td>0 auf Σ</td><td><span class="status">OPEN</span></td></tr>')
        details.append('<details id="exact-'+name+'"><summary>'+name+' <span class="tag">· exakte rationale K/E-Grenzen</span></summary><div class="exactgrid">'+''.join('<div><h3>'+key+'-Intervall</h3><p>Untere Grenze</p><code class="exact">'+escape(c[key+'_interval'][0])+'</code><p>Obere Grenze</p><code class="exact">'+escape(c[key+'_interval'][1])+'</code></div>' for key in ('K','E'))+'</div><p>SHA-256 des unveränderten ursprünglichen <code>final_state</code></p><code class="exact">'+escape(c['source_final_state_sha256'])+'</code><p>Stationär: δ45 = 0, bisheriger fester Minor = 0, altes R = 0 als logischer Folgeschluss. Gesamtrang <strong>OPEN</strong>; w4 = w5 nicht untersucht.</p></details>')
    firstrows=''.join('<tr><th scope="row"><a href="'+p+'">'+label+'</a></th><td>'+zurich_time(records[p]['start_utc'])+'</td><td>'+zurich_time(records[p]['finish_utc'])+'</td><td class="numeric">'+format(Decimal(str(records[p]['elapsed_seconds'])),'.6f')+' s</td><td>0 · kein Timeout</td></tr>' for label,p in PROCESSES)
    sealrows=''.join('<tr><th scope="row"><a href="'+p+'">'+label+'</a></th><td>'+zurich_time(records[p]['sealed_utc'])+'</td><td>'+str(len(records[p]['files']))+'</td></tr>' for label,p in SEALS)
    stageitems=''.join('<li>'+escape(t)+'.</li>' for t in STAGES)
    return '''<!doctype html>
<html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="CST-DUST: ursprüngliche Dichtegleichungen erzwingen y4=y5 auf 32 zertifizierten stationären Lösungsmengen. Fester Minor null; vollständiger Rang und P3 bleiben offen."><title>CST-DUST · Dichtegleichungen und stationäre Gleichheit · 9. Dezember 2026</title><style>'''+CSS+'''</style></head><body><a class="skip" href="#ergebnis">Zum Ergebnis</a><main>
<header><div class="eyebrow">CST-DUST · native_dichtegleichungen_delta45_v0_1 · 9. Dezember 2026</div><h1>Die stationären Lösungen erzwingen y<sub>4</sub> = y<sub>5</sub>.</h1>
<p class="lead">Die ursprünglichen Dichtegleichungen entscheiden die bisher offene Differenz auf allen <strong>32 unveränderten Archivfällen</strong>: Der neue Rest ist exakt das Nullpolynom; sein Koeffizient K ist auf jeder vollständigen Box strikt negativ. Daher gilt an allen zugehörigen stationären Lösungen <strong>δ45 = y<sub>4</sub> − y<sub>5</sub> = 0</strong>.</p>
<p>Der bisherige feste Minor verschwindet dort. Der Rang der vollständigen Matrix bleibt <span class="status">32 × OPEN</span>. <strong>P3 bleibt HOLD.</strong> Die Gleichheit der Gewichte w4 und w5 wurde nicht untersucht.</p></header>
<nav aria-label="Berichtsabschnitte"><a href="#ergebnis">Ergebnis</a><a href="#identitaet">Identität und Beweis</a><a href="#rest">Alter Rest und Rang</a><a href="#quellen">Feste Quellen</a><a href="#faelle">32 exakte Fälle</a><a href="#gegenrechnung">Gegenrechnung</a><a href="#siegel">Siegel und Erstläufe</a><a href="#weiter">Nächster Auftrag</a><a href="#reproduktion">Reproduktion</a><a href="#belege">Belege</a></nav>

<section id="ergebnis"><h2>1. Welche Frage jetzt entschieden ist</h2>
<div class="cards"><div class="card"><strong>32 / 32</strong><span>stationäre Delta-Nullschlüsse</span></div><div class="card"><strong>32 / 32</strong><span>K-Intervalle strikt negativ</span></div><div class="card"><strong>E ≡ 0</strong><span>in beiden Ordnungen exakt geprüft</span></div><div class="card"><strong>32 / 32</strong><span>bisherige feste Minoren stationär null</span></div><div class="card"><strong>86</strong><span>verglichene Polynomkoeffizientenzellen</span></div><div class="card"><strong>0</strong><span>Abweichungen zwischen Implementierungen</span></div></div>
<p>Die Faktorzeugen-Studie hatte gezeigt, dass allein y4−y5 die Null in den festen Zeugenintervallen verursacht. Der anschliessende Flow-Test bewies H=A·δ45+R. Dort war A überall positiv, während der achtgliedrige Rest formal nicht verschwand und seine expandierten Intervalle null enthielten. Dieser frühere Test konnte δ45 an den stationären Lösungen nicht entscheiden.</p>
<p>Der jetzige Anschluss verwendet zwei weitere, bereits vorhandene ursprüngliche Gleichungszeilen. Ihre Differenz liefert eine neue exakte Identität ohne Rest. Zusammen mit der Nullfreiheit ihres Koeffizienten entscheidet sie δ45 auf den übernommenen stationären Lösungsmengen. Es wird keine zusätzliche Gleichung an das Modell angehängt und keine Zustandsbox verändert.</p>
<div class="finding"><strong>Das endliche mathematische Ergebnis:</strong> In jedem der 32 bezeichneten Archivfälle erzwingt die vorhandene Stationarität y4=y5. Dies erklärt das Verschwinden des bisher festgehaltenen Minors auf diesen Lösungen. Eine Aussage über den Gesamtrang benötigt weitere Information aus der vollständigen Matrix.</div>
</section>

<section id="identitaet"><h2>2. Die vollständige Identität und ihr Schluss</h2>
<p>D4 und D5 bezeichnen die ursprünglichen G-Zeilen <code>density_w4</code> und <code>density_w5</code>, in beiden Ordnungen die nullbasierten Indizes 0 und 1. Jede besitzt neun gespeicherte Terme. Die feste Kombination lautet Sρ=D4+D5 und Hρ=D4−D5. Die Rückidentitäten D4=(Sρ+Hρ)/2 und D5=(Sρ−Hρ)/2 erhalten beide ursprünglichen Gleichungen genau.</p>
<div class="formula"><strong>Hρ<sub>N</sub> = K<sub>N</sub> · (y<sub>4</sub> − y<sub>5</sub>) + E<sub>N</sub></strong><br>E<sub>N</sub> ist unabhängig von y<sub>4</sub>; E<sub>N</sub> = Hρ<sub>N</sub>|<sub>y4=y5</sub>.</div>
<p>Die vorgegebene monische Division in y4 ergibt in beiden Ordnungen dieselben vier benannten K-Terme. Die folgende Formel druckt ausschliesslich die gespeicherten Koeffizienten; ihre Reihenfolge dient der Lesbarkeit.</p>
<div class="formula"><strong>K<sub>25</sub> = K<sub>26</sub> = </strong>'''+k25+'''<br><strong>E<sub>25</sub> = E<sub>26</sub> ≡ 0</strong></div>
<p>Die leeren E-Termlisten sind ausdrücklich gespeichert und durch die vollständige Restidentität sowie die unabhängige Restsubstitution geprüft. Ihr Nullstatus ist kein gerundeter Kleinstwert. Die Hauptrechnung verwendet die vorab festgelegte Monomregel; die getrennte Fraction-Implementierung eine eigene monische Langdivision.</p>
<p>Sei Σ die ursprüngliche stationäre Lösungsmenge in einer Archivbox B. Auf Σ gelten D4=D5=0 und damit Hρ=0. Die gespeicherten Einschliessungen beweisen K&lt;0 auf ganz B. Aus 0=K·δ45 folgt deshalb δ45=0 auf Σ. Dieser Schluss benötigt keine Intervalldivision und keine nachträgliche Kontraktion. K/E-Bereiche werden als gültige Einschliessungen verwendet; ein zusätzlicher Versuch über exakte Ganzboxbilder wurde nicht ausgeführt.</p>
</section>

<section id="rest"><h2>3. Was für den alten Rest und den Rang folgt</h2>
<p>Auf derselben stationären Lösungsmenge gilt auch die übernommene Flow-Identität H=A·δ45+R mit H=0. Der neue Delta-Nullschluss liefert dort daher <strong>R=0 als logische Konsequenz</strong>. Die alte Identität wird dabei nicht neu berechnet; ihre bereits geprüften Voraussetzungen und die ursprünglichen Zustands-Hashes werden übernommen.</p>
<p>Das alte R bleibt als formales Polynom nichtverschwindend und besitzt weiterhin acht Terme je Ordnung. Seine ursprünglichen expandierten Boxintervalle bleiben unverändert echt nullhaltig. Es gibt weder eine neue R-Intervallbewertung noch die Einsetzung y4=y5 in eine Zustandsbox. Stationäre Zusatzbeziehungen können innerhalb einer vollständigen kartesischen Box gelten, ohne dort für jeden Punkt zu gelten.</p>
<div class="note"><strong>Die Reichweite bleibt begrenzt:</strong> Der feste Minor ist stationär null. Daraus folgt kein Rangabfall der vollständigen C-Matrix. Andere Minoren könnten weiterhin Rang sechs zeigen. Ebenso folgt aus diesem Auftrag weder w4=w5 noch eine physikalische Austausch-Symmetrie, eine gemeinsame physikalische Präparation oder eine Kalibrierung der Modelluhren als Eigenzeiten.</div>
<p>Die zuvor übernommenen Existenz- und M-Regularitätszertifikate bleiben getrennte Voraussetzungen. Der Gesamtrang wird für keinen der 32 Fälle numerisch festgelegt. Die bestehende generische Rangsechs-Aussage und die jetzige Aussage über einen festen Minor auf speziellen stationären Lösungsmengen widersprechen sich nicht.</p>
</section>

<section id="quellen"><h2>4. Unveränderte Quellen und Auswahl</h2>
<p>Die Fälle sind genau N25/N26 × heavy/light × m=20,…,27. Alle ursprünglichen <code>final_state</code>-Boxen, gehaltenen Intervalle, Slotabbildungen und Nullgewichte w15, w17, w20, w22 bleiben erhalten. Die vollen aktiven Variablenlisten enthalten 46 beziehungsweise 48 Namen; jeder Monomdatensatz speichert sämtliche Exponenten. Beide Quelllabelregister, die G-Dimensionen und neun Terme je ausgewählter Zeile werden geprüft. Alle abgeleiteten Polynome sind pbar-frei.</p>
<p>Die vollständige Vorstudie mit <strong>369 unveränderten Dateien</strong> liegt unter <code>quellen/delta45/</code>. Ihre Veröffentlichung ist <a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/471">PR #471</a>, auf <code>main</code> zusammengeführt mit Commit <a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/bf51cabad93f304cd58778ef061b40206838c30c"><code>bf51cabad93f304cd58778ef061b40206838c30c</code></a>. Diese Herkunft belegt die Vorstudie; die Veröffentlichung der neuen Studie ist separat zu dokumentieren.</p>
<p>Es werden keine Alternativzeilen, neuen Wurzeln, Parameterpunkte, Mittelpunkte, Teilboxen, Intervallschnitte, veränderten Nullgewichte oder weiteren Faktorisierungen gesucht. Die ursprüngliche Wahl entscheidet die wissenschaftliche Reichweite.</p>
</section>

<section id="faelle"><h2>5. Alle 32 unveränderten Fälle</h2>
<p>Die Tabelle rundet ausschliesslich bereits gespeicherte Endpunkte für die Anzeige. Sie ersetzt keinen rationalen Nachweis. Jeder verlinkte Fall führt zu einem aufklappbaren Abschnitt mit unveränderten exakten K/E-Grenzen und dem Hash seiner ursprünglichen Zustandsbox. Das E-Intervall [0,0] hat eine leere Monomspur und zählt dennoch als vorgesehene Bewertung.</p>
<div class="tablewrap"><table class="results"><caption>Gespeicherte K/E-Einschliessungen; K-Dezimalwerte nur zur Orientierung</caption><thead><tr><th>Fall</th><th>K(B), ungefähr</th><th>E(B)</th><th>Stationär</th><th>Fester Minor</th><th>Gesamtrang</th></tr></thead><tbody>'''+''.join(table)+'''</tbody></table></div>
'''+''.join(details)+'''
</section>

<section id="gegenrechnung"><h2>6. Gegenrechnung und vollständige Zähler</h2>
<p>Die unabhängige Implementierung verwendet die Python-Standardbibliothek mit exakten <code>Fraction</code>-Zahlen und importiert keinen Hauptrechenkern. Beide Implementierungen lesen dieselben unveränderten Quellen, erzeugen aber getrennte Ergebnisse vor ihrem Vergleich. Die sechs Identitäten prüfen Summe, Differenz, beide Rückidentitäten, die monische Restidentität und die Restsubstitution. Quellen- und Restfreiheitsbedingungen werden gesondert geprüft.</p>
<div class="tablewrap"><table><thead><tr><th>Geprüfter Umfang</th><th>Anzahl</th></tr></thead><tbody><tr><td>Gemeinsame nichtverschwindende Koeffizientenzellen der sechs Polynome</td><td>86</td></tr><tr><td>Unabhängige Identitätszell-Vorkommen</td><td>94</td></tr><tr><td>K/E-Polynomintervallbewertungen je Implementierung</td><td>64</td></tr><tr><td>Monomdatensätze / Variablenpotenzschritte je Implementierung</td><td>128 / 128</td></tr><tr><td>Vergleichene Intervallfelder / Endpunktvorkommen</td><td>960 / 1920</td></tr><tr><td>Abweichungen</td><td>0</td></tr></tbody></table></div>
<p>Die beiden Koeffizientenzähler messen unterschiedliche Dinge: 86 Zellen gehören zu den sechs Ergebnislisten beider Ordnungen, 94 Vorkommen zu den unabhängigen Identitätsprüfungen. Auch Feld- und Endpunktvorkommen enthalten Wiederholungen in den Rechenspuren. Keiner dieser Zähler bezeichnet zusätzliche wissenschaftliche Fälle.</p>
<p>Das Budget beträgt 240 Sekunden je Ordnung und 200000 Monome je explizitem Ergebnis-Dictionary. Haupt- und Gegenrechnung beobachten jeweils maximal 13 Einträge. Die Überwachung zählt nach jedem Monombeitrag, behauptet aber keinen allocatorweiten Speicherhöchstwert. Synthetische Positiv- und Negativkontrollen prüfen unter anderem Nullpolynome, gerade Potenzen nullhaltiger Intervalle und ungültige Schlussregeln.</p>
</section>

<section id="siegel"><h2>7. Vorabsiegel und tatsächlich beobachtete Erstläufe</h2>
<p>Das Plansiegel bindet <strong>395 Dateien vor dem ersten wissenschaftlichen Lauf</strong>. Die vorhandenen vier Siegel belegen die gestufte Bindung von Codes, getrennten Ergebnissen und Identitätsprüfungen. Der <a href="audit_quellen/Phasenabschluss.md">Phasenabschlussaudit</a> kontrolliert Hashes, Zeitfolge und tatsächliche Prozessbelege. Die historischen 395 Dateien bleiben unverändert.</p>
<div class="tablewrap"><table><caption>Siegel am 9. Dezember 2026 · Europe/Zurich (UTC+1)</caption><thead><tr><th>Siegel</th><th>Uhrzeit</th><th>Gebundene Dateien</th></tr></thead><tbody>'''+sealrows+'''</tbody></table></div>
<div class="tablewrap"><table><caption>Sechs tatsächliche Erstläufe · lokale Uhrzeit Europe/Zurich</caption><thead><tr><th>Original-Prozessrecord</th><th>Start</th><th>Ende</th><th>Beobachtete Dauer</th><th>Exit</th></tr></thead><tbody>'''+firstrows+'''</tbody></table></div>
<p>Alle sechs Prozesse endeten erfolgreich. Der <a href="audit_unabhaengig/NACHAUDIT.md">unabhängige Ergebnis-Nachaudit</a> prüft ausschliesslich gespeicherte Records und alle logischen Übergänge; die <a href="audit_theorie/HERLEITUNG.md">Theorieherleitung</a> begründet deren Reichweite. Interne Zeitstempel sind keine externe Präregistrierung. Die internen Gegenrechnungen sind keine externe Replikation, kein externer Review und keine formale Beweisassistenz.</p>
</section>

<section id="weiter"><h2>8. Nächster Auftrag und physikalische Grenze</h2>
<p>Der <a href="Anschlussvertrag.md">nächste begrenzte Vertrag</a> richtet sich unmittelbar auf die vollständige ursprüngliche Matrix C unter der bereits bewiesenen stationären Relation y4=y5. Er muss klären, welche Rangaussage die gesamte Matrix in diesem Sektor erlaubt. Eine Gleichheit der Gewichte wird dabei nicht vorweggenommen. Der Vertrag steht auf <strong>NEXT_CONTRACT_NOT_RUN</strong>; keine seiner Untersuchungen wurde diesem Abschluss nachträglich zugerechnet.</p>
<p>Die jetzige Aussage betrifft vorhandene mathematische Stationaritätsrelationen. Sie ergänzt weder Wirkungsterme noch Randgleichungen, Materiequellen, Dynamikregeln oder eine physikalische Anfangspräparation und zählt keine physikalischen oder eichreduzierten Freiheitsgrade.</p>
<div class="note"><strong>P3 HOLD.</strong> Acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung NOT_PROVED.</div>
</section>

<section id="reproduktion"><h2>9. Reproduktion und noch getrennt zu beobachtender Abschluss</h2>
<p>Die <a href="Validierung.json">interne Validierungsreferenz</a> fasst die gespeicherten Phasen deterministisch zusammen. Sie ist ausdrücklich <strong>kein tatsächlicher Nachweis der abschliessenden Gesamtreplays</strong>. Diese sind beim Erstellen dieses Berichts noch nicht ausgeführt. Nach dem Einfrieren des finalen Pakets werden Original und frisch aus dem finalen ZIP extrahierte Kopie separat beobachtet; ihre späteren Prozessbelege bleiben ausserhalb der geprüften Eingaben.</p>
<p>Die <a href="Laufumgebung.json">neue Laufumgebung</a> dokumentiert Python 3.12.16 und die Fraction-Rechnung mit Standardbibliotheken. Der vollständige Replay umfasst zusätzlich die Vorstudien und benötigt deren Abhängigkeiten: SymPy 1.14.0 und mpmath 1.3.0 sind in der <a href="quellen/delta45/Laufumgebung.json">übernommenen Laufumgebung</a> ausgewiesen. Beide Umgebungsnachweise bleiben unverändert. Im entpackten Studienverzeichnis:</p>
<pre><code>python -B alles_pruefen.py</code></pre>
<p>Der lesende Prüfer umfasst zwölf Stufen:</p><ol>'''+stageitems+'''</ol>
<p>Dateimitgliedschaft, Bytes, Änderungszeiten und Modi müssen vor und nach dem Replay übereinstimmen. Assertions bleiben aktiv; <code>python -O</code> ist nicht unterstützt. Der Bericht und seine Referenz führen selbst keine wissenschaftliche Rechnung aus. Ihr <code>--check</code>-Modus vergleicht alle drei Ausgaben bytegenau und prüft lokale Verweise.</p>
<pre><code>python -B bericht_bauen.py --check
python -B paket_bauen.py --output ../CST_DUST_Dichtegleichungen_Reproduktion.zip</code></pre>
<p>Das Archivziel muss neu sein und ausserhalb des Studienverzeichnisses liegen. Der deterministische Archivbau prüft enthaltene Bytes und Manifest; er ersetzt keinen beobachteten wissenschaftlichen Gesamtreplay. Historische Vorbehalte im eingefrorenen Bericht werden durch spätere externe Ausführungsbelege ergänzt.</p>
</section>

<section id="belege"><h2>10. Direkte Belege</h2>
<ul class="links"><li><a href="Pruefplan.md">Vorab gebundener Prüfplan</a></li><li><a href="Planversiegelung.json">Plansiegel mit 395 Dateien</a></li><li><a href="Symbolregister.json">Hauptsymbolik und vollständige Polynomlisten</a></li><li><a href="audit_unabhaengig/Symbolregister.json">Unabhängige Symbolik und Identitätszellen</a></li><li><a href="Symbolvergleich.json">Vollständiger Symbolvergleich</a></li><li><a href="Intervallregister.json">Hauptintervalle mit allen Spuren</a></li><li><a href="audit_unabhaengig/Intervallregister.json">Unabhängige Intervallspuren</a></li><li><a href="Integrationsregister.json">32 Schlussentscheidungen und geerbte Voraussetzungen</a></li><li><a href="audit_unabhaengig/NACHAUDIT.json">Maschinenlesbarer Ergebnis-Nachaudit</a></li><li><a href="audit_theorie/NACHAUDIT.json">Theoretischer Ergebnis-Nachaudit</a></li><li><a href="audit_quellen/Phasenabschluss.json">Phasenabschluss mit Siegel- und Laufprüfung</a></li><li><a href="quellen/delta45/README.md">Unveränderte vollständige Vorstudie</a></li><li><a href="Anschlussvertrag.md">Noch nicht ausgeführter Gesamt-C-Vertrag</a></li><li><a href="Validierung.json">Deterministische interne Referenz</a></li><li><a href="alles_pruefen.py">Vollständiger lesender Prüfer</a></li><li><a href="README.md">Kompakte Paketübersicht</a></li></ul>
</section>
<footer>Studienstand: 9. Dezember 2026, Europe/Zurich. Offline lesbar ohne externe Schriftarten oder Skripte. Angezeigte Dezimalwerte sind ausschliesslich Darstellungsrundungen archivierter Endpunkte. Die tatsächlichen finalen Gesamtreplays und die Veröffentlichung der neuen Studie werden separat dokumentiert.</footer></main></body></html>
'''


def render_readme():
    return '''# CST-DUST: Dichtegleichungen und stationäre Gleichheit

**Die ursprünglichen Dichtegleichungen erzwingen y4=y5 auf allen 32
übernommenen stationären Lösungsmengen. Der bisherige feste Minor ist dort
null; der Rang der vollständigen Matrix bleibt OPEN. P3 bleibt HOLD.**

Der vollständige [deutsche HTML-Bericht](CST_DUST_Dichtegleichungen_und_Stationaere_Gleichheit.html)
ist offline auf Tablet und Desktop lesbar und enthält die Identität,
alle 32 exakten K/E-Einschliessungen, Quellen, Siegel und Erstlaufbelege.

## Exaktes Ergebnis

Aus den ursprünglichen G-Zeilen `density_w4` und `density_w5`, Indizes 0/1
in beiden Ordnungen, entstehen Sρ=D4+D5 und Hρ=D4−D5. Die vorgeschriebene
monische Division und die unabhängige Langdivision beweisen exakt:

```
Hrho_N = K_N (y4-y5) + E_N,
K_25 = K_26 = 16 y0 - 32 y1 + 18 y2 - 2 y3,
E_25 = E_26 = 0 als Polynome.
```

Alle 32 K-Intervalle sind strikt negativ. Alle E-Intervalle sind [0,0]
mit leerer Spur und zählen als vorgeschriebene Bewertungen. Stationär
gilt Hρ=0; deshalb folgt δ45=0 in allen Fällen. Aus der alten, auf
derselben stationären Menge geltenden Flow-Identität H=Aδ45+R=0 folgt
logisch auch R=0. Das alte R bleibt als formales Achtterm-Polynom
nichtverschwindend, und seine ursprünglichen Intervalle bleiben unverändert.

Ein stationärer Nullminor beweist keinen Gesamtrangabfall. Die vollständige
C-Matrix und Dq u erhalten hier keinen exakten Rang. Eine Gleichheit
w4=w5 wurde nicht untersucht. Modelluhren werden nicht als physikalische
Eigenzeiten kalibriert. Die K/E-Intervalle bleiben Einschliessungen;
ein zusätzlicher Nachweis ihrer exakten Ganzboxbilder ist nicht vorgesehen.

## Unveränderte Quellen und Auswahl

Genau N25/N26 × heavy/light × m=20,…,27; vollständige ursprüngliche
`final_state`-Boxen, Heldaten, Slots und Nullgewichte w15,w17,w20,w22.
Beide Quellzeilen besitzen neun Terme; die vollen aktiven Listen enthalten
46 beziehungsweise 48 Variablen. Alle beteiligten Polynome sind pbar-frei.

Die vollständigen 369 Dateien der Vorstudie liegen unter `quellen/delta45/`.
Quelle ist der auf main zusammengeführte
[PR #471](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/471),
Commit [bf51cabad93f304cd58778ef061b40206838c30c](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/bf51cabad93f304cd58778ef061b40206838c30c).
Die Veröffentlichung der neuen Studie ist gesondert zu belegen.

## Gegenrechnung und Ausführungsstatus

| Umfang | Ergebnis |
| --- | ---: |
| Verglichene nichtverschwindende Polynomkoeffizientenzellen | 86 |
| Unabhängige Identitätszell-Vorkommen | 94 |
| K/E-Polynomintervallbewertungen je Implementierung | 64 |
| Monomdatensätze / Potenzschritte je Implementierung | 128 / 128 |
| Vergleichene Intervallfelder / Endpunktvorkommen | 960 / 1920 |
| Abweichungen | 0 |
| Stationäre Delta-Nullschlüsse / feste Minor-Nullschlüsse | 32 / 32 |
| Gesamtrangstatus | 32 OPEN |

Die Zähler enthalten Rechenspuren und bezeichnen keine zusätzlichen Fälle.
Das Plansiegel bindet 395 Dateien vor der ersten wissenschaftlichen
Konstruktion. Vier gestufte Siegel und sechs tatsächliche Erstprozesse
sind geprüft. Haupt- und Gegenarithmetik beobachten jeweils maximal
13 Monome pro explizitem Ergebnis-Dictionary bei Budget 200000 und
240 Sekunden je Ordnung; dies ist kein allocatorweiter Speicherbeweis.
Die Gegenimplementation verwendet eigene Standardbibliotheksarithmetik.
Interne Zeitstempel sind keine externe Präregistrierung; externe
Replikation, Review oder formale Beweisassistenz werden nicht behauptet.

Die [interne Validierungsreferenz](Validierung.json) ist eine deterministische
Zusammenfassung gespeicherter Phasen, **kein tatsächlicher finaler
Ausführungsnachweis**. Die beiden abschliessenden Gesamtreplays sind zum
Zeitpunkt dieser Referenzerstellung noch nicht ausgeführt. Ihre spätere
Beobachtung am Originalpaket und an einer frisch aus dem finalen ZIP
extrahierten Kopie wird nach dem Einfrieren separat dokumentiert.

## Reproduktion

Die [neue Laufumgebung](Laufumgebung.json) dokumentiert Python 3.12.16
und die Fraction-Rechnung mit Standardbibliotheken. Der vollständige
Replay benötigt ausserdem die Abhängigkeiten der Vorstudien: SymPy 1.14.0
und mpmath 1.3.0 stehen in der
[übernommenen Laufumgebung](quellen/delta45/Laufumgebung.json).
Beide Nachweise bleiben unverändert. Im entpackten Studienverzeichnis:

```bash
python -B alles_pruefen.py
```

Der lesende Prüfer umfasst zwölf Stufen einschliesslich vollständiger
Vorstudie, synthetischer Kontrollen, beider Symbol- und Intervallreplays,
Vollvergleiche, Schlussregeln und deterministischer Berichtsreproduktion.
Mitgliedschaft, Bytes, Änderungszeiten und Dateimodi müssen unverändert
bleiben. Assertions müssen aktiv sein; `python -O` ist nicht unterstützt.

```bash
python -B bericht_bauen.py --check
python -B paket_bauen.py --output ../CST_DUST_Dichtegleichungen_Reproduktion.zip
```

Das Archivziel muss neu und ausserhalb des Studienverzeichnisses sein.
Der Archivbau ersetzt keinen tatsächlichen Gesamtreplay. Der Berichtsprüfer
vergleicht HTML, README und interne Referenz bytegenau und prüft lokale
Links, ohne neue wissenschaftliche Konstruktion oder Boxbewertung.

## Direkte Belege und Anschluss

- [Prüfplan](Pruefplan.md) und [Plansiegel](Planversiegelung.json).
- [Hauptsymbolik](Symbolregister.json), [unabhängige Symbolik](audit_unabhaengig/Symbolregister.json), [Koeffizientenvergleich](Symbolvergleich.json).
- [Hauptintervalle](Intervallregister.json), [unabhängige Intervalle](audit_unabhaengig/Intervallregister.json), [Integrationsregister](Integrationsregister.json).
- [Theorieherleitung](audit_theorie/HERLEITUNG.md), [Ergebnis-Nachaudit](audit_unabhaengig/NACHAUDIT.md), [Phasenabschlussaudit](audit_quellen/Phasenabschluss.md).

Der [nächste feste Vertrag](Anschlussvertrag.md) betrifft direkt die
vollständige ursprüngliche C-Matrix unter der bereits bewiesenen
stationären Relation y4=y5. Er steht auf NEXT_CONTRACT_NOT_RUN;
eine Gleichheit der Gewichte wird nicht vorweggenommen.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben NOT_PROVED.
'''


class Links(HTMLParser):
    def __init__(self):
        super().__init__();self.links=[];self.ids=set()
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if 'id' in attrs:
            require(attrs['id'] not in self.ids,'duplicate report anchor');self.ids.add(attrs['id'])
        if tag=='a' and 'href' in attrs:self.links.append(attrs['href'])
        require(tag not in ('script','iframe'),'offline report contains executable embed')


def check_links(html,readme):
    p=Links();p.feed(html);p.close()
    hrefs=p.links+re.findall(r'\[[^\]]+\]\(([^)]+)\)',readme)
    local=external=0;generated={HTML_NAME,README_NAME,REFERENCE_NAME}
    for href in hrefs:
        u=urlsplit(href)
        if u.scheme or u.netloc:
            require(u.scheme=='https','unsupported external scheme');external+=1;continue
        path=unquote(u.path)
        require(not Path(path).is_absolute() and '..' not in Path(path).parts and not u.query,'unsafe local link')
        if not path or path==HTML_NAME:
            if u.fragment:require(unquote(u.fragment) in p.ids,'missing report anchor: '+href)
        else:
            require(path in generated or (ROOT/path).is_file(),'missing local report link: '+href)
            require(not u.fragment,'unsupported document fragment')
        local+=1
    require(len([x for x in p.ids if x.startswith('exact-')])==32,'missing exact case sections')
    return {'local_links_and_anchors':local,'external_links':external,'exact_case_sections':32}


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true');args=parser.parse_args()
    records=load_records();html=render_html(records);readme=render_readme();reference=render_reference(records)
    links=check_links(html,readme)
    outputs={HTML_NAME:html.encode('utf-8'),README_NAME:readme.encode('utf-8'),
             REFERENCE_NAME:(json.dumps(reference,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf-8')}
    if args.check:
        for name,payload in outputs.items():require((ROOT/name).read_bytes()==payload,'stored output differs: '+name)
    else:
        require(all(not (ROOT/name).exists() for name in outputs),'refuse to overwrite report output')
        for name,payload in outputs.items():
            with (ROOT/name).open('xb') as f:f.write(payload)
    print(json.dumps({'execution_status':'PASS','check':args.check,'new_scientific_computations':0,
          'outputs':{n:{'sha256':sha(b),'bytes':len(b)} for n,b in outputs.items()},'link_checks':links},sort_keys=True,ensure_ascii=False))


if __name__=='__main__':main()

