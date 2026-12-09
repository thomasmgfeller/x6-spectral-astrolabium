# Publikationsnotiz: kanonische Faktorzeugen auf unveränderten Archivboxen

Stand: 9. Dezember 2026, Europe/Zurich. Veröffentlichung auf GitHub und
Zusammenführung auf `main` sind vom Projekteigentümer ausdrücklich beauftragt.

## 1. Veröffentlichungsgegenstand und unveränderte Herkunft

Die [Faktorzeugen-Studie](../native_faktorzeugen_v0_1/README.md) führt den
Faktoranschluss der [Sechsargument-Studie aus PR #469](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/469)
aus. Ihr veröffentlichter Quellencommit ist
`199cfd6da49e71d0f7cda11a4b8ad1e5b3cda8cf`, Tree
`78ba539598cfb00d87c0edd9098c2ce67dc3f4d7`.

Alle **310 Dateien** des abgeschlossenen neuen Studienpakets bleiben
bytegleich, darunter sämtliche **252 unveränderten Dateien der Vorstudie**.
Das Paket enthält 309 Manifesteinträge. Das ursprüngliche Reproduktions-ZIP
und der tatsächliche Auslieferungsnachweis werden ebenfalls ohne
Inhaltsänderung übernommen. Die beiden Forschungsübersichten und aktuellen
Repository-Inventare werden fortgeschrieben. Historische Studien, Verträge,
Laufbelege und Quelleninventare behalten ihren jeweiligen Zeitstand.

Die Auswahl umfasst ausschliesslich die beiden zuvor festgelegten
6×6-Originalminoren und dieselben 32 vollständigen letzten `final_state`-Boxen:
N25 und N26, jeweils heavy und light, jeweils m=20,…,27. Zeilen- und
Spaltenfolgen, Slotabbildungen, gehaltene Paare und die Nullgewichte bleiben
unverändert. Es werden keine neuen Wurzeln, Parameterpunkte, Teilboxen,
Minoren, Bildschnitte oder physikalischen Randgleichungen eingeführt.

## 2. Exaktes Ergebnis und seine Reichweite

Für die festgelegten Originalminoren gilt exakt

\[
F=(y_{12}-y_9)(y_{11}-y_8)(y_6-y_7)(y_4-y_5)(y_{10}-y_{14})W,
\qquad D_{25}=-331776F,\quad D_{26}=-1048576F.
\]

Die zwei vorgeschriebenen Faktorisierungen über den rationalen Zahlen liefern
jeweils dieselben sechs primitiven linearen Faktoren mit Vielfachheit eins.
Die getrennte Fraction-Implementierung expandiert beide Produkte vollständig
und bestätigt sämtliche **64 Koeffizientenzellen** der ursprünglichen
32-Term-Zeugen. Die linearen Faktoren sind über den rationalen Zahlen
irreduzibel; der vollständige Grad-eins-Beweis steht in der
[mathematischen Herleitung](../native_faktorzeugen_v0_1/audit_theorie/HERLEITUNG.md).

Je Intervallimplementierung werden genau **32 Endintervalle, 192
Faktorintervalle und 352 Monomintervalle** berechnet. Der vollständige
[Vollvergleich](../native_faktorzeugen_v0_1/audit_unabhaengig/Vergleichsregister.json)
findet keine Abweichung, auch nicht in den gespeicherten Rechenspuren:
**3680 Intervallfeld-Vorkommen und 7360 Endpunktvorkommen** stimmen überein.
Diese letzten Zähler enthalten wiederholte Vorkommen innerhalb der
Rechenspuren; sie sind keine zusätzlichen wissenschaftlichen Fälle.

In allen 32 Fällen enthält ausschliesslich **f4 = y4−y5** null. Die anderen
fünf Faktorintervalle sind in jedem Fall nullfrei. Alle neuen Endintervalle
liegen strikt innerhalb der alten expandierten Intervalle; das Verhältnis
neue Breite / alte Breite reicht von ungefähr **0,083953969194**
(N25_light_20) bis **0,328825044983** (N25_heavy_20). Es werden keine
Intervallschnitte gebildet. Die exakten rationalen Grenzen und Quotienten
stehen in den Registern und im [HTML-Bericht](../native_faktorzeugen_v0_1/CST_DUST_Faktorzeugen.html).

Der getrennte nachträgliche Theorieaudit begründet einen weitergehenden
Schluss: Die linearen Faktoren haben paarweise disjunkte
Koordinatensupports, und ihre elf Argumentnamen entsprechen in jeder Box
elf unterschiedlichen Quellslots. Die sechs Faktorwerte können deshalb
auf der vollständigen kartesischen Box unabhängig voneinander realisiert
werden. Das Produktintervall ist somit der **exakte Wertebereich des
festen Zeugen auf der gesamten kartesischen Box**.

Jede dieser 32 vollständigen Boxen enthält folglich einen Zeugen-Nullpunkt.
Auf ihr gilt punktweise `D_N=0` genau dann, wenn `y4=y5`, weil die fünf
anderen Faktoren nullfrei sind. Eine andere algebraisch identische
Darstellung desselben Zeugen auf derselben ganzen Box kann keinen gültigen
nullfreien Bereich liefern.

**Damit ist kein Zeugen-Nullpunkt an einer zertifizierten stationären Lösung
bewiesen. Alle 32 stationären Zeugen- und Gesamtrangprüfungen bleiben OPEN.**
Weder stationärer Rang sechs noch ein Gesamtrangabfall folgt daraus.
Andere Minoren könnten weiterhin Rang sechs nachweisen. Der übernommene
generische Rangsechs-Befund und die vorhandene Regularität der lokalen
gemischten Karten bleiben als eigene Aussagen erhalten.

Die Breiten- und Nullhaltigkeitsbeschreibung sowie der Satz über den
exakten kartesischen Wertebereich wurden nach Sichtung der Ergebnisse
gewonnen und separat an den bereits gespeicherten Daten geprüft. Sie
werden nicht als zusätzliche vorab registrierte numerische Untersuchungen
ausgegeben. Ausführungs- und Vergleichsstatus **PASS** bleiben vom
wissenschaftlichen Rangstatus **OPEN** getrennt.

## 3. Tatsächliche Replays und zeitliche Nachweisrollen

Die [interne Validierung](../native_faktorzeugen_v0_1/Validierung.json) ist eine
deterministische Sollreferenz. Ihre Erzeugung allein belegt keinen
wissenschaftlichen Vollreplay. Der separat veröffentlichte
[tatsächliche Auslieferungsnachweis](CST_DUST_Faktorzeugen_Validierung.json)
enthält die beobachteten Prozesse, vollständigen ursprünglichen Ausgaben,
Protokollhashes, Vorher-/Nachher-Snapshots und den verwendeten externen
Beobachtercode.

| Tatsächlicher finaler Lauf | Start Europe/Zurich | Ende Europe/Zurich | Dauer | Ergebnis |
| --- | --- | --- | ---: | --- |
| Versiegeltes Original | 09.12.2026 12:03:26.357951 | 09.12.2026 12:05:49.134778 | 142,776829 s | 12/12 Stufen PASS, Exit 0 |
| Frisch entpacktes finales ZIP | 09.12.2026 12:03:26.343763 | 09.12.2026 12:05:49.281838 | 142,938081 s | 12/12 Stufen PASS, Exit 0 |

Beide Läufe enthalten die vollständige neue Studie und sämtliche
unveränderten Vorstudien. Schlussresultate und Standardausgaben sind
bytegleich; beide Fehlerausgaben sind leer. Alle **310 Dateiinhalte,
die Dateimitgliedschaft und Änderungszeiten** bleiben je Lauf unverändert.
Das ZIP bleibt ebenfalls in Bytes und Änderungszeit unverändert. Sein
Inhalt stimmt in sämtlichen 310 Dateien exakt mit dem Studienverzeichnis
überein. Die Replays wiederholen dieselbe vorgeschriebene Auswahl und
schaffen keine zusätzlichen wissenschaftlichen Fälle.

Der im Auslieferungsnachweis enthaltene tatsächliche Doppelreplay-Record
hat SHA-256 `33da387069936a404d399b0ce4e6fb8bac9ca9326385c9d5c5eb653b312597ce`.
Die identische Standardausgabe beider Prozesse hat SHA-256
`a26abe0b74c263270b257798d265993d7eddb834fbc7f8cf559b7bb8e8a59df6`.
Der getrennte statische Paketaudit bestätigt unter anderem Quellen,
wissenschaftliche Siegel, Berichtverweise, Manifest und ZIP-Inhalte.
Die strukturelle HTML-Prüfung ist bestanden; eine erfolgreiche visuelle
Browserprüfung wird **nicht behauptet**.

[Planversiegelung](../native_faktorzeugen_v0_1/Planversiegelung.json) und
[Faktorversiegelung](../native_faktorzeugen_v0_1/Faktorversiegelung.json)
binden die wissenschaftlichen Codes, Quellen, Faktoren und Produktbelege
vor den jeweiligen ersten wissenschaftlichen Läufen. Haupt- und
Gegenintervalle erhalten getrennte Erstsiegel vor dem Vollvergleich.
Die internen UTC-Zeitstempel sind keine externe oder verblindete
Präregistrierung. Der statische Codeaudit der endgültigen Monitorfassung
wurde erst nach Erscheinen des Faktorregisters abgeschlossen, ohne dessen
wissenschaftliche Inhalte für diesen Codeaudit zu lesen. Dieser
nachträgliche Abschluss wird nicht als vor dem Lauf erteilte Freigabe
ausgegeben.

Die historischen Quellen- und Codeaudits unter `audit_paket/` bleiben
unveränderte Nebenbelege. Insbesondere bindet `SOURCE_AUDIT_SEAL.json` ein
damals extern ausgeführtes `source_inputs_audit.py`, das aufgrund seiner
historischen Arbeitsverzeichnisse kein Bestandteil des portablen Pakets
ist. Sein vorhandenes Original stimmt mit dem historischen Codehash
überein. Dieser Nebenbeleg wird nicht zur vollständig portablen
wissenschaftlichen Siegelliste gezählt; die portable vollständige
Quellenprüfung übernehmen `quellen_pruefen.py` und der lesende Replay der
unveränderten Vorstudie. Historische absolute Pfade in Originalbelegen
sind Herkunftsangaben und keine Voraussetzungen für einen neuen Replay.

Der Auslieferungsnachweis nennt den lokalen Forschungscommit
`177a2b619e0dd86fba3f648813589f0ab504e110`. Sein ursprüngliches Feld
`new_study_publication_status` enthält
`LOCAL_COMMIT_AND_DELIVERABLES_COMPLETE; NO_NEW_REMOTE_PUBLICATION_PERFORMED`.
Das beschreibt den tatsächlichen Stand vor diesem Publikationsauftrag.
GitHub-Publikation und Merge erhalten eigene Commit-IDs; die ursprünglichen
Ausführungsbelege werden dafür nicht umgeschrieben.

Die bestehenden GitHub-Workflows prüfen die Repository-Integration und ihre
bisherigen Referenzen. Sie sind kein erneuter vollständiger wissenschaftlicher
Replay dieser neuen Studie. CI-, Merge- und Pages-Ergebnisse werden nach
ihren tatsächlichen GitHub-Läufen separat kontrolliert.

## 4. Ressourcenmonitor und interne Unabhängigkeit

Vor den ersten wissenschaftlichen Faktoraufrufen wurde der Ressourcenmonitor
ausschliesslich an synthetischen Beispielen überarbeitet und anschliessend
versiegelt. Er beobachtet Python-Polynomcontainer an festgelegten
Funktionsgrenzen sowie explizit instrumentierte eigene Zwischenstände.
Die beiden Ordnungen erreichen jeweils höchstens **224 beobachtete skalare
Blätter** bei einem operativen Budget von 200000 und einem Zeitlimit von
240 Sekunden je Ordnung. Der getrennte Fraction-Produktbeleg erreicht
höchstens 32 explizite Monome.

`PASS_OBSERVED_CONTAINERS` ist kein formaler Beweis eines globalen internen
Monommaximums. Temporäre Spitzen innerhalb von Funktionen, auf dem
Operandstack oder in C sind nicht vollständig beobachtet.
`formal_global_peak_proof=false` bleibt ausdrücklich Bestandteil des
Ergebnisses. Diese Monitorgrenze ändert die unabhängig exakt geprüften
Produktidentitäten und rationalen Wertebereichsbeweise nicht.

Die Implementierungen und Audits sind intern getrennt und verwenden
unveränderte gemeinsame Rohquellen. Externe Replikation, institutionelle
Begutachtung und formale Beweisassistenz werden nicht behauptet.

## 5. Auslieferung und Prüfsummen

| Gegenstand | SHA-256 |
| --- | --- |
| [HTML-Bericht](../native_faktorzeugen_v0_1/CST_DUST_Faktorzeugen.html), 71.406 Bytes | `1121ce784fa644fe8cd9f6322cd18b675a0d4cc7d6aca6e78ce10ab04a8737e1` |
| [Original-Reproduktionspaket](../packages/CST_DUST_Faktorzeugen_Reproduktion.zip), 6.157.110 Bytes | `9cd55d675fb08eaf5d67d1d735a2a126d1cfb8fd73ae0088e67a609fbc1dc546` |
| [Tatsächlicher Auslieferungsnachweis](CST_DUST_Faktorzeugen_Validierung.json), 831.744 Bytes | `63b179c99bdab1fc87469cef26e424a4a74a1b4fd0eb05c74375c02a566a66b3` |
| [Studienmanifest](../native_faktorzeugen_v0_1/SHA256SUMS) | `d1537338399b4e288ce75379c1471ec39eec3940020530d5e85e06ccbb5d047e` |
| [Deterministische Sollreferenz](../native_faktorzeugen_v0_1/Validierung.json) | `a1d1dc92e50e65b88c2c5a3844c48b5f8f448e17c38845e0052a979912cd6c65` |
| [Vollvergleich](../native_faktorzeugen_v0_1/audit_unabhaengig/Vergleichsregister.json) | `9e77faede0d2d7df4b24111001bdb0e7a026ee2d119c406621b5db2d1db328f4` |
| [Theorieaudit](../native_faktorzeugen_v0_1/audit_theorie/Theorieregister.json) | `70442b8ef05e26c289b97673ccfd3c86dc91bd2e7ea051d4e8b452199c433866` |
| [Integrationsregister](../native_faktorzeugen_v0_1/Integrationsregister.json) | `21624c2bd592c5358089dd7478b8dc7c5acad362f7ccfd3fbe13f590ae50361e` |
| [Nächster Anschlussvertrag](../native_faktorzeugen_v0_1/Anschlussvertrag.md) | `8cfa440aa877caf1815cb5dfdf6264431af2f73d63aab59964d55818762c353d` |

## 6. Nächster Auftrag und unveränderte physikalische Grenzen

Der [neue Anschlussvertrag](../native_faktorzeugen_v0_1/Anschlussvertrag.md)
bleibt **NEXT_CONTRACT_NOT_RUN**. Er fragt ausschliesslich nach
`delta45 = y4-y5` innerhalb der bereits zertifizierten stationären
Lösungsmenge auf denselben 32 Boxen. Festgelegt sind die ursprünglichen
Zeilen `flow_y4` und `flow_y5`, ihre Summe und Differenz sowie genau eine
monische Restidentität `H=A*delta45+R` je Ordnung. Erst ein eigener
zukünftiger vorab versiegelter Auftrag darf diese Identitäten konstruieren
und A sowie R auf den unveränderten Boxen bewerten.

Es wird keine Austausch-Symmetrie des gesamten Modells vorausgesetzt,
keine neue Gleichung hinzugefügt und durch keinen möglicherweise
verschwindenden Ausdruck dividiert. Eine gegebenenfalls bewiesene
stationäre Null dieses festen Minors würde noch keinen Gesamtrangabfall
beweisen. Die vorgesehenen neuen symbolischen Konstruktionen und
Intervallbewertungen sind nicht Bestandteil des abgeschlossenen
Faktorzeugen-Versuchs.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben **NOT_DERIVED**.
Eine gemeinsame vollständige physikalische Anfangspräparation und eine
gemeinsame N25-/N26-Bildüberlappung bleiben **NOT_PROVED**. Der Befund zählt
keine physikalischen oder eichreduzierten Freiheitsgrade und begründet
kein neues physikalisches Anfangswertprinzip.
