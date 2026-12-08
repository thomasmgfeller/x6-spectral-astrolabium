# CST-DUST: Publikation der mathematischen Randantwort

Diese Publikationsnotiz begleitet die unveränderte Studie
[Mathematische Randantwort](../native_randantwort_v0_1/README.md), ihren
[HTML-Bericht](../native_randantwort_v0_1/CST_DUST_Mathematische_Randantwort.html)
und das [Original-Prüfpaket](../packages/CST_DUST_Mathematische_Randantwort_Pruefpaket.zip).
**In 24 von 32 festgelegten Archivfällen ist der untersuchte gemischte
Randantwortblock uniform von Rang vier; acht Fälle bleiben OPEN.** Das
Ergebnis bezeichnet eine mathematische Ableitung stationärer Randreaktionen.
**P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.**

Die Notiz ergänzt die versiegelte Studie um ihren tatsächlich abgeschlossenen
Auslieferungsnachweis. Sie ändert weder wissenschaftliche Dateien noch
Ergebnisregister und nimmt keinen Erfolg noch ausstehender GitHub-Prüfungen
oder einer Pages-Veröffentlichung vorweg.

## 1. Herkunft und vollständiger Publikationsumfang

Ausgangspunkt ist die bereits veröffentlichte Kovektorstudie aus
[PR #465](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/465),
Merge-Commit
[c33e9d85711ee13654dcc49cbf4957b2d3f1df43](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/c33e9d85711ee13654dcc49cbf4957b2d3f1df43).
Ihre **102 Dateien** sind unverändert unter
[`quellen/vorstudie/`](../native_randantwort_v0_1/quellen/vorstudie/README.md)
eingebettet. Damit bleiben die ursprünglichen Daten, Zertifikate,
Methodenvorgaben und vorherigen Prüfwege im neuen Offline-Paket verfügbar.
Das [Quellenregister](../native_randantwort_v0_1/Quellen.json) dokumentiert
die Zuordnung und Hashes.

Die neue Studie enthält **136 Dateien**. Davon sind 135 im
[SHA-256-Inventar](../native_randantwort_v0_1/SHA256SUMS) aufgeführt;
die Inventardatei hasht sich nicht selbst. Die interne
[Validierung](../native_randantwort_v0_1/Validierung.json) führt 134
Artefakthashes, ohne sich selbst oder das abschließende Inventar zu hashen.
Diese unterschiedlichen Zählungen bezeichnen denselben vollständigen
Dateibaum. Das Original-ZIP enthält genau 136 eindeutige Dateieinträge unter
`native_randantwort_v0_1/`, ohne Cache-, Bytecode-, Log- oder temporäre Dateien.
Die eingebettete Vorstudie ist Bestandteil der Reproduktion.

Separat erscheint das unveränderte
[Auslieferungs-JSON](CST_DUST_Mathematische_Randantwort_Validierung.json).
Es enthält die versiegelte interne Validierung und den späteren Prüflauf aus
einer frischen ZIP-Kopie. Diese Publikationsnotiz liegt außerhalb des
versiegelten Studienbaums.

## 2. Festgelegte Frage und Ergebnis

Der Auftrag untersucht die Ableitung der vier frühen Uhrkovektoren nach
zehn späten beziehungsweise terminalen Randargumenten. Die Zeilen des
4×10-Zielblocks sind `(p_y0,p_y1,p_y2,p_y3)`; seine Spalten lauten
`(y7,y8,y9,y10,w7,w8,w9,w10,τ,W)`. Der einzige Rangtest verwendet stets
den 4×4-Minor der ersten vier Spalten. Insbesondere bleiben `τ` und `y7`
getrennte Argumentplätze, auch wenn ihre gespeicherten Archivwerte
übereinstimmen.

Der Umfang ist N25/N26 × heavy/light × acht diskrete Terminalgewichte
`W=2^(−m)`, `m=20,...,27`, jeweils unter dem deklarierten modifizierten
Paarkern `archived_pairs`. Die Aussagen gelten für jedes ursprüngliche
gehaltene Parameter-Tupel innerhalb der jeweils benannten zertifizierten
Box. Die Archivnamen heavy/light führen keine neue physikalische
Masseneichung ein.

| Archivfamilie | m=20,21 | m=22,...,27 | Vorzeichen der zertifizierten Minoren |
| --- | --- | --- | --- |
| N25 heavy | 2 OPEN | 6 × uniform Rang vier | Negativ |
| N25 light | 2 OPEN | 6 × uniform Rang vier | Positiv |
| N26 heavy | 2 OPEN | 6 × uniform Rang vier | Negativ |
| N26 light | 2 OPEN | 6 × uniform Rang vier | Positiv |

Die Rechnung liefert **1.280 rationale Antwortintervalle und 32 feste
Determinantenintervalle**. Die vollständigen rationalen Endpunkte stehen im
[Antwortregister](../native_randantwort_v0_1/audit_intervalle/Antwortregister.json);
der Bericht zeigt alle 32 Determinanten mit nach außen gerundeten
Dezimalgrenzen. OPEN bedeutet hier, dass der vorab gewählte Intervalltest
Null nicht ausschließt. Es beweist weder Rangdefekt noch Singularität.
Die ursprüngliche Existenz und Eindeutigkeit der inneren stationären Lösung
bleibt in allen 32 Fällen durch die vollständigen Zertifikate abgesichert.

Die kleinste berechnete sichere Determinanten-Abstandsschranke unter den
**24 zertifizierten Fällen** stammt aus N26 light, m=22. Ihre nach unten
gerundete Darstellung ist
`δ_det = 0.000000000000030051530785`. Sie ist eine gemeinsame sichere
Untergrenze der zertifizierten Beträge in der Rohkoordinatennormierung,
kein exaktes Minimum tatsächlicher Determinanten und keine Schranke für
die acht offenen Fälle. In nativen Uhrkoordinaten lautet sie `δ_det/s^8`
bei festem `s>0`. Rang und Vorzeichen bleiben erhalten.

## 3. Methode und rechnerische Gegenprüfung

Der [Prüfplan](../native_randantwort_v0_1/Pruefplan.md) und die
[Arithmetikfestlegung](../native_randantwort_v0_1/Implementationsfestlegung.md)
wurden vor der neuen numerischen Auswertung gehasht. Dies ist eine interne
Methodenfestlegung, keine externe oder blinde Präregistrierung.

Die vollständige Wirkung `Q=-38 S(sy,w)` wird nach freien und gehaltenen
Argumenten differenziert. In der ursprünglichen Residuenordnung gilt
`F=(Q_w,−Q_y/2)=L grad_z Q`, also `J=L H_zz` und
`H_zz^(-1)=J^(-1)L`. Der Original-Jacobian darf nicht mit dem symmetrischen
Hesse-Block gleichgesetzt werden. Vollständige Stationarität und der
Hüllensatz liefern den Randantwortoperator

```text
R = [H_bb − H_bz H_zz^(-1) H_zb]/38.
```

Die [Theorieprüfung](../native_randantwort_v0_1/audit_theorie/HERLEITUNG.md)
verifiziert 4.420 Hesse-Blockeinträge, 1.684 ursprüngliche J-Einträge und
1.044 Rand-Jacobi-Einträge exakt. Der direkte frühe/späte Zielblock von
H_bb ist identisch null; seine Antwort entsteht aus dem inneren
stationären Schur-Term. Exakt geprüft sind ferner die Symmetrie von R,
die gemeinsame Neun-Uhr-Verschiebung als Nullrichtung und 80 symbolische
Nullantworten der frühen Gewichtskovektoren auf späte/terminale Argumente,
40 je Ordnung. Die Nullrichtung betrifft zugleich frühe, späte und
terminale Uhren und widerspricht dem regulären Mischblock nicht.

Für die Inverseneinschließung gelten die ursprünglichen Vorkonditionierer,
Radien und Kontraktionsschranken. Pro Fall werden genau neun Neumann-Terme,
Potenzen 0 bis 8, ausgewertet; der Rest erhält die ursprüngliche
Normschranke `q^9/(1−q)` und wird direkt auf die Zielkomponenten
fortgepflanzt. Das feste auswärts gerundete dyadische Gitter ist
`2^(−256)`. Es gibt **keine neuen Nullstellen, Parameterpunkte oder
Bildschnitte**. Alle 32 Originalzertifikate und die 160 bereits vorhandenen
Bildschnitte werden reproduziert.

Die [unabhängige Auditrolle](../native_randantwort_v0_1/audit_unabhaengig/AUDIT.md)
bestätigt exakte Übereinstimmung aller 1.280 Antwortintervalle,
1.280 Restschranken, 32 Determinanten, 288 Neumann-Termhashes und 224
Matrixhashes. Acht Kontrollen erkennen vier gezielt falsche
Implementationsvarianten für beide Ordnungen. Die getrennten internen
Implementierungen nutzen dieselben gepinnten Quellen und deklarierte
vorherige unabhängige Routinen. Dies ist keine externe Replikation oder
Verifikation durch einen Beweisassistenten.

## 4. Bedeutung und verbleibende Grenzen

In den 24 zertifizierten Fällen besitzt die formale lokale Abbildung von
vier späten Uhrargumenten auf vier frühe Uhrkovektoren einen invertierbaren
Jacobian. Das belegt vier unabhängige formale Reaktionsrichtungen.
Aus der Symmetrie folgt exakt `R_LI=R_ILᵀ`: Die stationären gemischten
Ableitungen sind reziprok. Daraus folgt weder ein Signalpropagator noch
ein Nachweis physikalischer Retardierung oder ihrer Verletzung.

Der gehaltene Randkragen enthält frühe und späte Daten. Die für die
Ableitungen verwendete formale lokale Fortsetzung erweitert keine
archivierten einelementigen Parameterintervalle zu physikalisch erlaubten
Präparationen. Ein physikalischer Cauchy-Datensatz oder eine
sechsdimensionale physikalische Lösungsfamilie ist nicht abgeleitet.
Die sechs alten Änderungen gegenüber dem geometrischen BD-Kern bleiben
Modellannahmen; die früheren Ausschlüsse der 32 benannten reinen
BD-Archivboxen bleiben unverändert. Die positiven Zertifikate wählen den
modifizierten Kern nicht als physikalisch richtig aus.

Eine nachträgliche, rein beschreibende Auswertung der 128 vorhandenen
Einträge in den acht offenen Minoren zeigt: Der gespeicherte Neumann-Rest
trägt höchstens **0.000020470154 Prozent** zur jeweiligen gesamten
Intervallbreite bei. Dabei wurden keine Antworten oder Determinanten neu
berechnet. Dies beweist nicht, dass eine kleinere Restschranke keine knappe
Entscheidung ändern könnte. Das
[Integrationsregister](../native_randantwort_v0_1/Integrationsregister.json)
weist diesen Befund ausdrücklich als post-hoc-Auswertung aus.

Der neue [Anschlussvertrag](../native_randantwort_v0_1/Anschlussvertrag.md)
begrenzt die nächste Aufgabe auf genau die acht vorhandenen offenen
4×4-Blöcke: Ein rationaler Hilfsvorkonditionierer P4 aus der festen
Mittelpunktmatrix soll einen einzigen Normtest
`||I4−P4 B||_∞<1` ermöglichen. Eine singuläre Mittelpunktmatrix oder
unzureichende Normschranke lässt den Fall offen. Der Hilfsmittelpunkt ist
kein neuer physikalischer Parameterpunkt; alternative Zentren, Minoren
oder Skalierungen sind nicht vorgesehen. **Dieser Vertrag ist
NEXT_CONTRACT_NOT_RUN.** Hilfsinversen und neue Rangentscheidungen sind
nicht Bestandteil der ausgelieferten Ergebnisse.

## 5. Tatsächlich abgeschlossener Auslieferungslauf

Das separate Auslieferungsprotokoll dokumentiert eine frisch angelegte und
aus dem Original-ZIP entpackte Arbeitskopie. Der gewöhnliche lesende Lauf
`python3 -B alles_pruefen.py` dauerte **218.097 Sekunden** und endete mit
**Exitcode 0**. Er lief am 8. Dezember 2026 von 17:52:44 bis 17:56:22 Uhr
Europe/Zurich; die vollständigen UTC-Zeitstempel stehen im JSON.
ZIP-CRC, vollständige Mitgliedschaft und identische Dateibytes sind PASS.
Dateibestand, Bytes und Änderungszeiten blieben während des frischen Laufs
unverändert; auch die versiegelte Ausgangsstudie blieb unverändert.

Der Lauf reproduzierte Quellenprüfung, vollständige Vorstudie, Theorie,
Intervallrechnung, unabhängige Rechnung, Registerintegration und
HTML-Inhaltskontrolle. Er verwendet SymPy 1.14.0 und mpmath 1.3.0.
Bei installierten Abhängigkeiten arbeitet die wissenschaftliche
Reproduktion offline. Die HTML-Prüfung bestätigt Struktur und vollständige
Text-/Tabellenübernahme; eine zusätzliche visuelle Browserprüfung wird
nicht behauptet.

| Artefakt | Bytes | SHA-256 |
| --- | ---: | --- |
| Original-ZIP | 4.156.086 | `e06fca72224728559f07d059e05268a611d8859da943a64e530e37f6bf035a86` |
| HTML-Bericht | 40.556 | `67916df8ca554e11b97cebe3339d48a172faad4ea276e78c1088171e0796a6c6` |
| Interne Validierung | 24.167 | `8d36805c459749000186811d1e8494f417ddf46750118feedf045b7f1724241c` |
| SHA256SUMS | 15.957 | `0d45e4cb9147a3ae4b2dec0b8a0103a9f6584bca403043cc7ffa7f9f9971b0f1` |
| Separates Auslieferungs-JSON | 27.446 | `e7b9a29560172b25ae29272dc0e3c54d44ecd9dcfe513108aac5f73abc4bd94f` |

Das Auslieferungs-JSON enthält weiterhin
`NEW_STUDY_NOT_YET_PUBLISHED_TO_GITHUB`. Dieser Wert bezeichnet ausdrücklich
den historischen Stand beim Abschluss des frischen Laufs um
**2026-12-08T16:56:22.318053+00:00**, vor dem anschließenden
GitHub-Publikationsschritt. Er bleibt zur Wahrung der Originalbytes
unverändert und ist nach einer Veröffentlichung kein Live-Status des
Repositories. Der versiegelte Hauptbericht kündigt diesen späteren
Auslieferungsnachweis ebenfalls nur an; das separate Protokoll dokumentiert
nun seine tatsächliche erfolgreiche Ausführung.

GitHub-CI, Merge und Pages-Deployment sind gesonderte Publikationsvorgänge;
ihr Erfolg wird in dieser Notiz nicht aus dem lokalen Lauf abgeleitet.
**Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation
NOT_PROVED; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**
