# N188 · Was bestätigt die Rechnung direkt auf der Ordnung?

[Prüfprogramm](test.py) · [Rationale Schranken](Lauf.txt) · [N159 und N160 am Ausgangsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a9bcc2b18d09885c1c489a5e9e8f06ccb116c408/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/reaktion/Herleitung.md)

Die interne Gegenrechnung übernimmt den Versuchsaufbau und die Wirkungsdefinition. Sie liest keine Ergebnisdateien ein. Die ergänzende Frage zum weiteren Nachfolger ℓ und seine ungefähre Zeit waren beim Hinzufügen dieses Tests bereits bekannt. Die Rechnungen sind weder verblindet noch eine externe Replikation.

## Rekonstruktion ohne vorgefertigte Lastformeln

Die 23 Orte der Gabel tragen die vier Stammzeiten −5/4, 0, 1, 2, die Gabelzeit 3 und zwei Arme mit je neun Zeiten von 4 bis 12. Für Elternränge 5 bis 9 verwenden wir zeilenweise 00020, 02002, 00600, 20020, 02000. Jede der 18 Spitzen erhält zwei Nachfolger. Das ergibt 77 Orte. Die Kennung e770 meint die erste von sechs Spitzen mit Eltern A₇ und B₇. Jeder Buchstabe steht für eine Stufe, die letzte Ziffer zählt ab null.

Die strikte Vergangenheit Pⱼ ist die Vereinigung der direkten Eltern und ihrer Vergangenheiten. Für i in Pⱼ zählt das Programm alle m in Pⱼ mit i in Pₘ. Diese Zahl bestimmt c aus der Folge 1, −9, 16, −8, 0, … . Für jedes freie Gewicht gelten mit z = 1062/137 und s = z²/4096

    Mⱼ = 531/z + Σᵢ c(nᵢⱼ)(tⱼ−tᵢ)²
    wⱼ = z Mⱼ / 4096
    S* / s = Konstante − Σⱼ Mⱼ² / 4.

Die Konstante gilt jeweils auf einer festen Ordnung bei den hier variierten Uhren. Die vier Stammgewichte bleiben vorgegeben. Verschiebt man eine Uhr oder zwei Uhren gemeinsam um u, ist die reduzierte Wirkung ein Polynom P(u) vom Grad höchstens vier. An den fünf Stellen −2d, −d, 0, d, 2d mit d = 1/1024 liefern die Skalarprodukte mit folgenden Vektoren daher exakt die Ableitungen

    P′(0)  mit  ( 1, −8,   0,  8, −1) / (12d)
    P″(0)  mit  (−1, 16, −30, 16, −1) / (12d²).

Probeauswertungen ausserhalb der strikten Zeitordnung verwenden dieselben Polynomkoeffizienten. Sie sind keine zulässigen Geburten. Alle Schranken stammen aus rationaler Intervallrechnung. Die Spalten von [Lauf.txt](Lauf.txt) geben ganzzahlige Intervallenden mit gemeinsamem Nenner an.

## Vorzeichenwechsel und Reaktionen

Bei x = 1/64 isolieren wir für jede belegte Zelle eine Nullstelle der ersten e-Ableitung zwischen x und 1/4 durch 180 Halbierungen. Die Eindeutigkeit ist in [N170](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a9bcc2b18d09885c1c489a5e9e8f06ccb116c408/research/rax_cqg/dust_collapse/x6_scale_n169_n178_v1_0/pruefung/lokal/Herleitung.md) begründet. Für A₇ und B₇ folgt y ≈ 0,04855757580528. Zwei dieser sechs Ketten verbinden wir über ihre g an h zur Zeit 13 + 1/4. Die Vergangenheit von h enthält 25 Orte. Das Gewicht in Einheiten z/4096 beträgt 69,59238856928.

Nach h kommt k mit einzigem direktem Elternort h zur Zeit 13 + v. Die Zusatzreaktion an e ist ein Polynom in v vom Grad höchstens drei, weil die partielle Ableitung nach einer Vorgängerzeit den Grad der quartischen Form um eins senkt. Es gibt Vorzeichenwechsel in (−16,0), (1/4,1) und (8,9). Der erste dient ausschliesslich dem Wurzelzählen. Die beiden anderen Lösungen sind einfach und zulässig. Die Symmetrie sichert die gleichzeitige Nullreaktion beider e. Auf dem kurzen Ast liefert die zusätzliche Geburt ℓ direkt nach k eine Nullstelle der f-Reaktion bei Abstand w ≈ 0,86031021028354 von e. ℓ erreicht e über mindestens vier Zwischenorte und ändert dessen Reaktion nicht.

| Stand | Rₑ/s | R_f/s | R_g/s |
|---|---:|---:|---:|
| 77 | 0 | 113,572 | −3354,644 |
| 78 mit h | 278,370 | −33,224 | −3340,625 |
| 79 mit v ≈ 0,508752 | 0 | 506,416 | −3623,901 |
| 79 mit v ≈ 8,140830 | 0 | 522,446 | −3651,923 |
| 80 kurz mit ℓ | 0 | 0 | −2650,557 |

## N186 · Die beiden Lösungen unterscheiden sich in der Krümmung

Wir variieren nur die Zeiten der zwei beteiligten e. Die freien Gewichte folgen jeweils stationär. Der symmetrische Hesseblock von S*/s hat gleiche Diagonalen D und Nebendiagonalen C. Die gemeinsame Variation ergibt 2(D+C), die Einzelvariation D. Daraus folgen die Eigenwerte D+C und D−C für gleichläufige und gegenläufige Verschiebungen.

| Stand | Gleichläufig | Gegenläufig |
|---|---:|---:|
| 77 | 905,933 | 905,933 |
| 78 mit h | −271,545 | −207,545 |
| 79 kurz | 209,357 | 339,617 |
| 79 lang | −17 203,267 | −173,351 |
| 80 kurz mit ℓ | 209,357 | 339,617 |

Im reduzierten Raum dieser beiden Zeiten liegt bei der kurzen Lösung ein striktes lokales Minimum vor, bei der langen ein striktes lokales Maximum. Nach h allein verschwindet der Gradient nicht. Dieser Zwischenzustand ist kein Extremum. Die Eigenwerte beschreiben die Krümmung bei festgehaltenen übrigen Zeiten. Um daraus Schwingungsfrequenzen oder eine zeitliche Instabilität abzuleiten, müsste man unter anderem Potential, Kinetik, Zeitmass und die Nachführung der Gewichte festlegen. Aus dem Minimum folgt keine Stabilität der ganzen Ordnung.
