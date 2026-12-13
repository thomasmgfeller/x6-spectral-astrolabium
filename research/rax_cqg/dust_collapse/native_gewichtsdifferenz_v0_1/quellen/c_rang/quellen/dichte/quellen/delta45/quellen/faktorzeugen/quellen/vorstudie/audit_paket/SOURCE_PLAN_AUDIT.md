# Quellen-, Plan- und Eingabenaudit vor den Rangzeugenintervallen

Stand: 9. Dezember 2026, Europe/Zurich. **PASS; keine offenen Eingabeblocker.** Dieser Audit hat keine Rangrechnung, keinen neuen Minor, keine Bewertung eines Rangzeugen und keinen wissenschaftlichen Vollreplay ausgeführt. Alle bisherigen Dateien bleiben unverändert. Die beiden neuen übernehmbaren Dateien liegen zunächst ausschließlich im äußeren Auditordner.

## 1. Ausgangspunkt und neue Planfixierung

Die veröffentlichte gemischte Randkartenstudie aus PR #468, Merge `c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970`, besitzt 197 versiegelte Dateien und 196 Manifest-Einträge. Das Manifest mit SHA-256 `cb407034f1f9c19e5a72e283624b2841ca0bb543ff54c67063b7335c27d1ca38` ist vollständig gültig. Der neue Snapshot enthält exakt diese Dateien und Hashes. Die ursprünglichen Bytes, Dateimenge und Änderungszeiten wurden durch diesen Audit nicht geändert.

Der vollständig gelesene neue Plan hat SHA-256 `3632297809c18425298e7b62fe323fc9e0053bd792a67db58ae183cdb12c59ac`; das neue vollständige Quelleninventar hat SHA-256 `e4cb6f8f1a069c8ed294375194c954efb66e20bf84ccc06a465d00cd6547703f`. Der veröffentlichte Anschlussvertrag bleibt bytegleich mit SHA-256 `31ee4add196cbae9c900788141a6f5e674711fd00b984fc106ae8a59943bf08f`.

Plan und Vertrag stimmen überein: zwei tatsächliche C-Blöcke mit 32×6 beziehungsweise 34×6 Einträgen, unveränderte q-Reihenfolge, festgelegte exakte Pivotwahl, getrennte Festlegung vor der Bewertung, genau 32 ursprüngliche Endboxen und keine zusätzliche Auswahl anhand späterer Intervalle. Die Ressourcenbegrenzung, restlose symbolische Division und Offenlassung bei einem Abbruch sind ausdrücklich festgehalten. Der Plan unterscheidet den generischen Rang vom Rang auf stationären Zuständen und hält die bisherigen wissenschaftlichen Grenzen aufrecht.

## 2. Verbindliche Datenquellen

Die folgenden Pfade sind relativ zur **aufgenommenen gemischten Vorstudie**. Relativ zum neuen Studienverzeichnis ist jeweils ein zusätzliches `quellen/vorstudie/` voranzustellen.

| Inhalt | Pfad in der gemischten Vorstudie | SHA-256 |
| --- | --- | --- |
| Vollständige gemischte Polynome und Variablenrollen | `Gemischte_Karte_Register.json` | `56a6e9828a0e5b208a0e50a25f383bc63f0200091f36675586e9c05410880881` |
| Verbindliche letzte Zustandsboxen | `quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/audit_intervalle/Intervallregister.json` | `98ef196904243e75241da02bb99cae7059c6f8e7be7858b8b96fe8b2e7b02b5e` |
| Rückverweise der Randantwort auf diese Zustände | `quellen/vorstudie/quellen/vorstudie/audit_intervalle/Antwortregister.json` | `ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8` |
| Ursprüngliche Zertifikate und freie Radien | `quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/audit_herkunft/Zertifikatsregister.json` | `cb8cb4a56999f28982ce1b84a3993a542c4df9119c644362151b6e21e57f4edc` |
| Gepinnte ursprüngliche vollständige Zustände und gehaltene Intervalle | `quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/quellen/vorstudie/audit_herkunft/source/Stationaritaetsdaten.json.gz` | `d81a72a11e5f4cd64af65c9dbf2fde795a2499925ad997ac89fc7c9ec52fbc9f` |

Alle Dateipins wurden unabhängig geprüft. Das verbindliche Kovektorregister hat Schema `early_boundary_covectors_interval_register_v0_1`; das Antwortregister hat Schema `boundary_response_interval_register_v0_1`. Deren Fallmengen sind exakt identisch: N25 und N26, jeweils heavy und light, jeweils m=20,…,27. Das zusätzliche Roharchiv enthält daneben zwei alte N23-Fälle; diese gehören ausdrücklich nicht zu den 32 neuen Eingaben.

## 3. Schema und vollständige Zustandsprüfung

Pro Fall wird ausschließlich `cases[name].final_state` aus dem Kovektorregister übernommen. Der Zustand enthält genau `coeff`, `order`, `side`, `y` und `w`. Beide Koordinatenfelder besitzen N Einträge als originale kanonische rationale `[lo,hi]`-Strings.

Die Hashbildung ist verbindlich:

```python
json.dumps(state, sort_keys=True, ensure_ascii=False,
           separators=(',', ':')).encode()
```

Es gibt keinen angehängten Zeilenumbruch. Für alle 32 Fälle stimmt der daraus gebildete SHA-256 sowohl mit `final_state_sha256` im Kovektorregister als auch mit `source_final_state_sha256` im Antwortregister überein. Zusätzlich stimmt der Hash des vollständigen Kovektor-Falldatensatzes mit `source_case_sha256` im Antwortregister überein.

Unabhängig geprüft wurden sämtliche **1.632 Koordinatenintervalle**. Ihre Endpunkte sind geordnet und exakt rationale Originalstrings. Die finalen Intervalle liegen innerhalb der ursprünglichen archivierten Boxen. Alle **576 gehaltenen Parameterintervalle** sind unverändert mit der gepinnten Rohquelle identisch. Die **928 freien Endintervalle** stimmen mit gespeichertem Zentrum plus/minus dem letzten archivierten Radius überein. Die fünf früher gespeicherten Radienübergänge bilden unverändert die dokumentierte Folge; es wurde keiner dieser Bildschritte neu ausgeführt. Die **128 festen Nullgewichtsintervalle** bleiben `[0,0]`.

## 4. Richtige Namen und Rollen

| Rolle | N25 | N26 |
| --- | --- | --- |
| Terminalplatz | 24 | 25 |
| tau | `final_state.y[24]` | `final_state.y[25]` |
| W | `final_state.w[24]` | `final_state.w[25]` |
| Ursprüngliche freie Uhren | 16 | 17 |
| Ursprüngliche freie Gewichte | 12 | 13 |
| z | 28 Namen | 30 Namen |
| u=(z,l) | 32 Namen | 34 Namen |
| Alle aktiven Zustandsnamen ohne pbar | 46 | 48 |

Für alle anderen aktiven Plätze werden yi und wi direkt auf den entsprechenden ursprünglichen Arrayeintrag abgebildet. Die vier Gewichte w15,w17,w20,w22 sind feste Stratumdaten und stehen zusätzlich unverändert im vollständigen final_state; ihre Uhren gehören weiterhin zu den freien Variablen. Die Terminalvariablen werden ausschließlich unter tau und W geführt. y7 bleibt ein eigenständiger später Uhrplatz.

Die sechs q-Spalten sind unverändert `w7,w8,w9,w10,tau,W`, also die letzten sechs Spalten des gepinnten G_c-Registers. Ihre 396 gespeicherten Einträge wurden ausschließlich hinsichtlich Schema, Beschriftungen und Variablennamen gelesen; keine neue Ableitung, Elimination oder Zeugenbewertung erfolgte. Alle dort vorkommenden Namen besitzen eine eindeutige Eingabenzuordnung.

pbar gehört zu den formalen Kartenargumenten, besitzt aber keinen zusätzlichen unabhängigen Platz im physikalischen Zustandsarray. Bei der partiellen q-Ableitung von `G=(F,Q_e/38-pbar)` verschwindet sein additiver Beitrag. Die gepinnten letzten sechs G_c-Spalten enthalten entsprechend keine pbar-Variablen. Es werden keine künstlichen pbar-Intervalle, Punktmitten oder frei kombinierten Kovektorboxen erzeugt. Die spätere Auswertung muss jede außerhalb von `variable_intervals` vorkommende Variable als fehlende zulässige Eingabe behandeln.

## 5. Übernehmbare Eingaben und Prüfer

`Eingabenregister.json` enthält alle 32 vollständigen final_state-Objekte, ihre ursprünglichen Hashes, die Variablenordnungen und sämtliche **1.504 aktiven Namensintervalle**. Die verlangte Schnittstelle ist:

```text
cases[name]['variable_intervals']
cases[name]['final_state']
cases[name]['source_final_state_sha256']
```

Die Werte in `variable_intervals` sind die originalen `[lo,hi]`-Strings. Die Hashpins der Quellen, des neuen Plans, des neuen Quelleninventars und des Prüfcodes sind im Register enthalten. Maschinen- oder scratchabhängige absolute Pfade und Zeitstempel gehen nicht in dieses reproduzierbare Register ein.

| Übernehmbare Datei | Bytes | SHA-256 |
| --- | ---: | --- |
| `eingaben_pruefen.py` | 19.533 | `3b0f75457c5ef8b7391708517c97a639009002b016991a0e40d11975f6fca3c1` |
| `Eingabenregister.json` | 1.448.010 | `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5` |

Beide Dateien sind für das Wurzelverzeichnis der neuen Studie vorgesehen. Dort genügt `python -B eingaben_pruefen.py`; alternativ ist `--check` zulässig. Der Standardlauf reproduziert das Register bytegleich und schreibt nichts. Der tatsächliche Standardlauf wurde beobachtet: PASS, alle 197 Quellbytes sowie Code, Register und ihre Änderungszeiten unverändert. `EINGABEN_QA.json` hält diese Beobachtung fest.

`--write` ist ausschließlich ein Aufbaukommando. Es wird bereits vor dem Lesen der Quellen verweigert, wenn die Studie versiegelt ist; eine zweite Prüfung liegt vor dem Schreibzugriff. Schreibziele innerhalb der erhaltenen Quellen oder unter einem versiegelten Ausgabeverzeichnis werden ebenfalls verweigert. Der Schreibschutz wurde an einem gesonderten temporären Siegelfall erfolgreich geprüft; keine Eingabequelle wurde dafür verändert.

## 6. Zulässige spätere Intervallbewertung

Vor der ersten Bewertung müssen symbolische Rangzeugen, zugehöriger Code und dieses Eingabenregister gemeinsam gehasht vorliegen. Danach ist pro Fall genau der vorher festgelegte Zeuge der zugehörigen Ordnung zu bewerten. Das Ergebnis darf die Auswahl nicht beeinflussen.

Die expandierte kanonische Termliste bleibt in ihrer festgelegten lexikographischen Reihenfolge. Koeffizienten und Endpunkte werden als Fraction verarbeitet. Für eine ungerade natürliche Potenz werden die Potenzen der geordneten Endpunkte verwendet. Für eine gerade positive Potenz ist bei einem nullhaltigen Intervall die Untergrenze null und die Obergrenze das Maximum der beiden Endpunktpotenzen; andernfalls gelten Minimum und Maximum dieser Potenzen. Potenz null ergibt `[1,1]`. Produkte verwenden die vier exakten Endpunktprodukte, Summen die exakten unteren beziehungsweise oberen Summen. Ein negativer Koeffizient vertauscht die entsprechend skalierten Grenzen.

Das ist eine konservative Bewertung auf der unveränderten vollständigen Box. Wiederkehrende Variablen dürfen weder durch Mittelpunkte ersetzt noch durch neue stationäre Substitutionen, Teilboxen oder Faktorisierungen für günstigere Grenzen verändert werden. Die bereits beseitigten symbolischen Hilfsnenner der Bareiss-Rechnung sind von einem verbliebenen Nenner des auszuwertenden Ausdrucks zu unterscheiden. Der direkt geprüfte vollständig expandierte Minor muss ein rationales Polynom sein. Ein ungesicherter verbliebener variabler Nenner oder eine fehlende benötigte Eingabe führt zu NOT_CERTIFIED.

Ein nullfreies Zeugenintervall liefert die untere Rangschranke r auf der ganzen Box. Zusammen mit der gültigen globalen symbolischen oberen Schranke folgt exakt Rang r. Ein nullhaltiges Intervall bleibt OPEN und beweist keinen Rangabfall. Der generische Rang allein wird nicht auf einen stationären Zweig übertragen. Der bisher nachgewiesene reguläre gemischte Jacobian bleibt Voraussetzung für die Aussage über die Ableitung `D_q u=-M^-1 C`.

## 7. Noch nicht behauptete Ergebnisse

Dieser Bericht behauptet keine Rangzahl und keine erfolgreiche oder erfolglose Rangzeugenbewertung. Die wissenschaftlichen Ergebnisse der neuen Studie und ihre abschließenden Vollreplays werden später getrennt geprüft. Ein vollständiger Replay durch diesen Agenten wird nur auf ausdrückliches Startsignal ausgeführt.

P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung bleiben NOT_PROVED. Es wurden keine neuen Wurzeln, Parameterpunkte, Bildschnitte oder Domänen eingeführt.
