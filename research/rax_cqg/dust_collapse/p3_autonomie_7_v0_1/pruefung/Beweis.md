# Freie Gewichte bei 16 und 19 an beiden Ankern

## Aussage

In der offenen Variante A seien H, k = 32, W = 2048, K = 2²¹ und p = (0,−10⁻¹⁴,+10⁻¹⁴,0) fest. Die Mittelpunkte und die je Ordnung getrennt gewählten Anfangstripel stammen aus Anker.json. Mit E sind die verbleibenden F- und J-Gleichungen nach Elimination der festen Daten **ohne** die drei Anfangsreaktionen gemeint. Die Ausgangszeiten 8, 9, 10 und T bleiben frei.

An jeder tatsächlichen Ankerlösung können w₁₆, w₁₉ und J₀ gleichzeitig und unabhängig in den folgenden geschlossenen Bereichen gewählt werden.

| Koordinate | Radius um den jeweiligen Ankerwert |
|---|---:|
| w₁₆ | 2 · 10⁻¹¹ |
| w₁₉ | 2 · 10⁻¹¹ |
| J₀ | 1/50 |

Jede Wahl hat genau eine Lösung im zugehörigen Nachweisquader. Die Zentren der Bereiche sind ordnungsabhängig. J₁ und J₂ werden dabei nicht vorgeschrieben.

## Unabhängige Kontrolle

Im Verzeichnis mit kontrolle.py genügt Python mit Standardbibliothek. Das Argument ist der entpackte Ordner der Studie zu den Anfangsreaktionen.

~~~sh
python3 -IBS kontrolle.py X6_Anfangsreaktionen
~~~

Das Programm liest ausschliesslich die beiden über SHA-256 identifizierten Dateien Modell.json und Anker.json. Es rekonstruiert die Kopplungen aus der transitiven Relation und den sechs vorgegebenen Änderungen. Es berechnet die Polynome aus den eingehenden G- und F-Summen und dem Ausdruck für J als ausgehende Flüsse abzüglich wᵢGᵢ. Die vorherigen Programme und deren Näherungsinversen werden nicht verwendet.

## Lokaler Nachweis

Sei c der rationale Mittelpunkt. Die freien Koordinaten z sind Abweichungen von c mit drei Ausnahmen. Für j = 8, 9, 10 sei zⱼ = wⱼ(tⱼ−cⱼ). Alle aus diesen Ausgängen führenden Kanten enden an Ausgängen. In den verwendeten Gleichungen erscheint tⱼ daher nur im Produkt wⱼ(tⱼ−tᵢ) = zⱼ + wⱼ(cⱼ−tᵢ). Für wⱼ > 0 ist der Wechsel glatt umkehrbar. So bleiben die Gleichungen quadratisch.

Zunächst werden E und die drei Reaktionen des Ankers zusammen geprüft. Im zweiten Durchgang wird E um w₁₆, w₁₉ und J₀ ergänzt. Der lineare Teil M jedes quadratischen Systems wird nach Beseitigung der Nenner mit ganzen Zahlen auf eine nichtverschwindende Diagonale gebracht. Die Rückmultiplikation prüft alle Koeffizienten. Nach dieser Umformung gilt die exakte Gleichung

    z + b + B u + H (zⱼ zₖ) = 0.

Hier bezeichnet u die Änderung der letzten drei Sollwerte, im ersten Durchgang gleich null. Die Spalten von H entsprechen den vorkommenden Monomen mit j ≤ k.

**Existenz am Anker.** Für die erste Rechnung ist ‖b‖∞ < 5 · 10⁻⁷³ und die grösste absolute Zeilensumme von H kleiner als 6 · 10⁹. Sowohl für r = 10⁻⁶⁰ als auch für r = 10⁻²⁸ sind ‖b‖∞ + ‖H‖∞ r² < r und 2 ‖H‖∞ r < 1 erfüllt. Damit liegt eine eindeutige Ankerlösung im kleineren Würfel und ist auch im grösseren eindeutig. Die Rücktransformation der kleineren Box ergibt Abweichungen unter 10⁻²⁸ in den ursprünglichen Variablen.

**Gleichzeitige Vorgaben.** Im zweiten Durchgang ist u auf die gespeicherten Gewichtsmittelpunkte und den exakten J₀-Ankerwert bezogen. Die Grenzen S₁ = S₂ = 2 · 10⁻¹¹ + 10⁻⁶⁰, S₃ = 1/50 decken deshalb auch die angegebenen Radien um die wirklichen Ankerwerte ab. Mit den folgenden rationalen Radien werden alle Zeilen geprüft.

    aᵢ = |bᵢ| + Σₗ |Bᵢₗ| Sₗ
    Rᵢ = (⌊1,1 · 10⁵⁴ aᵢ⌋ + 3) / 10⁵⁴
    hᵢ = Σⱼₖ |Hᵢ,ⱼₖ| Rⱼ Rₖ

Im Quader |zᵢ| ≤ Rᵢ hat die Abbildung z ↦ −b−Bu−H(zⱼzₖ) in der Norm maxᵢ |zᵢ|/Rᵢ den Bildradius höchstens maxᵢ (aᵢ+hᵢ)/Rᵢ. Ihre Ableitungsnorm ist höchstens q = maxᵢ 2hᵢ/Rᵢ. Die Ergebnisse sind nach oben gerundet.

| N | Rang DE | Rang D(E,w₁₆,w₁₉,J₀) | Bildradius | q |
|---|---:|---:|---:|---:|
| 25 | 30 | 33 | 0,936300869 | 0,054419919 |
| 26 | 32 | 35 | 0,936298309 | 0,054414799 |

Damit greift der Banachsche Fixpunktsatz für jede der Vorgaben. Aus q < 1 folgt zugleich die Regularität der Jacobi-Matrix überall im Quader, denn sie ist nach der Zeilenumformung die Identität abzüglich der Ableitung der Fixpunktabbildung. Alle positiven Gewichte haben über 9 · 10⁻⁸ Abstand zu 0 und 1. Für die drei umgerechneten Ausgangszeiten wird die Abweichung durch Rⱼ/(cₙ₊ⱼ−Rₙ₊ⱼ) begrenzt. Auf sämtlichen Ordnungsrelationen betragen die Zeitabstände mehr als 0,09.

## Bedeutung

Auf der lokalen dreidimensionalen Lösungsmenge von E bilden die drei Zusatzgrössen glatte Koordinaten. Selbst bei festem J₀ haben die beiden Gewichte dort zwei unabhängige Freiheitsgrade. Bei beiden festgehaltenen Gewichten kann J₀ zwischen zwei Lösungen derselben Ordnung um 0,04 variieren. Die Zeiten bei 16 und 19 bleiben gleich, da sie nacheinander dieselben quadratischen oder linearen Gleichungen mit demselben strikten Ableitungsvorzeichen erfüllen. Dasselbe gilt für 21 innerhalb jeder Ordnung. Alle übrigen Vorgängerzeiten und Vorgängergewichte sind vorgegeben. Diese lokale Freiheit betrifft unbekannte Anfangsreaktionen. Aus ihr folgt weder eine Freiheit bei vollständig festgehaltenem Tripel noch eine physikalische Präparationsregel.
