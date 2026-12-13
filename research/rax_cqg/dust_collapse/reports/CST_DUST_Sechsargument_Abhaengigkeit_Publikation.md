# Publikationsnotiz: Sechsargument-Abhängigkeit

Stand: 9. Dezember 2026, Europe/Zurich. Veröffentlichung und Zusammenführung
auf `main` sind vom Projekteigentümer ausdrücklich beauftragt.

## 1. Veröffentlichter Gegenstand

Die [Sechsargument-Studie](../native_sechsargument_abhaengigkeit_v0_1/README.md)
führt den Anschlussvertrag aus [PR #468](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/468)
aus, Quellencommit `c8f708ff55effbe9d1cd186f2aaeb5bee4dc4970`.
Alle 252 versiegelten Studiendateien bleiben bytegleich, darunter 197
unveränderte Quellen. Original-ZIP und tatsächlicher Auslieferungsnachweis
werden ohne Inhaltsänderung übernommen. Die zwei Forschungsübersichten
und aktuellen Quelleninventare werden fortgeschrieben; historische Studien,
Verträge, Belege und Inventarverläufe bleiben erhalten.

## 2. Ergebnis und genaue Reichweite

Die tatsächlichen partiellen Blöcke `C=G_q` haben Grösse 32×6 beziehungsweise
34×6. Alle **396 Zellen**, darunter 100 nichtverschwindende Zellen mit 182
rationalen Koeffiziententermen, stimmen zwischen direkter Differentiation
und unabhängiger Rekonstruktion aus den ursprünglichen Wirkungskanten überein.
Die feste bruchfreie Pivotregel liefert **generischen Rang sechs** bei beiden
Ordnungen. Die beiden Originalminoren sind direkt per Leibnizsumme geprüft;
die vollständig expandierten Zeugen haben jeweils Grad sechs und 32 Terme.

Die anschliessenden 32 vorgeschriebenen Bewertungen verwenden ausschliesslich
die vorab versiegelten Zeugen und unveränderten letzten `final_state`-Boxen.
**Alle 32 einschliessenden Intervalle enthalten null und bleiben OPEN.**
Es ist weder stationärer Rang sechs noch ein Rangabfall zertifiziert.
Die Ursache der offenen Intervalle ist nicht entschieden. Ausführungs- und
Vergleichsstatus **PASS** werden nicht als erfolgreiche stationäre
Rangzertifikate ausgegeben. Alle **1.024 Monomintervalle und 32 Endintervalle**
stimmen exakt mit der getrennten Gegenrechnung überein.

Mit der übernommenen Regularität von `M=G_u` gilt an den vorhandenen stationären
Ausgangszuständen `D_q u=-M^(-1) C` und damit Gleichheit der Ränge. Die bisherige
Regularität der 32 lokalen gemischten Karten bleibt erhalten. Der neue
generische Rang allein sichert keine sechs unabhängigen stationären
Einflussrichtungen. Die sechs Argumente bleiben im derzeitigen Kartenvertrag
Eingaben; ihre stationäre Unentbehrlichkeit oder Redundanz bleibt offen.

Wirkung, Kernmodifikationen, Masken und Residuenordnung des stationären
`archived_pairs`-Modells bleiben unverändert. Keine neuen Wurzeln,
Parameterpunkte, Bildschnitte, Teilboxen, alternativen Minoren, Antwortblöcke,
numerischen Skalen oder verbreiterten einelementigen Parameterdomänen.
Die Aussage zählt keine physikalischen Freiheitsgrade und begründet keinen
retardierten Transfer oder ein neues physikalisches Anfangswertprinzip.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben **NOT_DERIVED**;
gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben **NOT_PROVED**.

## 3. Tatsächliche Replays und historische Nachweisrollen

Die [interne Validierung](../native_sechsargument_abhaengigkeit_v0_1/Validierung.json)
ist eine deterministische erwartete Prüfreferenz. Ihre Erzeugung allein
belegt keinen wissenschaftlichen Vollreplay. Der separat veröffentlichte
[tatsächliche Auslieferungsnachweis](CST_DUST_Sechsargument_Abhaengigkeit_Validierung.json)
enthält dagegen die beobachteten finalen Läufe, Zeitstempel, Protokollhashes,
Dateisnapshots und die abschliessende unabhängige Abnahme.

| Finaler tatsächlicher Lauf | Start Europe/Zurich | Ende Europe/Zurich | Dauer | Ergebnis |
| --- | --- | --- | ---: | --- |
| Versiegeltes Original | 09.12.2026 10:08:29.175100 | 09.12.2026 10:10:57.244634 | 148.069499 s | 13/13 Stufen PASS, Exit 0 |
| Frisch entpacktes finales ZIP | 09.12.2026 10:08:29.189373 | 09.12.2026 10:10:56.168036 | 146.978648 s | 13/13 Stufen PASS, Exit 0 |

Beide Läufe enthalten die vollständige neue Studie und unveränderten
Vorstudien. Schlussresultate und Protokolle sind identisch. Alle 252
Dateiinhalte, die Mitgliedschaft und Änderungszeiten bleiben je Lauf
unverändert. Sämtliche 251 Manifesteinträge und 250 internen Referenzhashes
sind geprüft. Eine unabhängige Rekonstruktion erzeugt ein bytegleiches ZIP.
Alle 17 HTML-Ziele sowie 17 neue und 94 geerbte Markdown-Belegverweise sind
geprüft. Visuelle Browserprüfung: **NOT_RUN**.

Die [Paketkorrektur](../native_sechsargument_abhaengigkeit_v0_1/Paketkorrektur.json)
dokumentiert eine reine Auslieferungsbereinigung vor diesen beiden finalen
Läufen: Ein historisches, nicht zum Replay gehörendes Scratch-Aufbauskript
wurde entfernt und durch den Korrekturbeleg ersetzt. Die vorherige ZIP-Fassung
und ihre beiden erfolgreichen Vorabläufe bleiben durch Prüfsummen belegt.
Keine erstversiegelte wissenschaftliche Datei wurde geändert. Der tragbare
lesende Eingabenprüfer reproduziert die vollständigen Quellen- und Boxprüfungen.
Historische Zwischenstatus in Aufbau- und Auditbelegen werden durch den
abschliessenden tatsächlichen Nachweis ausdrücklich eingeordnet.

Der im tatsächlichen Nachweis genannte Commit
`c42c05ae54f6a7531595331f59de69967a6cb896` bezeichnet den lokalen geprüften
Forschungsstand vor der Publikationsintegration. Sein damaliges Feld
`new_study_published_by_this_execution=false` dokumentiert diesen Zeitstand.
GitHub-Publikation und Merge erhalten eigene Commit-IDs; die ursprünglichen
Laufnachweise werden dafür nicht umgeschrieben.

Die bestehenden GitHub-Workflows prüfen Repository-Integration und ihre
bisherigen Referenzen. Sie sind keine automatische erneute Ausführung der
neuen Sechsargument-Studie. CI-, Merge- und Pages-Ergebnisse werden nach
ihren tatsächlichen GitHub-Läufen separat kontrolliert.

## 4. Auslieferung und Prüfsummen

| Gegenstand | SHA-256 |
| --- | --- |
| [HTML-Bericht](../native_sechsargument_abhaengigkeit_v0_1/CST_DUST_Sechsargument_Abhaengigkeit.html), 16.935 Bytes | `7f9dc08586e1e7915f155e7e1f583319e2110900ce035209d70b0ad745959198` |
| [Original-Prüfpaket](../packages/CST_DUST_Sechsargument_Abhaengigkeit_Pruefpaket.zip), 5.410.825 Bytes | `dc8e7fa7bd53aff1fc623037dca61ab6325aa1556df33a8e9d74f0264374933d` |
| [Tatsächlicher Auslieferungsnachweis](CST_DUST_Sechsargument_Abhaengigkeit_Validierung.json), 23.494 Bytes | `2ba5dfe5893ee0e3adae0d60a7164df63b97a08b051d9148d9e310e8ad2a7f87` |
| [Studienmanifest](../native_sechsargument_abhaengigkeit_v0_1/SHA256SUMS) | `f3d5503342a20fd9d961d5ac8090b3b065d48ced05fef3b87ca22aa197cbed4a` |
| [Deterministische Prüfreferenz](../native_sechsargument_abhaengigkeit_v0_1/Validierung.json) | `fccd30b9adac355b34bfc2c6ae7724fff9de28741b983b515efbb5c4002616df` |
| [Symbolischer Vergleich](../native_sechsargument_abhaengigkeit_v0_1/audit_unabhaengig/Vergleichsregister.json) | `1663cb4c4338cb9176054346fca0fb2fbd67590520aca391796673d094bfc4a1` |
| [Intervallvergleich](../native_sechsargument_abhaengigkeit_v0_1/audit_unabhaengig/Intervallvergleichsregister.json) | `29a352ed5978406d2e5a35c29aae92f6670d09038855f72f67dd9cd22b4da98a` |

## 5. Vorbereiteter nächster Auftrag

Der [feste Faktoranschluss](../native_sechsargument_abhaengigkeit_v0_1/Anschlussvertrag.md)
bleibt **NEXT_CONTRACT_NOT_RUN**. Er betrifft ausschliesslich die kanonische
exakte Faktorisierung derselben zwei Zeugen, eine getrennte Prüfung ihrer
vollständigen Produktidentität und die anschliessende Bewertung auf denselben
32 unveränderten Boxen. Darstellung, Code und Eingaben werden vorher versiegelt.
Keine alternative Minorwahl, neuen Wurzeln, Teilboxen oder günstigen
Umgruppierungen nach Sichtung der Intervalle. Ein Erfolg wird nicht zugesagt.
Auch ein exakt nuller fester Minor würde keinen Rangabfall der gesamten
Matrix C beweisen. Die physikalischen Grenzen und P3 HOLD bleiben erhalten.
