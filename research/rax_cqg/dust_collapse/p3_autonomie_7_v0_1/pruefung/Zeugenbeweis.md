# Gegenprüfung der 22 Existenzbeispiele

Der Prüfer benötigt Python 3.11 oder neuer mit der Standardbibliothek. Das erste Argument ist der entpackte Ordner der Ursprungsstudie. Daraus wird nur Modell.json gelesen.

~~~sh
python3 -IBS zeugen_kontrolle.py X6_Anfangsreaktionen Zeugen.json
~~~

Für H, k = 32, W = 2049 und K = 2²² werden in N25 und N26 genau die elf vorgesehenen Kombinationen je Ordnung geprüft. Die Impulse sind p = (0, −εd/2, +εd/2, 0) mit ε = 10⁻¹¹.

| 10⁶ d | Festes w₁₆ |
|---|---:|
| 1901 | 0,036 |
| 2099 | 0,063 |
| 1941, 1951, 1961, 1971, 1981, 1991, 2001, 2011, 2021 | 0,048 |

**Gleichungen.** Die beiden Ausgangszeiten t₉ und t₁₀ werden für jeden Zeugen exakt auf die gespeicherten rationalen Werte gesetzt. Alle übrigen festen Daten stammen aus den Vorgaben des Modells einschliesslich des gewählten w₁₆. Für die Zeitpunkte in Z werden die exakten Werte eingesetzt und mit dem gerundeten Eintrag auf dem 10⁻⁷²-Raster verglichen. J₀, J₁ und J₂ sind freie Ausgaben. Es verbleiben 30 bzw. 32 Unbekannte mit ebenso vielen Gleichungen. J₁₇ und J₂₀ werden einzeln in der ursprünglichen Form erzwungen. Der Prüfer verwendet keine Differenzgleichung anstelle von J₂₀.

**Verfahren.** Sei C = 10¹¹ der Kopplungsnenner und D ein gemeinsamer Nenner der Mittelpunktkoordinaten, festen Daten und Impulse. Die ganzzahlige Auswertung des Gleichungsvektors F ist mit CD² skaliert. Zentrale Differenzen mit einem Schritt 1/D ergeben nach Halbierung exakt CD mal die Jacobi-Matrix, weil alle Gleichungen höchstens quadratisch sind. Analytische Ableitungen aller Kanten liefern dieselben Werte. Eine ganzzahlige Zeilenrechnung liefert eine rationale Testmatrix B auf dem Raster 10⁻¹⁰⁰. Ihre Güte wird anschliessend ohne Rundung geprüft.

Für jede Zeile i beschränkt Hᵢ die Summe der absoluten Hesse-Einträge. Pro Zeitquadrat genügt 8|c|, pro Fluss 4|c|. Mit Mittelpunkt x und Maximumsnorm werden folgende Grössen berechnet.

    e = ‖B F(x)‖∞
    q(r) = ‖I − B F′(x)‖∞ + r · maxᵢ Σⱼ |Bᵢⱼ| Hⱼ

Bei allen Zeugen gelten e < 5 · 10⁻⁷³ und q(10⁻³⁸) < 7,811 · 10⁻²¹. Für r = 10⁻³⁸ und r = 10⁻⁶⁰ werden q(r) < 1 und e + q(r)r < r geprüft. Damit ist z ↦ z − B F(z) eine kontrahierende Selbstabbildung. Wegen ‖I − B F′(x)‖∞ < 1 ist B invertierbar. Der Fixpunkt ist die eindeutige Nullstelle in beiden konzentrischen Würfeln.

Im grösseren Würfel betragen sämtliche Zeitabstände auf der Ordnung mehr als 0,083836 und die Abstände der positiven Gewichte zu 0 und 1 mehr als 9,2726 · 10⁻⁸. Die Vorzeichen der Zweige an 18 und 21 sind ebenfalls gesichert. Die Prüfung belegt Existenz für diese Beispiele und lokale Eindeutigkeit bei den jeweils zusätzlich fixierten Grössen. Sie trifft keine Aussage zur globalen Eindeutigkeit oder zur physikalischen Erzeugung dieser Daten.
