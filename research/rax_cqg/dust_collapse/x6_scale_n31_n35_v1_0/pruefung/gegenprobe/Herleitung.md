# Interne Gegenprobe · Was verrät eine einzelne Schicht?

**Die Zahl der Kinder kann sich unter einer Umverteilung der Ladung in beide Richtungen ändern. Zwei Präparationen können im ersten Schritt sogar dieselbe Verteilung über alle neuen Ordnungen liefern und im zweiten Schritt auseinanderlaufen.** Die folgenden Paarregeln bilden eine eigene Kontrollklasse. Sie prüfen, wie stark der Befund von der Modellwahl abhängt.

[Plan](Plan.md) · [Rechnung](test.py) · [Lauf](Lauf.txt) · Aufruf mit Python 3.12 und `python3 -IBS test.py`.

## Modell, Symmetrien und Bilanz

Vier untere Ereignisse bilden eine Antikette. Je zwei aufeinanderfolgende, zyklisch gezählte Ereignisse erhalten ein gemeinsames Kind. Diese vier Kinder bilden über gemeinsame Eltern wieder einen Kreis, wie in [N15]. Auf diesem oberen Kreis setzen wir eine Ladung q frei als Anfangsdaten. Die feste Präparation von [N19] gäbe im Kreis nur null. Nach dem Start gibt es hier keine Quellen. Wir verändern keine stationären Daten in [S1].

Jedes benachbarte Paar mit Ladungen a und b erzeugt ein oder zwei Kinder mit genau diesem Elternpaar. Die Entscheidungen erfolgen unabhängig. Regel 0 erzeugt ein Kind. Bei positivem a+b beträgt die Wahrscheinlichkeit eines zweiten Kindes in Regel 1 bzw. 2

    p₁ = 4ab/(a+b)²,     p₂ = (a−b)²/(a+b)².

Beide sind symmetrisch, liegen zwischen null und eins und haben auf positiven Summen zusammen den Wert eins. An (0,0) definieren wir beide als null. Das Wachstum kann mehrere Paare zugleich verdoppeln. Diese Annahmen ersetzen die Schwellenregel der [früheren Gegenprobe]. Es liegt keine Ableitung aus der Wirkung vor.

Wie in [N26] charakterisiert bei festem Präfix die Vielfachheit jeder Elternmenge die Geometrie der Fortsetzung. Die vier Zahlen mᵢ ∈ {1,2} beziehen sich auf die Kanten (i,i+1) modulo vier. Für pᵢ=nᵢ/dᵢ erhält jeder Vektor ein ganzzahliges Gewicht als Produkt der nᵢ für doppelte und der dᵢ−nᵢ für einfache Kanten. Der gemeinsame Nenner ist das Produkt aller dᵢ. Die Wahl eines ausgezeichneten Zwillings entfällt. Der Test prüft die Normierung und sämtliche Randwahrscheinlichkeiten durch Aufsummieren der Gewichte.

Jeder Ort gibt an jedes seiner Kinder qᵢ/(mᵢ₋₁+mᵢ) weiter. Das ergibt in jedem Ausgang zusammen qᵢ. Jedes Kind addiert die beiden Beiträge. Die Ladung bleibt über die ganze Schicht erhalten. Beim Vertauschen der vier Orte durch eine Drehung oder Spiegelung wandern alle Kanten und Beiträge entsprechend mit. Die acht Symmetrien sind genau die Automorphismen des oberen Kreises und setzen sich auf die vier unteren Orte fort. Der Test prüft sie einzeln und fasst zusätzlich die Wahrscheinlichkeiten der geometrischen Ausgänge in jeder Symmetriebahn zusammen. Die totale Variation TV ist die halbe Summe der absoluten Wahrscheinlichkeitsdifferenzen.

## Gegensätzliche Reaktionen

Die Eingaben A=(1,1,2,2)/6 und B=(1,2,1,2)/6 verwenden dieselben vier Ladungswerte. A besitzt zwei gleich belegte Nachbarpaare, B keines. Für gemischte Paare betragen die beiden Wahrscheinlichkeiten 8/9 und 1/9. Addition der vier Wahrscheinlichkeiten zur Grundzahl vier ergibt die Erwartungswerte.

| Regel | Kinder bei A im Mittel | Kinder bei B im Mittel | TV bei festem Präfix | TV nach Symmetrien |
|---|---:|---:|---:|---:|
| 0 | 4 | 4 | 0 | 0 |
| 1 | 70/9 | 68/9 | 17/81 | 1088/6561 |
| 2 | 38/9 | 40/9 | 17/81 | 1088/6561 |

Die Trennung bleibt bei beiden Zusatzregeln auch ohne ausgezeichnete Startstelle bestehen. Ihre Richtung hängt von der Wahl der Regel ab. Die beiden TV-Werte jeder Spalte stimmen für 1 und 2 überein, weil bei positiven Ladungen das Vertauschen aller einfachen und doppelten Kanten eine gemeinsame Bijektion der Ausgänge gibt.

## Ein blinder erster Schritt

Setze R=(1,2,3,4)/10 und S=(12,6,4,3)/25. S besteht aus den auf Summe eins normierten Kehrwerten von R. Die Profile unterscheiden sich selbst bis auf Drehung und Spiegelung. In beiden Formeln erhält der Übergang (a,b) zu (1/a,1/b) die Wahrscheinlichkeit. Eine gemeinsame positive Skalierung kürzt sich heraus. Deshalb sind alle 16 geometrischen Wahrscheinlichkeiten in jeder Regel für R und S identisch.

Betrachte nun den Ausgang mit vier einfachen Kanten. Er führt wieder zu einem Viererkreis. Die Ladung jedes Kindes ist die halbe Summe seiner Elternladungen. Für R und S entstehen (3,5,7,5)/20 und (18,10,7,15)/50. Jetzt greifen die Kehrwertsymmetrien nicht mehr für alle Paare. Die Rechnung liefert folgende bedingte Mittelwerte für die Zahl der Kinder im zweiten Schritt.

| Regel | Wahrscheinlichkeit des Zweigs | Nach R | Nach S |
|---|---:|---:|---:|
| 0 | 1 | 4 | 4 |
| 1 | 1/30625 | 563/72 | 13273874/1713481 |
| 2 | 16384/30625 | 301/72 | 7287898/1713481 |

Der Zweig hat jeweils positive Wahrscheinlichkeit, bei Regel 1 ist er sehr selten. Der Unterschied belegt verschiedene Gesetze des gemeinsamen geometrischen Protokolls über zwei Schritte. Ein Vergleich der unbedingten Endgrössen wurde nicht durchgeführt.

## Was ein Kind wissen müsste

Vergleiche die Präparationen (1,0,1,0)/2 und (1,0,0,1)/2. Beim Paar (0,1) bleiben die Ladungen 1/2 und 0, seine direkte Elternstruktur und die weitere eigene Vergangenheit gleich. Nur die Ladung ausserhalb dieser Vergangenheit wechselt. In Regel 1 entsteht hier jeweils ein Kind. Das andere Paar (3,0) wechselt von einem auf zwei Kinder. Die Ladung des beobachteten Kindes sinkt von 1/4 auf 1/6. In Regel 2 gibt es beim beobachteten Paar jeweils zwei Kinder. Die Ladung pro Kind wechselt von 1/8 auf 1/6. Alle Ausgänge dieser Probe sind deterministisch.

Der Übergang lässt sich mit der vollständigen alten Schicht und den Ziehungen für die neue Schicht vorwärts berechnen. Die eigene markierte Vergangenheit des Kindes genügt für seine Ladung unter dieser Gleichteilung nicht. Der Unterschied betrifft den Transport. Die lokale Wahrscheinlichkeit des zweiten Kindes beim beobachteten Paar bleibt gleich.

## Grenze der Verdünnung

Eine gemeinsame positive Skalierung lässt die geometrischen Wahrscheinlichkeiten unverändert. Bei denselben Ausgängen skaliert jede weitergegebene Ladung mit. Durch Wiederholung bleibt bei fortgesetzter gleicher Regel ohne Quellen das gesamte geometrische Gesetz für jeden endlichen Horizont gleich, solange die Übergänge definiert sind. Die Rechnung prüft den ersten Schritt mit Faktor 10⁻¹². Für A und B ist die TV zum Vakuum bei Regel 1 gleich 1 bzw. 6560/6561, bei Regel 2 gleich 17/81 bzw. 2465/6561. Jeder dieser Abstände bleibt unter beliebig starker positiver Verdünnung erhalten. Allgemein kann eine homogene Funktion vom Grad null mit Wert null am Ursprung dort nur stetig sein, wenn sie überall null ist. Dazu genügt der Grenzübergang entlang jedes Strahls.

Damit trennen diese Regeln bestimmte Verteilungen, verlieren aber die absolute Ladungsskala. Das ist keine Aussage über physikalische Massen, eine Gitterverfeinerung oder Gravitation. P3 bleibt gesperrt.

[N15]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/pruefung/n15/Herleitung.md
[N19]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/pruefung/n19/Herleitung.md
[N26]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/pruefung/n26/Herleitung.md
[früheren Gegenprobe]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_n25_n30_v1_0/pruefung/gegenprobe/Herleitung.md
[S1]: https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5577b93df4be44dec79d2c916deda370b8052974/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md
