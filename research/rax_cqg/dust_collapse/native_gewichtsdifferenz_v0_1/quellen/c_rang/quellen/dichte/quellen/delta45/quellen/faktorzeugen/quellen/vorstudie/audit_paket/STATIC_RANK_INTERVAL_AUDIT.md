# Statischer Audit der festen Rangrechnung und Zeugenintervalle

Stand: 9. Dezember 2026, Europe/Zurich. **PASS für die beiden versiegelten Programme und die geprüften vorhandenen Register; keine offenen Ergebnisblocker.** Der Audit hat keine wissenschaftliche Implementierung gestartet oder importiert, keine neue Rangrechnung und keine neue Zeugenbewertung ausgeführt. Seine eigenen Operationen beschränken sich auf Codeprüfung, Pins, Registervergleiche, vorhandene Intervallsummen und kombinatorische Ressourcenobergrenzen des bereits festgelegten Rechenwegs.

## 1. Gegenstand und Siegel

| Artefakt | SHA-256 |
| --- | --- |
| `abhaengigkeit_pruefen.py` | `331d06e728fc6b693debb961fe4aca39c3c995577c6efdd71b9a86cb31b161e4` |
| `zeugen_intervalle_pruefen.py` | `97bdae9760e12ae10cecb32e123ccb4d96d888654345fc12682e4a5c722dd9e7` |
| `Abhaengigkeitsregister.json` | `6cb60bd92b85f24e5f489f3f6665b2010592bf21f762155bd43b2dc9db6a8938` |
| `Zeugen_Intervallregister.json` | `0829ea43a735416f78ece70f4324d03328da9198ff008af9e2532a721a5fa952` |
| `Eingabenregister.json` | `7b3c5df7f596e95a16cc545642a8396a288c7615b3fd8a3579705fcb0d29b5a5` |
| `Zeugenversiegelung.json` | `7f3bbb666268460d26f96f420d43003d970d4c4c4e85486712439b534e6f497d` |

Alle 28 Dateiverweise in Haupt-Erstversiegelung, Zeugenversiegelung und Intervall-Erstversiegelung stimmen mit den aktuellen Bytes überein. Die dokumentierte Zeitfolge ist konsistent: Planfixierung vor Hauptregister, Hauptregister vor gemeinsamer Zeugen-/Eingabenfixierung, diese vor den ersten 32 Zeugenintervallen. Die Zeugenversiegelung bindet beide wissenschaftlichen Implementierungen, beide festgelegten Rangzeugen, die Eingaben und den Code der Intervallbewertung. Ihre Aussage, zu diesem Zeitpunkt seien null neue stationäre Zeugenintervalle bewertet gewesen, wird nicht mit einem externen oder blinden Präregistrierungsnachweis gleichgesetzt.

## 2. Tatsächliche partielle Ableitung C

Die Hauptrechnung rekonstruiert G aus den vollständigen gepinnten Polynomen und bildet `g.jacobian([w7,w8,w9,w10,tau,W])` mit voneinander unabhängigen symbolischen Argumenten. Eine stationäre Substitution oder Einsetzung von Zustandsintervallen erfolgt davor nicht. Das frühe Paket a und die Unbekannten u sind als getrennte Argumentmengen kontrolliert.

Jeder neue C-Eintrag wird mit der entsprechenden letzten G_c-Spalte verglichen. Der zusätzliche unabhängige reine Registervergleich dieses Audits bestätigt die vollständige Gleichheit aller **396 Zellen** mit den ursprünglichen gepinnten Spalten:

| Ordnung | Form | Nichtnullzellen | Rationale Koeffiziententerme |
| --- | --- | ---: | ---: |
| N25 | 32×6 | 52 | 94 |
| N26 | 34×6 | 48 | 88 |
| Gesamt | 396 Zellen | 100 | 182 |

Spaltenreihenfolge, Residuenzeilen und Beschriftungen bleiben erhalten. Insbesondere werden die ursprünglichen Flusszeilen nicht als unskalierte Wirkungsgradienten behandelt. Die pbar-Argumente werden nicht als numerische Daten benötigt.

Die wissenschaftliche Zeugenwahl verwendet ausschließlich die gepinnten Polynome. Der allgemeine Quellenprüfer liest zwar sämtliche Quellbytes zum Hashvergleich, darunter Dateien mit alten Intervallen; diese Werte werden nicht zur Pivotwahl oder zur Auswertung des Rangzeugen benutzt. Diese präzise Aussage ist der Bedeutung des kurzen Modulkommentars zugrunde zu legen.

## 3. Festgelegte Bareiss-Rechnung und ursprünglicher Minor

Die Spalten werden in der festgelegten q-Reihenfolge abgearbeitet. In jeder Restspalte wird die erste aktuell verbleibende Zeile mit nicht identisch verschwindendem Polynom genommen und mit der nächsten Pivotzeile getauscht. Andere Zeilen werden nicht sortiert. Die Division verwendet den vorherigen Pivot, zunächst 1; `divmod` muss Rest null liefern und die Rückmultiplikation den Zähler exakt reproduzieren.

Der Prüfer unterscheidet aktuelle Zeilenpositionen von ursprünglichen Zeilenindizes. Der nachträglich direkt geprüfte Minor stammt aus der ursprünglichen C-Matrix und verwendet die ursprünglichen Indizes ausdrücklich in **Pivotreihenfolge**:

| Ordnung | Ursprüngliche Zeilen, nullbasiert | Spalten | Generischer Rang | Zeugenmonome | Grad |
| --- | --- | --- | ---: | ---: | ---: |
| N25 | 14, 15, 16, 18, 12, 13 | 0, 1, 2, 3, 4, 5 | 6 | 32 | 6 |
| N26 | 15, 16, 17, 19, 13, 14 | 0, 1, 2, 3, 4, 5 | 6 | 32 | 6 |

Die zugehörigen Zeilenbeschriftungen sind in beiden Fällen `flow_y6`, `flow_y11`, `flow_y12`, `flow_y14`, `flow_y4`, `flow_y5`. Ihre absichtlich nicht numerisch sortierte Reihenfolge ist korrekt erhalten. Die gespeicherten Tauschpositionen und ursprünglichen Zeilenindizes wurden unabhängig nachverfolgt. Jeder gespeicherte vorherige Nenner ist genau das vorherige Pivotpolynom.

Der Code berechnet die direkte Leibnizsumme über die ursprüngliche Untermatrix in lexikographischer Permutationsreihenfolge und verlangt ihre exakte Gleichheit mit dem letzten Pivot. Die gespeicherte letzte Pivottermliste ist tatsächlich identisch mit der gespeicherten Zeugenliste und hat den versiegelten Hash. Dieser Audit hat keinen weiteren Minor berechnet.

Da C sechs Spalten besitzt, ist die globale obere Rangschranke sechs bereits unabhängig von lokalen Hilfspivots gültig. Die vorhandenen nichtverschwindenden Polynomzeugen belegen den generischen Rang sechs. Daraus folgt ohne zusätzliche stationäre Nullfreiheit noch kein stationärer Rang sechs.

## 4. Symbolische Nenner und Ressourcenbudget

Sämtliche symbolischen Hilfsnenner werden als Polynome dokumentiert. Die Hauptrechnung verlangt restlose Division im rationalen Polynomring. Der endgültige Zeuge wird direkt als vollständig expandiertes rationales Polynom gespeichert; seine Liste unbeseitigter variabler Nenner ist leer. Deshalb entstehen in seiner späteren Intervallbewertung keine Variablenquotienten. Zusätzliche lokale Nullfreiheitstests bereits beseitigter Hilfsnenner sind für diesen direkt geprüften Polynomzeugen nicht erforderlich.

Eine Metadatenpräzisierung ist nötig: Das Feld `maximum_intermediate_terms=926` erfasst im Hauptcode die ursprünglichen Einträge und gebildeten Eliminationszähler. Es darf nicht ungeprüft als lückenlos gemessenes Maximum jedes temporären Produkt- oder Divisionspolynoms bezeichnet werden.

Für genau den festgelegten Lauf wurde deshalb eine zusätzliche **rein kombinatorische Obergrenze** geprüft. Die ursprünglichen Zellen besitzen höchstens zwei Monome. Die Zahl möglicher Monombeiträge eines festgelegten Bareiss-Zwischeneintrags wird durch die vorzeichenfreie Leibnizsumme der bloßen Zelltermzahlen seiner ursprünglichen gerandeten Untermatrix begrenzt. Dabei wurden keine Polynomkoeffizienten multipliziert, keine Determinantenwerte berechnet und keine Zeugen ausgewählt. Die dokumentierten Pivottermlängen begrenzen anschließend die temporären Produkte und Zähler. Die Unterstützung eines Divisionsrestes ist durch Zählerunterstützung plus Quotiententermzahl mal Nennertermzahl begrenzt.

Die vollständigen Schrittgrenzen stehen im JSON-Audit. Sie liefern für beide Ordnungen höchstens **18.432 mögliche Monome** in den relevanten Zwischenoperationen; die direkte ursprüngliche Leibnizsumme besitzt höchstens 64 Monombeiträge vor Zusammenfassung. Damit liegt der feste tatsächlich verwendete Rechenweg sicher unter dem vereinbarten Limit von 200.000 Monomen. Die Grenze gilt für diesen festgelegten Lauf und ist keine allgemeine Aussage über beliebige Eingabematrizen.

Der 240-Sekunden-Alarm umfasst pro Ordnung die symbolische Rekonstruktion, Ableitung und Rangrechnung; er wird auch bei Fehlern im finally-Block aufgehoben. Ein Fehler löst keine alternative Pivot- oder Zeugenwahl aus.

## 5. Intervallbewertung und 32 unveränderte Fälle

Das Intervallprogramm bindet Eingaben, Zeugen und Code über das vorab erzeugte Siegel. Es verwendet genau die 32 Fälle N25/N26 × heavy/light × m=20,…,27 in festgelegter Reihenfolge. Je Fall wird der eine versiegelte Zeuge der zugehörigen Ordnung genau einmal als wissenschaftlicher Versuch bewertet. Die zusätzlichen acht elementaren Implementationskontrollen sind als solche bezeichnet und keine zusätzlichen stationären Fälle.

Die Arithmetik verwendet ausschließlich Fraction. Produkte verwenden alle vier Endpunktprodukte. Ungerade Potenzen sind monoton; gerade Potenzen eines nullhaltigen Intervalls erhalten Untergrenze null. Negative Koeffizienten werden über dieselbe korrekte Intervallmultiplikation behandelt. Die vollständig expandierten Terme werden in der festgelegten lexikographischen Reihenfolge summiert. Es gibt keine Faktorisierung zur Verbesserung der Grenzen, keine neue Box und keine Punktmitte.

Dezimalanzeigen werden erst nach den exakten Endpunkten durch rationale Ganzzahloperationen nach außen gerundet. Die Klassifikation verwendet ausschließlich die exakten Endpunkte. Die acht im Code hinterlegten Kontrollfälle stimmen mit diesen Regeln überein.

Der Audit hat die bereits gespeicherten Ergebnisse ohne neue Zeugenbewertung geprüft: alle 32 Zustands- und Variablenhashes passen zum Eingabenregister, alle Zeugen- und Indexverweise passen zur Vorversiegelung. Jede vorhandene Summe der 32 gespeicherten Termintervalle ergibt exakt das gespeicherte Gesamtintervall. Alle 32 Dezimalanzeigen schließen dieses Intervall nach außen ein.

## 6. Richtige Bedeutung der 32 OPEN-Ergebnisse

Alle 32 gespeicherten exakten Zeugenintervalle enthalten null. Die Datensätze melden daher konsistent:

- `status: OPEN` und `sign: UNRESOLVED`;
- `zero_free: false`;
- `certified_exact_rank: null`;
- `global_rank_upper_bound: 6`;
- `certified_rank_lower_bound: 0` als ausschließlich triviale untere Schranke.

Die untere Schranke null bedeutet **keinen nachgewiesenen Rang null**. Ein nullhaltiges Intervall bedeutet ebenfalls weder einen bewiesenen Rangabfall noch ein auf dem stationären Zweig exakt verschwindendes Minorpolynom. Die sechs lokal unabhängigen Restabhängigkeiten sind mit diesem Test für keinen der 32 Fälle zertifiziert; ihre tatsächliche Zahl bleibt offen. Die bereits bewiesene Regularität der gemischten Karte und die früheren Innen-/Randantwortzertifikate werden dadurch nicht zurückgenommen.

Fehlende erforderliche Eingaben oder eine nichtleere Liste unbeseitigter Nenner würden im konkreten Prüfprogramm einen Fehler und Abbruch auslösen, ohne Ersatzdaten oder alternative Minoren. Der vorliegende vollständige feste Datensatz benötigt keinen solchen Fehlerzweig. Es wird deshalb nicht behauptet, dass bereits ein allgemeiner zusätzlicher NOT_CERTIFIED-Ausgabepfad getestet worden sei.

## 7. Reproduktions- und Aussagegrenzen

Default und --check beider Programme sind lesend. Ihre --write-Modi verweigern einen bereits versiegelten Studienordner oder ein vorhandenes Erstregister. Die Aktivierung von Python-Assertions wird erzwungen; Bytecode-Erzeugung ist abgeschaltet. Die bestehenden wissenschaftlichen Erstregister und Codepins wurden durch diesen Audit nicht geändert.

Dieser statische Audit ersetzt keinen späteren tatsächlichen vollständigen Paket-Replay. Er hat keinen solchen Lauf gestartet. Die noch entstehende Dokumentation, Integration, endgültige Referenz, das Manifest und das ZIP werden erst nach Fertigstellung gesondert geprüft.

P3 bleibt HOLD. Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25-/N26-Bildüberlappung bleiben NOT_PROVED. Keine neuen Wurzeln, Parameterpunkte, Bildschnitte, Skalen oder Domänen wurden durch diesen Audit eingeführt.
