# SW94 · Was R über den wirklichen P-Eingang aussagen kann

[Prüfplan](Pruefplan.md) · [Unabhängige Rechnung](kritik94.py) · [Intervallgrenzen und Suchdaten](kritik94.json) · [Leser](fenster93.py)

## Ein defekter Zweig mit zwei internen Wirkungen

Der [Vorabplan](Pruefplan.md) zählt den Komparator C und die nachgeordneten Register P und Q als einen Zweig. Bei Ausfall dieses Zweigs darf die gesamte Kette betroffen sein. Die Sollspannung am Anschluss, der Ausgang eines möglicherweise defekten Komparators und die gespeicherte Probe sind drei verschiedene Grössen. Gefordert ist Treue der gespeicherten Probe zum tatsächlichen Eingang von P.

Betrachte eine ID mit einem START bei 4735 ps, einer Pulsdauer von 3000 ps und vier stillen Ports. Zeiten ab Beginn der ID, Adressen einschliesslich des Vorlaufs von 20 ns. Alle intakten Komparatoren seien auf 250 mV eingestellt. R hat eine konstante Phase von +16 ps, perfekte Referenz und keinen lokalen Restfehler, also zwei zulässige Anzeigen von +16 ps. Der C-Takt ist nominell, nur die Apertur von P an Adresse 27 liegt 4 ps später. Das ist eine zulässige Toleranz. Vergleiche die folgenden Aufnahmen bei gleichem Abtastplan.

| Aufnahme | C-Schwelle | Eingang P, Adressen 24–27 | P gespeichert | Q | R rekonstruiert |
|---|---:|---|---|---|---|
| Intakt | 250 mV | 0111 | 0111 | 0111 | 0111 |
| C defekt | 467 mV | 0110 | 0111 | 0111 | 0111 |

In der zweiten Aufnahme ist die C-Schwelle defekt und P hält an Adresse 27 einmal seine vorige Eins. **467 mV liegt ausserhalb des intakten Toleranzbandes.** Das Beispiel benutzt ausdrücklich den beliebigen Zweigfehler. Es verlangt zwei interne Wirkungen im selben Zweig und wäre mit der Forderung nach höchstens einem elementaren Bauteilfehler nicht begründet. Q arbeitet richtig und kein anderer Zweig ist gestört.

Bei 467 mV steigt C zwischen 5501,410906 und 5501,410907 ps. Der Abfall zwischen 7752,096928 und 7752,096929 ps liegt streng zwischen Q bei 7750 und P bei 7754 ps. An Adresse 26 war die Eins korrekt. Ausserhalb der vier gezeigten Stellen liegen die Proben beider Aufnahmen tief. Die Erholungsabstände sind mindestens 996 ps. R misst dieselbe Spannung in beiden Verläufen. Die Flanken nach Qualifikation, Latenzabzug, Phase und Rundung liegen bei 4940 und 7940 ps, beide 190 ps von der nächsten Sollprobe entfernt. Das Fenster von 180 ps bleibt frei. Auch ein kompensierter R-Lastrest von 0,386294 bis 0,386295 ps aus 25 Ω und 80 fF ändert hier die Rundung nicht.

Die Folge am P-Eingang unterscheidet sich an genau einem Bit. Alle sichtbaren Angaben einschliesslich der gebundenen Aufzeichnungen können übereinstimmen. Derselbe Leser kann also nur beide freigeben oder beide sperren. Der konkrete Fall betrifft die Übernahmetreue. Die elektrische START-Belegung bleibt richtig. Der Start bei 4735 ps liegt ausserhalb der ausdrücklich geforderten Kontrollklasse bei 5000 ps. Für sich genommen widerlegt dieser Fall daher keine abweichende Architektur, die beide Aufnahmen vorsorglich sperrt.

## Unabhängige Einordnung und Suche

Die Rechnung verwendet Brüche und den geladenen Einpol mit U = 2 000 000 / 4023 mV und T = 1 100 000 / 4023 ps. Für eine Rechteckbreite L ab Ruhe ist die Spitze w = U (1 − exp(−L/T)). Die Verzögerungen vom Beginn bis zu den beiden Flanken bei Schwelle q sind T ln(U/(U−q)) und L + T ln(w/q). Für exp(x) begrenzt die Summe bis Grad 64 von unten, der nächste Term geteilt durch (1 − x/66) deckt den Rest nach oben. Kehrwerte begrenzen exp(−x). Für ln(x) wird x mit Zweierpotenzen auf [1,2] gebracht. Mit z = (x−1)/(x+1) ist nach der Summe über ungerade k bis 41 von 2zᵏ/k der Rest höchstens 2z⁴³/(43(1−z²)). Die Ausgabe rundet Intervallgrenzen nach aussen auf Attosekunden.

Für alle START-Zeiten von 4734 bis 4736 ps bleiben die oben gezeigten lokalen Bitmuster selbst mit zusätzlichen ±0,020 ps pro P/Q-Probe gleich. Die R-Marken bleiben bei nominellem lokalen Fehler gleich. Dies betrifft die lokalen Register und den Vergleich mit R. Die Gesamtprüfung des Lesers erfolgt gesondert am Vertreter 4735 ps.

Die Suche prüft 501 ganzzahlige START-Zeiten von 4500 bis 5000 ps bei R-Phase +16 ps. In 269 Fällen ist die vorgegebene Rekonstruktion 0111 ohne Fensterveto möglich. Für jede dieser Zeiten werden 266 ganzzahlige C-Schwellen von 225 bis 490 mV bei einmaligem Halten an Adresse 27 und später P-Apertur geprüft. Unter 71 554 Paaren bleiben 93 lokale Treffer, alle mit defekter Schwelle. Diese Zahlen sind weder Häufigkeitsschätzungen noch Nachweise über alle Aufzeichnungen.

## Engere Aussage für einen intakten C-Komparator

Bei gültiger Zeitbasis, intaktem C-Komparator und beliebigem Ersatz der P/Q-Daten als einzigem Zweigfehler bleiben R, B und die Zeitzeugen intakt. Dann folgt **für jede Freigabe** aus der Zählung mit B in [SW64](../sw61_sw70_v1_0/SW64_Beweis.md), dass die Ansteuerungsphasen je Leitung durch mehr als 3400 ps Ruhe getrennt sind. Diese Trennung ist eine Konsequenz der früheren Vetos. Sie wird nicht am Eingang verlangt. Jede zusammenhängende Hochphase dauert mindestens 3000 ps. Damit werden alle R-Flanken qualifiziert und die jeweiligen Schwellen an denselben monotonen Abschnitten überschritten. Bei gemeinsamer Vorladung kürzt sich die Anfangsspannung beziehungsweise Spitze in der Differenz der beiden Flankenzeiten heraus.

- Anstieg höchstens T ln((U−225)/(U−275)) ≤ 55,507930 ps.
- Abfall höchstens T ln(275/225) ≤ 54,868945 ps.

Wären das am wirklichen P-Zeitpunkt anliegende Bit und die Rekonstruktion am Sollzeitpunkt verschieden, läge mindestens eine zugeordnete R-Marke innerhalb 49 + 55,507930 + 48 < 153 ps der Sollprobe. Auch der Fall genau auf der C-Schwelle ist so erfasst. Das Veto würde zwingend greifen. Bei Freigabe stimmen daher P-Eingang und Rekonstruktion überein. Der anschliessende Vergleich sichert dann das gespeicherte Bit, auch bei gemeinsamem Halten von P und Q in diesem engeren Modell. Ein isolierter Defekt von R erlaubt seinerseits keinen gleichzeitigen P-Fehler. Für einen **beliebig** defekten C-Komparator entfällt die obige Schranke zur R-Flanke.

## Ein unterdrücktes Tief

Bei START-Anfängen 4200, 4560 und 7802 ps bilden die ersten beiden Rechtecke ein Hoch bis 7560 ps. Die Pause von 242 ps führt bei 250 mV zu einem Tief von 99,627921 bis 99,627923 ps. Es enthält die Probe bei 7750 ps. R unterdrückt das Tief. Beginnt der dritte Impuls bei 7803 ps, dauert das Tief 101,328411 bis 101,328413 ps und wird qualifiziert. Die Rechnung verwendet die Restspannung am Beginn des dritten Pulses. Der erste Fall zeigt eine Grenze der lokalen Beobachtung, keine Fehlfreigabe des Gesamtsystems. Bereits das intakte B fasst das kurze Tief mit seinen beiden Hochteilen zusammen und überschreitet die Breitenbeschränkung.

Reproduktion im Studienordner mit Python 3.12.16 ohne Zusatzpakete oder Zufall über `python3 -IBS kritik94.py | cmp - kritik94.json`.
