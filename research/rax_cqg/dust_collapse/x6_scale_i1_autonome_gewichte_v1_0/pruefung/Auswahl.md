# I1.15 · Wie die beiden Gewichte ohne Feldtabelle entstehen

## Was bei der Vorbereitung bekannt sein muss

Der [Rechner](auswahl.py) erhält die drei Sollreaktionen $j_0,j_1,j_2$, das Zweigsignal $s=\pm1$, die Präparation $D$, den Quellenanteil $a$ und den Stellwert $W$. Der [Schalter aus I1.4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/schalter.py) erzeugt die Sollreaktionen im Test. Setze $d=D/10^6$, $S=2^{21}$, $K=2S$, $\epsilon=10^{-11}$. Die vier Quellenimpulse bei 15, 17, 20, 22 lauten $0,(a-\epsilon d)/2,(a+\epsilon d)/2,-a$. Sie haben Summe null. Die Quelluhren sind daher $t_i=\tau_i+p_i/K$. Die übrigen festen Uhren sind $0,1,2+32/S$.

Die Rechnung setzt voraus, dass die Eingaben schon vor 16 vorliegen. Zum Beispiel können $D,a$ an 0 vorbereitet und $s,W$ bei 2 festgelegt werden. In U geben die drei Anfangsreaktionen allein keinen Aufschluss über $D$. Die getrennten Quellen 17 und 20 sind mit 16 und 19 unvergleichbar. Ihre später gemessenen Uhren stehen dem frühen Rechner nicht zur Verfügung.

Der Rechner kennt den gesamten vorgeschriebenen Stamm, die sechs Sonderkopplungen, die festen Gewichte und die Paarregel. Er konstruiert die Modellordnung für ein oder zwei gemeinsame Kinder aus $s$. Die identischen Anschlussvektoren der Enden erlauben ein gemeinsames Ende mit Gewicht $H=2^{-20}$ und mittlerer Uhr $T$. Die Entstehung der Anschlussregel ist damit ebenso offen wie die physikalische Übertragung der Eingaben. Die Methode löst das vorgegebene **globale** Gleichungssystem.

## Ein einziger freier Uhrenwert

Setze $Z=S(t_3-19/6)$ und $z=t_3$. Für festes $Z$ wird jede vorgeschriebene Zeitgleichung in der Reihenfolge 4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23 und gegebenenfalls 24 gelöst. Mit $A=\sum_i c_{ij}$, $B=\sum_i c_{ij}t_i$ und $C=19+\sum_i c_{ij}t_i^2$ gilt

$$
t_j=\frac{C}{2B}\quad(A=0),\qquad
t_j=\frac{B+\sigma_j\sqrt{B^2-AC}}{A}\quad(A\ne0).
$$

Bei 11 und den Kindern ist $\sigma_j=+1$, bei 21 ist $\sigma_{21}=s$, bei allen anderen quadratischen Zeilen gilt $\sigma_j=-1$. Dies ist das Vorzeichen von $G_j=At_j-B$. Die [Wurzelwahl der Vorstufe](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/sekanten.md) gilt für die beiden hier betrachteten Anschlüsse.

Für $i\prec j$ sei $f_{ij}=c_{ij}w_j(t_j-t_i)$, $J_i=\sum_{j\succ i} f_{ij}-w_iG_i$ und $R_i=J_i-J_i^{\rm soll}$. Bei 8, 9 und 10 verwende $X_j=w_jt_j$ als eigene Variable. Die einzigen noch unbekannten Uhren, die ausser diesen drei auftreten, sind $t_7$ und $T$. Ihre Gewichte stehen fest. Ein Produkt $t_7w_j$ kann deshalb nur in einer Zeile mit Ursprung 7 oder einem ihrer Ziele auftreten. Alle ihre Ziele sind offene Ausgänge.

Lasse **nur** die Reaktionszeile 7 der vorgeschriebenen Zeilen zunächst beiseite. Die übrigen Zeilen sind linear in den freien Gewichten, $X_8,X_9,X_{10},t_7,T$. Das ergibt 20 Gleichungen in N25 und 21 in N26. In der Kandidatensuche ersetzt die exakt äquivalente Gleichung

$$
(R_{20}-R_{17})/\epsilon =
w_{18}(t_{18}-t_{17})-(d/K)\sum_j c_{20,j}w_j-d=0
$$

die Zeile 20. Die Koeffizienten bei 17 und 20 unterscheiden sich allein am Ziel 18, und $t_{20}-t_{17}=\epsilon d/K$. So bleibt die sehr kleine Differenz der Quelluhren während der Elimination getrennt von den absoluten Uhren. Mit der Lösung des linearen Systems lässt sich die letzte Bedingung auswerten.

$$
R_7(Z)=\sum_{j=8}^{10} c_{7j}(X_j-w_jt_7)-w_7G_7-S(t_7-7)=0.
$$

Damit bestimmt eine einzige Gleichung die noch freie Uhr und über das lineare System beide gesuchten Gewichte. Zwischenschritte dürfen unzulässige Gewichte besitzen. Die Gewichtsschranken und die strikte Ordnung werden an der resultierenden Lösung gefordert.

## Garantierte Konvergenz in exakter Arithmetik

Die [Intervallprüfung](monoton.py) schliesst für $-32\le Z\le34$ in allen sechs Familien Singularitäten des linearen Systems aus und liefert $13\,000<R_7'(Z)<27\,500$ und $56\,000<R_7(0)<61\,000$. Folglich ist $R_7(-5)<0<R_7(-2)$ und die Nullstelle $Z_*$ eindeutig. Die folgende Iteration verwendet für alle Eingaben denselben Start und denselben Divisor.

$$
Z_0=0,\qquad Z_{k+1}=\Phi(Z_k),\qquad
\Phi(Z)=Z-R_7(Z)/20\,000.
$$

Aus $-3/8<\Phi'(Z)<7/20$ folgt $|\Phi(Z)|\le 61\,000/20\,000+(3/8)\,34=15{,}8$. Das Startintervall wird in sein Inneres abgebildet. Die Kontraktion und der Mittelwertsatz geben unabhängig voneinander

$$
|Z_k-Z_*|\le 5(3/8)^k,\qquad
|Z-Z_*|\le |R_7(Z)|/13\,000.
$$

Nach 160 exakten Schritten ist die erste Schranke kleiner als $4\cdot10^{-68}$. Bei einem numerisch berechneten Rest $\widehat R$ mit nachgewiesenem Fehler $\delta$ verwendet die zweite Schranke $(|\widehat R|+\delta)/13\,000$. Ohne Fehlereinschluss dient der numerische Rest als Abbruchkriterium. Für die Zulässigkeit auf den ganzen Bereichen kann man zusätzlich die [Existenz der Referenzlösungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e446523e6cf689e38a160e438729e63b9a716c55/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md) heranziehen. Jede solche Lösung muss die einzige Nullstelle treffen.

## Kontrolle von 216 Lösungen in den ursprünglichen Koordinaten

[Die Prüfung](positiv.py) verwendet vier Werte von $D$ je Familie und jeweils drei Werte von $a$ und $W$. Der schnelle Kandidatensucher arbeitet mit 110 Dezimalstellen und der Sekantenmethode mit den beiden Startwerten $Z=-32$ und $Z=34$. In den 216 Fällen reichen jeweils höchstens sieben Aktualisierungen nach den beiden Startauswertungen. Für dieses Sekantenverfahren wird keine allgemeine Konvergenz behauptet.

[Der getrennte Punktprüfer](punktbeweis.py) setzt die 33 oder 35 ursprünglichen Gleichungen als $F(b)=0$ neu auf. Dabei verwendet er die Uhren $t_8,t_9,t_{10}$ selbst und die beiden einzelnen Zeilen bei 17 und 20. Alle Kandidaten werden vor dem Vergleich mit früheren Feldwerten berechnet und geprüft. Für den rationalen Kandidaten $b_0$ dient eine auf das Raster $10^{-68}$ gebrachte Näherung $M$ an die Inverse von $F'(b_0)$ als Vorschlag. Sei $L$ eine Obergrenze für die Summe der Beträge aller Einträge der Hesse-Matrix jeder einzelnen Zeile. Pro Term einer Zeitgleichung genügt $8|c_{ij}|$, pro Flussterm $4|c_{ij}|$.

Mit der Maximumsnorm und der zugehörigen Zeilensummennorm prüft das Programm ausschliesslich durch ganze Zahlen und Brüche für $r=10^{-50}$

$$
q=\|I-MF'(b_0)\|_\infty+r\|M\|_\infty L <9{,}18\cdot10^{-24},\qquad
\beta=\|M\|_\infty\|F(b_0)\|_\infty,\qquad \beta+rq<r.
$$

Damit kontrahiert $b\mapsto b-MF(b)$ den abgeschlossenen Würfel in sein Inneres. $MF'(b_0)$ und somit $M$ sind invertierbar. Der Fixpunkt löst die Originalgleichungen eindeutig im Würfel und erfüllt $\|b_*-b_0\|_\infty\le\beta/(1-q)<7{,}83\cdot10^{-65}$. Strikte Zeitordnung und Gewichtsschranken gelten im ganzen Würfel. Die angezeigten 20 Nachkommastellen von $Z,t_3,w_{16},w_{19}$ werden einschliesslich des Faktors $S$ auf stabile Rundung geprüft.

Anschliessend werden mit zwei hälftigen Enden und $T\pm0{,}999(T-t_{23})$ insgesamt 7 344 Gleichungen geprüft. Die Restbeträge und zusätzlich die normierte Reaktionsdifferenz bleiben unter $9{,}06\cdot10^{-89}$. Der Abstand zu den früheren I1.6-Polynomen beträgt weniger als $7{,}91\cdot10^{-24}$ für $w_{16}$ und $1{,}97\cdot10^{-25}$ für $w_{19}$. Diese Zahlen vergleichen zwei Rechenverfahren. Die Punkttests sind auf die ausgewählten Eingaben beschränkt.

Im entpackten Ordner mit Python 3.12 und Standardbibliothek starten.

~~~sh
python3 -IBS positiv.py
~~~
