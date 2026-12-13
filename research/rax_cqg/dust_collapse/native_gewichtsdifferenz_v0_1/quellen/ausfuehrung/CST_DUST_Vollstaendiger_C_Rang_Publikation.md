# Publikationsvermerk: vollständiger C-Rang unter y4=y5

Stand: **9. Dezember 2026, Europe/Zurich**. Dieser Vermerk begleitet die Veröffentlichung der abgeschlossenen Studie `native_c_rang_y4gleichy5_v0_1`. Ausgangspunkt ist die Dichtestudie aus [PR #472](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/472), Commit `93806d1969d8bcfeff94dd0a6914e65a9011805e`. Das neue Paket enthält **493 Dateien**, darunter **428 unveränderte Quellen**: die 423 Dateien der Dichtestudie sowie fünf gesondert übernommene Ausführungs- und Publikationsbelege. Die Veröffentlichung übernimmt die vorhandene Rechnung und ihre tatsächlichen Laufbelege; sie führt keinen neuen wissenschaftlichen Versuch aus.

## Ergebnis und Geltungsbereich

Die Dichtegleichungen hatten bereits `y4=y5` auf allen 32 geerbten stationären Lösungsmengen bewiesen. Damit verschwindet der frühere feste Minor. Die Anschlussfrage betrifft deshalb die **vollständige ursprüngliche Matrix `C=∂G/∂q`**, deren Rang durch das Verschwinden eines einzelnen Minors nicht bestimmt ist.

Die [vollständige Studie](../native_c_rang_y4gleichy5_v0_1/README.md) behandelt alle **396 ursprünglichen C-Zellen** mit der festen Spaltenfolge `q=(w7,w8,w9,w10,tau,W)`. Erst nach Übernahme des bereits differenzierten C wird `φ(y4)=y5` eingesetzt. Die ursprünglichen Variablenfolgen mit 46 beziehungsweise 48 Namen bleiben erhalten; ein reduziertes G wird nicht neu differenziert.

| Ordnung | Vollständige Matrix | Eingeschränkter generischer Rang | Fester Zeuge | Exakter stationärer Rang |
| --- | --- | --- | --- | --- |
| N25 | 32×6 | 6 | 48 Terme; 16 nullhaltige Intervalle | 16 OPEN |
| N26 | 34×6 | 6 | 48 Terme; 16 nullhaltige Intervalle | 16 OPEN |

**Beide Matrizen behalten Rang 6 über dem rationalen Funktionenkörper. Alle 32 exakten stationären Ränge bleiben OPEN.** Die festgelegten Zeugenintervalle enthalten null jeweils strikt im Innern. Damit wird weder stationärer Rang 6 noch ein stationärer Rangabfall zertifiziert. Die obere Schranke 6 verschärft die aus sechs Spalten folgende Schranke nicht. Eine Übertragung auf `Rang(D_q u)` bleibt an dieselbe geerbte M-Regularität und stationäre Existenz gebunden. Matrixränge sind keine Zählung physikalischer oder eichreduzierter Freiheitsgrade.

## Vollständiger exakter Abgleich

Die feste fraktionsfreie Elimination verarbeitet alle sechs Originalspalten. Pivotwahl und Zeilenfolge sind vorgegeben; formale Divisionen werden durch Nullreste und exakte Identitäten belegt. Auch die vollständigen abschliessenden Nullblöcke werden geprüft. Der jeweils festgelegte Minor wird vor jeder Intervallbewertung gebunden und unabhängig über Leibniz- beziehungsweise Laplace-Expansion berechnet.

Der [Symbolvergleich](../native_c_rang_y4gleichy5_v0_1/Symbolvergleich.json) bestätigt **920 Eliminationsidentitäten und 27 635 gespeicherte Polynomkoeffizientenzellen**, einschliesslich ursprünglicher und eingeschränkter Matrizen, ohne Abweichung. Das [Integrationsregister](../native_c_rang_y4gleichy5_v0_1/Integrationsregister.json) bestätigt **32 Zeugenbewertungen je Implementierung**, **1 536 Termdatensätze**, **9 216 Potenzschritte**, **32 288 Intervallfeld-Vorkommen** und **64 576 Endpunktvorkommen**, ebenfalls ohne Abweichung. Neue Wurzeln, Parameterpunkte, Boxkontraktionen, Teilboxen und zusätzliche Zeugen gehören nicht zu diesem Versuch.

Vier Phasensiegel binden den Ablauf; **461 Dateien waren vor der wissenschaftlichen Ausführung versiegelt**. Alle sechs tatsächlich beobachteten wissenschaftlichen Erst- und Vergleichsprozesse bestehen. Das grösste explizite Polynom-Dictionary enthält 1 389 Monome, in allen vier Kombinationen aus Ordnung und Implementierung. Die festen Grenzen betragen 200 000 Monome je Dictionary nach jedem Beitrag und 240 Sekunden je symbolischer Familie. Daraus folgt keine globale Speichergrenze. Interne Siegel sind keine externe Präregistrierung; zwei interne Implementierungen sind keine externe Replikation oder Beweisassistenten-Verifikation.

## Tatsächliche abschliessende Wiederholungen

Der [separate tatsächliche Validierungsnachweis](CST_DUST_Vollstaendiger_C_Rang_Validierung.json) dokumentiert zwei real ausgeführte abschliessende lesende Replays, einschliesslich der vollständigen übernommenen Dichtestudienkette:

| Geprüftes Paket | Tatsächlich beobachtete Sekunden | Ergebnis |
| --- | ---: | --- |
| Original | 146.3273783520017 | 12/12 Stufen PASS |
| Frische Extraktion der endgültigen ZIP-Datei | 146.3028824139983 | 12/12 Stufen PASS |

In jedem Lauf bleiben Dateimenge, Bytes, Änderungszeiten und Modi aller **493 Dateien** unverändert. Beide Pakete haben dieselben Dateinamen und Bytes; auch ihre vollständigen Standardausgaben sind byteidentisch. Deren gemeinsamer SHA-256 lautet `fe843858069dac866f85cda37131e459f5aed364dfeb507840357e9aa8d0345b`. Der Nachweis enthält die tatsächlichen Prozessprotokolle und Vorher-/Nachher-Inventare sowie die sechs Erstprozesse, drei synthetische Kontrollprozesse, sechs Auditregister und vier Siegel.

### Historische Statusfelder bleiben erhalten

Die unveränderlichen wissenschaftlichen Berichte wurden nach der Rechnung, aber vor den beiden abschliessenden Replays erzeugt. Ihr `PENDING_SEPARATE_OBSERVED_DELIVERY_EVIDENCE` beschreibt diesen Erstellungszeitpunkt. Die [interne wissenschaftliche Validierung](../native_c_rang_y4gleichy5_v0_1/Wissenschaftliche_Validierung.json) behauptet diese späteren Läufe daher nicht. Der separate tatsächliche Nachweis belegt sie anschliessend am endgültigen Paket. Auch dessen `NOT_YET_PUBLISHED_TO_GITHUB` entstand vor der GitHub-Veröffentlichung. Diese Felder werden nicht nachträglich umgeschrieben; Ausführung, wissenschaftlicher Befund und spätere Publikation bleiben nachvollziehbar getrennt.

## Auslieferungsdateien und Bindungen

Der [vollständige Studienordner mit Quellen und Prüfcodes](../native_c_rang_y4gleichy5_v0_1/) und das Original-ZIP enthalten dieselben wissenschaftlichen Paketdateien. Der HTML-Bericht ist eigenständig lesbar. Die folgenden SHA-256-Werte binden die übergebenen Originaldateien:

| Datei | Bytes, soweit aufgeführt | SHA-256 |
| --- | ---: | --- |
| [HTML-Bericht](../native_c_rang_y4gleichy5_v0_1/CST_DUST_Vollstaendiger_C_Rang.html) | 50 495 | `343c280caf62d9930a7f93af97297a20a91d9d135fff950a46b09eadca07864c` |
| [Original-Reproduktionspaket](../packages/CST_DUST_Vollstaendiger_C_Rang_Reproduktion.zip) | 10 564 302 | `4d160013b36adc28177b69153daca99e0fe1c0f4bab2f2ef1009dd47e22ba0ec` |
| [Tatsächlicher abschliessender Validierungsnachweis](CST_DUST_Vollstaendiger_C_Rang_Validierung.json) | 5 021 979 | `24a49238788f44ec9407ec462f26aabd50f18b343014c6edcc25220102f0900b` |
| [Paketmanifest](../native_c_rang_y4gleichy5_v0_1/SHA256SUMS) | — | `6161c67e829966b89c3b29713b8d59b642d90b20d70961f77fab0a1ed0aabd0a` |
| [Nächster Anschlussvertrag](../native_c_rang_y4gleichy5_v0_1/Anschlussvertrag.md) | — | `6dce3b5ad00608d735e934bad04f9936c376be6ae83d83295bd8db600f74ff1e` |

Der dokumentierte Wiederholungseinstieg ist `python -B alles_pruefen.py` im entpackten Studienordner. Die gebundene [Laufumgebung](../native_c_rang_y4gleichy5_v0_1/Laufumgebung.json) beschreibt die Voraussetzungen einschliesslich der geerbten Prüfungen.

## Festgelegte Fortsetzung und offene physikalische Fragen

Der nächste Vertrag bleibt **NEXT_CONTRACT_NOT_RUN**. Er bildet die ursprüngliche Differenz `G_flow_y4-G_flow_y5`, setzt danach `y4=y5` ein und teilt monisch durch `w4-w5`: `T_N=B_N(w4-w5)+E_N`. Vorgesehen sind die festen symbolischen Vergleiche mit dem geerbten `K` und `-K` sowie **64 B/E-Intervallbewertungen je Implementierung** auf denselben 32 Boxen. Gewichtsgleichheit `w4=w5` wird derzeit weder vorausgesetzt noch bewiesen. Der Vertrag enthält keinen weiteren C-Ranglauf.

**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.** Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben **NOT_DERIVED**. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung bleiben **NOT_PROVED**. Diese Veröffentlichung ändert keine dieser Grenzen.
