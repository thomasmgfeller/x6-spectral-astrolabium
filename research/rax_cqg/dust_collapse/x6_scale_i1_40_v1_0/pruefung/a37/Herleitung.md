# I1.37 · Was muss der Sender wissen?

## Eine zusätzliche reelle Angabe

Fixiere Stamm, D, a, W, Ordnung, Zeitäste und alle übrigen Vorgaben von I1.36. Der Empfänger kennt diese Festlegungen einschliesslich der Zweigwahl. Die einzige noch freie Grösse im Vergleich ist η = (δ − δ₀) / 10⁻¹⁴ in [−1,1]. Schreibe f = w₁₆ und g = w₁₉ als Funktionen von η. Die rationalen Schranken aus I1.36 lauten 0 < b < g′ < c < l < f′ < u. Sie gelten einheitlich je Stamm und sind im Prüflauf als Eingabedatei und durch erneute Rechnung verfügbar.

Verschiedene η liefern verschiedene f. Jede fehlerfreie deterministische Nachricht muss also jeden Punkt des Intervalls unterscheiden. Insbesondere genügen weder endlich viele Zeichen bei fester Wortlänge noch eine abzählbare Menge endlicher Wörter. Ein reeller Skalar wie η genügt für das stationäre Rechenproblem wegen der zertifizierten Eindeutigkeit. Der Rang ist eins. Das ist eine Aussage über Identifizierbarkeit. Sie setzt die Modellgleichungen und die vollständigen sonstigen Daten voraus. Sie konstruiert keine kausale Quelle für einen freien künftigen Parameter.

Ein vorab festes, bekanntes δ benötigt keine laufende Nachricht. Eine frühe Mitteilung wählt eine andere Präparationsklasse als die freie, verdeckte Variation. Der konstante Summenwert 16 der Hilfsuhren und das feste Gesamtendgewicht liefern keine Trennung. Auch jede Funktion der identischen Eingaben bei 16 scheidet aus. Die Differenz der Hilfsuhren wäre hinreichend, ist aber ein Randdatum. Eine neue frühe Erhaltungsgrösse, die diese Differenz mitbestimmt, müsste die Menge zulässiger Fortsetzungen einschränken. Ein solches Gesetz folgt aus den bisherigen lokalen Eingaben nicht.

## Toleranz und Wortlänge

Verlangt ist ein absoluter Fehler von höchstens 10⁻¹¹ in jedem Gewicht. Es gilt die Maximumsnorm. Sender und Empfänger kennen die übrigen Parameter exakt, die Übermittlung ist fehlerfrei, die Ausgabelänge ist fest. Für M verschiedene Nachrichten muss das Bildintervall von f durch M Intervalle der Länge 2ε abgedeckt sein. Seine Länge ist grösser als 2l. Somit ist M > l/ε notwendig, sogar bei nicht zusammenhängenden Codierzellen. M gleich breite η-Zellen mit Auswertung am Zentrum liefern Fehler kleiner als u/M bzw. c/M. Für g allein ersetzt man l und u durch b und c. Die Zwischenräume der Schranken legen nicht immer die exakte Zahl der Niveaus fest.

| Stamm | Gemeinsam mindestens / hinreichend | Nur 19 mindestens / hinreichend |
|---|---:|---:|
| N25 | 42 359 / 42 359 | 1 048 / 1 048 |
| N26 | 42 868 / 42 869 | 1 057 / 1 057 |

Somit sind gemeinsam 16 Bit notwendig und hinreichend, für 19 allein 11 Bit. Bei 65 536 Zellen bleiben die reinen Quantisierungsfehler unter 6,55 · 10⁻¹² und 1,62 · 10⁻¹³. Bei der Auswertung darf insbesondere ein zusätzlicher absoluter Rechenfehler von 3 · 10⁻¹² je Komponente auftreten. Die Kontraktion lässt beliebige Verfeinerung durch rationale Iteration mit Restschranke zu. Die Zellprüfung prüft die Codierung, keine 131 072 Vollsystemlösungen. Die Herleitung benutzt durchgehende Ableitungsschranken.

## Was 19 erben kann

Mit bekanntem D, a und Zweig gilt g = (g ∘ f⁻¹)(w₁₆). Der Quotient c/l ist kleiner als 1/40. Selbst bei verrauschtem w₁₆ mit Fehler ε liefert Projektion auf das zulässige f-Intervall und anschliessende Umrechnung einen g-Fehler unter ε/40 für ε > 0, sofern die Umrechnung exakt erfolgt. Zusätzliche Nachrichtenbits für 19 entfallen dann. Eine Auslesung, die f bei 16 schon benötigt, erklärt dessen Entstehung nicht. Der getrennte Rangtest in [a37rank](../a37rank/Herleitung.md) lockert die Kenntnis von a.
