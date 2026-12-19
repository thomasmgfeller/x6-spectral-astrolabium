# X6-SCALE S4 · Braucht A7 ungleiche Kopplungen?

19. Dezember 2026 · Version 1.0 · Stationäre Variante A · P3 HOLD

[Interaktiver Bericht](X6_SCALE_S4_A7.html) · [PDF](X6_SCALE_S4_A7.pdf) · [Prüftabelle](Pruefungen.csv) · [Herleitung der Schranken](Dual.md) · [Quellen](Quellen.json)

## Aussage

Die zwei an 18 ankommenden Quellen 17 und 20 sind in beiden Ordnungen strukturell vertauschbar. In A7 sind ihre externen Impulse verschieden. Bei gleichen nichtnegativen konstanten Kopplungen kann keine der elf ursprünglichen Präparationen in N25 oder N26 die beiden Quellengleichungen erfüllen. Eine unter Vertauschung invariante Wirkung kann die verlangte ungleiche Antwort aus den vorhandenen Zeiten liefern. Das Beispiel mit der früheren Uhr stammt aus S2. Der Schluss gilt für die mathematische Wirkung, eine unabhängige physikalische Begründung steht aus.

Für feste Paarwerte im Quadrat [1−ε, 1]² kann bei der grössten Impulsdifferenz kein gemeinsames Modell mit höchstens 99,09 % der A7-Differenz auskommen. Eine konkrete Differenz von 99,3 % erlaubt in der offenen Variante A Lösungen für sämtliche 22 Archivfälle. Für diese Prüfung sind die Präparationsdaten der Tupel (H, k, W, K, p) fest. Die bei der Originalkonstruktion gewählten t₉, t₁₀ und w₁₆ zählen hier zu den offenen Grössen. Ein weiterer Test mit 99,999 % behält auch diese drei Werte. Die Endantworten der konstruierten Lösungen ändern sich dabei nachweislich. Kein Nachweis der globalen Eindeutigkeit oder einer allgemein messbaren Trennung.

## Offline ausführen

Den ZIP-Inhalt entpacken und im Verzeichnis X6_SCALE_S4 mit Python 3.12 starten.

~~~sh
python3 -IBS verify.py
~~~

Es werden weder Netzwerk noch Drittbibliotheken benötigt. Die Prüfung vergleicht die sichtbaren Dateien einschliesslich der Berichte mit SHA256SUMS. Das Verzeichnis während der Prüfung unverändert lassen. Python mit -O oder -OO wird abgewiesen. Die Zeit hängt vom Rechner ab. Die Prüfer verwenden exakte Brüche für alle beweistragenden Ungleichungen. Dezimalrechnung dient nur dem Vorschlag von Zentren und Näherungsinversen. Die beiden Berichte werden auf Integrität geprüft. Der Prüfer setzt sie nicht neu.

- studie.py erstellt die beiden Vergleichspfade und die neuen Lösungen. gegenprobe.py wertet an den Endpunkten zusätzlich das in Monome aufgelöste S1-Polynom aus und prüft die reduzierten Ableitungen gegen seine Hesse-Matrix.
- dual.py kontrolliert die acht Vektoren aus Dual.json ohne Optimierer. Dual.md begründet die Zeitgrenzen und die Übertragbarkeit. Die dort formulierten etwas gröberen Schranken gelten für K ≥ 2²¹. Der Hauptlauf verwendet zusätzlich L₂₀ > −17 und K = 2²². Damit gibt d(1−17/K)/(0,145424 U) die strengere Untergrenze für λ bei U = 0,014646 bzw. 0,014565.
- quellen/ enthält acht unveränderte Dateien zu A7, S1, S2 und den Modellgrundlagen. Die Verweise in den historischen Quelldateien betreffen teilweise die jeweiligen Vollarchive. Für verify.py genügen die acht Auszüge. Quellen.json bezeichnet die zugehörigen GitHub-Stände und Prüfsummen.
- Start.json enthält numerische Startvorschläge für λ = 0,993 in Einheiten von 10⁻¹³. Zur Suche diente die lineare Näherung aus A7 mit d/λ für die Differenzzeile und anschliessender Neuberechnung mit den tatsächlichen Koeffizienten. Diese Erkundung ist keine Annahme des Beweises. Jeder Vorschlag wird gegen den Auftrag mit dem ursprünglichen d geprüft. Es liegt keine externe Vorregistrierung vor.
- Ergebnisse.json, Zentren.json und Pruefungen.csv werden beim Prüflauf im Speicher neu berechnet und bytegenau verglichen. Mit python3 -IBS studie.py lässt sich die Zusammenfassung direkt ausgeben.

## Modell und Freiheitsgrade

Für eine Relation i ≺ j ist der Grundwert nach der Zahl strikter Zwischenereignisse 1, −9, 16, −8 oder ab vier null. Die fünf unveränderten Zusätze betragen −ε auf (15,16), (16,18), (18,7), ferner −89/8 auf (22,7) und +19969/256 auf (22,21). S4 variiert ausschliesslich die zwei konstanten Werte am Leser oder vergleicht die bereits in S2 geprüfte Uhrenregel. ε = 10⁻¹¹. Die Zahlen z, λ und r sind Parameter der mathematischen Vergleiche. Im stationären System werden sie weder als Felder variiert noch als zusätzliche Anfangsdaten eingegeben.

Das Gewicht am Ziel multipliziert den gerichteten Fluss. Es gelten Fⱼ = 19 + Σᵢ cᵢⱼ(tⱼ−tᵢ)² und Jᵢ gleich Ausfluss minus Zufluss. Fest sind die Anfangszeiten (0,1,2+k/s) mit s = 2²¹, die Gewichte 1/8 an 0 bis 3, w₇ = 786361718748578919257229775609/(2·10³²) und w_T = 2⁻²⁰. An Z = (15,17,20,22) sind die Gewichte null. Alle anderen liegen strikt zwischen null und eins. Die Zeiten steigen auf jeder strikten Relation. Für die 22 Vergleiche gilt H, k = 32, W = 2049, K = 2²². Die p-Komponenten in Z-Reihenfolge lauten (0,−εd/2,+εd/2,0), auf Pfad I mit z multipliziert, auf Pfad II null.

Die unabhängige Variation der Hilfsimpulse bei anschliessend festem π = p ergibt tᵢ = τᵢ + (pᵢ+Σp)/K an Z. Dort ist zugleich Jᵢ = pᵢ. Die Steller fordern J₃ = s(t₃−19/6)−(W−2048) und J₇ = s(t₇−7). An 0,1,2,8,9,10 und T = N−1 ist J offen, die übrigen J sind null. Die F-Zeilen 4,5,6,11,12,13,14,16,18,19,21 und 23 bis T−1 verschwinden. Alle übrigen F sind frei.

## Existenznachweis

Mit x = t₂₀−t₁₇, Paarmittel m und D = t₁₈−m bezeichne L den gewichteten Mittelwert der zwei ausgehenden Koeffizientenzeilen. Nach Abzug der vorgegebenen Impulse ist die Differenz der beiden Residuen genau δ w₁₈ D − (K+L)x. Die Summenzeile wird beibehalten. Für λ ≠ 0 und unverändertes p liefert Division durch ελ die Zeile w₁₈ D − (d/λ)(1+L/K). Die vollständigen Gleichungen werden an den berechneten Zentren mit dem ursprünglichen Gradienten verglichen. Hier und im Code beschreibt L die Zeile mit gemittelten Koeffizienten, während L₂₀ im Bericht nur Zeile 20 bezeichnet.

### Zwei Pfade und zwei diskrete Tests

1. Für Pfad I ist δ = εz und x = εdz/K. Bei festem Koeffizientenmittel 1−ε/2 ist der Anteil des Paars in einer F-Zeile die Summe zweier Quadrate mit gegensinniger Verschiebung und gegensinniger Koeffizientenkorrektur. Ungerade Terme heben sich unter dem Tausch auf. Entsprechend enthält die Flusssumme nur die konstante und die quadratische Potenz. Die reduzierte Differenzzeile nach Division durch εz ist unabhängig von z. Die übrigen Gleichungen und die elf betrachteten Randreaktionen sind damit bei festem Zentrum affin in z². Dies gilt auch für ihre Ableitungen nach den freien Variablen. Die Werte bei 0 und 1 schliessen das ganze Intervall ein. Der Test bei 1/2 und die Spiegelung sind Kontrollen. Bei z = 0 erfüllt jeder Vertreter der fortgesetzten Familie die ursprünglichen Gleichungen. Die geteilte Zeile ist dort keine physikalische Forderung. Die für den Beweis fixierten Werte sind t₉, t₁₀ und w₁₆.
2. Pfad II verwendet p = 0, identische Paarwerte 1−(1−r)ε/2 für 0 ≤ r ≤ 1 und ein zusätzlich festgehaltenes w₁₈. Dieser Wert stammt aus dem S1-Zentrum. Eine der nun identischen Quellengleichungen entfällt. Das Zentrum verläuft linear zwischen der Ausgangsnäherung und einer Newton-Korrektur für r = 1. Die Gleichungen sind höchstens quadratisch in den freien Unbekannten und affin im Koeffizienten. Daher sind Residuen, Ableitungen und Ausgaben an diesem bewegten Zentrum höchstens kubisch in r. Aus den Werten a,b,c,d bei 0,1/3,2/3,1 gewinnt man die Bernstein-Koeffizienten a, (−5a+18b−9c+2d)/6, (2a−9b+18c−5d)/6 und d. Ihre konvexe Hülle schliesst den ganzen Pfad ein.
3. Bei λ = 0,993 und λ = 0,99999 werden die Impulse unverändert eingesetzt. Neu gelöst wird mit Koeffizienten 1−ε(1±λ)/2, auf der 17-Seite mit Pluszeichen innerhalb der Klammer. Die Ergebnisse p993 und p99999 sind jeweils einzelne nachgewiesene Punkte. Die exakte Grenze und die Machbarkeit an sämtlichen Zwischenwerten bleiben offen.

### Kontraktion und Rang

Sei G das reduzierte System, y das jeweilige Zentrum und B die numerisch vorgeschlagene, auf ein rationales Raster gebrachte Näherungsinverse. Der Test berechnet e ≥ ‖BG(y)‖∞, η ≥ ‖I−BG′(y)‖∞ und β ≥ ‖B‖∞ an den Punkten oder über alle Bernstein-Koeffizienten. Pro Zeile reicht H = 10⁵ als Betragssumme der zweiten Ableitungen. Jedes Zeitquadrat trägt höchstens 8|c| bei, ein Fluss höchstens 4|c|, und eine Summenzeile enthält höchstens zwei Zeilen mit je höchstens 25 Beiträgen und |c| < 80. Die geteilte Zeile enthält nur ein bilineares Produkt und lineare Terme.

Für die Radien R = 10⁻²⁶ auf Pfad I, 10⁻¹⁵ auf Pfad II und 10⁻⁴⁵ für die diskreten Tests werden q = η + βHR < 1 und e + qR < R exakt geprüft. Somit ist y ↦ y−BG(y) auf der jeweiligen Box kontrahierend und selbstabbildend. B ist wegen η < 1 invertierbar. Der Fixpunkt ist eine lokale Lösung. Eine Taylor-Schranke von R mal der absoluten Zeilensumme der ersten Ableitung plus HR²/2 sichert die Ausgabeintervalle. Bei beiden Pfaden werden Zeitordnung sowie positive und nach oben begrenzte Gewichte für die gesamte Box geprüft. Die volle Zeilenunabhängigkeit folgt aus der invertierbaren quadratischen Teilmatrix. Bei p = 0 und gleichen Kopplungen liefert die identische Quellengleichung zugleich die Rangobergrenze. Die vier lokalen Richtungen im Nullfall sind ein Verlust an Bestimmtheit. Wir verwenden diesen Fall für den Kontrollversuch. Auf dem A7-Zweig mit ungleichen Impulsen bleiben drei Richtungen.

## Tabellen lesen

Pruefungen.csv enthält je Fall die Kennungen I, II, p993 und p99999. d_Millionstel bezeichnet das ursprüngliche d mal 10⁶, auch wenn der Impuls im Test verändert wird. Die Werte ab J0_min sind ganzzahlige Intervallgrenzen mit Faktor 10⁻¹⁸. Die Bezeichnung mFjh steht für −Fⱼ/2. Alle Grenzen werden nach aussen gerundet. Abstand_max bezieht sich auf das jeweils eingesetzte Zentrum am Beginn der Berechnung, bei p993 also auf den Suchvorschlag. Die Zeitverschiebung in Z wird separat exakt eingesetzt. Zentren.json speichert für beide neuen konstanten Gesetze die t- und w-Komponenten als Brüche. Zum Einsetzen der tatsächlichen Quellzeiten sind an 17 und 20 noch ∓εd/(2K) zu addieren.

Die elf dokumentierten Randgrössen umfassen die drei Anfangsreaktionen, die sieben S1-Ausgangsgrössen und zusätzlich −F_T/2. Das gleiche S1-Raster auf Pfad I belegt keine exakte Gleichheit reeller Zahlen und keine Gleichheit bei unveränderten Impulsen. Die beiden Fortsetzungen sind stationäre Parametervergleiche, keine physikalischen Zeitverläufe.

## Grenzen

Die Materialien sind projektintern nachgerechnet. Die beiden Ordnungen haben dieselbe Gerätegeometrie. Ein externer Messnachweis, eine kausale Erzeugung der Anfangsdaten oder eine Quantendynamik folgen daraus nicht. Eine unabhängige Replikation steht aus. P3 bleibt auf HOLD.

[Lizenz](LICENSE) · [Hinweise](NOTICE) · [Prüfsummen](SHA256SUMS)
