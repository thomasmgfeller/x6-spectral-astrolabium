# CST-DUST: Acht offene Randantworten geschlossen

**Der veröffentlichte Blocknorm-Vertrag ist ausgeführt. Alle acht bisher
offenen 4×4-Randantwortblöcke sind uniform invertierbar. Zusammen mit den
24 früheren Zertifikaten besitzen damit alle 32 benannten stationären
Archivfälle einen mathematischen Zielblock von Rang vier.**

Die grösste exakt berechnete Normhülle liegt zwischen
`0.480659441850` und `0.480659441851`, also strikt unter der entscheidenden
Grenze 1. Hauptrechnung und getrennte Gegenrechnung stimmen in sämtlichen
Primärwerten exakt überein. Die ursprünglichen 1.280 Antwortintervalle und
32 Determinantenintervalle bleiben unverändert. Der frühere Befund
24 zertifiziert / 8 offen ist weiterhin vollständig archiviert.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Das Ergebnis
betrifft die mathematische Randantwort eines stationären Problems mit
frühen und späten Randvorgaben. Physikalischer Randimpuls, Materietransfer
und retardierte Dynamik bleiben NOT_DERIVED; eine gemeinsame vollständige
physikalische Anfangspräparation bleibt NOT_PROVED.

## 1. Warum dieser Schritt nötig war

Die vorherige [Randantwortstudie](quellen/vorstudie/README.md) und
[PR #466](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/466)
lieferten einen 4×10-Block: vier frühe mathematische Uhrkovektoren als
Funktion von zehn späteren beziehungsweise terminalen Randargumenten.
Der festgelegte 4×4-Minor verwendet die vier späten Uhren y7,y8,y9,y10.
Bei m=22,...,27 war seine Determinante uniform von null getrennt. Bei
m=20,21 enthielten die direkt berechneten Determinantenintervalle null.
Diese offenen Intervalle bewiesen weder einen Rangdefekt noch einen
singulären stationären Zustand.

Der bereits veröffentlichte [Anschlussvertrag](quellen/vorstudie/Anschlussvertrag.md)
legt deshalb einen festen zweiten Regularitätstest auf genau denselben
acht Intervallmatrizen fest. Die Methodenwahl wurde nach Sichtung der
vorherigen Ergebnisse begründet. Der [interne Ausführungsplan](Pruefplan.md)
wurde vor der neuen Hauptauswertung gehasht; dies ist keine externe oder
blinde Präregistrierung.

Die 136 Vorstudiendateien stammen unverändert aus dem gepinnten
[Merge-Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/83945d6def56eb76fbf84206d40ecce034017a59).
Die Quellprüfung kontrolliert ihre vollständige Dateimenge und alle
ursprünglichen Prüfsummen. Das neue Zahlenregister übernimmt ausschliesslich
die ersten vier Spalten der bereits archivierten Antwortintervalle.

## 2. Alle acht Ergebnisse

W=2^(−m) ist das jeweilige diskrete Terminalgewicht. Die Dezimalzahlen in
der folgenden Tabelle sind **nach oben gerundete Schranken** für die
exakten rationalen Normwerte r4. Die Rangentscheidung verwendet die
rationalen Werte, nicht die Dezimaldarstellung.

| Ordnung | Archivfamilie | m | Obere Schranke für r4 | Determinantenvorzeichen | Ergebnis |
| --- | --- | ---: | ---: | --- | --- |
| N25 | heavy | 20 | 0.002992698128 | Negativ | Uniform Rang vier |
| N25 | heavy | 21 | 0.002702333792 | Negativ | Uniform Rang vier |
| N25 | light | 20 | 0.480659441851 | Positiv | Uniform Rang vier |
| N25 | light | 21 | 0.098608136897 | Positiv | Uniform Rang vier |
| N26 | heavy | 20 | 0.002127963446 | Negativ | Uniform Rang vier |
| N26 | heavy | 21 | 0.002284771516 | Negativ | Uniform Rang vier |
| N26 | light | 20 | 0.026445150374 | Negativ | Uniform Rang vier |
| N26 | light | 21 | 0.212137862257 | Negativ | Uniform Rang vier |

Alle acht Mittelpunktmatrizen sind exakt invertierbar. In allen acht Fällen
gilt r4<1. Der maximale Wert gehört zu N25/light bei m=20; sogar seine
angegebene obere Dezimalschranke lässt einen Abstand von mindestens
0.519340558149 zur Grenze 1. Dieser Abstand beschreibt den mathematischen
Normtest in der vorgegebenen Normierung. Er ist keine physikalische
Messgenauigkeit und kein Mass für die Stärke eines Materiesignals.

| Bilanz | Zertifiziert | Offen |
| --- | ---: | ---: |
| Frühere feste Leibniz-Intervalle | 24 | 8 |
| Neuer fester Normtest auf den acht offenen Fällen | 8 | 0 |
| Vereinigung beider getrennt archivierten Zertifikate | 32 | 0 |

Die vollständigen rationalen B-, B0-, P4- und Z-Matrizen, Hilfsdeterminanten,
Zeilensummen und Normentscheidungen stehen im
[Hauptregister](Blocknormregister.json). Die gemeinsame Bilanz steht im
[Integrationsregister](Integrationsregister.json). Die ursprünglichen
32 vollständigen stationären Existenz- und Eindeutigkeitszertifikate
bleiben gültig; der neue Test ergänzt die Aussage über die Randantwort.

## 3. Der exakte Regularitätsnachweis

B ist ausschliesslich die bereits eingeschlossene 4×4-Matrix mit Zeilen
p_y0,...,p_y3 und Spalten y7,y8,y9,y10. B0 bezeichnet ihren eintragsweisen
rationalen Mittelpunkt. Dieser algebraische Mittelpunkt muss keinem
stationären Zustand und keinem gemeinsamen physikalischen Parameterwert
entsprechen. Er ist auch nicht der früher gleichnamig bezeichnete direkte
Hesse-Block H_IB.

```text
B0_ij = (B_ij,unten + B_ij,oben)/2,
P4 = adj(B0)/det(B0),
P4 B0 = B0 P4 = I4,
Z = I4 − P4 B,
r4 = max_i sum_j max(abs(Z_ij,unten), abs(Z_ij,oben)).
```

Die Hauptrechnung bildet jedes Intervallprodukt mit vollständigen exakten
rationalen Dot-Summen. Es gibt kein neues Rundungsgitter und keine Suche
nach einer günstigeren Matrix. Bei einem singulären Mittelpunkt würde der
Fall OPEN_MIDPOINT_SINGULAR bleiben; bei r4≥1 würde er OPEN_NORM_BOUND
bleiben. Keiner dieser beiden offenen Fälle tritt im ausgeführten Lauf auf.

Für jede reelle Matrix B_true in der unveränderten Intervallmatrix gilt
die Normabschätzung `norm_infinity(I4−P4 B_true) ≤ r4 < 1`.
Die Neumann-Reihe macht P4 B_true invertierbar. Weil P4 invertierbar ist,
ist auch B_true invertierbar. Dies umfasst insbesondere jeden tatsächlichen
stationären Antwortblock in der ursprünglichen zertifizierten Box.
Ein invertierbarer 4×4-Teilblock sichert Rang genau vier des 4×10-Zielblocks.

Das Determinantenvorzeichen folgt durch die algebraische Strecke
`B_t=B0+t(B_true−B0)`, 0≤t≤1. Der gleiche Normbeweis hält die ganze Strecke
invertierbar; ihre reelle Determinante kann daher das Vorzeichen nicht
wechseln. Somit gilt `sign det(B_true)=sign det(B0)`.
Die Strecke wird nicht als physikalische Präparationsfamilie interpretiert.
Der Versuch liefert keine neuen quantitativen Determinantenuntergrenzen.

Der ausführliche [Theorieaudit](audit_theorie/HERLEITUNG.md) behandelt
zusätzlich die unabhängige Mittelpunkt-Radius-Identität und die Grenzen
dieses Schlusses.

## 4. Das unterschiedliche Vorzeichen bei N26/light

Bei N26/light sind die neu zertifizierten Minoren für m=20,21 **negativ**.
Für die sechs bereits zertifizierten Gewichte m=22,...,27 sind sie
**positiv**. Bei N25/light sind alle acht Minoren positiv, bei beiden
heavy-Familien alle acht negativ. Die Gesamtbilanz umfasst somit
18 negative und 14 positive Minoren.

Diese Aussage ist an die feste Zeilen- und Spaltenorientierung gebunden.
Die beobachteten unterschiedlichen Vorzeichen betreffen verschiedene
diskrete Archivfälle. Für eine Aussage über eine Nullstelle dazwischen
müsste zunächst nachgewiesen werden, dass sie auf demselben stetigen
stationären Fortsetzungszweig mit festgelegten übrigen Daten liegen.
Ein solcher Fortsetzungsnachweis wurde hier nicht ausgeführt.
Es wird weder eine Zwischengewichtssingularität noch eine physikalische
Schwelle behauptet.

## 5. Was unverändert bleibt

Der neue Versuch verwendet genau acht wissenschaftliche Fälle, acht
Hilfsinversen und acht Normtests. Die Hilfsdeterminanten und Cofaktoren
dienen ausschliesslich den festgelegten Mittelpunktinversen.

- Alle 1.280 ursprünglichen Antwortintervalle und 32 Leibniz-Determinantenintervalle bleiben unverändert.
- Zentren, ursprüngliche Vorkonditionierer, Radien, gehaltene Parameterboxen und Lösungsboxen bleiben unverändert.
- Die neun Neumann-Terme und die 160 bereits vorhandenen Bildschritte werden im Quellenreplay reproduziert; es gibt keine neuen Bildschnitte.
- Es werden keine neuen Nullstellen, Parameterpunkte, Zwischengewichte, anderen Minoren oder Skalierungsoptimierungen eingeführt.
- Die sechs deklarierten Änderungen des modifizierten archived_pairs-Kerns bleiben Modellannahmen. Frühere Ausschlüsse des reinen geometrischen BD-Kerns bleiben bestehen.

Für native Uhrkoordinaten bei derselben festen positiven Skala s wird der
vier-Uhr-Block durch s² geteilt, seine Determinante durch s⁸. Rang und
Vorzeichen bleiben erhalten. Eine numerische physikalische Skala wurde
nicht gewählt. Die Bezeichnungen heavy und light bleiben Archivnamen;
dieser Versuch fügt keine neue physikalische Masseneichung hinzu.

## 6. Getrennte Rechnungen und Reproduktion

Die Hauptimplementierung verwendet feste Leibnizsummen für die exakten
Hilfsdeterminanten und direkte Intervall-Dot-Summen. Die unabhängig
erstellte [Gegenrechnung](audit_unabhaengig/AUDIT.md) liest ausschliesslich
das ursprüngliche gepinnte Zahlenregister, entwickelt Cofaktoren nach
Laplace und propagiert Intervallradien mit abs(P4). Beide Rechnungen
verwenden rationale Arithmetik. Die gemeinsame Datenquelle und die
gemeinsame Python-Fraction-Grundlage begrenzen die Unabhängigkeit;
es handelt sich um getrennte interne Implementierungen.

Der nachgelagerte [exakte Registervergleich](audit_unabhaengig/Vergleichsregister.json)
bestätigt 816 primäre rationale Skalare, alle acht Inhaltshashes der
extrahierten Blöcke, alle acht Normentscheidungen und alle acht Vorzeichen.
Dazu gehören 128 Eingangsintervalle, 128 Mittelpunktwerte, acht
Hilfsdeterminanten, 128 Inversenwerte, 128 Z-Intervalle, 32 Zeilensummen
und acht Normwerte. Beidseitig werden insgesamt 256 Einträge der
Inversenidentitäten geprüft. Synthetische Implementations- und
Mutationskontrollen prüfen unter anderem Vorzeichen, Adjunktenorientierung,
die strikte Grenze 1 und die Zurückweisung veränderter Daten.

Der vollständige lesende Prüflauf lautet im entpackten Studienordner:

```sh
python3 -B alles_pruefen.py
```

Die neue Acht-Fälle-Rechnung selbst benötigt nur die Python-Standardbibliothek.
Der vollständige Replay der eingeschlossenen Vorstudie benötigt zusätzlich
die in requirements.txt festgehaltenen Versionen SymPy 1.14.0 und mpmath 1.3.0.
Die verwendete Umgebung ist in [Laufumgebung.json](Laufumgebung.json) dokumentiert.
Die Vollprüfung liest die versiegelten Dateien, reproduziert die Vorstudie,
beide neuen Rechnungen, ihren Vergleich und den vollständigen HTML-Bericht.
Sie prüft ausserdem, dass Dateimenge, Bytes und Änderungszeiten erhalten bleiben.
Die [Validierungsreferenz](Validierung.json) beschreibt vorab die erwarteten
Prüfergebnisse und das vollständige Dateiinventar. Sie ist ausdrücklich kein
Laufprotokoll. Erst ein erfolgreicher Gesamtlauf gibt den beobachteten
Status PASS aus. Seine tatsächlichen Ausführungsbelege werden getrennt vom
versiegelten Paket aufbewahrt. Referenz und SHA-256-Manifest gehören zum
vollständigen Offline-Prüfpaket.

Die Kontrollen sind weder eine externe Replikation noch eine Blindprüfung
oder eine Validierung physischen Staubkollapses.

## 7. Bedeutung für den roten Faden

Der bisherige numerische Unklarheitspunkt ist geschlossen: Für jeden der
32 benannten Archivfälle liegt jetzt ein Uniformzertifikat für Rang vier
vor. Die vier frühen mathematischen Uhrkovektoren reagieren
lokal auf vier unabhängig variierbare späte Uhrargumente im formalen
stationären Problem. Die Antwort wird weiterhin durch die stationäre
Anpassung der freien inneren Uhren und Gewichte vermittelt.

Das liefert eine Grundlage, die mathematischen Randdaten anders zu ordnen:
Kann man vier späte Uhrvorgaben lokal durch vier frühe Kovektorvorgaben
ersetzen, und welche späten Vorgaben bleiben danach noch notwendig?
Diese Frage führt näher an die Abgrenzung einer Anfangswertaufgabe heran.
Der [nächste begrenzte Anschlussvertrag](Anschlussvertrag.md) fixiert die
entsprechende gemischte Randkarte und ihre Datenbilanz. Sein Status ist
NEXT_CONTRACT_NOT_RUN; neue Parameterbereiche und gemeinsame Lösungen
werden durch seine Formulierung nicht vorweggenommen.

Einpunktige gehaltene Parameterbereiche werden durch formale Ableitungen
oder vollen Rang nicht zu zertifizierten offenen Präparationsdomänen.
Rang vier beweist weder eine gemeinsame vollständige frühe Präparation
von N25 und N26 noch physikalische Signalübertragung, Retardierung oder
Rückwärtskausalität. Der vollständige stationäre Schur-Operator bleibt
symmetrisch. Eine physikalische Anfangswerttheorie muss ihre Variablen,
zulässigen Daten, Kopplungen und kausale Entwicklung zusätzlich begründen.

## 8. Verbindlicher Abschlussstatus

| Gegenstand | Status |
| --- | --- |
| Acht-Fälle-Blocknormvertrag | Ausgeführt, 8 neue Uniformzertifikate |
| Rang vier über die 32 benannten Archivfälle | Zertifiziert, 32 von 32 |
| Ursprüngliche Studien- und Intervallbytes | Unverändert |
| Physikalischer Randimpuls | NOT_DERIVED |
| Physikalischer Materietransfer | NOT_DERIVED |
| Retardierte Dynamik | NOT_DERIVED |
| Gemeinsame vollständige physikalische Anfangspräparation | NOT_PROVED |
| P3 | HOLD |
| Acht Pilotradien | NOT_RUN |
| 60 P3-Prüfpunkte | NOT_RUN |
| Nächste gemischte Randkarte | NEXT_CONTRACT_NOT_RUN |

Stand: 9. Dezember 2026, Europe/Zurich. Der neue Studienstand ist als
eigenständiges Prüfartefakt erstellt; eine spätere Veröffentlichung muss
die hier versiegelten Bytes und die unveränderten historischen Befunde
erhalten.
