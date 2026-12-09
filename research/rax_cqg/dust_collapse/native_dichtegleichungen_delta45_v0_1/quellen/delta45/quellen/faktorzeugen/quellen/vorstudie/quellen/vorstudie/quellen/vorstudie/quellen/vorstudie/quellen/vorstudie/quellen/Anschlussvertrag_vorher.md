# Anschlussvertrag: frühe Randkovektoren der vollständig stationären Geschichten

**Status: NEXT_CONTRACT_NOT_RUN.**

Stand: 8. Dezember 2026, Europe/Zurich. Dieser Folgeauftrag baut auf der
abgeschlossenen reduzierten Gleichungs- und Zertifikatsbilanz auf. Er wurde
im aktuellen Lauf nicht ausgeführt.

## 1. Gesicherter Ausgangspunkt und konkrete Frage

Für alle 32 `archived_pairs`-Archivfälle existiert unter dem vorhandenen
Variationsvertrag für jedes gehaltene Parameter-Tupel genau eine vollständige
freie stationäre Lösung in der ursprünglichen zertifizierten Vollbox. Die
reduzierten Gleichungen und vollständigen Jacobi-Matrizen sind bekannt.
Der tatsächliche volle freie Jacobian und sein reduziertes Schur-Komplement
sind an diesen Lösungen invertierbar. Die 32 entsprechenden `pure_BD`-Boxen
sind ausgeschlossen. Die Vollzertifikate des archivierten Paarkerns dürfen
nicht auf `pure_BD` übertragen werden.

Je 16 Fälle teilen bei heavy beziehungsweise light exakt denselben gehaltenen
alten Randkragen. Dieser enthält frühe Daten an I={0,1,2,3} und späte Daten an
L={7,8,9,10}. I ist ein Anfangsideal, der vollständige Kragen ist keines.
Die freien alten Zustände der verschiedenen Anschlüsse müssen nicht gleich
sein; eine identische vollständige Altbelegung für N25 und N26 bleibt unter
dem bisherigen Vertrag ausgeschlossen.

Die nächste begrenzte Frage lautet:

**Besitzen N25 und N26 bei gemeinsamem gehaltenem Randkragen und demselben
Terminalgewicht auch dieselben mathematischen frühen Randkovektoren?**

Damit wird geprüft, ob nur die frühen Koordinaten oder auch die zugehörigen
konjugierten mathematischen Randdaten übereinstimmen. Weder wird vorausgesetzt,
dass diese Daten bereits eine vollständige physikalische Anfangspräparation
bilden, noch wird aus einer Abhängigkeit von späten Randdaten allein
physikalische Akausalität gefolgert.

## 2. Wirkung, Randrollen und Normierung

Verwendet werden ausschließlich die vollständigen ursprünglichen Wirkungen
mit `archived_pairs`, als ausdrücklich benannter mathematischer Kandidat.
Seine Auswahl für diesen Zertifikatstest erklärt ihn nicht zum physikalisch
richtigen CST-Kern. Alle sechs alten Änderungen bleiben sichtbar.

Die freie Innenlösung z_star(b) wird vollständig eingesetzt. Für die lokal
durch den regulären freien Jacobian bestimmte stationäre Wirkungsfunktion
S_on(b) ist der Randkovektor durch `p_b=-d_b S_on` definiert. Die freie
Stationarität rechtfertigt die Auswertung der vollständigen expliziten
Randableitung an z_star; Innenableitungen dürfen nicht willkürlich weggelassen
werden, sondern müssen durch diesen Hüllensatz verschwinden.

Der Bericht weist 18 Randkomponenten aus:

- acht frühe Komponenten für y0,...,y3 und w0,...,w3;
- acht späte Komponenten für y7,...,y10 und w7,...,w10;
- die beiden Terminalkomponenten τ und W.

Die vier festen Nullgewichte w15,w17,w20,w22 bleiben Stratumdaten und werden
nicht zu zusätzlichen freien oder offenen Randvariationen erklärt. τ und y7
bleiben getrennte gehaltene Argumentplätze; ihre gleichen Archivwerte
begründen keinen stillschweigenden Pullback. Keine gehaltene Reaktion wird
als zusätzliche freie Nullgleichung auferlegt.

Bei `Q=-38 S(s*y,w)` und gemeinsamer Skala `s²=2/(19a)` gilt:

```text
p_y = (∂Q/∂y)/38,     p_T = p_y/s,     p_w = (∂Q/∂w)/38.
```

Die frühere skalierte Größe π wird nicht ohne diese Faktorbrücke übernommen.
Eine numerische Wahl von a oder s findet nicht statt.

## 3. Bereits bekannte algebraische Kontrolle

Die vier frühen Gewichtsableitungen hängen nur von den Vorgängern des
jeweiligen frühen Ereignisses ab. Weil I ein Anfangsideal ist und dort beide
Erweiterungen dieselbe alte Wirkung besitzen, stimmen die vier frühen
Gewichtskovektoren bei identischen frühen Uhren exakt überein. Diese Gleichheit
ist symbolisch nachzuweisen und als solche auszuweisen; die Subtraktion zweier
gleich aussehender Intervallboxen wäre dafür kein hinreichender Beweis.

Die zu prüfenden Identitäten lauten in der festgelegten Normierung:

```text
38 p_w0 = 19,
38 p_w1 = 19 + (y1−y0)²,
38 p_w2 = 19 − 9(y2−y0)² + (y2−y1)²,
38 p_w3 = 19 + 16(y3−y0)² − 9(y3−y1)² + (y3−y2)².
```

Der nichttriviale Vergleich betrifft deshalb die vier frühen Uhrkovektoren.
Ihre Gleichheit wird nicht vorausgesetzt und ihre Verschiedenheit wird nicht
als gewünschtes Ergebnis festgelegt.

Eine zweite exakte Kontrolle folgt aus der gemeinsamen Uhrverschiebung: Die
vollständige Wirkung hängt von Uhrdifferenzen ab. Auf dem stationären Zweig
müssen deshalb alle gehaltenen Uhrreaktionen die Randbilanz erfüllen:

```text
Σ_(i∈I) p_yi + Σ_(i∈L) p_yi + p_τ = 0.
```

Diese Identität prüft Vorzeichen und Vollständigkeit der Randableitungen.
Dabei werden y7 und τ weiterhin als getrennte Plätze gezählt.

## 4. Endlicher Auswertungs- und Einschließungsplan

1. Alle 18 Randableitungen für N25 und N26 aus den vollständigen ursprünglichen
   Wirkungen herleiten, einschließlich der Normierungs- und Hüllensatzprüfung.
   Die vier frühen Gewichtsidentitäten und die Uhrverschiebungsbilanz als
   algebraische Kontrollen führen.
2. Die bereits archivierten 32 Zentren, rationalen Vorkonditionierer,
   ursprünglichen Vollboxen und gehaltenen Parameterboxen unverändert nutzen.
   Für die bisher nicht enger exportierten 23 Fälle sind ausdrücklich genau
   fünf sichere Bildschnitt-Schritte nach dem bereits dokumentierten
   historischen Verfahren erlaubt. Die neun schon verengten Fälle behalten
   ihre fünf bisherigen Schritte; es werden dort keine weiteren ergänzt.
   Jede Rundung erfolgt nach außen auf dem vorhandenen Gitter 10^(−28).
   Gleichbleibende Radien bleiben erhalten. Jeder Schritt muss die uniforme
   Wurzelerhaltung beweisen und vollständig protokollieren. Ein unerwartet
   leerer Schnitt ist ein Prüf- oder Reproduktionsfehler und kein negatives
   wissenschaftliches Vergleichsergebnis.
3. Alle 18 Kovektorkomponenten auf den 32 so festgelegten Lösungsboxen mit
   exakter rationaler Intervallarithmetik einschließen: insgesamt 576
   Komponentenintervalle. Keine Box wird durch ihren Mittelpunkt ersetzt.
4. Genau 16 Paare vergleichen: N25 gegen N26 bei derselben Familie
   heavy/light, demselben m=20,...,27, demselben gehaltenen alten Parameter-
   Tupel und derselben Skala. Für die vier frühen Uhrkomponenten entstehen
   64 benannte Differenzprüfungen. Gemeinsame Parameter müssen als gemeinsam
   behandelt werden; unabhängige äußere Einschließungen sind zulässige
   konservative Schranken, aber keine Gleichheitszertifikate. Identische
   Terme, die ausschließlich von den gemeinsamen gehaltenen Parametern
   abhängen, dürfen vor der Intervallauswertung exakt algebraisch gekürzt
   werden. Die verbleibende Differenz wird über X25×X26×P eingeschlossen;
   diese Kürzung ändert keine Parameter oder Lösungsboxen.
5. Eine nullfreie Differenz ist ein konkreter uniformer Trennungsnachweis.
   Der Vergleichsstatus lautet dann `UNIFORMLY_SEPARATED`. Eine algebraisch
   identische Differenz wird als `EXACT_EQUAL` ausgewiesen.
   Enthält nur das Differenzintervall null, bleibt der Vergleich ausdrücklich
   `OPEN`; das beweist auch keinen gemeinsamen Parameterpunkt mit gleichen
   Kovektoren. Nach den festgelegten fünf Schritten folgen keine adaptive
   Verfeinerung, neue Nullstellensuche, Boxausweitung oder Parameterwahl.

Die Intervallbeweise gelten weiterhin nur für die benannten acht diskreten
Terminalgewichte. Zwischenwerte, Grenzübergänge und eine kontinuierliche
Terminalgewichtsfamilie werden dadurch nicht zertifiziert.

## 5. Auswertung und physikalische Grenze

Ein Unterschied der frühen mathematischen Kovektoren würde zeigen, dass
gleiche gehaltene frühe Koordinaten noch keine Gleichheit dieses erweiterten
mathematischen Randdatensatzes gewährleisten. Ein Gleichheitsbefund würde
für sich noch keine vollständige physikalische Anfangspräparation oder
retardierte Zeitentwicklung begründen.

Die physikalische Herkunft des modifizierten Kerns, der Randgeräte und der
Materialquelle, die Bedeutung von Anfangsimpulsen, das physikalische
Skalarprodukt und der operative P3-Vertrag bleiben gesonderte Aufgaben.
Ein Erfolg des Kovektortests ist kein Ersatz für diese Herleitungen.

**NEXT_CONTRACT_NOT_RUN; P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.**
