#!/usr/bin/env python3
"""Deterministic report from existing certificates; performs no scientific arithmetic.

The report describes the stage BEFORE the two observed final read-only replays.
Those later executions belong in the separate outer delivery evidence.  Neither
report construction nor --check evaluates a polynomial or a witness interval.
"""
import argparse
import hashlib
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TITLE = 'CST-DUST: Vollständiger C-Rang unter y4 = y5'
HTML_NAME = 'CST_DUST_Vollstaendiger_C_Rang.html'
VALIDATION_NAME = 'Wissenschaftliche_Validierung.json'
EXPECTED_CASES = [f'N{n}_{side}_{m}' for n in (25, 26)
                  for side in ('heavy', 'light') for m in range(20, 28)]
PROCESS_NAMES = [
    ('Haupt_Symbol_Prozess.json', 'Hauptrechnung: Symbolik'),
    ('Unabhaengig_Symbol_Prozess.json', 'Unabhängige Symbolik'),
    ('Symbolvergleich_Prozess.json', 'Vollständiger Symbolvergleich'),
    ('Haupt_Intervall_Prozess.json', 'Hauptrechnung: feste Zeugenintervalle'),
    ('Unabhaengig_Intervall_Prozess.json', 'Unabhängige feste Zeugenintervalle'),
    ('Integration_Prozess.json', 'Vollvergleich und Schlussregeln'),
]
SOURCE_PR = 'https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/472'
SOURCE_COMMIT = '93806d1969d8bcfeff94dd0a6914e65a9011805e'


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + '\n').encode('utf-8')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def escaped(value):
    return html.escape(str(value), quote=True)


def display(value, absent='—'):
    return absent if value is None else str(value)


def table_markdown(headers, rows):
    def cell(value):
        return str(value).replace('|', '\\|').replace('\n', ' ')
    return '\n'.join(['| ' + ' | '.join(map(cell, headers)) + ' |',
                      '| ' + ' | '.join('---' for _ in headers) + ' |'] +
                     ['| ' + ' | '.join(map(cell, row)) + ' |' for row in rows])


def table_html(headers, rows, raw_columns=()):
    head = ''.join('<th scope="col">' + escaped(v) + '</th>' for v in headers)
    body = ''.join('<tr>' + ''.join('<td>' + (str(v) if i in raw_columns else escaped(v)) + '</td>'
                                     for i, v in enumerate(row)) + '</tr>' for row in rows)
    return '<div class="table-scroll" tabindex="0"><table><thead><tr>' + head + '</tr></thead><tbody>' + body + '</tbody></table></div>'


def process_summary(value):
    if value is None:
        return {'execution_status': 'NOT_RUN', 'elapsed_seconds': None,
                'exit_code': None, 'timed_out': None, 'record_present': False}
    keys = ('execution_status', 'elapsed_seconds', 'exit_code', 'timed_out',
            'stdout_sha256', 'stderr_sha256', 'start_utc', 'finish_utc')
    return {key: value.get(key) for key in keys} | {'record_present': True}


def seconds(value):
    return '—' if value is None else format(value, '.6f')


def monitor_summary(value):
    value = value or {}
    return {
        'maximum_monomials': value.get('maximum_explicit_dictionary_monomials',
                            value.get('maximum_explicit_polynomial_dictionary_monomials')),
        'monomial_limit': value.get('limit_monomials', value.get('monomial_limit', 200000)),
        'wall_limit_seconds': value.get('limit_seconds', value.get('wall_limit_seconds', 240)),
        'observations': value.get('dictionary_observations', value.get('guard_observations')),
    }


def collect(root):
    inputs, hashes = {}, {}
    paths = ['Symbolvergleich.json', 'Integrationsregister.json', 'Symbolregister.json',
             'audit_unabhaengig/Symbolregister.json', 'audit_quellen/Quellenaudit.json',
             'Planversiegelung.json', 'Symbol_Erstversiegelung.json',
             'Symbolversiegelung.json', 'Intervall_Erstversiegelung.json']
    paths += [name for name, _ in PROCESS_NAMES]
    for name in paths:
        path = root / name
        if path.is_file():
            data = path.read_bytes()
            inputs[name] = json.loads(data)
            hashes[name] = digest(data)
        else:
            inputs[name] = None
    return inputs, hashes


def build(root):
    inputs, hashes = collect(root)
    symbol = inputs['Symbolvergleich.json'] or {}
    integration = inputs['Integrationsregister.json'] or {}
    source = inputs['audit_quellen/Quellenaudit.json'] or {}
    primary = inputs['Symbolregister.json'] or {}
    independent = inputs['audit_unabhaengig/Symbolregister.json'] or {}
    processes = {name: process_summary(inputs[name]) for name, _ in PROCESS_NAMES}
    good = (symbol.get('execution_status') == 'PASS' and symbol.get('differences') == 0
            and integration.get('execution_status') == 'PASS' and integration.get('differences') == 0
            and source.get('execution_status') == 'PASS' and not source.get('blockers')
            and primary.get('execution_status') == independent.get('execution_status') == 'PASS'
            and all(p['execution_status'] == 'PASS' and p['exit_code'] == 0
                    and p['timed_out'] is False for p in processes.values()))
    status = 'PASS' if good else 'NOT_CERTIFIED'
    cases = integration.get('cases', {})
    if good:
        if integration.get('case_order') != EXPECTED_CASES or set(cases) != set(EXPECTED_CASES):
            raise ValueError('Certified report requires the complete fixed 32-case register')
    summary = integration.get('summary', {})
    exact_count = summary.get('EXACT_RANK_CERTIFIED', 0) if good else 0
    open_count = summary.get('UPPER_BOUND_ONLY_EXACT_RANK_OPEN', 0) if good else 0
    families = symbol.get('families', {}) if symbol.get('execution_status') == 'PASS' else {}
    if good and (exact_count + open_count != 32 or set(families) != {'N25', 'N26'}):
        raise ValueError('Report summary and complete family coverage disagree')
    r25 = families.get('N25', {}).get('rank_over_fraction_field')
    r26 = families.get('N26', {}).get('rank_over_fraction_field')
    if good:
        lead = (f'Der Rang der durch y4 = y5 eingeschränkten vollständigen C-Matrix über dem '
                f'rationalen Funktionenkörper beträgt für N25 {r25} und für N26 {r26}. '
                f'Die festen Zeugen zertifizieren den exakten stationären Rang in {exact_count} '
                f'der 32 unveränderten Archivfälle; in {open_count} Fällen bleibt der exakte Rang offen.')
    else:
        lead = ('Die vollständige Zertifizierung ist nicht abgeschlossen. Der Bericht weist '
                'NOT_CERTIFIED aus und leitet keine neuen stationären Rangzertifikate ab. '
                'Vorhandene Teilregister und tatsächlich vorhandene Prozessbelege bleiben sichtbar; '
                'fehlende Folgeprozesse werden als NOT_RUN geführt.')
    chronology = ('Dieser Bericht wird nach der wissenschaftlichen Rechnung und vor den zwei '
                  'abschliessenden lesenden Wiederholungen des finalen Pakets erzeugt. Er behauptet '
                  'deren Durchführung nicht. Die späteren tatsächlichen Ausführungen des Originals '
                  'und einer frischen Extraktion des endgültigen ZIP werden im separaten äusseren '
                  'Liefernachweis dokumentiert. Der Bericht bleibt danach bytegleich. '
                  'Die neue Studie ist zu diesem Berichtszeitpunkt noch nicht auf GitHub publiziert.')
    scope = ('Gegenstand sind sämtliche ursprünglichen Zellen von C = ∂G/∂q: N25 mit 32 × 6 '
             'und N26 mit 34 × 6 Einträgen, zusammen 396 Zellen. Die sechs festen Spalten sind '
             'q = (w7, w8, w9, w10, tau, W). Zuerst wurde das originale C übernommen; erst danach '
             'wurde der bereits bewiesene Polynomhomomorphismus y4 ↦ y5 angewendet. Es wurde '
             'kein reduziertes Gleichungssystem neu differenziert. Die vollen Variablenfolgen '
             'mit 46 beziehungsweise 48 Namen bleiben erhalten.')
    proof = ('Die feste fraktionsfreie Elimination behandelt alle sechs Spalten in Originalfolge '
             'und verwendet jeweils die kleinste aktuelle Zeilenposition mit nichtnull Polynom. '
             'Jede formale Division wird durch einen Nullrest und die exakte Identität d·Q = U '
             'belegt. Der geforderte Nachweis umfasst alle verbleibenden Zeilen und alle sechs '
             'Spalten des abschliessenden Nullblocks. Bei vollständig bestätigtem Zertifikat '
             'erhalten diese Zeilenoperationen im Funktionenkörper '
             'den Rang. Daher verschwinden alle Minoren oberhalb des festgestellten Rangs '
             'als Polynome identisch. Die obere Rangschranke gilt an jedem reellen Punkt '
             'der eingeschränkten Matrix, auch wenn ein formaler Eliminationspivot dort null ist. '
             'Es wird kein inverser Pivot an einem Archivpunkt ausgewertet.')
    witness_rule = ('Genau ein Minor je Ordnung wird durch die ausgewählten Originalzeilen in '
                    'Auswahlfolge und die ursprünglichen Pivotspalten festgelegt. Hauptrechnung '
                    'und Gegenrechnung expandieren denselben Minor mit Leibniz- beziehungsweise '
                    'Laplace-Expansion. Der Zeuge wird vor jeder Intervallbewertung gebunden. '
                    'Ein nullfreies Zeugenintervall auf der unveränderten Originalbox liefert '
                    'die passende untere Schranke. Ein nullhaltiges Intervall belässt den '
                    'exakten stationären Rang bei OPEN. Bei Rang null gilt der leere Minor '
                    'definitionsgemäss als 1.')
    limitations = [
        'Der alte feste 6×6-Minor ist auf den betrachteten stationären Lösungsmengen null. '
        'Das allein beweist keinen Gesamtrangabfall; der neue Oberrangnachweis benötigt die vollständige Matrix.',
        'Die geerbte Gleichheit y4 = y5 ist keine Behauptung w4 = w5. Gewichtsgleichheit wird weder vorausgesetzt noch geprüft.',
        'Die 32 stationären Aussagen beziehen sich auf dieselben archivierten Zustands- und Boxhashes. '
        'Neue Wurzeln, neue Parameter, Boxkontraktionen, Teilboxen und zusätzliche Zeugen sind nicht Bestandteil dieses Auftrags.',
        'Rang(D_q u) = Rang(C) gilt hier unter der getrennt geerbten M-Regularität und stationären Existenz. '
        'Diese Voraussetzung wird an dieselben historischen Zustände gebunden und nicht durch den Ranglauf neu bewiesen.',
        'Ein Matrixrang oder eine daraus folgende mathematische Kerndimension ist keine Zählung physikalischer oder eichreduzierter Freiheitsgrade.',
        'Interne Zeitstempel und SHA-256-Siegel sind keine externe Präregistrierung. '
        'Zwei interne exakte Implementierungen sind keine externe Replikation und kein formal verifizierter Beweisassistent.',
        'Das Limit von 200000 Monomen gilt je explizitem Polynom-Dictionary nach jedem Beitrag. '
        'Es ist keine globale Grenze für den Speicherverbrauch des gesamten Prozesses.',
    ]
    physical = ('P3 bleibt HOLD. Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. '
                'Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben '
                'NOT_DERIVED; eine gemeinsame vollständige physikalische Anfangspräparation '
                'und gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED.')
    family_rows, witness_rows = [], []
    for family in ('N25', 'N26'):
        row = families.get(family, {})
        family_rows.append([family, display(row.get('original_generic_rank_inherited')),
                            display(row.get('rank_over_fraction_field')),
                            display(row.get('global_rank_upper_bound')),
                            display(row.get('full_trailing_zero_cells')),
                            display(row.get('witness_monomials'))])
        witness_rows.append([family, json.dumps(row.get('pivot_original_rows', [])),
                             json.dumps(row.get('pivot_columns', [])),
                             ', '.join(row.get('witness_row_labels', [])) or '—',
                             ', '.join(row.get('witness_column_labels', [])) or '—'])
    monitor_records, monitor_rows = {}, []
    for label, register in [('Hauptrechnung', primary), ('Unabhängige Rechnung', independent)]:
        monitor_records[label] = {}
        for family in ('N25', 'N26'):
            record = monitor_summary(register.get('monitors', {}).get(family))
            monitor_records[label][family] = record
            monitor_rows.append([label, family, display(record['maximum_monomials']),
                                 record['monomial_limit'], record['wall_limit_seconds'],
                                 display(record['observations'])])
    process_rows = [[label, processes[name]['execution_status'],
                     seconds(processes[name]['elapsed_seconds']), display(processes[name]['exit_code'])]
                    for name, label in PROCESS_NAMES]
    count_rows = [
        ['Verglichene ursprüngliche C-Zellen', symbol.get('compared_original_C_cells')],
        ['Verglichene eingeschränkte C-Zellen', symbol.get('compared_restricted_C_cells')],
        ['Vollständig verglichene Eliminationsidentitäten', symbol.get('compared_elimination_identities')],
        ['Koeffizientenzellen der gespeicherten Polynome', symbol.get('compared_unique_polynomial_coefficient_cells')],
        ['Feste Zeugenintervallbewertungen je Implementierung', integration.get('compared_witness_interval_evaluations')],
        ['Verglichene Termdatensätze', integration.get('compared_term_records')],
        ['Verglichene Potenzschritte', integration.get('compared_power_steps')],
        ['Verglichene Intervallfeld-Vorkommen', integration.get('compared_interval_field_occurrences')],
        ['Verglichene Endpunkt-Vorkommen', integration.get('compared_endpoint_occurrences')],
        ['Symbolische Abweichungen', symbol.get('differences')],
        ['Intervall-/Integrationsabweichungen', integration.get('differences')],
        ['Übernommene Quelldateien einschliesslich Ausführungsbelegen', source.get('all_copied_source_files')],
    ]
    count_rows = [[label, display(value)] for label, value in count_rows]
    case_rows_md, case_rows_html = [], []
    for name in EXPECTED_CASES:
        row = cases.get(name, {}) if good else {}
        upper = display(row.get('global_restricted_rank_upper_bound'))
        exact = display(row.get('certified_exact_C_rank'), 'OPEN' if good else 'NOT_CERTIFIED')
        implicit = display(row.get('D_q_u_rank_under_inherited_M_regularity'), 'OPEN' if good else 'NOT_CERTIFIED')
        case_status = row.get('rank_status', 'NOT_CERTIFIED')
        zero_free = ('nullfrei' if row.get('witness_zero_free') else 'nullhaltig') if good else 'NOT_RUN'
        case_rows_md.append([name, upper, exact, implicit, zero_free, case_status])
        interval = row.get('witness_interval')
        if interval is not None:
            interval_cell = ('<strong>' + escaped(zero_free) + '</strong><details><summary>Exakte Grenzen</summary>'
                             '<div class="fraction"><span>Untergrenze</span><code>' + escaped(interval[0]) +
                             '</code><span>Obergrenze</span><code>' + escaped(interval[1]) + '</code></div></details>')
        else:
            interval_cell = escaped(zero_free)
        case_rows_html.append([name, upper, exact, implicit, interval_cell, case_status])
    seal_rows = [[name, hashes.get(name, 'NOT_RUN')] for name in (
        'Planversiegelung.json', 'Symbol_Erstversiegelung.json',
        'Symbolversiegelung.json', 'Intervall_Erstversiegelung.json')]
    seal_rows += [['Übernommenes Dichtepaket: SHA256SUMS', source.get('source_manifest_sha256', '—')],
                  ['Geltender Anschlussvertrag', source.get('governing_contract_sha256', '—')],
                  ['Tatsächlicher Ausführungsnachweis der Vorstudie', source.get('actual_execution_evidence_sha256', '—')]]
    links = [
        ('HTML-Bericht', HTML_NAME), ('Wissenschaftliche Validierung', VALIDATION_NAME),
        ('Vollständiger Symbolvergleich', 'Symbolvergleich.json'),
        ('Stationäre Schlussregeln und 32 Fälle', 'Integrationsregister.json'),
        ('Haupt-Symbolregister', 'Symbolregister.json'),
        ('Unabhängiges Symbolregister', 'audit_unabhaengig/Symbolregister.json'),
        ('Haupt-Intervallregister', 'Intervallregister.json'),
        ('Unabhängiges Intervallregister', 'audit_unabhaengig/Intervallregister.json'),
        ('Quellenaudit', 'audit_quellen/Quellenaudit.json'),
        ('Feste Serialisierung', 'Serialisierung.md'),
        ('Nächster Anschlussvertrag — NOT_RUN', 'Anschlussvertrag.md'),
    ]
    headings = ['Fall', 'Oberrang', 'Exakter C-Rang', 'D_q u unter M-Regularität', 'Fester Zeuge', 'Status']
    family_heads = ['Ordnung', 'Alter freier generischer Rang', 'Eingeschränkter generischer Rang', 'Globaler Oberrang', 'Zellen im vollen Nullblock', 'Zeugenmonome']
    witness_heads = ['Ordnung', 'I: Originalzeilen', 'J: Originalspalten', 'Zeilenlabels', 'Spaltenlabels']
    monitor_heads = ['Implementierung', 'Ordnung', 'Maximale Monome', 'Monomlimit', 'Sekundenlimit je Familie', 'Wächterbeobachtungen']
    process_heads = ['Tatsächlich beobachteter Prozess', 'Status', 'Sekunden', 'Exitcode']
    note_next = ('Der nächste Anschlussvertrag ist gesondert in Anschlussvertrag.md dokumentiert. '
                 'Sein Status ist NEXT_CONTRACT_NOT_RUN. Dieser Bericht führt keinen weiteren Versuch aus.')
    readme_sections = [
        '# ' + TITLE, '**Wissenschaftlicher Status: ' + status + '.**', lead,
        '## Zeitliche Einordnung', chronology,
        '## Gegenstand und vollständiger Oberrang', scope, proof,
        table_markdown(family_heads, family_rows),
        '## Vorab festgelegte Zeugen', witness_rule,
        'Die Indizes I und J sind nullbasiert; I bleibt in Auswahlfolge.',
        table_markdown(witness_heads, witness_rows),
        '## Alle 32 stationären Archivfälle',
        'Die vollständigen exakten rationalen Zeugenintervalle stehen im Integrationsregister und im aufklappbaren HTML-Bericht. '
        'Die folgende Tabelle übernimmt ausschliesslich die bereits geprüften Schlussfelder.',
        table_markdown(headings, case_rows_md),
        '## Umfang des exakten Abgleichs', table_markdown(['Prüfgegenstand', 'Anzahl'], count_rows),
        '## Ressourcen und tatsächliche erste Ausführungen',
        'Ressourcenwerte stammen aus den jeweiligen Implementierungsregistern. Die Sekundenwerte sind extern beobachtete '
        'Laufzeiten der sechs ersten Prozesse; sie sind keine Schätzungen und keine Laufzeiten der späteren Finalreplays.',
        table_markdown(monitor_heads, monitor_rows), table_markdown(process_heads, process_rows),
        '## Grenzen und unveränderte physikalische Gates',
        '\n'.join('- ' + item for item in limitations), physical,
        '## Quellenbindung und Siegel',
        'Die Quelle ist die veröffentlichte Dichtestudie aus [PR #472](' + SOURCE_PR + ') mit Commit `' + SOURCE_COMMIT + '`.',
        table_markdown(['Bindung', 'SHA-256'], seal_rows),
        '## Dateien und Fortsetzung', '\n'.join('- [' + label + '](' + path + ')' for label, path in links),
        note_next,
    ]
    readme = ('\n\n'.join(readme_sections) + '\n').encode('utf-8')
    css = '''
+:root{color-scheme:light;--ink:#172535;--muted:#4a5e70;--blue:#154b77;--line:#ced9e3;--paper:#fff;--bg:#eef3f7}
+*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,-apple-system,sans-serif}
+main{max-width:1160px;margin:auto;padding:24px}header,section{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:24px;margin-bottom:20px}
+h1{font-size:clamp(1.8rem,4vw,2.7rem);line-height:1.18;margin:.3em 0 .7em}h2{font-size:1.45rem;line-height:1.3;margin:0 0 1em}p{margin:.8em 0}
+a{color:var(--blue);text-underline-offset:3px}a:focus-visible,summary:focus-visible,.table-scroll:focus-visible{outline:3px solid #dc8c00;outline-offset:3px}
+.eyebrow{font-size:.83rem;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}.status{display:inline-block;border-radius:30px;padding:5px 14px;background:#e2f0e8;color:#1b5631;font-weight:700}.status.hold{background:#fff0d4;color:#70480c}
+.lead{font-size:1.17rem}.note{background:#f4f7fa;border-left:4px solid #617e96;padding:14px 18px}.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:22px 0 4px}.metric{padding:14px;background:#f1f6fa;border-radius:10px}.metric strong{display:block;font-size:1.8rem;line-height:1.2}.metric span{font-size:.9rem;color:var(--muted)}
+nav{display:flex;gap:12px 22px;flex-wrap:wrap;margin-top:20px}nav a{min-height:40px;display:inline-flex;align-items:center}.table-scroll{overflow-x:auto;border:1px solid var(--line);border-radius:10px;margin:16px 0}table{border-collapse:collapse;width:100%;font-size:.88rem}th,td{padding:11px 12px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}th{background:#eaf1f7;font-weight:700}tr:last-child td{border-bottom:0}tbody tr:nth-child(even){background:#fafcfd}td{overflow-wrap:anywhere;min-width:80px}th:first-child,td:first-child{white-space:nowrap}.cases table{min-width:820px}.cases td:last-child{max-width:260px;font-size:.78rem}.cases details{min-width:145px}
+code{font: .86em/1.55 ui-monospace,SFMono-Regular,Consolas,monospace;overflow-wrap:anywhere;word-break:break-word}details{margin:6px 0}summary{cursor:pointer;min-height:40px;padding:6px 0;color:var(--blue)}.fraction{max-width:420px;min-width:200px}.fraction span{display:block;color:var(--muted);font-size:.8rem;margin-top:8px}.fraction code{display:block;font-size:.76rem}.hashes td:last-child{word-break:break-all;font-family:ui-monospace,monospace;font-size:.76rem}.files{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 25px;padding-left:20px}.files li{padding:5px 0}.small{font-size:.88rem;color:var(--muted)}footer{padding:5px 12px 24px;color:var(--muted);font-size:.85rem}li{margin:.5em 0}
+@media(max-width:700px){main{padding:10px}header,section{padding:18px;border-radius:12px}.metrics{grid-template-columns:1fr}.metric{display:flex;gap:16px;align-items:center}.metric strong{min-width:55px}.files{grid-template-columns:1fr}body{font-size:16px}th,td{padding:10px}.table-scroll{margin-left:-7px;margin-right:-7px}}
+@media print{body{background:white;font-size:11pt}main{max-width:none;padding:0}header,section{break-inside:avoid;border-radius:0;padding:12px}.table-scroll{overflow:visible}table{font-size:8pt}.cases table{min-width:0}.metrics{grid-template-columns:repeat(3,1fr)}nav{display:none}}
+'''.replace('\n+', '\n')
    sections = [
        ('zeit', 'Zeitliche Einordnung', '<p class="note">' + escaped(chronology) + '</p>'),
        ('gegenstand', 'Gegenstand und vollständiger Oberrang', '<p>' + escaped(scope) + '</p><p>' + escaped(proof) + '</p>' + table_html(family_heads, family_rows)),
        ('zeugen', 'Vorab festgelegte Zeugen', '<p>' + escaped(witness_rule) + '</p><p class="small">I und J sind nullbasiert; die Originalzeilen bleiben in Auswahlfolge.</p>' + table_html(witness_heads, witness_rows)),
        ('faelle', 'Alle 32 stationären Archivfälle', '<p>Alle Schlussfelder werden aus dem geprüften Integrationsregister übernommen. Die exakten rationalen Grenzen lassen sich je Fall aufklappen. Auf schmalen Bildschirmen ist die Tabelle horizontal verschiebbar.</p><div class="cases">' + table_html(headings, case_rows_html, raw_columns=(4,)) + '</div>'),
        ('abgleich', 'Umfang des exakten Abgleichs', table_html(['Prüfgegenstand', 'Anzahl'], count_rows)),
        ('ressourcen', 'Ressourcen und tatsächliche erste Ausführungen', '<p>Die Monommaxima stammen aus den Implementierungsregistern. Je Familie gelten 240 Sekunden und 200000 Monome je explizitem Polynom-Dictionary. Die unten genannten Sekunden sind extern beobachtete Laufzeiten der sechs ersten Prozesse. Sie sind keine Laufzeiten der späteren Finalreplays.</p>' + table_html(monitor_heads, monitor_rows) + table_html(process_heads, process_rows)),
        ('grenzen', 'Grenzen und unveränderte physikalische Gates', '<ul>' + ''.join('<li>' + escaped(item) + '</li>' for item in limitations) + '</ul><p class="note">' + escaped(physical) + '</p>'),
        ('quellen', 'Quellenbindung und Siegel', '<p>Die Quelle ist die veröffentlichte Dichtestudie aus <a href="' + SOURCE_PR + '">PR #472</a>, Commit <code>' + SOURCE_COMMIT + '</code>.</p><div class="hashes">' + table_html(['Bindung', 'SHA-256'], seal_rows) + '</div>'),
        ('dateien', 'Dateien und Fortsetzung', '<ul class="files">' + ''.join('<li><a href="' + escaped(path) + '">' + escaped(label) + '</a></li>' for label, path in links if path != HTML_NAME) + '</ul><p>' + escaped(note_next) + '</p>'),
    ]
    html_text = ('<!doctype html>\n<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                 '<meta name="description" content="Exakte Prüfung des vollständigen C-Rangs unter der stationär bewiesenen Relation y4 = y5. Quellen, Zeugen und 32 Archivfälle.">'
                 '<title>' + escaped(TITLE) + '</title><style>' + css + '</style></head><body><main>'
                 '<header><div class="eyebrow">X6 Spectral Astrolabium · CST-DUST · Prüfakte v0.1</div><h1>' + escaped(TITLE) + '</h1>'
                 '<span class="status' + ('' if good else ' hold') + '">Wissenschaftlicher Status: ' + status + '</span><p class="lead">' + escaped(lead) + '</p>'
                 '<div class="metrics"><div class="metric"><strong>' + str(exact_count) + '</strong><span>exakte stationäre Rangzertifikate</span></div>'
                 '<div class="metric"><strong>' + (str(open_count) if good else '—') + '</strong><span>stationäre Ränge weiterhin OPEN</span></div>'
                 '<div class="metric"><strong>HOLD</strong><span>P3 · acht Pilotradien und 60 Prüfpunkte NOT_RUN</span></div></div>'
                 '<nav aria-label="Berichtsabschnitte"><a href="#faelle">32 Fälle</a><a href="#zeugen">Feste Zeugen</a><a href="#ressourcen">Ausführungsnachweise</a><a href="#grenzen">Aussagegrenzen</a><a href="#dateien">Dateien</a></nav></header>'
                 + ''.join('<section id="' + ident + '"><h2>' + escaped(title) + '</h2>' + content + '</section>' for ident, title, content in sections)
                 + '<footer>Deterministisch aus vorhandenen Registern erzeugt. Keine neue Polynom- oder Intervallrechnung durch den Berichtbauer. Historischer Stand vor den separat belegten Finalreplays; neue Studie noch nicht auf GitHub publiziert.</footer></main></body></html>\n')
    rendered_html = html_text.encode('utf-8')
    validation = {
        'schema': 'native_c_rank_scientific_report_before_final_replays_v0_1',
        'execution_status': status,
        'report_stage': 'SCIENTIFIC_RECORDS_REPORTED_BEFORE_FINAL_PACKAGE_REPLAYS',
        'final_replay_status_at_report_creation': 'PENDING_SEPARATE_OBSERVED_DELIVERY_EVIDENCE',
        'publication_status_at_report_creation': 'NOT_YET_PUBLISHED_TO_GITHUB',
        'next_contract_status': 'NEXT_CONTRACT_NOT_RUN',
        'new_polynomial_constructions_by_report': 0,
        'new_interval_evaluations_by_report': 0,
        'source_commit': SOURCE_COMMIT,
        'source_pr': 472,
        'input_files_sha256': hashes,
        'missing_planned_report_inputs': [name for name, value in inputs.items() if value is None],
        'symbolic_family_summaries': families,
        'stationary_summary': summary if good else {'NOT_CERTIFIED': 32},
        'case_order': EXPECTED_CASES,
        'cases': cases if good else {name: {'rank_status': 'NOT_CERTIFIED'} for name in EXPECTED_CASES},
        'comparison_counts': {key: value for key, value in integration.items() if key.startswith('compared_')},
        'symbolic_comparison_counts': {key: value for key, value in symbol.items() if key.startswith('compared_')},
        'differences': {'symbolic': symbol.get('differences'), 'intervals_and_integration': integration.get('differences')},
        'resource_monitors': monitor_records,
        'observed_first_processes': processes,
        'inherited_source_summary': {key: source.get(key) for key in (
            'execution_status', 'source_files', 'all_copied_source_files', 'inherited_existence_cases',
            'inherited_M_regular_cases', 'inherited_y4_equals_y5_cases', 'source_manifest_sha256',
            'governing_contract_sha256', 'actual_execution_evidence_sha256')},
        'report_outputs_sha256': {'README.md': digest(readme), HTML_NAME: digest(rendered_html)},
        'P3': 'HOLD', 'pilot_radii': '8 NOT_RUN', 'P3_checkpoints': '60 NOT_RUN',
        'equal_weights_assumed_or_tested': False,
        'physical_boundary_impulse': 'NOT_DERIVED', 'physical_material_transfer': 'NOT_DERIVED',
        'retarded_dynamics': 'NOT_DERIVED', 'common_physical_initial_preparation': 'NOT_PROVED',
        'common_image_overlap': 'NOT_PROVED', 'physical_or_gauge_reduced_degree_count': 'NOT_DERIVED',
        'external_preregistration_claimed': False, 'external_replication_claimed': False,
        'proof_assistant_verification_claimed': False,
    }
    return {'README.md': readme, HTML_NAME: rendered_html, VALIDATION_NAME: encode(validation)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    if not args.check and (ROOT / 'SHA256SUMS').exists():
        raise RuntimeError('Final package is immutable; only --check is permitted')
    outputs = build(ROOT)
    if args.check:
        for name, expected in outputs.items():
            if (ROOT / name).read_bytes() != expected:
                raise RuntimeError('Report bytes differ: ' + name)
    else:
        if any((ROOT / name).exists() for name in outputs):
            raise RuntimeError('Report output already exists; first report is not overwritten')
        if (ROOT / 'SHA256SUMS').exists():
            raise RuntimeError('Final package is immutable')
        for name, data in outputs.items():
            with (ROOT / name).open('xb') as stream:
                stream.write(data)
    print(json.dumps({'execution_status': 'PASS', 'check': args.check,
                      'outputs_sha256': {name: digest(data) for name, data in outputs.items()},
                      'new_scientific_operations': 0}, sort_keys=True))


if __name__ == '__main__':
    main()
