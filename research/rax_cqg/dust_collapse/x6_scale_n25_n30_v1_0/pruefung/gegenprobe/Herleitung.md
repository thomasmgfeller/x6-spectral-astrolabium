# Gegenprobe · Verbleib der markierten Probe und Rückwirkung

**Die N20-Zahlen stimmen.** In der untersuchten Familie bleibt eine ausgetretene Teilprobe bis zum vierten Übergang auch vom zugeordneten Endträger fern. Das ist eine endliche Zusatzbeobachtung. Über spätere Zeiten sagt sie nichts.

[Plan](Plan.md) · [Programm](test.py) · [Ausgabe](Lauf.txt) · Aufruf mit Python 3.12 im selben Ordner und `python3 -IBS test.py`.

## Zählung über ausgelassene Ziele

Der Test baut die Saat als Weg mit einer schliessenden Kante auf. An jedem Ort kodiert eine Bitmaske die inzidenten Kanten. Die Vereinigung beider Masken einer Kante liefert nach Entfernung der Kante ihre Nachbarn im Kantengraphen. Jede Kante der Folgeschicht wird genau einmal aufgenommen. Die sechs Höhen der 168 Versuche umfassen zusammen 91 748 Orte.

Für gleich grosse Ränder X und Y sei A(x) die Menge zulässiger Anschlüsse in Y. Auf eine Teilmenge S von Y gibt es genau ∏ₓ |A(x) ∩ S| Abbildungen mit Bild in S. Summieren wir diese Produkte mit dem Vorzeichen (−1) hoch |Y|−|S| über alle S, fällt jede Abbildung mit fehlenden Zielen weg. Übrig bleiben die Bijektionen. Ungleiche Grössen liefern null und zwei leere Ränder eine leere Abbildung. Dieser Weg umgeht die Permutationszählung aus [N20](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/pruefung/n20/Herleitung.md).

| Inneres | Leere Kreise | Defekte ohne Paarung über alle fünf Schritte | Eindeutige Fälle | Spuren | Ganze Übergänge | Übergänge mit einem Drittel | Ganze Spuren |
|---|---:|---:|---:|---:|---:|---:|---:|
| Grad ≠ 2 | 4 | 35 | 129 | 516 | 516 | 1 548 | 129 |
| Grad > 2 | 4 | 32 | 132 | 396 | 0 | 1 584 | 0 |

Bei m = 12 und d = 6 scheitern beide Varianten erstmals am fünften Paarungsschritt. Bis dahin wäre jede Erfolgsmeldung für die ganze Folge verfrüht. In sämtlichen gelungenen Fällen hat jeder einzelne Träger genau eine geometrische Option. Das setzt Kenntnis des betreffenden Schichtpräfixes voraus.

## Vier Übergänge mit erhaltener Gesamtprobe

Die ersten fünf Kanten einer zugeordneten Folge erzeugen fünf beobachtete Träger. Für jede Spur starten wir separat mit einer Einheit und verteilen sie auf **alle** Kinder zu gleichen Teilen. Parallel multiplizieren wir nur die Anteile entlang der ausgewählten Spur. Der erste Weg zählt auch abgewanderte und später zurückgekehrte Ladung. Der zweite schliesst solche Umwege aus. Die Gesamtprobe bleibt nach jedem Schritt exakt eins. In keinem Defektfall mit durchgehendem Rand behalten alle Randträger ihre ganze Probe, selbst wenn wir mehrere Anschlüsse zulassen.

Die folgenden Auswertungen gehen über den vorher festgehaltenen Zahlenvergleich hinaus. Das Feld `intact` in N20 zählt ganze **Einzelübergänge**. Eine erste Kontrollannahme im neuen Test setzte dies irrtümlich mit ganzen Spuren gleich. Die direkte Rechnung und die Kontrolle des N20-Quelltexts ergaben die Unterscheidung in der Tabelle. Beim ersten Rand bleiben 129 Spuren vollständig erhalten. Auf den übrigen 387 Spuren und allen 396 Spuren des zweiten Randes bleibt jeweils 1/81. Bei sämtlichen 912 Auswertungen ist die Ladung aus der eigenen Probe am zugeordneten Endträger genau so gross wie das Produkt entlang der Spur. Die beiden Randdefinitionen können dieselben Träger erfassen. Das sind keine unabhängigen Stichproben.

## Kann die Ladung das Wachstum ändern?

Für m = 12 und d = 1 liegt nach [N19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/pruefung/n19/Herleitung.md) zunächst je eine Hälfte auf Blatt und Verzweigung. Das Kind ihrer gemeinsamen Kante erhält bei Gleichteilung 1/2 + 1/6 = 2/3 und bei Gradgewichtung 1/2 + 1/10 = 3/5. Die drei positiven Ladungen auf Höhe 1 sind damit a = (2/3, 1/6, 1/6) und b = (3/5, 1/5, 1/5).

N15 bildet für jedes Paar mit gemeinsamem direktem Elternort ein Kind. Die Ladung kommt in dieser Vorschrift nirgends vor. Das Vergessen der Ladung vor oder nach dem Wachstum liefert somit für jede erlaubte Eingabe dieselbe Geometrie. Hier entstehen beide Male 13 Kinder.

Für eine **künstliche Gegenregel** bekommt jedes Paar ein zweites, geometrisch gleichberechtigtes Kind, wenn eine der beiden Ladungen 5/8 übersteigt. Nur der Träger mit 2/3 erfüllt diese Bedingung. Er gehört zu zwei Paaren. Die Kinderzahlen 15 und 13 unterscheiden sich unter jeder Umbenennung. Beide Male teilen wir die Ladungen gleich auf die tatsächlich erzeugten Kinder auf. Ihre Summe bleibt eins. Dieser Versuch betrifft nur eine Geburt. Die doppelten Kinder verlassen die einfache N15-Familie.

Zwei Kontrollen grenzen die Folgerung ein.

- Für die Mischung (a + 3b)/4 und b entstehen jeweils dieselben 13 Kinder. Ein einzelnes übereinstimmendes Paar genügt also nicht, um die Unabhängigkeit von der Ladung zu beweisen.
- Beim Vergleich a gegen b wurde die anfängliche Transportregel variiert. Als zusätzliche Kontrolle halten wir die Gleichteilung fest und legen die Einheit wahlweise nur auf die Verzweigung. Die drei Anteile sind dann je 1/3. Es entstehen wiederum 13 statt 15 Kinder. Diese Variation ist nur zulässig, wenn die Vorbereitung der Ladung frei ist.

Ist die Ladung durch die Geometrie bereits eindeutig vorgeschrieben, muss die Zulässigkeit eines zweiten Eingangs eigens begründet werden. Die Schwelle wurde für diesen Kontrast gewählt. Die Rechnung prüft, ob das Verfahren eine eingebaute Kopplung erkennt. Sie begründet keine physikalische Kopplung für X6. P3 bleibt gesperrt.
