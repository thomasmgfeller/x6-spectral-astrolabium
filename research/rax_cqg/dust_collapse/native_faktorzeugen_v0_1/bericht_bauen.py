"""Deterministic German report from already recorded exact factor results.

No scientific polynomial evaluation, root search or new witness selection.
Decimal numbers are display approximations; exact endpoints remain available.
"""
from __future__ import annotations
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit, unquote

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
NAME = 'CST_DUST_Faktorzeugen.html'


def read(name):
    return json.loads((ROOT / name).read_bytes())


def digest(name):
    return sha256((ROOT / name).read_bytes()).hexdigest()


def dec(value, digits=7, percent=False):
    f = Fraction(value)
    with localcontext() as context:
        context.prec = 45
        d = Decimal(f.numerator) / Decimal(f.denominator)
        return format(100*d, '.3f')+' %' if percent else format(d, f'.{digits}E')


def interval(values):
    return '[' + '; '.join(dec(v) for v in values) + ']'


def link(path, label):
    return '<a href="'+escape(path, quote=True)+'">'+escape(label)+'</a>'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []
        self.ids = set()
        self.external_assets = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'href' in a:
            self.hrefs.append(a['href'])
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if tag in ('script', 'iframe', 'img', 'link'):
            self.external_assets.append((tag, a))


def build():
    factor = read('Faktorisierungsregister.json')
    result = read('Faktor_Intervallregister.json')
    compare = read('audit_unabhaengig/Vergleichsregister.json')
    post = read('audit_unabhaengig/Nachauditregister.json')
    theory = read('audit_theorie/Theorieregister.json')
    integrated = read('Integrationsregister.json')
    for record in (factor, result, compare, post, theory, integrated):
        assert record['execution_status'] == 'PASS'
    assert result['summary']['same_prescribed_cases'] == 32
    assert result['summary']['rank_status_counts'] == {'OPEN': 32}
    assert post['summary']['cases_with_f4_as_unique_zero_containing_factor'] == 32
    assert theory['summary']['exact_cartesian_range_cases'] == 32
    assert factor['families']['N25']['gamma'] == '-331776'
    assert factor['families']['N26']['gamma'] == '-1048576'
    assert all(f['multiplicity'] == 1 for n in factor['families'].values() for f in n['factors'])
    observed = read('audit_paket/Haupt_Erstlaufnachweise.json')
    for stage in observed['stages'].values():
        record = stage['record']
        assert record['execution_status'] == 'PASS' and record['exit_code'] == 0
        assert record['before_snapshot'] == record['after_snapshot']
        assert sha256(stage['stdout'].encode()).hexdigest() == record['stdout_sha256']
        assert sha256(stage['stderr'].encode()).hexdigest() == record['stderr_sha256']

    cases = result['cases']
    names = result['case_order']
    ratios = {}
    case_rows = []
    exact_rows = []
    for name in names:
        case = cases[name]
        new = list(map(Fraction, case['witness_interval']))
        old = list(map(Fraction, case['old_expanded_witness_interval']))
        assert old[0] <= new[0] <= 0 <= new[1] <= old[1] and new != old
        ratio = (new[1]-new[0])/(old[1]-old[0])
        ratios[name] = ratio
        zero = [f['id'] for f in case['factor_intervals']
                if Fraction(f['factor_interval'][0]) <= 0 <= Fraction(f['factor_interval'][1])]
        assert zero == ['f4']
        case_rows.append('<tr><th scope="row">'+escape(name)+'</th><td class="number">'+
                         escape(interval(case['witness_interval']))+'</td><td>'+dec(ratio, percent=True)+
                         '</td><td>f₄</td><td><span class="status">OPEN</span></td></tr>')
        exact_rows.append('<details><summary>'+escape(name)+' · exakte rationale Endpunkte</summary>'+
                          '<p>Untere Grenze</p><code class="long">'+escape(case['witness_interval'][0])+
                          '</code><p>Obere Grenze</p><code class="long">'+escape(case['witness_interval'][1])+
                          '</code><p>Breitenquotient neu / alt</p><code class="long">'+
                          escape(str(ratio))+'</code></details>')
    assert str(min(ratios.values())) == post['summary']['new_over_old_width_ratio_min_exact']
    assert str(max(ratios.values())) == post['summary']['new_over_old_width_ratio_max_exact']

    group_rows = []
    for N in (25, 26):
        for family in ('heavy', 'light'):
            selected = [f'N{N}_{family}_{m}' for m in range(20, 28)]
            group_rows.append('<tr><th scope="row">N'+str(N)+' / '+family+'</th><td>8</td><td>8 OPEN</td>'+
                              '<td>'+dec(min(ratios[n] for n in selected), percent=True)+' – '+
                              dec(max(ratios[n] for n in selected), percent=True)+'</td><td>8 × f₄</td></tr>')

    evidence_names = [
        ('Pruefplan.md', 'Vorab fixierter Ausführungsplan'),
        ('Planversiegelung.json', 'Code- und Plansiegel vor der Faktorisierung'),
        ('Faktorversiegelung.json', 'Faktoren- und Eingabensiegel vor den Intervallen'),
        ('Faktorisierungsregister.json', 'Kanonische Faktoren, Normalisierung und Hauptproduktbelege'),
        ('Faktor_Intervallregister.json', 'Alle exakten rationalen Intervalle und vollständigen Rechenspuren'),
        ('audit_unabhaengig/AUDIT.md', 'Unabhängige Gegenrechnung und vollständiger Vergleich'),
        ('audit_unabhaengig/Vergleichsregister.json', 'Maschinenlesbarer Vollvergleich'),
        ('audit_unabhaengig/Nachauditregister.json', 'Beschreibender Nachaudit der gespeicherten Endpunkte'),
        ('audit_theorie/HERLEITUNG.md', 'Vollständige mathematische Herleitung'),
        ('audit_theorie/Theorieregister.json', 'Getrennter Theorie-Ergebnisaudit'),
        ('Integrationsregister.json', 'Zusammengeführte Quellen- und Ergebnisprüfung'),
        ('audit_paket/Haupt_Erstlaufnachweise.json', 'Tatsächlich beobachtete erste Hauptläufe mit Originalprotokollen'),
        ('audit_paket/Audit_Erstlaufnachweise.json', 'Tatsächlich beobachtete erste Theorie- und Integrationsaudits'),
        ('audit_unabhaengig/Erstlaufnachweise.json', 'Tatsächlich beobachtete erste unabhängige Läufe'),
        ('Anschlussvertrag.md', 'Begrenzter nächster Auftrag: stationäre Uhrdifferenz δ₄₅, NOT_RUN'),
        ('README.md', 'Paketübersicht und Reproduktionsbefehle'),
        ('Quellen.json', 'Unverändertes Quelleninventar'),
        ('Laufumgebung.json', 'Festgelegte Softwareumgebung'),
    ]
    evidence = '\n'.join('<li>'+link(path, label)+'</li>' for path, label in evidence_names)
    factor_seconds = observed['stages']['first_factorization']['record']['elapsed_seconds']
    interval_seconds = observed['stages']['first_primary_intervals']['record']['elapsed_seconds']
    chronology = compare['chronology']['recorded_utc_times']
    time_rows = '\n'.join('<tr><th scope="row">'+escape(label)+'</th><td>'+escape(chronology[key])+ '</td></tr>'
        for key, label in [
            ('comparison_code_and_plan_seal','Vergleichscode und -plan versiegelt'),
            ('primary_factorization_first_seal','Erste Hauptfaktorisierung versiegelt'),
            ('independent_product_first_seal','Unabhängiger Produktbeleg versiegelt'),
            ('fixed_factor_seal','Faktoren und Intervalleingaben festgelegt'),
            ('primary_interval_first_seal','Erste Hauptintervalle versiegelt'),
            ('independent_interval_first_seal','Erste unabhängige Intervalle versiegelt')])

    body = '''<!doctype html>
<html lang="de-CH"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="CST-DUST: exakte Faktorisierung zweier fester Rangzeugen, 32 unveränderte Archivboxen, unabhängige Gegenrechnung und exakter kartesischer Wertebereich.">
<title>CST-DUST · Feste Faktorzeugen · 9. Dezember 2026</title>
<style>
:root{color-scheme:light;--ink:#172b35;--muted:#4d626a;--paper:#f4f7f8;--line:#cbd9df;--accent:#075b6b;--amber:#744910}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}
main{max-width:1120px;margin:auto;padding:36px 28px 72px}header{padding:24px 0;border-bottom:3px solid var(--accent)}
h1{font-size:clamp(2rem,5vw,3.2rem);line-height:1.13;margin:.35em 0}h2{font-size:1.65rem;line-height:1.25;margin-top:2.4em}h3{font-size:1.17rem;margin-top:1.5em}
p{max-width:88ch}a{color:var(--accent);text-underline-offset:.18em}nav{display:flex;flex-wrap:wrap;gap:12px 22px;margin:22px 0}
.eyebrow{color:var(--accent);font-weight:700;letter-spacing:.07em;font-size:.85rem;text-transform:uppercase}.lead{font-size:1.2rem;max-width:76ch}
.note,.finding{padding:18px 22px;background:#fff;border:1px solid var(--line);border-left:5px solid var(--accent);border-radius:5px;margin:22px 0}
.finding{background:#e8f2f4}.status{display:inline-block;color:var(--amber);background:#fff1d8;border-radius:4px;padding:1px 8px;font-weight:700}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:22px 0}.card{padding:14px 18px;background:#fff;border:1px solid var(--line);border-radius:6px}.card strong{display:block;font-size:1.5rem}.card small{color:var(--muted)}
.formula{padding:20px;background:#fff;border:1px solid var(--line);font-size:1.16rem;overflow-x:auto;line-height:1.9;font-family:Georgia,"Times New Roman",serif}
.tablewrap{overflow-x:auto;background:#fff;border:1px solid var(--line);border-radius:6px;margin:18px 0}table{border-collapse:collapse;width:100%;font-size:.94rem}th,td{padding:11px 13px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}thead{background:#e7eef1}tbody tr:last-child>*{border-bottom:0}th{font-weight:650}.number{font-variant-numeric:tabular-nums;white-space:nowrap;font-family:ui-monospace,monospace;font-size:.85em}
code,pre{font-family:ui-monospace,SFMono-Regular,Consolas,monospace}code{font-size:.88em}pre{padding:16px;background:#e8eef1;overflow-x:auto;border-radius:5px}.long{display:block;overflow-wrap:anywhere;white-space:normal;padding:10px;background:#f3f6f7}
details{border:1px solid var(--line);background:white;border-radius:5px;margin:9px 0;padding:12px 16px}summary{cursor:pointer;font-weight:650}details p{margin:12px 0 5px}.muted{color:var(--muted);font-size:.9rem}li{margin:6px 0}footer{margin-top:48px;border-top:1px solid var(--line);padding-top:20px;color:var(--muted);font-size:.88rem}
@media(max-width:650px){main{padding:18px 16px 42px}.cards{grid-template-columns:repeat(2,minmax(0,1fr))}th,td{padding:9px}.formula{font-size:1rem}.lead{font-size:1.1rem}}
@media print{body{background:white;font-size:11pt}main{max-width:none;padding:0}nav{display:none}a{color:inherit}.tablewrap{overflow:visible}details{break-inside:avoid}h2{break-after:avoid}.cards{break-inside:avoid}}
</style></head><body><main>
<header><div class="eyebrow">CST-DUST · native_faktorzeugen_v0_1 · 9. Dezember 2026</div>
<h1>Feste Faktorzeugen:<br>der genaue Engpass ist sichtbar.</h1>
<p class="lead">Der veröffentlichte Anschlussauftrag ist ausgeführt: zwei kanonische Faktorisierungen über ℚ, getrennte Produktbeweise und rationale Bewertungen auf denselben 32 Archivboxen. Alle 32 Rangprüfungen bleiben <span class="status">OPEN</span>.</p>
<p>Neu bewiesen ist mehr als eine engere Einschliessung: Die neuen Produktintervalle sind die <strong>exakten Wertebereiche dieses festen Minors auf jeder vollständigen kartesischen Box</strong>. In allen Fällen ist ausschliesslich der Faktor <strong>y₄ − y₅</strong> nullhaltig.</p></header>
<nav aria-label="Berichtsabschnitte"><a href="#ergebnis">Ergebnis</a><a href="#faktoren">Faktoren</a><a href="#beweis">Exakter Wertebereich</a><a href="#faelle">32 Fälle</a><a href="#pruefung">Prüfung</a><a href="#weiter">Nächster Auftrag</a><a href="#belege">Belege</a></nav>

<section id="ergebnis"><h2>1. Ergebnis und Reichweite</h2>
<div class="cards"><div class="card"><strong>2</strong><small>unveränderte Originalminoren</small></div><div class="card"><strong>6</strong><small>primitive lineare Faktoren je Minor</small></div><div class="card"><strong>32 / 32</strong><small>Rangstatus OPEN</small></div><div class="card"><strong>192</strong><small>Faktorbewertungen je Implementierung</small></div><div class="card"><strong>352</strong><small>Monombewertungen je Implementierung</small></div><div class="card"><strong>0</strong><small>Abweichungen im Vollvergleich</small></div></div>
<p>Der Test übernimmt N25 und N26, die Familien <code>heavy</code> und <code>light</code> sowie m = 20,…,27 unverändert. Die zwei 6×6-Minoren stammen aus C<sub>N</sub> = ∂G<sub>N</sub>/∂q mit q = (w₇,w₈,w₉,w₁₀,τ,W). Die Ableitungen werden vor der stationären Einsetzung gebildet. Die Matrix C besitzt sechs Spalten; ein nullfreier Minor würde daher Rang sechs beweisen. Dieser Nachweis gelingt hier in keinem Fall.</p>
<p>Alle 32 neuen Intervalle sind echte Teilmengen der bisher expandiert berechneten Intervalle. Ihre Breite beträgt ungefähr <strong>8,395 % bis 32,883 %</strong> der alten Breite. Die Null bleibt dennoch enthalten. Die Verbesserung und der einzelne nullhaltige Faktor werden nachträglich aus den gespeicherten Endpunkten beschrieben; es gab keinen Intervallschnitt und keine nachträgliche Auswahl eines günstigeren Zeugen.</p>
<div class="finding"><strong>Entscheidender Schluss:</strong> Eine andere algebraisch identische Darstellung desselben Minors kann auf derselben vollständigen Box keinen gültigen nullfreien Wertebereich liefern. Die Box enthält tatsächlich Zeugen-Nullpunkte. Ob darunter eine stationäre Lösung G<sub>N</sub> = 0 liegt, ist damit noch nicht entschieden.</div>
<div class="tablewrap"><table><thead><tr><th>Ordnung / Familie</th><th>Fälle</th><th>Rangstatus</th><th>Breite neu / alt, ungefähr</th><th>Nullhaltiger Faktor</th></tr></thead><tbody>@@GROUPS@@</tbody></table></div>
</section>

<section id="faktoren"><h2>2. Die vollständige Faktorisierung</h2>
<p>Beide ursprünglichen Polynome haben 32 Terme und Gesamtgrad sechs. Die kanonische Faktorisierung liefert dieselben sechs primitiven ganzzahligen Faktoren, jeweils mit Vielfachheit eins. Unterschiede zwischen den Ordnungen liegen hier nur im konstanten Vorfaktor.</p>
<div class="formula">F = (y₁₂ − y₉)(y₁₁ − y₈)(y₆ − y₇)(y₄ − y₅)(y₁₀ − y₁₄)W<br><strong>D₂₅ = −331776 · F</strong><br><strong>D₂₆ = −1048576 · F</strong></div>
<div class="tablewrap"><table><thead><tr><th>Faktor</th><th>Polynom</th><th>Vielfachheit</th><th>Nullhaltige Intervalle</th></tr></thead><tbody>
<tr><th>f₁</th><td>y₁₂ − y₉</td><td>1</td><td>0 / 32</td></tr><tr><th>f₂</th><td>y₁₁ − y₈</td><td>1</td><td>0 / 32</td></tr><tr><th>f₃</th><td>y₆ − y₇</td><td>1</td><td>0 / 32</td></tr><tr><th>f₄</th><td><strong>y₄ − y₅</strong></td><td>1</td><td><strong>32 / 32</strong></td></tr><tr><th>f₅</th><td>y₁₀ − y₁₄</td><td>1</td><td>0 / 32</td></tr><tr><th>f₆</th><td>W</td><td>1</td><td>0 / 32</td></tr></tbody></table></div>
<p>Das sind fünf Differenzen der Modell-Uhrkoordinaten und das Terminalgewicht W. Die Koordinaten werden dadurch nicht als physikalische Eigenzeiten ausgewiesen. In N25 ist τ = y₂₄ und W = w₂₄; in N26 ist τ = y₂₅ und W = w₂₅. Alle übrigen Indizes behalten ihre ursprüngliche Slotzuordnung.</p>
<p>Die Variablenfolge ist <code>W, y10, y11, y12, y14, y4, y5, y6, y7, y8, y9</code>. Vollständige Exponentenvektoren, positive Leitkoeffizienten und primitive ganzzahlige Normierung bestimmen die gespeicherte Faktorfolge. Alle Vorzeichen und Inhalte sind in γ enthalten. Die separate Fraction-Implementierung hat beide Produkte vollständig expandiert und <strong>alle 64 Koeffizientenzellen</strong> mit den Originalzeugen verglichen.</p>
<p>Jeder nichtkonstante Faktor hat Gesamtgrad eins. Da Gesamtgrade nichtverschwindender Polynome über ℚ unter Multiplikation additiv sind, kann keiner in zwei nichtkonstante Faktoren zerfallen. Die Irreduzibilität folgt deshalb unmittelbar, zusätzlich zum algorithmischen Faktorisierungsergebnis.</p>
<p>Bei rein formaler Identifikation der elf Argumentnamen gilt D₂₆ = (256/81)D₂₅. Die tatsächlichen stationären Boxen und Karten der beiden Ordnungen sind verschieden. Aus dieser Proportionalität folgt weder ein Zertifikat auf der jeweils anderen Box noch eine gemeinsame physikalische Präparation.</p>
</section>

<section id="beweis"><h2>3. Warum der neue Bereich exakt ist</h2>
<p>Allgemein können Intervallrechnungen durch mehrfach verwendete Variablen zu breite Ergebnisse liefern. Für die jetzt tatsächlich gefundenen Faktoren lässt sich dieses Problem auf der vollständigen kartesischen Box vollständig ausschliessen.</p>
<ol><li>Jede Differenz y<sub>i</sub> − y<sub>j</sub> nimmt auf ihren beiden unabhängigen Koordinatenintervallen genau das Intervall [untere(y<sub>i</sub>) − obere(y<sub>j</sub>), obere(y<sub>i</sub>) − untere(y<sub>j</sub>)] an. Der Faktor W hat genau sein ursprüngliches Koordinatenintervall als Bild.</li>
<li>Die sechs Faktoren verwenden paarweise getrennte Koordinaten. Die elf Variablennamen sind in jedem Fall elf unterschiedlichen Originalslots zugeordnet. Daher kann jede Kombination von Faktorwerten aus ihren sechs Intervallen gleichzeitig innerhalb der kartesischen Zustandsbox realisiert werden.</li>
<li>Das Produkt zweier reeller Intervalle hat genau die durch die vier Endpunktprodukte bestimmten Extremwerte. Sein Bild ist als stetiges Bild einer zusammenhängenden Menge selbst ein Intervall. Induktiv gilt das auch für alle sechs Faktoren und den konstanten Vorfaktor.</li></ol>
<div class="formula">D<sub>N</sub>(B) = [γ<sub>N</sub>, γ<sub>N</sub>] · I(f₁,B) · I(f₂,B) · I(f₃,B) · I(f₄,B) · I(f₅,B) · I(f₆,B)</div>
<p>Der getrennte Theorieaudit hat die Voraussetzungen anhand der bereits versiegelten Koeffizienten, Variablenabbildungen und Endpunkte für alle 32 Fälle geprüft. Das ist ein <strong>nach dem Ergebnis gewonnener mathematischer Schluss</strong>, keine zusätzliche vorab registrierte numerische Untersuchung.</p>
<p>Weil die anderen fünf Faktoren in jeder Box nullfrei sind, gilt für Punkte dieser Box sogar die Äquivalenz <strong>D<sub>N</sub>(x) = 0 genau dann, wenn y₄ = y₅</strong>. Der kartesische Bereich enthält null, also gibt es in jeder Box solche Zeugen-Nullpunkte. Die stationären Gleichungen können innerhalb derselben Box jedoch zusätzliche Abhängigkeiten erzwingen. Der jetzige Test beweist nicht, dass ein solcher Nullpunkt zugleich stationär ist.</p>
<p>Auch ein an einer stationären Lösung verschwindender einzelner Minor würde keinen gesamten Rangabfall beweisen: Ein anderer 6×6-Minor könnte dort ungleich null sein. Die bereits zertifizierte Regularität der anderen Matrix M<sub>N</sub> = ∂G<sub>N</sub>/∂u bleibt eine getrennte Aussage. Unter dieser Regularität gilt D<sub>q</sub>u = −M<sub>N</sub><sup>−1</sup>C<sub>N</sub> und damit Rang(D<sub>q</sub>u) = Rang(C<sub>N</sub>).</p>
</section>

<section id="faelle"><h2>4. Alle 32 unveränderten Fälle</h2>
<p>Die Zahlen in dieser Tabelle sind gerundete Darstellungswerte. Die Beweise verwenden ausschliesslich gekürzte rationale Brüche; sämtliche exakten Endpunkte folgen darunter und stehen mit allen Rechenspuren im Intervallregister. Die Breitenquote wird nur aus den schon gespeicherten Endpunkten berechnet.</p>
<div class="tablewrap"><table><thead><tr><th>Fall</th><th>Exakter Bereich, hier ungefähr dargestellt</th><th>Breite neu / alt</th><th>Nullhaltig</th><th>Rang</th></tr></thead><tbody>@@CASES@@</tbody></table></div>
<details><summary>Alle exakten rationalen Endpunkte und Breitenquotienten anzeigen</summary>@@EXACT@@</details>
</section>

<section id="pruefung"><h2>5. Was tatsächlich geprüft wurde</h2>
<h3>Quellen, feste Auswahl und unabhängige Implementierungen</h3>
<p>Grundlage ist der veröffentlichte Stand <a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/469">PR #469</a>, Commit <code>199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf</code>. Die 252 Dateien der Vorstudie wurden unverändert übernommen. Die Hashketten aller 32 vollständigen Zustände, die aktiven Variablenintervalle, gehaltenen Paare und Nullgewichte sind erhalten. Es wurden keine neuen Parameterpunkte, Wurzeln, Minoren, Teilboxen oder Bildschnitte eingeführt.</p>
<p>Die Hauptrechnung faktorisiert über ℚ mit SymPy 1.14.0. Die getrennte Produkt- und Intervallrechnung verwendet einen eigenen Kern auf Basis rationaler <code>Fraction</code>-Arithmetik und importiert keine wissenschaftliche Hauptimplementierung. Beide Intervallergebnisse wurden vor dem Vergleich separat erstversiegelt. Der Vollvergleich prüft 32 Endintervalle, 192 Faktorrecords, 352 Termrecords und 352 Variablenpotenzrecords. Über die vollständigen gespeicherten Spuren sind das <strong>3680 Intervallfeld-Vorkommen beziehungsweise 7360 Endpunktvorkommen</strong>, ohne Abweichung. Wiederholte Werte in den Spuren sind keine zusätzlichen wissenschaftlichen Fälle.</p>
<p>Die Unabhängigkeit betrifft getrennte interne Implementierungen und Audits auf gemeinsamen eingefrorenen Quellen. Externe Replikation, institutionelle Begutachtung oder eine Prüfung durch einen formalen Beweisassistenten wird nicht behauptet.</p>
<h3>Tatsächliche Erstläufe und interne Siegelreihenfolge</h3>
<p>Der extern aufgezeichnete erste Hauptprozess für beide Faktorisierungen dauerte @@FACTOR_SECONDS@@ Sekunden; der erste Hauptlauf für alle Faktorintervalle @@INTERVAL_SECONDS@@ Sekunden. Beide endeten mit Exit 0. Die unveränderten 268 damals gepinnten Quellen- und Plandateien wurden vor und nach jedem Lauf auf Mitgliedschaft, Bytes und Änderungszeiten geprüft. Die Originalprotokolle sind im Paket enthalten.</p>
<div class="tablewrap"><table><thead><tr><th>Beleg</th><th>Aufgezeichnete Zeit in UTC</th></tr></thead><tbody>@@TIMES@@</tbody></table></div>
<p>Diese Zeitstempel dokumentieren die interne Ausführungsfolge. Die unveränderte Sammlung ist keine externe, verblindete Präregistrierung. Der Codeaudit der endgültigen Monitorfassung wurde ehrlich als nach Erscheinen des Faktorregisters fertiggestellt gekennzeichnet; die wissenschaftlichen Inhalte wurden bei diesem statischen Codeaudit nicht gelesen.</p>
<h3>Ressourcenmonitor: präziser Geltungsbereich</h3>
<p>Vor dem ersten wissenschaftlichen Faktoraufruf wurde der Monitor ausschliesslich an synthetischen Beispielen angepasst. Die endgültige Fassung beobachtet Python-Polynomcontainer an Funktionsgrenzen und zusätzlich ausdrücklich instrumentierte Zwischenstände. Je Ordnung wurden höchstens 224 konservativ gezählte skalare Blätter beobachtet; das operative Budget betrug 200000, das Zeitlimit 240 Sekunden je Ordnung. Beide Aufrufe bestanden.</p>
<p><code>PASS_OBSERVED_CONTAINERS</code> ist kein formaler Beweis eines globalen internen Monommaximums. Temporäre Spitzen innerhalb einer Funktion, auf dem Python-Operandstack oder in C sind nicht vollständig erfasst. <code>formal_global_peak_proof=false</code> bleibt deshalb ausdrücklich festgehalten. Der getrennte Fraction-Produktbeleg erreichte höchstens 32 explizite Monome. Diese Überwachungsgrenze ändert die exakt nachgerechnete Produktidentität und den rationalen Wertebereichsbeweis nicht.</p>
<h3>Vollständige Reproduktion</h3>
<p>Der Paketprüfer führt zwölf äussere Stufen aus, darunter die vollständige unveränderte Vorstudie samt ihren Vorstudien, beide Faktorproduktrechnungen, beide Intervallrechnungen, Vollvergleich, beschreibenden Nachaudit, Theorieaudit, Integration und diesen Bericht. Er prüft anschliessend sämtliche Paketbytes, die Dateimitgliedschaft und Änderungszeiten auf Unverändertheit.</p>
<pre>python -B alles_pruefen.py</pre>
<p>Erforderlich sind die in <code>Laufumgebung.json</code> dokumentierten Versionen, insbesondere Python 3.12, SymPy 1.14.0 und mpmath 1.3.0. Die neue Faktorstufe verwendet den Python-Koeffizientenbackend ohne SymPy-Cache; die unveränderte Vorstudie behält ausdrücklich ihren historischen Cachemodus.</p>
<p><code>Validierung.json</code> im Paket ist eine deterministische Sollreferenz. Der Bau dieses Berichts oder eines ZIP-Archivs führt keinen vollständigen Replay aus. Die tatsächlich beobachteten beiden abschliessenden Vollläufe – Originalpaket und frisch entpacktes ZIP – werden nach der finalen Paketversiegelung in einem separat gelieferten Ausführungsbeleg aufgezeichnet, damit keine zirkuläre Selbstbeglaubigung entsteht.</p>
</section>

<section id="weiter"><h2>6. Der nächste begrenzte Auftrag</h2>
<p>Der Befund richtet die nächste Untersuchung auf <strong>δ₄₅ = y₄ − y₅ innerhalb der stationären Lösungsmenge</strong>. Eine weitere Umformung desselben Minors auf der unveränderten vollständigen Box hat keinen offenen Spielraum mehr.</p>
<p>Der beigefügte Anschlussvertrag legt die ursprünglichen Gleichungszeilen <code>flow_y4</code> und <code>flow_y5</code> fest. Aus ihrer Differenz H entsteht durch eine vorgegebene monische Polynomdivision die exakte Identität H = A·δ₄₅ + R, wobei R von y₄ unabhängig ist. Nach einer eigenen zukünftigen Versiegelung sind höchstens 64 Bewertungen von A und R auf denselben 32 Boxen je Implementierung vorgesehen.</p>
<p>Ist A nullfrei und R genau null, erzwingt die Stationarität δ₄₅ = 0. Ist R nullfrei, erzwingt sie δ₄₅ ≠ 0. Ohne diese Nachweise bleibt der Test offen. Es wird keine Austausch-Symmetrie des Modells vorausgesetzt und durch keinen möglicherweise verschwindenden Ausdruck dividiert. Der Vertrag wird hier vorbereitet, aber nicht ausgeführt: <code>NEXT_CONTRACT_NOT_RUN</code>. Seine Einzelheiten, Abbruchregeln und getrennten möglichen Schlüsse stehen im <a href="Anschlussvertrag.md">vollständigen Anschlussvertrag</a>.</p>
<p>Für diesen Abschluss wurden keine neuen Nullstellen gesucht, Boxen verkleinert, anderen Minoren gewählt oder zusätzlichen Randgleichungen postuliert. Ein weiterer Versuch benötigt eine eigene vorab feste Auswahl und eine getrennte Beweiskette.</p>
<div class="note"><strong>Unveränderter physikalischer Status:</strong> P3 <strong>HOLD</strong>; acht Pilotradien und 60 Prüfpunkte <strong>NOT_RUN</strong>. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben <strong>NOT_DERIVED</strong>. Eine gemeinsame vollständige physikalische Anfangspräparation sowie eine gemeinsame N25-/N26-Bildüberlappung bleiben <strong>NOT_PROVED</strong>.</div>
</section>

<section id="belege"><h2>7. Vollständige Belege</h2>
<p>Dieser Bericht enthält seine Gestaltung und alle Tabellen ohne externe Inhalte. Die folgenden relativen Beleglinks funktionieren innerhalb des entpackten Reproduktionspakets; die wichtigsten Ergebnisse und exakten Endpunkte sind auch in dieser einzelnen HTML-Datei enthalten.</p><ul>@@EVIDENCE@@</ul>
<p>Offizielle Softwaredokumentation: <a href="https://docs.sympy.org/latest/modules/polys/reference.html">SymPy-Polynomreferenz</a>. Die mathematischen Argumente zur Normierung, Grad-eins-Irreduzibilität und zum exakten kartesischen Wertebereich stehen vollständig in der lokalen Herleitung.</p>
</section>
<footer>Quellenstand: veröffentlichter Commit 199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf. Studienabschluss vom 9. Dezember 2026, Europe/Zurich. Dieser Bericht dokumentiert die neue Untersuchung; er ist für sich keine Bestätigung ihrer späteren Veröffentlichung auf main.</footer>
</main></body></html>
'''
    for key, value in {
        '@@GROUPS@@': ''.join(group_rows), '@@CASES@@': ''.join(case_rows),
        '@@EXACT@@': ''.join(exact_rows), '@@EVIDENCE@@': evidence,
        '@@FACTOR_SECONDS@@': str(factor_seconds), '@@INTERVAL_SECONDS@@': str(interval_seconds),
        '@@TIMES@@': time_rows,
    }.items():
        assert key in body
        body = body.replace(key, value)
    assert '@@' not in body
    parser = Links(); parser.feed(body)
    assert not parser.external_assets
    local_links = []
    for href in parser.hrefs:
        url = urlsplit(href)
        if url.scheme:
            assert url.scheme == 'https'
            continue
        if not url.path:
            assert url.fragment in parser.ids
            continue
        path = Path(unquote(url.path))
        assert not path.is_absolute() and '..' not in path.parts
        assert (ROOT/path).is_file(), str(path)
        local_links.append(path.as_posix())
    qa = {'execution_status': 'PASS', 'case_rows': len(case_rows), 'group_rows': len(group_rows),
          'exact_endpoint_rows': len(exact_rows), 'external_assets': 0,
          'missing_local_targets': 0, 'local_targets': sorted(set(local_links)),
          'decimal_numbers': 'DISPLAY_APPROXIMATIONS_ONLY', 'new_polynomial_evaluations': 0,
          'data_sha256': {name: digest(name) for name in [
              'Faktorisierungsregister.json', 'Faktor_Intervallregister.json',
              'audit_unabhaengig/Vergleichsregister.json', 'audit_unabhaengig/Nachauditregister.json',
              'audit_theorie/Theorieregister.json', 'Integrationsregister.json',
              'audit_paket/Haupt_Erstlaufnachweise.json']}}
    return body.encode('utf-8'), qa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--write', action='store_true')
    group.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if args.write:
        assert not (ROOT/'SHA256SUMS').exists()
    raw, qa = build()
    if args.write:
        (ROOT/NAME).write_bytes(raw)
    else:
        assert (ROOT/NAME).read_bytes() == raw
    print(json.dumps({'execution_status': 'PASS', 'html_sha256': sha256(raw).hexdigest(),
                      'bytes': len(raw), 'quality_assurance': qa}, ensure_ascii=False, sort_keys=True))


if __name__ == '__main__':
    main()
