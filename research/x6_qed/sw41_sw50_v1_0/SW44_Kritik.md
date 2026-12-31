# SW44 · Wie die Abtastphase einen Doppel-START verbirgt

[Vorabplan](Pruefplan.md) · [Eigenständige Suche](suche.py) · [Daten](suche.json)

Zwei 3 ns lange Ansteuerungen ab **4,170 und 7,350 ns** erzeugen steigende 250-mV-Querungen bei 4,326322 und 7,373548 ns. Beide liegen im START-Fenster. Am Anschluss bleibt die Spannung dazwischen 49,577 ps unter 250 mV. Die beiden Pufferproben bei 7,25 und 7,75 ns messen 419,101 und 438,179 mV. Die Codes 42 und 44 lösen keinen Abfall auf Code 35 oder tiefer aus. Das abschliessende Abklingen hat keinen Wiederanstieg. Der Konfliktspeicher bleibt leer.

| Ansteuerungen in ns | H, W in ns | Z1, Z2 | Speicher A | Lokale Freigabe |
|---|---|---|---|---|
| 4,170 | 4, 4 | 1, 1 | leer | ja |
| 4,170 und 7,350 | 4, 4 | 1, 1 | leer | ja |
| 4,500 und 7,750 | 5, 5 | 1, 1 | Minimumcode 21 | gesperrt |

Bei den ersten beiden Fällen sind die vollständigen **gespeicherten** Leitungsdaten gleich. Die simulierten Probencodes unterscheiden sich. Laut SW41 gehen sie nur in die Zustandslogik ein und sind ohne Alarm nach der Ruhezeit nicht verfügbar. Der lokale Prüfer erhält nur die Marken, Summen und den Konfliktspeicher. Er betrachtet eine ID mit sonst gleichen Daten, fehlerfreien Quittungen und stabilen Abzügen. Die vollständigen Serien werden getrennt geprüft.

## Unabhängiger Rechenweg

Das Programm berechnet Spannungen durch Überlagerung der Sprungantworten für nicht überlappende Ansteuerungen aus Ruhe. Es importiert keine X6-Simulationslogik. In mV und ps gelten A₀ = 2 000 000/4 021, τ = 900 000/4 021 und p = 50. Für positive Zeit t nach einem Sprung lautet die Spannungsantwort am Knoten A₀(1−exp(−t/τ)). Der Puffer folgt mit

    B(t) = A₀ [1 − (τ exp(−t/τ) − p exp(−t/p)) / (τ−p)].

Beide Antworten sind vor dem Sprung null. Je Rechteck wird die um 3 000 ps versetzte Antwort abgezogen. Der Knotenzustand unmittelbar vor dem Einschalten und der Spitzenwert vor dem Abschalten bestimmen die exakten Exponentialansätze für steigende und fallende Querungen. Die Rechnung verwendet 42 Dezimalstellen, die Ausgabe rundet erst nach der Entscheidung. Aufruf mit Python ab 3.11 im Studienordner über `python3 -IBS suche.py`.

## Phasen und Störungen

Bei nominellen Schwellen und Fehlern null variiert der erste Quellenstart von 4 000 bis 4 495 ps in Schritten von 5 ps. Das deckt 100 Punkte einer Abtastperiode ab. Für jeden doppelt belegten, dennoch freigegebenen Fall prüft das Programm Gleichheit mit dem Einzelpuls.

| Abstand in ps | Unentdeckte Doppelbelegungen unter 100 Rasterpunkten |
|---|---:|
| 3 150 | 0, am neu belasteten Knoten fehlt die zweite 250-mV-Querung |
| 3 180 | 49 |
| 3 200 | 41 |
| 3 250 | 25 |

Diese Zahlen beschreiben das gewählte Raster. Sie erlauben keine Schätzung einer Laborfehlerrate.

- **Gegensätzliche Schwellen.** Bei 225 mV für H und Z1 sowie 275 mV für W und Z2 liegen die Tiefzeiten des Paars 4,170 und 7,350 ns bei 4,447 und 94,755 ps. Mit −500 und +500 ps Zeitfehler melden H und W 4 und 5 ns. Beide Marken genügen der verschärften Regel. Bei jeder der neun Kombinationen konstanter Aperturfehler −20, 0, +20 ps und Messfehler −5, 0, +5 mV bleibt diese Doppelbelegung verborgen.
- **Dritte Flanke.** Eine weitere Ansteuerung ab 10,515 ns erzeugt einen dritten Anstieg ausserhalb des START-Fensters. Im selben Neun-Punkte-Test bleibt auch diese Störung mit einem Einzelpuls verwechselbar.
- **Messfehler allein.** Bei 4,125 und 7,305 ns liefert die Probe bei 7,25 ns rund 354,652 mV. Die Rundung ergibt Code 35 und damit eine Sperre nach Wiederanstieg. Schon ein konstanter Fehler von +5 mV ergibt Code 36 und eine unzulässige Freigabe.
- **Stummer Einzeldefekt.** Beim bisherigen Fall 4,500 und 7,750 ns genügt der Verlust des Konflikteintrags in A bei sonst intakten Daten zur Freigabe. Für das erste Gegenbeispiel ist keinerlei Defekt nötig.

Die Gegenprobe betrifft den festgelegten Entwurf mit seiner endlichen Abtastung und seinem Speicherformat. Sie sagt nichts über die tatsächliche Häufigkeit dieser Verläufe oder eine Photonenemission aus.
