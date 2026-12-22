# I1.6 · Was ein einzelnes bereits gesetztes Gewicht verrät

**Satz.** Für die Grundform N25 und die N26-Form mit beiden Zusätzen 11 und 13 seien Modus, D und a beim Empfänger bekannt. Aus $x=w_{16}$ lassen sich der Zweig $s$ und der Stellwert $W$ eindeutig bestimmen. Dasselbe gelingt getrennt mit $y=w_{19}$. Die Aussage gilt sowohl für die exakten stationären Werte als auch für die realisierten Polynome vierten Grades. Für die genaue Inversion muss der Empfänger wissen, welches der beiden Verfahren der Sender verwendet hat.

Die Aussage betrifft das Lesen eines bereits erzeugten Gewichts. Sie liefert keine Herleitung des Gewichts aus reinen Vergangenheitsdaten.

## 1. Daten am Empfänger

Wir betrachten die Modi L, B und U über ihre ganzen D-Intervalle aus I1.5. Es gelten $s=-1$ in N25, $s=+1$ in N26, $D=10^6d$, $|a|\le1{,}5\cdot10^{-9}$ und $|W-2049|\le0{,}01$. Die Endregel ist fest vorgegeben. Sämtliche sechs Familien sind auf diesen Bereichen zulässig.

Die direkten Vorgänger von 18 sind 16, 17 und 20. Bei 21 sind es 19 und 22. Der Wert x kann daher am Ereignis 18 direkt und bei 21 über 19 gelesen werden, wenn die jeweiligen Feldwerte zugänglich sind. Bei Zugriff auf die gesamte strikte Vergangenheit von 21 steht auch x darin. Bei Beschränkung auf die direkten Vorgänger genügt dort y. Der Stellort 3 gehört zu keiner dieser beiden Vergangenheiten.

Modus, D und a können als frühe Daten bei 0 bereitgestellt und über geeignete Träger weitergereicht werden. Für die Übertragung von D und a ergibt sich ausserdem eine Möglichkeit aus den Sollimpulsen

$$
p_{17}=(a-10^{-17}D)/2,\qquad p_{20}=(a+10^{-17}D)/2.
$$

Sind beide Werte als lokale Daten tatsächlich verfügbar, erhält man $a=p_{17}+p_{20}$ und $D=10^{17}|p_{20}-p_{17}|$. Die Reihenfolge des Paars ist unerheblich. Auch 22 hat 17 und 20 als direkte Vorgänger und könnte die rekonstruierten Daten an 21 weiterreichen. Der einzelne Impuls $p_{22}=-a$ genügt dazu nicht. Die Möglichkeit eines solchen Kanals setzt die Auslesbarkeit der Sollwerte oder entsprechende Register voraus. Die stationären Reaktionen allein begründen keine physische Übertragung.

Im Vorwärtslauf `wachstum.py` werden die ungerundeten Quellzeiten benutzt. Bei $K=2^{22}$ und $\tau_{17}=\tau_{20}=39/8$ gilt $p_j=K(t_j-\tau_j)$. Der Empfänger bei 18 verwendet die beiden Uhren und x direkt. Ereignis 22 leitet Modus und D weiter, während der Empfänger bei 21 aus der Uhr bei 22 zusätzlich $a=K(\tau_{22}-t_{22})$ bestimmt und y liest.

## 2. Zweigwahl

Für das jeweilige Modusintervall $[l,h]$ sei $u=(2D-l-h)/(h-l)$. Für denselben Modus und dasselbe D ergibt sich bei **unabhängiger** Wahl der beiden Quellenanteile und Stellwerte

$$
x_- - x_+ > 0{,}00795,\qquad y_- - y_+ > 0{,}0001346.
$$

Die Indizes bezeichnen die beiden Zweige. Die folgenden Schwellen sind einfache rationale Ausleseregeln. Oberhalb der jeweiligen Schwelle gilt $s=-1$, unterhalb gilt $s=+1$. Der Abstand zur Schwelle ist für x grösser als 0,00397 und für y grösser als 0,0000668. Bereits für diesen ersten Schritt wird a nicht benötigt.

| Modus | D-Intervall | Schwelle für x | Schwelle für y |
| --- | --- | --- | --- |
| L | 1938,81 bis 1948,07 | $0{,}04275-0{,}00415u$ | $0{,}006550-0{,}000102u$ |
| B | 1901 bis 2050 | $0{,}04733+0{,}01165u$ | $0{,}006666+0{,}000297u$ |
| U | 1940,9995 bis 1941,002 | $0{,}04494$ | $0{,}006603$ |

**Ohne Kenntnis von D** unterscheidet ein einzelnes Gewicht die Zweige in U weiterhin. In L und B ist das unmöglich. Schon bei $a=0$ und $W=2049$ nehmen beide x-Kurven in L den Wert 0,0428 und in B den Wert 0,045 an, jeweils bei unterschiedlichen D. Für die separate y-Auslese sind 0,00655 in L und 0,0066 in B solche gemeinsamen Werte. Dies sind getrennte Kollisionsnachweise für Einzelwerte. Die beiden D-Werte einer x-Kollision müssen keine y-Kollision liefern.

## 3. Stellwert und Empfindlichkeit

Bei bekannten Modus-, D-, a- und Zweigdaten gelten für die beiden Einzelkanäle durchgehend

$$
2{,}90\cdot10^{-6}<\partial_W x<3{,}06\cdot10^{-6},\qquad
7{,}18\cdot10^{-8}<\partial_W y<7{,}60\cdot10^{-8}.
$$

Jede dieser Funktionen ist stetig und streng steigend. Auf dem abgeschlossenen Werteintervall zwischen ihren beiden Randwerten gibt es genau ein Urbild W. Ausserhalb liegt kein dazu passender unverfälschter Modellwert vor. Auch die beiden Randpunkte sind erfasst.

Für ein Einzelgewicht g und die zugehörige untere Ableitungsschranke m folgt aus dem Mittelwertsatz $|\Delta W|\le |\Delta g|/m$. Bei gestörter Messung darf der Wert zuerst auf das erreichbare Intervall projiziert werden, sofern der Zweig zuvor richtig bestimmt wurde. Die Projektion vergrössert den Fehler gegenüber einem erreichbaren Wert nicht.

| Kanal | Obergrenze für $1/m$ | Angenommener absoluter Messfehler | Garantierter absoluter W-Fehler |
| --- | ---: | ---: | ---: |
| x über 16 | 344 828 | ≤ 2,2 · 10⁻⁹ | < 0,000759 |
| y über 19 | 13 927 577 | ≤ 5,3 · 10⁻¹¹ | < 0,000739 |

Bei gleichem absoluten Gewichtsfehler ist die Inversion über y etwa vierzigmal empfindlicher. Für den reinen Wechsel zwischen den exakten Werten und den Quartiken ergeben die separat geprüften Feldfehler aus `zertifikat.py` nach Projektion W-Fehler unter $7{,}25\cdot10^{-18}$ über x und $6{,}41\cdot10^{-18}$ über y. Diese Aussagen betreffen die mathematische Auslese. Eine endliche Inversionsgenauigkeit und unsichere Eingangsdaten kommen hinzu.

**Was die Kenntnis von a leistet.** Die geprüften Schranken lauten $12{,}96<\partial_a x<13{,}21$ und $0{,}2196<\partial_a y<0{,}2237$. Halte Modus, D und Zweig fest und setze $A=1{,}5\cdot10^{-9}$. Das Signal bei $a=A$, $W=2048{,}99$ wird bei $a=-A$ mit einem grösseren W nochmals erreicht. Liegen die Ableitungen nach a zwischen p und q und jene nach W zwischen m und M, so liegt der benötigte Zuwachs zwischen $2Ap/M$ und $2Aq/m$. Beide oberen Schranken sind kleiner als 0,02, daher folgt die Existenz schon aus dem Zwischenwertsatz. Die beiden getrennten Kollisionen haben W-Abstände zwischen 0,01270 und 0,01367 bei x bzw. 0,00866 und 0,00935 bei y.

**Was die Kenntnis von D leistet.** In L und B überstreicht jeder Zweig die in Abschnitt 2 genannten Einzelwerte sogar bei jeder festen Wahl von a und W. In U gilt das ebenfalls für zweigspezifische Werte. Für N25 sind dies x = 0,048930 oder separat y = 0,00667095, für N26 x = 0,040953 oder separat y = 0,00653589. Ohne D lässt sich W also auch in U aus einem Einzelgewicht nicht eindeutig ermitteln.

Die Quellenrekonstruktion aus Abschnitt 1 ist besonders empfindlich. Bei einem absoluten Fehler $\eta$ je Sollimpuls gilt $|\Delta D|\le2\cdot10^{17}\eta$ und $|\Delta a|\le2\eta$. Der Prüfer bestätigt $|\partial_D x|<0{,}000902$ und $|\partial_D y|<0{,}0000222$. Bei gleichbleibendem Modus und richtigem Zweig folgt für rekonstruierte Daten innerhalb des Modellbereichs mit Projektion

$$
|\Delta W|\le \frac{|\Delta g|+\sup|\partial_D g|\,|\Delta D|+\sup|\partial_a g|\,|\Delta a|}{m}.
$$

Beispielsweise ergäbe $\eta\le10^{-23}$ bei sonst exakter Messung eine Schranke unter 0,00063 für beide Auslesen. Das ist eine hinreichende mathematische Genauigkeit. Ob solche Daten überhaupt physisch zugänglich sind, bleibt offen.

Bei den Quelluhren entspricht $\eta\le10^{-23}$ beispielsweise einer hinreichenden absoluten Zeitgenauigkeit von $2{,}38\cdot10^{-30}$ je beteiligter Uhr. Schon die Differenz $t_{20}-t_{17}=D/(10^{17}K)$ liegt zwischen $4{,}53\cdot10^{-21}$ und $4{,}89\cdot10^{-21}$. Bei $a=0$ liegen beide Zeiten näher am exakt darstellbaren $39/8$ als eine halbe Schrittweite des Zahlenformats IEEE 754 binary64, also näher als $2^{-51}$. Rundung auf den nächsten binary64-Wert würde die Differenz vollständig löschen. Der rationale Modelllauf vermeidet diese Rundung.

## 4. Rationale Prüfung

Im vollständigen, entpackten Archiv mit Python 3.12 ausführen.

~~~sh
python3 -IBS ruecklesen.py
~~~

[Das Prüfprogramm](ruecklesen.py) erzeugt zunächst die sechs Boxen mit `ref/boxen.py` neu. Jede exakte Koordinate hat die Form $c+bu+e$ mit $|e|\le r$ aus dem Fixpunktbeweis. Für jede Parameterableitung löst `tangente` aus `ref/ref/nachweis.py` die differenzierte Fixpunktgleichung mit rationaler Fehlereinschliessung. Die explizite Ableitung des affinen Ursprungs kommt hinzu. Die Skalierungen der drei Parameter sind $(h-l)/2$, $1{,}5\cdot10^{-9}$ und $0{,}01$.

Für die zweite Prüfung werden die Tupel $(i,j,k,c_{ijk})$ aus `Felder.json` als rationale Koeffizienten von $u^iv^jz^k$ gelesen, mit $v=a/A$ und $z=(W-2049)/0{,}01$. Nach Abzug des konstanten und des in u linearen Terms liefert die Summe der Beträge sämtlicher übriger Koeffizienten eine Schranke r. Die Ableitungen werden als eigene Polynome gebildet. Die Summe der Beträge ihrer nichtkonstanten Koeffizienten begrenzt die Abweichung vom Mittelpunkt. Insbesondere wird die Ableitung der Quartik direkt geprüft und nicht aus einem kleinen Funktionsfehler abgeleitet.

Die Zweiglücke ist mindestens $c_- - c_+ - |b_- - b_+| - r_- - r_+$. Die Rechnung benutzt für beide Seiten dasselbe u und lässt die Restterme unabhängig. Für den Nachweis einer Kollision bei unbekanntem D wird der jeweilige Zeugenwert strikt zwischen $c-|b|+r$ und $c+|b|-r$ eingeschlossen. Stetigkeit auf dem gesamten D-Intervall genügt dann zur Existenz eines Urbilds. Sämtliche Ungleichungen werden mit Brüchen geprüft.
