# Geometrische Kontrolle eines späteren Empfängerpunkts

**Status: ausgeführt, exakte Algebra PASS. Der neue Punkt ist kein nachgewiesener materieller Detektor.**

Diese Kontrolle benutzt unverändert die Ordnungen, den normalisierten masselosen
Skalaroperator und die sieben festen Nullwerte des vorherigen Quellenversuchs.
Sie prüft ausschließlich, ob ein einheitlich definierter neuer Punkt die späten
materiellen Quellen kausal erreichen kann und welche skalaren Testantworten er
besitzt. Die Quelle ist ein äußerer Diagnoseimpuls; sie wird nicht aus der
Staubwirkung abgeleitet.

## 1. Gemeinsame Regel und genauer Sinn der Minimalität

Sei M die Menge der vorhandenen Staubereignisse, deren untere Gewichtsschranke
in allen archivierten Präparationen derselben Ordnung strikt positiv ist.
Die Kontrolle bestätigt, dass diese positive Stützmenge innerhalb jedes
Endtyps in sämtlichen Archivzuständen übereinstimmt. Kein neues Gewicht wird
aus dieser Klassifikation erzeugt.

Es wird genau ein neuer maximaler Punkt r* mit der Vorgängermenge

\[
P=\mathord{\downarrow}M
 = M\cup\{y:\exists m\in M,\ y\prec m\}
\]

angefügt. Es entstehen keine weiteren Relationen unter alten Punkten.
P ist ein Anfangsideal und das eindeutig kleinste Ideal, das **alle** in M
markierten materiellen Quellen enthält: Enthält ein Ideal Q jedes m aus M,
so muss es auch jeden Vorgänger dieser m enthalten, also P⊆Q.

Das ist Minimalität unter dieser ausdrücklich gewählten vollständigen
Quellenabdeckung. Für die eingeschränkte Aufgabe, nur einzelne späte Quellen
zu erreichen, können kleinere Ideale genügen. Die Regel ist kein aus der
Wirkung abgeleitetes Geburts- oder Detektorprinzip.

Unter einem Ordnungsisomorphismus f, der die Materialmarkierung mitführt,
gilt f(↓M)=↓f(M). Der neue Punkt kann daher gemeinsam mit der alten Ordnung
und der Markierung transportiert werden. Der Code prüft dies zusätzlich bei
nichttrivialer Umbenennung und geänderter Speicherreihenfolge.

## 2. Tatsächliche Mengen in den drei Ordnungen

In N23 ist M die Menge aus v0 und den 18 bisherigen Quellorten:

`v0,v1,v2,v3,v4,v5,v6,v7,v8,v9,v10,v11,v12,v13,v14,v16,v18,v19,v21`.

N25 ergänzt `v23,v24`; N26 ergänzt `v23,v24,v25`. Daraus folgt exakt:

| Ordnung | Positive Orte | P innerhalb der alten Skalarordnung | Unmittelbare Vorgänger von r* |
| --- | ---: | --- | --- |
| N23 | 19 | v0,…,v22 | v10,v21 |
| N25 | 21 | v0,…,v24 | v10,v24 |
| N26 | 22 | v0,…,v25 | v10,v25 |

Die leeren Ereignisse v15,v17,v20,v22 liegen trotzdem in P, weil sie vor
positiven materiellen Ereignissen liegen. Insbesondere liegt v22 vor v21.
Die skalaren Hilfsorte b,c und der bisherige Empfänger r liegen **nicht** in
P und bleiben mit r* unvergleichbar. Für b,c,r und r* enthält der verwendete
Staubdatenbestand keinen Materialrecord.

Mit vorgeschaltetem Siebenerpräfix enthält die volle Vorgängermenge zusätzlich
alle sieben Präfixereignisse. Deren interne Ordnung verändert keine Intervalle
zwischen freien Ereignissen: Kein Präfixereignis kann zwischen zwei freien
Ereignissen liegen. Da alle sieben Anfangswerte null sind, bleiben auch ihre
Beiträge zur freien Gleichung null. Dies gilt strukturell für alle 32 früher
aufgezählten Geburten; eine erneute 32-fache Inversion ist nicht erforderlich.

## 3. Exakte retardierte Antworten

Verwendet wird dieselbe Gleichung Aφ=j mit Diagonale −1 und den vier
Intervallkoeffizienten 1,−9,16,−8. Außerhalb dieser Schichten ist der direkte
Koeffizient null. Für eine Einheitsquelle am angegebenen späten Ort erhält man:

| Ordnung | Quelle | Direkter Koeffizient A(r*,s) | Antwort G(r*,s) | Alter Empfänger G(r,s) | Rückwärts G(s,r*) |
| --- | --- | ---: | ---: | ---: | ---: |
| N25 | v23 | −9 | 8 | 0 | 0 |
| N25 | v24 | 1 | −1 | 0 | 0 |
| N26 | v23 | −9 | 8 | 0 | 0 |
| N26 | v24 | −9 | 8 | 0 | 0 |
| N26 | v25 | 1 | −1 | 0 | 0 |

Jede Zeile gilt für beide alten Anschlussvarianten r11 und r13. Die
vollständige neue Empfängerzeile der Inversen ist zwischen diesen Varianten
gleich. Bei der Nullquelle ist das gesamte freie Feld null. Vorzeichenwechsel
aller Quellen kehrt alle Feldwerte um.

Zur Erläuterung des Werts 8: Zwischen v23 und r* liegt in N25 genau v24.
Für die Quelle j(v23)=1 gilt φ(v23)=−1, φ(v24)=−1 und somit
φ(r*)=−9(−1)+(−1)=8. In N26 ist für jede der beiden ersten späten Quellen
der Zwischenpunkt v25 verantwortlich. Der nicht angeregte andere erste
späte Punkt bleibt bei diesem Einzelimpuls null.

Eine zusätzliche, ausdrücklich künstliche Sammelprobe setzt j=1 an jedem
positiven Ereignis außerhalb des mitgeführten gemeinsamen Stamms K und
j=0 sonst. Sie ergibt an r* die Werte **0,7,15** für N23,N25,N26. Die
N23-Quelle ist dabei leer. Diese Zahlen charakterisieren die deklarierte
Diagnosepräparation, keine kalibrierte Staubdichte oder physische Messgröße.
Die Markierung des gemeinsamen Stamms gehört zur Probe und wird bei
Umbenennung ebenfalls transportiert.

## 4. Erhaltene Vergangenheit und bereitgestellte Uhrkoeffizienten

Die neue freie Matrix besitzt die Blockform

\[
A'=\begin{pmatrix}A&0\\a&-1\end{pmatrix},
\qquad
(A')^{-1}=\begin{pmatrix}G&0\\aG&-1\end{pmatrix}.
\]

Die direkte Inversion mit rationaler Gauss-Elimination stimmt mit dieser
separat ausgewerteten Blockidentität überein. Alle alten skalaren Antworten
bleiben damit unverändert; eine Quelle am neuen Punkt erreicht keinen alten
Punkt. Diese Eigenschaft betrifft das retardierte Skalar-Testgesetz und
behauptet nicht, dass alte Staub-Euler–Lagrange-Gleichungen unverändert bleiben.

Für den gesonderten Wirkungs-/Staubaudit werden die direkten Zeilen für
sämtliche archivierten freien alten Staubuhren mitgeführt. Drei besonders
kurze geometrische Zeugen sind:

| Ordnung | Alter freier Uhrort k | Offenes Intervall I(k,r*) | A(r*,k) |
| --- | --- | --- | ---: |
| N23 | v21 | leer | 1 |
| N25 | v23 | {v24} | −9 |
| N26 | v23 beziehungsweise v24 | {v25} | −9 |

Die entsprechenden Uhrlastterme sind im gemeinsamen Wirkungsproblem mit
dessen tatsächlicher Normierung und freien Variablen zu prüfen. Aus den hier
angegebenen skalaren Koeffizienten allein wird weder ein neues positives
Staubgewicht noch eine zulässige erweiterte stationäre Staubgeschichte gefolgert.

## 5. Prüfregister und Reproduktion

| Prüfung | Exakter Umfang |
| --- | ---: |
| Endtyp-/Altanschluss-Kombinationen | 6 |
| Inverseinträge mit geprüftem Matrixprodukt | 4 940 |
| Kausal verbotene Inverseinträge, alle exakt null | 3 244 |
| Alte Inverseinträge, unverändert erhalten | 4 602 |
| Umbenannte und erneut invertierte Geometrien | 6 |
| Späte Einzelimpulse einschließlich beider Altanschlüsse | 10 |
| Nullantworten dieser Impulse am alten Empfänger | 10 |

Der ausführbare Prüfer verwendet nur die Python-Standardbibliothek:

```sh
python3 -B geometrie_pruefen.py --check
```

`Geometrie_Ergebnisse.json` enthält vollständige Matrizen und Antworten,
Materialmengen, freie alte Uhrkoeffizienten sowie die SHA-256-Pins beider
bytegleich übernommenen Eingaben. Der vorherige Quellenversuch ist im
Publikationsstand `6989647968c1ba7aa244e3f6a40b1adf58f6e8c6` enthalten; die
Eingaben behalten ihre ursprünglichen Herkunftsangaben.

**Offen bleiben:** materielle Realisierung des neuen Punktes, seine Uhr,
Quellen-/Detektorkopplung, gemeinsame retardierte materielle Vorgeschichte
und vollständige Lösung der gekoppelten Gleichungen. P3 bleibt HOLD; die
acht Pilotradien und 60 P3-Prüfpunkte bleiben NOT_RUN.
