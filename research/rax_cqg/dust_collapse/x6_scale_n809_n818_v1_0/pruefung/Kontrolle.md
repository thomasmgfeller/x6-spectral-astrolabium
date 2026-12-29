# Unabhängige Nachrechnung N810–812

[Festlegung](Pruefplan.md) · [Rechenweg](kontrolle.py) · [Ausgabe](kontrolle.json)

Der Kontrollcode benutzt nur die Python-Standardbibliothek. Im entpackten Verzeichnis genügt `python3 -IBS kontrolle.py`. Er importiert keinen X6-Rechencode. Das Elternschema und die rationalen Mittelpunkte von v und ℓ sind [kern.py](kern.py) entnommen. Die Gleichungen entsprechen [N720–724](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/87adc26bfa1afb09fddef7db44f7f525d3ca4805/research/rax_cqg/dust_collapse/x6_scale_n699_n738_v1_0/pruefung/Herleitung.md) und [N762](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/87adc26bfa1afb09fddef7db44f7f525d3ca4805/research/rax_cqg/dust_collapse/x6_scale_n759_n768_v1_0/pruefung/Herleitung.md). Die Kontrolle löst die neuen Kontaktgleichungen. Sie enthält keine erneute Gleichgewichtsprüfung aller alten Orte. Die Bruchrechnung ist für die gewählten Mittelpunkte exakt. Die Ausgabe rundet erst am Ende auf 15 Nachkommastellen. Der Intervallnachweis für die unsicheren Stammeingaben gehört zur Hauptrechnung.

## Kontrolle über Polynome

Für jede der zwei Randbedingungen rekonstruiert das Programm den stationären Punkt einer quadratischen Funktion f aus drei Auswertungen

    x* = [f(−1) − f(1)] / [2(f(1) + f(−1) − 2f(0))].

Zuerst verwenden wir den Spaltenkoeffizienten als Funktion der Kontaktzeit. Bei positivem Gewicht ist sein stationärer Punkt zugleich derjenige der ursprünglichen Wirkung in dieser Variablen. Für die feste Vergleichsuhr wird dieser Zeitpunkt nur bei der Nullanregung bestimmt. Danach löst dieselbe Dreipunktrechnung die Gewichtsgleichung an der jeweiligen Uhr mit der tatsächlichen Anregung. Die Stützstellen sind rein algebraisch.

Für die Verschiebungen a und b der beiden r-Eltern ist die gelöste Kontaktzeit affin, das Gewicht höchstens quadratisch und der Wert der Wirkung höchstens vom Grad vier. Auf den fünf Punkten iδ für i von 0 bis 4 verwenden wir die Gewichte (−25, 48, −36, 16, −3)/(12δ). Die exakte Momentenkontrolle auf den Monomen der Grade 0 bis 4 liefert (0,1,0,0,0). Somit extrahiert das Tensorprodukt den gemischten Koeffizienten der mit L²/4096 skalierten Wirkung exakt. Die direkte Extraktion der einfachen Ableitung der linken Reaktion nach b liefert denselben Wert. Die alten Stammspalten haben keine gemischten Beiträge über beide Seiten.

| Kontaktzeit | ∂τ/∂a | ∂w/∂a gerundet | γ gerundet |
|---|---:|---:|---:|
| fest | 0 | −0,003295678444284 | −1,516252968073471 |
| mitgeführt | 1/16 | −0,003295678444284 | +1,182974024207965 |

Für b gelten dieselben Werte, für die vier nicht angeschlossenen r jeweils null. Der Aufbau der gemischten Matrix summiert die Koeffizienten einzeln über die Kontakte. Für beide Randbedingungen bestätigt die Rechnung G = γM und ‖G‖²_F = γ²(9+2D). Über alle 55 benannten Matrizen summiert sich ‖M‖²_F zu 927. Die Norm wird am Rechner gebildet. Eine gleichzeitige Messung aller Einträge ist damit nicht gezeigt.

## Vollständigkeit, Anregung und Zugriff

Alle geordneten Tripel aus sechs Permutationen erzeugen durch Addition 55 verschiedene Matrizen. Als Vollständigkeitskontrolle liefern alle nichtnegativen ganzzahligen Zeilen mit Summe drei, kombiniert und nach den Spaltensummen gefiltert, genau dieselbe Menge. Für jede Matrix baut der Kontrollcode beide 99er-Stämme und alle Kontakte aus direkten Eltern neu auf. Die offenen Intervalle werden über Schnitte inklusiver Zukunft und Vergangenheit gezählt. Das vollständige Histogramm ist identisch, die BDG-Klammer beträgt −377. Die 36 Kontaktpaare haben in 18+D, 18−2D und D Fällen genau 38, 51 und 64 gemeinsame strikte Vorfahren.

Entscheidend für jede lokale statische Antwort ist die Zahl der angeregten Eltern, also null, eins oder zwei. Die drei in der Ausgabedatei unter shift aufgeführten Paare (Δτ, Δw) werden jeweils direkt aus der ursprünglichen Wirkung berechnet. Sie sind innerhalb jeder Randbedingung paarweise verschieden. Ihre Indizes sind daher eine verlustfreie Kodierung für den Vergleich. Eine einseitige Einzelanregung trifft genau drei Kontakte. Bei einer beidseitigen Einzelanregung am Paar ij gibt es 3+Mᵢⱼ ungetroffene, 6−2Mᵢⱼ einfach und Mᵢⱼ doppelt getroffene Kontakte. Die 495 beidseitigen Tests liefern 180, 171, 108, 36 Fälle mit jeweils null, eins, zwei, drei doppelt getroffenen Kontakten. Diese Zahlen sind keine Wahrscheinlichkeiten.

Die 17 Anregungsmuster je Matrix ergeben 935 Tests. Jeweils 72 Umbenennungen mit mitgeführten Eltern, Eingaben und Kontakten liefern 67 320 Vergleiche der lokalen Antwortvektoren. Beide Randbedingungen nutzen dieselbe Indexprüfung. Ein Austausch gleich angeschlossener Kontakte permutiert identische Einträge. Beim gemeinsamen Impuls haben alle neun Kontakte zwei angeregte Eltern. Die stationären Änderungen sind überall Δτ = 1/80 000 und Δw ≈ −0,000000659102569. Die identischen Antworten folgen für die gesamte symmetrische Präparation direkt aus den gleichen Elternschichten. Die Übereinstimmung hängt nicht von der Rundung ab.

Kein inklusiver Vergangenheitskegel enthält mehrere Kontakte. Bei keinem r gehört ein X zur strikten Vergangenheit. Das getrennte Auszählen der Treffer an verschiedenen X und die Rekonstruktion der Reaktion am früheren r liefern deshalb keinen gemeinsamen kausalen Empfänger innerhalb dieser Ordnung. Ein physikalischer Antrieb und die zeitliche Auslese sind durch die Neuberechnung von stationären Werten ebenfalls nicht definiert.

**Empfehlung an die Entscheidung N813.** STOP. Die festgelegte lokale statische Primärantwort ist gleich. Ein Schluss auf eine gemessene Nullantwort einer zeitabhängigen Apparatur wäre unbegründet.
