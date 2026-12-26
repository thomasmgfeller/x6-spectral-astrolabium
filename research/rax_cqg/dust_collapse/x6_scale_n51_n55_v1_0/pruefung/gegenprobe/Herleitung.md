# Gegenprobe · Ein stationärer Stern bei anderer Präparation

## Welche Daten sind fest?

Wir testen eine Erweiterung der Fragestellung. Wir ersetzen die früheren Armzeiten durch eigens gewählte Werte und halten sie als Dirichlet-Daten fest. Die Wurzel hat u = 0. Arm 0 trägt (11/2, 6, 8, 16), die übrigen fünf Arme (5, 6, 8, 16). Wurzel und Armorte tragen je b = 1/8. Ihre Uhr- und Gewichtsableitungen werden ausgewiesen und dürfen ungleich null sein. Als freie Variable zählen die Uhren und Gewichte der neun Kinder und des neuen Orts z. Für diese zehn Orte gilt die quadratische Gewichtskorrektur mit k = 2048 und H = h² = 19/3528 wie im Anschlussversuch zu N50. Die diskrete Ordnung wird jeweils vorgegeben.

Das Programm prüft die vollständigen Ordnungen mit 35 Orten für das Prisma und K₃,₃. Beide enthalten die Paare 01, 02, 03. Die Konstruktion verwendet absichtlich die Sonderrolle des Arms 0 und die Kenntnis der angestrebten Erweiterung. Der Existenzbeweis liefert daher keine autonome Präparation.

## Die Uhrgleichungen erzwingen einen Stern

Schreibe qⱼ = Σᵢ cᵢⱼ (uⱼ−uᵢ). Pro Arm liefert das Kind die Koeffizienten (−8,16,−9,1), deren Summe null ist. Der Beitrag zu qⱼ bleibt daher unabhängig von der Kinderuhr. Für Lücken (a,2,8) auf dem Arm ist er −8a+8. Damit ist qⱼ = 4 für jedes Kind am Arm 0 und null für alle übrigen.

Für einen einzigen maximalen Ort z mit direkten Vorgängern S unter den Kindern gilt

    Jⱼ/h = −wⱼ qⱼ + 1{j∈S} w_z (u_z−uⱼ).

Bei positiven Gewichten und strikter Zeitordnung muss folglich S genau aus den drei Kindern am Arm 0 bestehen. Dies ist eine notwendige Bedingung für eine gemeinsame stationäre Lösung mit einem weiteren Ort. Die neun Kinder allein wären an diesem geänderten Rand als freie Endschicht gar nicht stationär. Mit den ursprünglichen N50-Zeiten hätten alle qⱼ den Wert null und jeder nichtleere Anschluss wäre unmöglich.

## Existenz durch eine reelle Nullstelle

Setze uⱼ = 16+r für die drei ausgewählten Kinder, u_z = 16+s. Die übrigen sechs Kinder dürfen beliebige Zeiten oberhalb von 16 tragen. Sie sind mit z unvergleichbar. In der z-Spalte zählen die drei Kinder mit 1, die Spitze von Arm 0 mit −8 und die letzten drei Orte der Arme 1 bis 3 je mit (−8,16,−9). Daher gilt

    q_z = 3(s−r) − 8s + 3[−8(s+10)+16(s+8)−9s] = 144−3r−8s.
    s = 18−3r/8.

Für einen freien Ort liegt das stationäre Gewicht bei (531+H Σ c δ²)/4096, wobei δ die jeweilige Differenz der Skalenzeiten ist. Direktes Einsetzen und q_z = 0 ergeben

    w(r) = (531+H(198+8r))/4096     für ausgewählte Kinder,
    w₀   = (531+112H)/4096          für andere Kinder,
    v(r) = (531+H(8s²+672+3r²))/4096 für z.

Alle freien Gewichte liegen für 8 ≤ r ≤ 12 strikt zwischen null und eins. In diesem Intervall gilt s−r > 0, w steigt und v fällt, denn d(8s²+672+3r²)/dr = −6(s−r). Die letzte skalare Gleichung lautet

    R(r) = 4w(r)−(s−r)v(r) = 0.
    R(8) = −744313/1806336,   R(12) = 220607/688128.

R ist streng steigend und stetig. Die eindeutige Nullstelle in diesem Intervall liegt bei r ≈ 10,24824133. Das Vorzeichenargument beweist Existenz exakt. Die Bisektion im Protokoll dient der Einordnung. Eindeutigkeit betrifft allein diesen skalaren Ansatz im angegebenen Intervall.

## Reaktionen und nachträgliche Mehrdeutigkeitskontrolle

Die Berechnung erzeugt die transitive Hülle aus den Links. Sie zählt alle Zwischenorte erneut und bestimmt J/h = (∂I/∂t)/h und K = ∂I/∂w direkt. Auf den zehn freien Orten verschwinden sämtliche K. Nur die drei ausgewählten Kinder liefern je −R als Uhrableitung in Einheiten von h. An den 25 Randorten ergibt sich in Summe 3R. Auch an der Nullstelle bleiben einzelne Reaktionen erhalten, beispielsweise J_Wurzel/h = −587/16. Das Programm protokolliert die vollständigen Randvektoren in der Reihenfolge Wurzel, dann die Arme 0 bis 5 von früh bis spät. K am Rand ist konstant in r. Um alle Randorte kraftfrei zu machen, wären im Allgemeinen zusätzliche Beiträge erforderlich.

Als Zusatzkontrolle tragen die übrigen sechs Kinder einmal 24 und einmal 27. Für jede dieser Vorgaben stimmen bei beiden Graphen alle Randreaktionen und Wirkungsanteile (D,M,A) überein. D ist 37. Die ausgewählten drei Paare sind identisch, die übrigen haben dieselben Häufigkeiten je Arm. Die Eingaben des Programms sind rationale Zahlen. Die Gewichte hängen höchstens quadratisch von r ab, die Reaktionen höchstens kubisch, die Wirkungsanteile höchstens quartisch. Die mit fünf verschiedenen rationalen Stützstellen geprüften Gleichheiten gelten daher als Polynomidentitäten einschliesslich der Nullstelle. Auch die exakten Randvektoren an der Lösung sind durch diese Stützwerte festgelegt.

Die Geometrien bleiben verschieden. Entfernt man den einzigen Ort der grössten Höhe, erhält man die durch Dreiecke unterscheidbaren Armgraphen. Die erzwungene Sternwahl innerhalb eines gegebenen Graphen legt also weder den Graphen noch seine Wahrscheinlichkeit fest. Eine abweichende Zeit eines freien, mit z unvergleichbaren Kindes kann bei unveränderten Dirichlet-Daten einzelne Randreaktionen verschieben. Das Beispiel zeigt gemeinsame Stationarität mit vorbereiteten Randdaten, keine Fortschreibung einer bereits geschlossenen 34er-Lösung und keinen Beleg für physikalische Dynamik.
