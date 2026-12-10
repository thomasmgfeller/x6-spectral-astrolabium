# Publikationsvermerk: stationäre Gewichtsdifferenz nach y4=y5

Stand: **10. Dezember 2026, Europe/Zurich**. Dieser Vermerk begleitet die Veröffentlichung der abgeschlossenen Studie `native_gewichtsdifferenz_v0_1`. Ausgangspunkt ist die vollständige C-Rangstudie aus [PR #473](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/473), Commit `1e728481b329ae58b5779ddf211e6e86c881d5da`; der gelesene Repository-Stand ist `39ed9c195c6b1da8c4eaccdf5665dbd2e46dcd77`. Das neue Paket enthält **572 Dateien**, darunter **498 unveränderte Quellen**: die 493 Dateien der C-Rangstudie und fünf gesondert übernommene Ausführungs- und Publikationsbelege. Die Publikation übernimmt die vorhandene Rechnung samt tatsächlichen Laufbelegen und führt keinen neuen wissenschaftlichen Versuch aus.

## Ergebnis und Geltungsbereich

Die geerbte Dichtestudie hatte `y4=y5` auf allen 32 benannten stationären Lösungsmengen bewiesen. Die nachfolgende vollständige C-Rangstudie erhielt generischen Rang sechs in beiden Ordnungen, liess aber alle 32 genauen stationären Ränge offen. Ihr festgelegter Fluss-/Gewichtsanschluss ist jetzt abgeschlossen.

Die [vollständige neue Studie](../native_gewichtsdifferenz_v0_1/README.md) übernimmt die ursprünglichen Gleichungszeilen `flow_y4` und `flow_y5`, bildet ihre Differenz und setzt erst danach die bereits bewiesene Relation `y4=y5` ein. Die vollständigen Variablenfolgen mit 46 beziehungsweise 48 Namen bleiben erhalten. Exakte monische Division durch `w4-w5` ergibt

`T_N = B_N (w4-w5) + E_N`.

| Ordnung | Originalzeilen, nullbasiert | Terme je ursprünglicher Flow-Zeile | B | E | Stationäres Ergebnis |
| --- | --- | ---: | --- | --- | --- |
| N25 | 12, 13 | 16 | `-8 y0+16 y1-9 y2+y3` | identisch 0 | 16 Fälle `w4=w5` |
| N26 | 13, 14 | 18 | `-8 y0+16 y1-9 y2+y3` | identisch 0 | 16 Fälle `w4=w5` |

Alle **32 B-Einschliessungen sind strikt positiv**. Beide E-Polynome haben eine leere Termliste; alle E-Intervalle sind exakt `[0,0]`. Auf jeder geerbten stationären Lösungsmenge verschwindet die ursprüngliche Flow-Differenz. Die exakte Identität und das nullfreie B beweisen deshalb **w4=w5 in 32 von 32 Fällen**. Kein Fall beweist eine Gewichtsdifferenz, kein Fall bleibt unentschieden. Diese Gleichheit gilt auf den stationären Lösungsmengen; die vollständigen kartesischen Archivboxen werden dadurch nicht verändert oder kontrahiert.

Die beiden vorab festgelegten symbolischen Vergleiche `B=K` und `B=-K` sind in beiden Ordnungen **falsch**. Es wurde kein weiterer B/K-Vergleich ausgeführt. Neue Wurzeln, Parameterpunkte, Teilboxen, Kontraktionen oder alternative Zeugen gehören nicht zu diesem Versuch.

## Vollständiger exakter Abgleich

Der [Symbolvergleich](../native_gewichtsdifferenz_v0_1/Symbolvergleich.json) bestätigt **146 gespeicherte Polynomkoeffizientenzellen**, davon 70 für N25 und 76 für N26, sowie **20 Identitätsprüfungen** ohne Abweichung. Der Vergleich umfasst die vollständigen symbolischen Familieninhalte beider Implementierungen. Das [Integrationsregister](../native_gewichtsdifferenz_v0_1/Integrationsregister.json) bestätigt **64 B/E-Polynomintervallbewertungen je Implementierung**, **128 Termdatensätze**, **128 Potenzschritte**, **960 Intervallfeld-Vorkommen** und **1 920 Endpunktvorkommen**, ebenfalls ohne Abweichung.

Vier Phasensiegel binden den Ablauf; **536 Dateien waren vor der wissenschaftlichen Ausführung versiegelt**. Alle sechs tatsächlich beobachteten wissenschaftlichen Erst- und Vergleichsprozesse bestehen. Die beiden Implementierungen besitzen getrennte rationale Arithmetik. Die festen Ressourcenregeln sind im [Prüfplan](../native_gewichtsdifferenz_v0_1/Pruefplan.md) und im [Serialisierungsvertrag](../native_gewichtsdifferenz_v0_1/Serialisierung.md) dokumentiert: 240 Sekunden je symbolischer Familie und 200 000 Monome je explizitem Dictionary nach jedem Beitrag. Daraus folgt keine globale Speichergrenze. Interne Siegel sind keine externe Präregistrierung; zwei interne Implementierungen sind keine externe Replikation oder Beweisassistenten-Verifikation.

## Gewichtsgleichheit und weiterhin offener stationärer Rang

Der rein lesende [Theorieaudit](../native_gewichtsdifferenz_v0_1/audit_theorie/ERGEBNISAUDIT.md) bestätigt die Abwesenheit von `w4` und `w5` in sämtlichen **396 ursprünglichen C-Zellen**. Ein weiterer Ranglauf, der allein zusätzlich `w4=w5` einsetzte, würde deshalb dieselbe Matrix prüfen. **Es fand kein neuer C-Ranglauf statt. Alle 32 genauen stationären C-Ränge bleiben OPEN.** Die neue Gewichtsgleichheit beweist weder stationären Rang sechs noch einen Gesamtrangabfall.

Die geerbten Existenz- und Regularitätsaussagen bleiben an dieselben ursprünglichen Zustandshashes gebunden. Eine Rangübertragung auf `D_q u` setzt weiterhin die geerbte M-Regularität und stationäre Existenz voraus. Die zwei stationären Relationen `y4=y5` und `w4=w5` liefern keine physikalische oder eichreduzierte Freiheitsgradzählung. Die Aussagen betreffen das endliche stationäre modifizierte `archived_pairs`-Modell; eine physikalische Singularitätsauflösung wird nicht behauptet.

## Tatsächliche abschliessende Wiederholungen

Der [separate tatsächliche Validierungsnachweis](CST_DUST_Stationaere_Gewichtsdifferenz_Validierung.json) dokumentiert zwei real ausgeführte abschliessende lesende Replays, einschliesslich der vollständigen übernommenen C-Rangstudienkette:

| Geprüftes Paket | Tatsächlich beobachtete Sekunden | Ergebnis |
| --- | ---: | --- |
| Original | 300.86317817099984 | 12/12 Stufen PASS |
| Frische Extraktion der endgültigen ZIP-Datei | 300.339768132 | 12/12 Stufen PASS |

In jedem Lauf bleiben Dateimenge, Bytes, Änderungszeiten und Modi aller **572 Dateien** unverändert. Beide endgültigen Pakete haben dieselben Dateinamen und Bytes; auch ihre vollständigen Standardausgaben sind byteidentisch. Der gemeinsame SHA-256 der Standardausgabe lautet `0227c9b39f61257b87751e5260648eadf59565f0ac52f977c07a3d4597200ef2`. Der Nachweis enthält die tatsächlichen Prozessprotokolle und Vorher-/Nachher-Inventare sowie die sechs Erstprozesse, drei synthetische Kontrollprozesse, sechs Auditregister und vier Phasensiegel.

### Historische Statusfelder bleiben erhalten

Die unveränderlichen wissenschaftlichen Berichte wurden nach den sechs beobachteten wissenschaftlichen Erst- und Vergleichsprozessen, aber vor den beiden abschliessenden Replays erzeugt. Ihr `PENDING_SEPARATE_OBSERVED_DELIVERY_EVIDENCE` beschreibt diesen Erstellungszeitpunkt. Die [interne wissenschaftliche Validierung](../native_gewichtsdifferenz_v0_1/Wissenschaftliche_Validierung.json) behauptet diese späteren Läufe daher nicht. Der separate tatsächliche Nachweis belegt sie anschliessend am endgültigen Paket.

Auch `NOT_YET_PUBLISHED_TO_GITHUB` in den gebundenen wissenschaftlichen und tatsächlichen Nachweisen entstand vor der GitHub-Veröffentlichung. Diese historischen Felder bleiben unverändert. Sie dokumentieren keine laufende Statusabfrage des Repositorys. Ausführung, wissenschaftlicher Befund und spätere Publikation bleiben so zeitlich nachvollziehbar. Der vorliegende Publikationsvermerk ergänzt die Navigation und die Auslieferungsbindungen, ohne die versiegelten Studienbytes zu ändern.

## Auslieferungsdateien und Bindungen

Der [vollständige Studienordner mit Quellen und Prüfcodes](../native_gewichtsdifferenz_v0_1/) und das Original-ZIP enthalten dieselben wissenschaftlichen Paketdateien. Der HTML-Bericht ist eigenständig lesbar; seine [öffentliche Berichtsadresse](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/native_gewichtsdifferenz_v0_1/CST_DUST_Stationaere_Gewichtsdifferenz.html) gehört zur GitHub-Pages-Ausgabe dieses Repositorys. Die folgenden SHA-256-Werte binden die übergebenen Originaldateien:

| Datei | Bytes, soweit aufgeführt | SHA-256 |
| --- | ---: | --- |
| [HTML-Bericht](../native_gewichtsdifferenz_v0_1/CST_DUST_Stationaere_Gewichtsdifferenz.html) | 23 620 | `23be3a66cc5228b56b64a849d9998b8e92b41709d0a09d7ba0100ea61a3180a3` |
| [Original-Reproduktionspaket](../packages/CST_DUST_Stationaere_Gewichtsdifferenz_Reproduktion.zip) | 12 324 203 | `028e782d0b5b613ec96b993dc1ce58001b7a2f2983f7413ec3252ded6d1a0741` |
| [Tatsächlicher abschliessender Validierungsnachweis](CST_DUST_Stationaere_Gewichtsdifferenz_Validierung.json) | 5 768 235 | `6c3a131f870886891ea59300139dd4f65ae867327a67fef601eddb9370904f99` |
| [Paketmanifest](../native_gewichtsdifferenz_v0_1/SHA256SUMS) | — | `85dd07925ff3554d765a61654214be42e8ba2559e6a23cc923923e91e9d408f1` |
| [Nächster Anschlussvertrag](../native_gewichtsdifferenz_v0_1/Anschlussvertrag.md) | — | `62e5db9c1f88f96ff1ed0f9f657f5405b951947a8c7f455b8963f1c9d71ab21b` |

Der dokumentierte Wiederholungseinstieg ist `python3 -B alles_pruefen.py` im entpackten Studienordner. Die gebundene [Laufumgebung](../native_gewichtsdifferenz_v0_1/Laufumgebung.json) beschreibt die Voraussetzungen einschliesslich der geerbten Prüfungen. Die abgeschlossenen finalen Replays sind von diesen Reproduktionsanweisungen und von den ursprünglichen sechs wissenschaftlichen Prozessen getrennt dokumentiert.

## Festgelegte Fortsetzung und offene physikalische Fragen

Der [neue feste Anschlussvertrag](../native_gewichtsdifferenz_v0_1/Anschlussvertrag.md) bleibt **NEXT_CONTRACT_NOT_RUN**. Er untersucht ausschliesslich die Faktoren der **beiden bereits gespeicherten aktuellen 48-Term-Zeugen** aus der C-Rangstudie, je einen für N25 und N26. Vorgegeben sind eine rationale Faktorzerlegung je Ordnung, exakte Rückexpansion in zwei getrennten Implementierungen und anschliessende Faktor- und Produktintervalle auf genau denselben 32 Originalboxen. Die ursprünglichen Zeugen, Zeilenfolgen, Variablenfolgen und alten Intervalle bleiben gebunden; ein anderer Minor wird nicht gewählt.

Die Faktorzerlegungen, Rückexpansionen und neuen Faktorintervalle dieses Anschlusses wurden in der Gewichtsstudie nicht ausgeführt. Es gibt keinen zusätzlichen Rangeliminationslauf. Nullhaltige Intervalle allein beweisen weiterhin keine stationäre Nullstelle und keinen Rangdefekt der gesamten Matrix.

**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.** Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben **NOT_DERIVED**. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung bleiben **NOT_PROVED**. Diese Veröffentlichung ändert keine dieser Grenzen.
