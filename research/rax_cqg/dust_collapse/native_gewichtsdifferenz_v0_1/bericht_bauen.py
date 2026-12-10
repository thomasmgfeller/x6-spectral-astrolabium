#!/usr/bin/env python3
"""Deterministic report from saved results; no new scientific evaluation."""
import argparse
from fractions import Fraction
import hashlib
import html
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
TITLE='CST-DUST: Stationäre Gewichtsdifferenz nach y4 = y5'
HTML_NAME='CST_DUST_Stationaere_Gewichtsdifferenz.html'
BASE='https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/39ed9c195c6b1da8c4eaccdf5665dbd2e46dcd77/research/rax_cqg/dust_collapse/'
def read(p):return json.loads((ROOT/p).read_text())
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def esc(v):return html.escape(str(v),quote=True)
def encoded(x):return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()

def polynomial(terms,names):
    if not terms:return '0'
    out=[]
    for term in terms:
        c=Fraction(term['coefficient']);factors=[v if e==1 else f'{v}^{e}' for v,e in zip(names,term['exponents']) if e]
        factor=' '.join(factors)
        coefficient=str(abs(c))
        content=(('' if abs(c)==1 and factor else coefficient+' ')+factor).strip()
        out.append(('− ' if c<0 else '+ ')+content)
    result=' '.join(out)
    return result[2:] if result.startswith('+ ') else result

def build():
    data=read('Integrationsregister.json');sym=read('Symbolregister.json');comparison=read('Symbolvergleich.json')
    source=read('audit_quellen/Quellenaudit.json');summary=data['summary']
    assert data['execution_status']==comparison['execution_status']==source['execution_status']=='PASS'
    assert (ROOT/'Anschlussvertrag.md').is_file()
    families=[]
    for key in ('N25','N26'):
        f=sym['families'][key];p=f['polynomials'];names=f['variable_order']
        families.append({'family':key,'B':polynomial(p['B'],names),'E':polynomial(p['E'],names),
                         'T':polynomial(p['T'],names),'fixed_comparisons':f['fixed_comparisons']})
    lead=(f"Der festgelegte Fluss-/Gewichtstest ist abgeschlossen. In {summary['weights_equal_stationary']} von 32 unveränderten Archivfällen "
          f"ist w4 = w5 auf der jeweils geerbten stationären Lösungsmenge bewiesen. "
          f"{summary['weight_difference_nonzero_stationary']} Fälle beweisen eine Gewichtsdifferenz; {summary['undecided']} bleiben unentschieden. "
          'Der genaue stationäre C-Rang bleibt in allen 32 Fällen OPEN; P3 bleibt HOLD.')
    physical=('Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED. '
              'Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED. '
              'Acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN.')
    chronology=('Dieser Bericht wird nach den sechs beobachteten wissenschaftlichen Erst-/Vergleichsprozessen und vor den zwei abschliessenden '
                'lesenden Wiederholungen des finalen Pakets erstellt. Er behauptet deren spätere Durchführung nicht. '
                'Die tatsächlichen letzten Läufe werden separat im äusseren Validierungsnachweis dokumentiert; der Bericht bleibt danach bytegleich. '
                'Diese neue Studie ist zum Berichtszeitpunkt noch nicht auf GitHub publiziert.')
    operations=['Haupt_Symbol_Prozess.json','Unabhaengig_Symbol_Prozess.json','Symbolvergleich_Prozess.json',
                'Haupt_Intervall_Prozess.json','Unabhaengig_Intervall_Prozess.json','Integration_Prozess.json']
    processes=[{'file':p,'status':read(p)['execution_status'],'seconds':read(p)['elapsed_seconds'],
                'sha256':sha(p),'exit_code':read(p)['exit_code']} for p in operations]
    assert all(p['status']=='PASS' for p in processes)
    rows=[]
    for case in data['case_order']:
        c=data['cases'][case];B=c['B_interval'];E=c['E_interval']
        approx=f'[{float(Fraction(B[0])):.12g}, {float(Fraction(B[1])):.12g}]'
        details=f'<details><summary>Exakte B-Grenzen</summary><code>{esc(B[0])}</code><br><code>{esc(B[1])}</code></details>'
        rows.append(f'<tr><th scope="row">{esc(case)}</th><td>{esc(approx)}<small>gerundete Anzeige</small>{details}</td>'
                    f'<td>{esc(E)}</td><td>{esc(c["weight_conclusion"])}</td><td>OPEN</td></tr>')
    formula_rows=''.join(f'<tr><th scope="row">{esc(f["family"])}</th><td><code>{esc(f["B"])}</code></td><td>{esc(f["E"])}</td>'
                         f'<td>{esc(f["fixed_comparisons"])}</td></tr>' for f in families)
    count_rows=''.join(f'<tr><th scope="row">{esc(label)}</th><td>{value}</td></tr>' for label,value in [
        ('Übernommene Quelldateien',498),('Exakt verglichene Polynomkoeffizientenzellen',comparison['compared_polynomial_coefficient_cells']),
        ('B/E-Bewertungen je Implementierung',64),('Verglichene Termrecords',data['compared_term_records']),
        ('Verglichene Potenzschritte',data['compared_power_steps']),('Intervallfeld-Vorkommen',data['compared_interval_field_occurrences']),
        ('Endpunkt-Vorkommen',data['compared_endpoint_occurrences']),('Abweichungen',data['differences'])])
    process_rows=''.join(f'<tr><th scope="row">{esc(p["file"])}</th><td>{p["status"]}</td><td>{p["seconds"]:.6f}</td><td>{p["exit_code"]}</td></tr>' for p in processes)
    css='''*{box-sizing:border-box}body{margin:0;background:#edf2f6;color:#172b3c;font:17px/1.65 system-ui,sans-serif}main{max-width:1120px;margin:auto;padding:24px}header,section{background:#fff;border:1px solid #d1dce5;border-radius:14px;padding:26px;margin-bottom:18px}h1{font-size:clamp(1.8rem,4vw,2.8rem);line-height:1.2}h2{font-size:1.45rem;line-height:1.3}a{color:#075582}code{font-size:.87em;overflow-wrap:anywhere}.eyebrow,small{color:#4b6377}small{display:block}.status{display:inline-block;border-radius:24px;padding:6px 14px;background:#e3f2e8;color:#17512d;font-weight:700}.hold{background:#fff0cf;color:#785414}.lead{font-size:1.13rem}.note{background:#f1f5f9;border-left:4px solid #4e7189;padding:15px}.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.metric{padding:16px;background:#f2f6f9;border-radius:10px}.metric strong{display:block;font-size:1.8rem}.scroll{overflow:auto;margin:15px 0}table{width:100%;border-collapse:collapse;font-size:.88rem}th,td{text-align:left;padding:12px;border-bottom:1px solid #d1dce5;vertical-align:top}thead th{background:#eaf1f7}th:first-child{white-space:nowrap}summary{cursor:pointer;padding:9px 0;min-height:44px;color:#075582}details code{display:block;max-width:430px}nav{display:flex;flex-wrap:wrap;gap:20px}nav a{min-height:44px;display:inline-flex;align-items:center}a:focus-visible,summary:focus-visible,.scroll:focus-visible{outline:3px solid #b46d00;outline-offset:3px}footer{color:#4b6377;font-size:.85rem;padding:15px}li{margin:.6em 0}@media(max-width:650px){main{padding:10px}header,section{padding:18px}.metrics{grid-template-columns:1fr}body{font-size:16px}th,td{padding:9px}}@media print{body{background:white}main{padding:0}nav{display:none}header,section{border-radius:0}.scroll{overflow:visible}table{font-size:8pt}}'''
    html_text=f'''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(TITLE)}</title><style>{css}</style></head><body><main>
<header><div class="eyebrow">X6 Spectral Astrolabium · 10. Dezember 2026 · Prüfakte v0.1</div><h1>{esc(TITLE)}</h1><span class="status">Wissenschaftlicher Vertrag: PASS</span> <span class="status hold">P3: HOLD</span><p class="lead">{esc(lead)}</p><div class="metrics"><div class="metric"><strong>{summary['weights_equal_stationary']}/32</strong>stationäre Gewichtsgleichheiten</div><div class="metric"><strong>0</strong>Abweichungen der Rechenwege</div><div class="metric"><strong>32 OPEN</strong>genaue stationäre C-Ränge</div></div><nav><a href="#herleitung">Herleitung</a><a href="#faelle">32 Fälle</a><a href="#pruefung">Prüfung</a><a href="#weiter">Fortsetzung</a></nav></header>
<section id="herleitung"><h2>Was genau bewiesen wurde</h2><p>Aus den unveränderten Originalzeilen wird H<sub>N</sub> = G<sub>flow_y4</sub> − G<sub>flow_y5</sub> gebildet. Die früher bewiesene Uhrgleichheit erlaubt T<sub>N</sub> = H<sub>N</sub>|<sub>y4=y5</sub>. Die feste monische Division liefert:</p><p class="note"><strong>T<sub>N</sub> = B<sub>N</sub> (w4 − w5) + E<sub>N</sub>.</strong></p><div class="scroll" tabindex="0"><table><thead><tr><th>Ordnung</th><th>B</th><th>E</th><th>Feste Vergleiche</th></tr></thead><tbody>{formula_rows}</tbody></table></div><p>Auf derselben stationären Lösung ist T<sub>N</sub> = 0. Ist E dort exakt null und das B-Intervall nullfrei, folgt w4 − w5 = 0. Diese Gleichheit wird aus den Gleichungen abgeleitet; sie wird nicht in die Archivboxen hineingeschnitten. Originalzustände, gehaltene Daten, Terminalslots und die 46/48 Variablen bleiben unverändert.</p><p>Die Aussage gehört zum endlichen stationären archived_pairs-Modell. Sie bestimmt weder einen physikalischen Materietransfer noch eine Eichsymmetrie. Die bekannte Beziehung y4 = y5 wird als bereits bewiesene Voraussetzung verwendet.</p></section>
<section id="faelle"><h2>Alle 32 unveränderten Archivfälle</h2><p>Die Dezimalanzeige dient der Lesbarkeit. Die aufklappbaren rationalen Grenzen sind die tatsächlichen exakten Einschliessungen. Jede E-Nullbewertung ist als eigener Record erhalten.</p><div class="scroll" tabindex="0"><table><thead><tr><th>Fall</th><th>B-Einschliessung</th><th>E</th><th>Stationäre Gewichtsaussage</th><th>C-Rang</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div></section>
<section id="pruefung"><h2>Unabhängige exakte Prüfung</h2><p>Zwei getrennte interne Implementierungen verwenden rationale Polynome und rationale Intervallgrenzen. Beide ursprünglichen Flusszeilen und sämtliche H/T/δw/B/E/K-Koeffizienten sind vollständig verglichen. Der Intervallvergleich erfasst auch alle gespeicherten Potenz-, Produkt-, Term- und Summenschritte.</p><table><tbody>{count_rows}</tbody></table><p>Plan, Eingaben, Code, Serialisierung und Umgebung waren vor der neuen Rechnung versiegelt. Zwei Symbolerstregister wurden vor ihrem Vergleich gebunden; die gemeinsam geprüfte Symbolik war vor den 64 Bewertungen versiegelt. Beide Intervallerstregister wurden vor ihrem Vollvergleich gebunden. Die internen Siegel belegen den Ablauf; sie sind keine externe Präregistrierung.</p><p>Die Grenzen betragen je symbolischer Familie 240 Sekunden und 200000 Monome je explizitem Polynom-Dictionary nach jedem Beitrag. Das ist keine globale Speichergrenze. Es gab keine neue Nullstellensuche, Boxkontraktion, Teilbox, Parameterwahl, Faktorsuche oder C-Rangrechnung.</p><div class="scroll" tabindex="0"><table><thead><tr><th>Beobachteter erster Prozess</th><th>Status</th><th>Sekunden</th><th>Exit</th></tr></thead><tbody>{process_rows}</tbody></table></div></section>
<section id="weiter"><h2>Bedeutung für den nächsten Schritt</h2><p>Der vorab lesende Theorieaudit aller 396 ursprünglichen C-Zellen bestätigt: w4 und w5 kommen in diesen Polynomen nicht vor. Das Einsetzen einer Gewichtsgleichheit würde die C-Matrix daher unverändert lassen. Alle 32 genauen stationären Ränge bleiben OPEN. Ein identischer weiterer Ranglauf würde diese Lücke nicht schliessen.</p><p>Der nächste begrenzte Auftrag steht im beigefügten <a href="Anschlussvertrag.md">Anschlussvertrag</a> und bleibt <strong>NEXT_CONTRACT_NOT_RUN</strong>. Er darf nicht als ausgeführtes Resultat gelesen werden.</p><p class="note">{esc(physical)}</p></section>
<section><h2>Quellen und zeitliche Einordnung</h2><p>Ausgangspunkt ist die veröffentlichte <a href="{BASE}native_c_rang_y4gleichy5_v0_1/README.md">C-Rangstudie</a> aus <a href="https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/473">PR #473</a>. Originalvertrag und Manifest sind mit dem aktuellen main-Stand bytegleich; alle vier übernommenen veröffentlichten Dateien passen zu ihren Git-Blob-Hashes. Die 493 wissenschaftlichen Quelldateien und fünf zusätzlichen Belege sind unverändert übernommen.</p><p class="note">{esc(chronology)}</p><p>Zwei interne exakte Implementierungen sind keine externe Replikation und kein formal verifizierter Beweisassistent. Keine physikalische oder eichreduzierte Freiheitsgradzahl wird behauptet.</p><ul><li><a href="Integrationsregister.json">Vollständige stationäre Schlussregeln</a></li><li><a href="Symbolvergleich.json">Vollständiger Symbolvergleich</a></li><li><a href="Wissenschaftliche_Validierung.json">Wissenschaftlicher Ergebnisnachweis</a></li><li><a href="Pruefplan.md">Vorab gebundener Prüfplan</a></li><li><a href="audit_theorie/ERGEBNISAUDIT.md">Unabhängiger Theorieaudit</a></li></ul></section>
<footer>Deterministisch aus geprüften Registern erzeugt. Keine neue wissenschaftliche Rechnung durch den Berichtbauer.</footer></main></body></html>
'''
    family_md='\n'.join(f'| {f["family"]} | `{f["B"]}` | `{f["E"]}` |' for f in families)
    md=f'''# {TITLE}

{lead}

## Exakte Identität

Nach der bewiesenen stationären Relation y4=y5 gilt `T_N = B_N (w4-w5) + E_N`.

| Ordnung | B | E |
| --- | --- | --- |
{family_md}

Die Identität und die nullfreien B-Einschliessungen beziehen sich auf die ursprünglichen stationären Lösungen. Keine Box wurde verändert. Der Vergleich mit K und −K steht im [Symbolvergleich](Symbolvergleich.json).

## Exakter Vollvergleich

{comparison['compared_polynomial_coefficient_cells']} Polynomkoeffizientenzellen; 64 B/E-Bewertungen je Implementierung; {data['compared_term_records']} Termrecords; {data['compared_power_steps']} Potenzschritte; {data['compared_interval_field_occurrences']} Intervallfelder und {data['compared_endpoint_occurrences']} Endpunkte. Null Abweichungen. Alle 498 Quellen bleiben unverändert.

Die beiden Programme besitzen getrennte rationale Arithmetik. Vier Phasensiegel und sechs tatsächliche erste wissenschaftliche Prozesse belegen den vorab festgelegten Ablauf. Der [Prüfplan](Pruefplan.md) und der [Serialisierungsvertrag](Serialisierung.md) beschreiben die Grenzen. Je symbolischer Familie gelten 240 Sekunden und 200000 Monome je explizitem Dictionary; das begrenzt nicht den Gesamtprozessspeicher.

## Stationärer Rang und Physik

Der vorab lesende Theorieaudit aller 396 ursprünglichen C-Zellen bestätigt die Abwesenheit von w4/w5. Eine Gewichtsgleichheit verändert C nicht. Alle 32 genauen stationären C-Ränge bleiben OPEN; es fand kein neuer Ranglauf statt. {physical}

## Reproduktion und Ausführungsstand

`python3 -B alles_pruefen.py` führt den vollständigen lesenden Zwölf-Stufen-Replay einschliesslich der geerbten C-Rangstudie aus. `SHA256SUMS` bindet das endgültige Paket. {chronology}

Interne Siegel sind keine externe Präregistrierung; die zwei Implementierungen sind keine externe Replikation und keine Beweisassistenten-Verifikation.

[HTML-Bericht]({HTML_NAME}) · [Alle 32 Fälle](Integrationsregister.json) · [Quellenaudit](audit_quellen/Quellenaudit.md) · [Theorieaudit](audit_theorie/ERGEBNISAUDIT.md) · [Nächster Vertrag — NOT_RUN](Anschlussvertrag.md)
'''
    validation={'schema':'native_weight_difference_scientific_validation_v0_1','execution_status':'PASS',
                'scientific_summary':summary,'family_identities':families,'source_files_preserved':498,
                'comparison_counts':{k:v for k,v in data.items() if k.startswith('compared_')},
                'symbolic_coefficient_cells':comparison['compared_polynomial_coefficient_cells'],
                'differences':0,'observed_first_processes':processes,
                'phase_seals':{p:sha(p) for p in ['Planversiegelung.json','Symbol_Erstversiegelung.json','Symbolversiegelung.json','Intervall_Erstversiegelung.json']},
                'final_replays':'PENDING_SEPARATE_OBSERVED_DELIVERY_EVIDENCE',
                'new_study_publication_status':'NOT_YET_PUBLISHED_TO_GITHUB','P3':'HOLD',
                'pilot_radii':'8 NOT_RUN','P3_checkpoints':'60 NOT_RUN',
                'external_preregistration_claimed':False,'external_replication_claimed':False,
                'proof_assistant_verification_claimed':False,'new_C_rank_computation':False}
    return {HTML_NAME:html_text.encode(),'README.md':md.encode(),'Wissenschaftliche_Validierung.json':encoded(validation)}

def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
    audit=subprocess.run([sys.executable,'-B','audit_quellen/ergebnisse_pruefen.py','--check'],cwd=ROOT,capture_output=True)
    assert audit.returncode==0 and not audit.stderr,(audit.stdout.decode(),audit.stderr.decode())
    outputs=build()
    for name,contents in outputs.items():
        if a.check:assert (ROOT/name).read_bytes()==contents,('report differs',name)
        else:
            with (ROOT/name).open('xb') as f:f.write(contents)
    print(json.dumps({'execution_status':'PASS','report_files':{p:hashlib.sha256(v).hexdigest() for p,v in outputs.items()},
                     'new_scientific_evaluations':0},sort_keys=True))

if __name__=='__main__':main()
