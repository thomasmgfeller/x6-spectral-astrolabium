# CST-DUST: Publikation der festen Randantwort-Blocknorm

**Alle acht bisher offenen Antwortblöcke bestehen den veröffentlichten
Blocknorm-Vertrag. Zusammen mit den 24 früheren Zertifikaten ist der
ausgewählte 4×4-Block in allen 32 benannten stationären Archivfällen
uniform invertierbar; der zugehörige 4×10-Zielblock hat Rang vier.**

Diese Notiz begleitet die unveränderte
[Studie](../native_randantwort_blocknorm_v0_1/README.md), ihren
[eigenständigen HTML-Bericht](../native_randantwort_blocknorm_v0_1/CST_DUST_Randantwort_Blocknorm.html),
das [Original-Prüfpaket](../packages/CST_DUST_Randantwort_Blocknorm_Pruefpaket.zip)
und den [tatsächlichen Auslieferungsnachweis](CST_DUST_Randantwort_Blocknorm_Validierung.json).
Sie liegt ausserhalb des versiegelten Studienbaums. Die ursprünglichen
wissenschaftlichen Dateien, Intervallregister und bisherigen offenen
Leibniz-Entscheidungen bleiben erhalten.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation bleibt NOT_PROVED.

## 1. Herkunft und Umfang

Ausgangspunkt ist [PR #466](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/466)
mit Merge-Commit
[83945d6def56eb76fbf84206d40ecce034017a59](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/83945d6def56eb76fbf84206d40ecce034017a59).
Der dort veröffentlichte feste Acht-Fälle-Vertrag wird hier abgeschlossen.
Die neue Studie enthält die 136 vollständigen Vorstudiendateien bytegleich
unter `quellen/vorstudie/`. Ihr
[Quellenregister](../native_randantwort_blocknorm_v0_1/Quellen.json) enthält
die Herkunft und vollständigen SHA-256-Prüfsummen.

Die neue versiegelte Studie umfasst **164 Dateien**. Ihr
[SHA256SUMS](../native_randantwort_blocknorm_v0_1/SHA256SUMS) enthält 163
Einträge, da das Manifest sich nicht selbst hasht. Die interne
[Validierungsreferenz](../native_randantwort_blocknorm_v0_1/Validierung.json)
enthält 162 Artefakthashes, ohne Referenzdatei und abschliessendes Manifest.
Das Original-ZIP enthält genau dieselben 164 Dateien unter
`native_randantwort_blocknorm_v0_1/`.

Der wissenschaftliche Arbeitscommit
`e9f556a495f62c63aaafa77a16365375a91c8b79` enthält diese unveränderte Studie.
Die Publikation ergänzt das Original-ZIP, den unveränderten tatsächlichen
Auslieferungsnachweis, diese Notiz und die beiden Forschungsübersichten.
Nur die davon abhängigen aktuellen Quelleninventare werden fortgeschrieben.
Historische Inventare, wissenschaftliche Schutzregeln und CI-Konfiguration
bleiben erhalten.

## 2. Resultat und feste Methode

Gegenstand sind genau N25/N26 × heavy/light × m=20,21 unter dem
modifizierten `archived_pairs`-Kern, mit W=2^(−m). Zeilen sind
`p_y0,p_y1,p_y2,p_y3`, Spalten `y7,y8,y9,y10`. Die ersten vier Spalten der
vorhandenen `response_bounds` werden unverändert übernommen. Aus ihrem
exakten rationalen Mittelpunkt B0 wird ausschliesslich P4=B0^(-1) mittels
Adjunkte und Determinante gebildet; beide Inversenidentitäten sind geprüft.

Der Test schliesst Z=I4−P4 B mit rationaler Intervallarithmetik ein und
prüft die feste Zeilensummennorm r4<1. Damit ist jede eingeschlossene
reelle Matrix invertierbar. Die algebraische Strecke vom Mittelpunkt
erhält die Invertierbarkeit und liefert das Determinantenvorzeichen.
Der Hilfsmittelpunkt und diese Strecke werden nicht als physikalische
Präparationen ausgegeben. Neue quantitative Determinantenschranken gehören
nicht zu diesem Resultat.

| Ordnung | Archivfamilie | m | Nach oben gerundete Schranke für r4 | Zertifiziertes Vorzeichen |
| --- | --- | ---: | ---: | --- |
| N25 | heavy | 20 | 0.002992698128 | Negativ |
| N25 | heavy | 21 | 0.002702333792 | Negativ |
| N25 | light | 20 | 0.480659441851 | Positiv |
| N25 | light | 21 | 0.098608136897 | Positiv |
| N26 | heavy | 20 | 0.002127963446 | Negativ |
| N26 | heavy | 21 | 0.002284771516 | Negativ |
| N26 | light | 20 | 0.026445150374 | Negativ |
| N26 | light | 21 | 0.212137862257 | Negativ |

Die vollständigen rationalen Werte stehen im
[Blocknormregister](../native_randantwort_blocknorm_v0_1/Blocknormregister.json).
Der Maximalwert gehört zu N25/light, m=20 und bleibt unter
0.480659441851<1. Alle 1.280 früheren Antwortintervalle, die 32 ursprünglichen
Leibniz-Determinantenintervalle und die ursprünglichen Parameterbereiche
bleiben unverändert. Keine neuen Nullstellen, Bildschnitte, Parameterpunkte,
Zwischengewichte, anderen Minoren oder numerischen Skalen werden eingeführt.

**N26/light besitzt für m=20,21 negatives, für m=22,...,27 positives
Vorzeichen.** Über alle 32 Fälle ergeben sich 18 negative und 14 positive
zertifizierte Minoren. Ohne einen zusätzlich nachgewiesenen gemeinsamen
stetigen stationären Zweig folgt daraus keine Zwischengewichtssingularität.
Ein Nullpunkt des Mischblocks wäre zudem für sich kein Nachweis einer
physikalischen Raumzeitsingularität.

## 3. Getrennte Rechnung und tatsächlich beobachtete Replays

Die Hauptrechnung verwendet feste Leibnizsummen und direkte Intervallprodukte.
Die unabhängig erstellte interne Gegenrechnung verwendet Laplace-Cofaktoren
und die Mittelpunkt-Radius-Identität. Der nachgelagerte Vergleich bestätigt
**816 primäre rationale Skalare**, alle acht Blockhashes, acht Entscheidungen
und acht Vorzeichen exakt. Beide Implementierungen teilen die gepinnten
Originaldaten und Python-Fraction-Arithmetik; eine externe Replikation
oder Beweisassistentenverifikation wird nicht behauptet.

Die interne `Validierung.json` ist ausdrücklich eine **deterministische
Prüfreferenz**, kein beobachtetes Laufprotokoll. Ihr Aufbaukommando führt
keinen Vollreplay aus. Erst der normale lesende Prüfer emittiert nach allen
sieben erfolgreichen Stufen einen beobachteten Status PASS. Das separate
Auslieferungs-JSON dokumentiert genau zwei solche tatsächlichen Läufe:

| Lauf | Beginn und Ende, Europe/Zurich | Dauer | Ergebnis |
| --- | --- | ---: | --- |
| Versiegelter Studienordner | 9. Dezember 2026, 08:02:08 bis 08:04:11 | 123.061155 s | PASS, Exit 0, sieben Stufen |
| Frisch aus dem Original-ZIP entpackte Kopie | 9. Dezember 2026, 08:03:24 bis 08:05:23 | 119.291082 s | PASS, Exit 0, sieben Stufen |

Beide Läufe reproduzieren die vollständige Vorstudie und die neue Rechnung.
Ihre vollständigen Ausgaben und Schlussresultate stimmen exakt überein.
Dateimenge, Bytes und Änderungszeiten aller 164 Dateien bleiben jeweils
unverändert. Der zusätzliche Publikationsaudit kontrolliert Bytes,
Inventare, Git-Zuordnung und die vorhandenen Laufbelege; er wird nicht als
dritter vollständiger wissenschaftlicher Replay gezählt.

Die HTML-Prüfung bestätigt Struktur, vollständige Text-/Tabellenübernahme
und Verweise. Eine zusätzliche visuelle Browserprüfung wird nicht behauptet.
Bei installierten Abhängigkeiten arbeitet der wissenschaftliche Replay
offline mit `python3 -B alles_pruefen.py`; die vollständige Vorstudie
verwendet SymPy 1.14.0 und mpmath 1.3.0.

| Artefakt | Bytes | SHA-256 |
| --- | ---: | --- |
| Original-ZIP | 4.430.566 | `3e193425373e8d3ba4286110a13bc3095e6d1aed16af7f41bc5bb7b3310b6140` |
| HTML-Bericht | 26.319 | `842041b92bc745506e72a82775a46b8fdacdca59ddff3059c86fe69efadd75f1` |
| Interne Prüfreferenz | 27.408 | `df5f5ef85c92351736cb79e8a8495270048273c24a795862cf380f8c46d39073` |
| SHA256SUMS | 20.865 | `8768281c6d28fc70edf2d47f7a2a371d446e2198b5c88936c80ffe53877acdfd` |
| Tatsächliches Auslieferungs-JSON | 21.019 | `7ae59aea0ae742b216ee3382ae9771a24bb3b28c0b5ed55456b089b7da02940a` |

## 4. Zeitliche Einordnung des Publikationsstatus

Das unveränderte Auslieferungs-JSON enthält
`NEW_STUDY_NOT_YET_PUBLISHED_TO_GITHUB`. Dieser Eintrag bezeichnet den
historischen Auslieferungsstand nach Abschluss der beiden Replays und vor
dem hier anschliessenden GitHub-Publikationsschritt. Er wird zur Erhaltung
der Originalbytes nicht geändert und beschreibt nach Veröffentlichung
nicht den aktuellen GitHub-Status. Dasselbe gilt für die zeitliche
Einordnung im versiegelten Hauptbericht.

GitHub-CI, Merge und Pages-Deployment sind gesonderte Vorgänge. Deren Erfolg
wird in dieser Notiz nicht aus den lokalen Replays abgeleitet. Die
anschliessenden Repository-Prüfungen kontrollieren Integration und ihre
bisherigen Referenzen; sie werden nicht automatisch als erneute Ausführung
der neuen Blocknormstudie bezeichnet.

## 5. Reichweite und nächster Auftrag

Die Aussagen betreffen die formale lokale stationäre Randantwort auf den
benannten endlichen Archivboxen. Der vollständige Schur-Operator bleibt
symmetrisch; der Rangnachweis ist kein retardierter Signalpropagator.
Einelementige Parameterbereiche werden nicht verbreitert. Die sechs alten
Kerneländerungen bleiben Modellannahmen; frühere `pure_BD`-Ausschlüsse
behalten ihren genau benannten Geltungsbereich.

Der [nächste Anschlussvertrag](../native_randantwort_blocknorm_v0_1/Anschlussvertrag.md)
behandelt die tatsächlichen symbolischen gemischten Randkarten für N25
und N26 mit 32 beziehungsweise 34 Unbekannten. Er soll prüfen, wie vier
frühe mathematische Uhrkovektoren lokal vier späte Uhrvorgaben ersetzen.
Vier späte Gewichte und die beiden Terminaldaten bleiben Eingaben.
Gemeinsame Bildgebiete oder eine vollständige gemeinsame Anfangspräparation
sind damit nicht nachgewiesen. Der Auftrag bleibt **NEXT_CONTRACT_NOT_RUN**.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED;
gemeinsame vollständige physikalische Anfangspräparation NOT_PROVED.**
