# N849–852 · Fachliche Gegenprüfung

## Abdeckung ohne Auswahl nach der Antwort

Sei n die Summe der vier Zellen im A/B-Teil einer Matrix. Die Randsummen drei ergänzen diesen Block eindeutig. Genau n = 3 + CC Kontakte sind verwendbar. Das sind alle, deren Elternliste die beiden zusätzlichen direkten C-Anschlüsse an Z zulässt.

Für n von 3 bis 6 sind zunächst C(n+3,3) nichtnegative Viererbelegungen möglich, mit C als Binomialkoeffizient. Eine festgelegte Zeile oder Spalte mit verbotener Summe j ≥ 4 belegt davon (j+1)(n−j+1). Zwei Zeilen oder zwei Spalten können nicht gleichzeitig verboten sein. Bei verbotener Zeile und Spalte sei u der Eintrag gegenüber ihrem Schnittpunkt. Die beiden Nachbarn von u haben jeweils n−3−u mögliche Werte, die letzte Zelle ist dann fest. Einschluss und Ausschluss liefert somit

    A(n) = C(n+3,3) − 4 Σ[j=4..n] (j+1)(n−j+1)
                     + 4 Σ[u=0..n−4] (n−3−u)².

Das ergibt 20, 19, 12, 4 Matrizen und Σ A(n) C(n,3) = 296 anwendbare Dreiermengen. Die 4 324 übrigen Eingaben verletzen die direkte Elternregel. Kopien sind verschiedene Orte.

* Zwei gemeinsame Eltern erfordern drei Kopien in einer der vier Zellen. Der übrige 2×2-Block der Gesamtmatrix hat Randsummen drei, also vier Belegungen. Das ergibt 16 Eingaben.
* Genau ein gemeinsamer Elternort erfordert eine der vier A/B-Zeilen oder -Spalten mit Verteilung 2,1 auf die beiden zulässigen Gegenzweige. Dafür gibt es zwei Reihenfolgen. Die nächste Linie hat Restkapazitäten 1,2,3 bis auf Umordnung. Die ersten beiden Einträge lassen 2·3 Möglichkeiten zu und bestimmen den dritten. Das ergibt 4·2·6 = 48 Eingaben.
* Somit bleiben 232 ohne gemeinsame Eltern. Die Zahlen hängen weder vom Stationaritätstest noch von der Bewegung ab.

## Grobe Schranken direkt aus der Spaltengleichung

Wir verwenden die Koeffizienten der X- und Z-Spalten aus [Algebra](Algebra.md). Zum Nachrechnen genügen die folgenden Mittelpunkte für b und c mit jeweils ±10⁻⁷ aus den Stammwerten. D bedeutet tZ−T. Im Quader 0,48 ≤ D ≤ 0,52 und |hᵢ| ≤ 0,002 für die drei gelesenen X erhält man folgende nach aussen gerundete Grenzen.

| Gemeinsame Eltern | a | b | c | mZ | FZ |
|---:|---:|---:|---:|---:|---:|
| 0 | 17 | −4,79171515 | 35,84375604 | [34,7 / 35,9] | [3,36 / 4,06] |
| 1 | 10 | −9,36149430 | 33,45068208 | [26,0 / 27,2] | [−4,57 / −4,15] |
| 2 | 3 | −13,93127345 | 31,05760813 | [17,2 / 18,6] | [−12,50 / −12,36] |

Hier genügen |Σhᵢ| ≤ 0,006 und 0 ≤ Σhᵢ² ≤ 0,000012 in mZ = c+2bD+aD²−2DΣhᵢ+Σhᵢ² und FZ = b+aD−Σhᵢ. Selbst ohne Gleichsetzen der drei Verschiebungen folgt 100 < |RZ| < 240 mit Vorzeichen −, +, +. Wegen 43 < M < 44 gilt für jeden gelesenen Kontakt

    |Rᵢ| ≤ 16(44+16·0,002²)·0,002 + 36·0,522 < 21.

Die sechs ungelesenen X bleiben nach Eindeutigkeit in Ruhe. Bis zum ersten Austritt, längstens bis λ = 1/100, gelten durch zweimaliges Integrieren |hᵢ| ≤ 21/20000 und |D−1/2| ≤ 240/20000. Beides liegt strikt im Innern. Ein erster Austritt ist damit unmöglich. Auch die Geschwindigkeiten bleiben beschränkt. Das polynomiale Feld erlaubt die Fortsetzung bis zum Fensterende. Im gesamten Fenster folgt |d| > 50λ² ≥ 1/800. Diese grobe Kontrolle der Bewegung ergänzt die Kontrollen der einzelnen Stammreaktionen.

## Was steckt schon im Start?

Eine externe Wahl von wZ nach dem Zielbit wäre ein Zirkelschluss. Bei derselben algebraischen Gewichtsvariation aus den tatsächlichen Schichten hat Z allerdings bereits am Start drei verschiedene, aus den obigen Intervallen unterscheidbare Gewichte. Die externe Uhrenvorgabe stimmt überein, der vollständige lokale Zustand unterscheidet sich. Selbst bei unbekanntem Betrag von mZ bestimmt sein positives Vorzeichen zusammen mit FZ die Richtung der Beschleunigung. Das genaue Gewicht beeinflusst Betrag und Rückwirkung.

Die Zuordnung nach gemeinsamer Elternzahl dient der Kontrolle. Die Uhrdifferenz benötigt keine Übermittlung dieser Zuordnung. Das kontrolliert die Beobachtbarkeit im Hilfsmodell. Die Bereitstellung der Kontakte, die lokale Bildung der Schichtkoeffizienten, ein physikalischer Zeitgeber und die Speicherung der Anfangsanzeige sind dadurch nicht konstruiert. Für die 16 Fälle ohne stationäre Lösung wird nur ein endlicher Abschnitt einer anderen Aufgabe untersucht. Die stationäre Sperre bleibt unberührt.

## Codeprüfung

In [zeit.py](zeit.py) liefern die Zweigbelegungen die Koeffizienten. Erst nach Berechnung und Graphprüfung wird der Schnitt der drei Elternmengen als Prüfwert gebildet. Die fünf letzten der zehn geschlossenen Zeitschritte enthalten den gesamten Bereich ab 5/1000 einschliesslich beider Enden. Die laufenden Orts- und Geschwindigkeitsintervalle werden weitergetragen. Die [Gegenrechnung](gegen.py) lässt im Einschluss sogar unabhängige Verschiebungen der neun X zu. Alle 4 620 Stellen in der Haupttabelle stimmen mit der direkten Kontrolle der beiden Seiten jeder Dreiermenge überein. Alle drei feineren Fensterintervalle aus zeit.json liegen in den jeweiligen Einschlüssen aus gegen.json.
