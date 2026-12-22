# I1.7 A · Globaler Ausschluss bei späterem Kontakt

**Satz.** Für die in [Plan.md](Plan.md) festgehaltenen Daten hat **keines der 48 geänderten Kontaktmuster** eine zulässige stationäre Lösung. Das gilt jeweils für alle reellen Eingaben der Modi L, B und U, mit $|a|\le 1{,}5\cdot10^{-9}$ und $|W-2049|\le0{,}01$. Die beiden Ordnungen ohne Kontakt behalten die eindeutigen Lösungen aus [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md).

Schon bei der einzigen zusätzlichen Relation $21\prec10$ erzwingen die Gleichungen unter den Zulässigkeitsannahmen $w_{12}<-0{,}00246$, in N25 und N26. Das widerspricht $w_{12}>0$. Für die Gewichte bei 16 und 19 ergibt sich bei einem solchen Kontakt kein zulässiger stationärer Vergleichswert.

## 1. Welche Fälle erfasst sind

Ein Eintrag des Musters nennt den ersten Kontakt einer Rolle mit der Kette 7, 8, 9, 10. Der Wert 11 bedeutet, dass die Rolle keinen Kontakt hat. Zuerst steht 21, dann folgen 23 und in N26 zusätzlich 24. Wegen $21\prec23$ und gegebenenfalls $21\prec24$ steht der früheste Kontakt zuerst. Die Kinder sind bis auf die Benennung austauschbar. Die nicht absteigenden Tupel ergeben 15 Muster in N25 und 35 in N26. Davon sind 14 und 34 echte Änderungen.

[Der Prüfer](eindeutig.py) zählt für jedes vergleichbare Paar sämtliche Zwischenereignisse und wendet die sechs Kopplungskorrekturen mit den ursprünglichen Werten an. Er vergleicht den Abschluss und die Änderungen mit [kontakt.py](kontakt.py). Die Endspalte bleibt durch die Paarregel bestimmt. Jede vorgeschriebene Zeitgleichung $F_j=0$ bleibt samt ihrer Vorgängermenge gleich. Auch die Koeffizienten der Reaktion $J_3$ bleiben gleich. Dagegen können sich die bisherigen Argumente zur Wurzelwahl an 18 und 21 ändern. Der Nachweis untersucht daher für jedes Muster alle vier Paare der kleineren und grösseren Wurzeln.

## 2. Innere Zeiten

Wir verwenden die [Modellgleichungen und die groben Grenzen aus I1.3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md), insbesondere § 2.1 bis einschliesslich der Zerlegung des Bereichs von $t_3$. Die Funktion `broad('H')` aus [modell.py](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/modell.py) prüft die Intervallrechnungen erneut. Aus Zeitordnung, den unveränderten $F$-Zeilen und $0<w_j<1$ für die freien Gewichte folgen

$$
|J_3|<1050,\qquad 3{,}165\le t_3\le3{,}169.
$$

Zur Erinnerung liefert $F_4=0$ erst $t_3<4$, dann liefert $F_{13}=0$ die Schranke 6 für die Zeiten an 4, 5, 6 und 13. Die quadratischen Zeilen bei 11 und den Kindern geben die oberen Grenzen 25 und 30. In $J_3$ genügt damit $3\cdot6+16\cdot25+8\cdot6+16\cdot30+26\cdot4=1050$. Es wird keine frühere Abschätzung für $t_7$ übernommen.

Mit $S=2^{21}$ setzen wir

$$
u_3=S(t_3-19/6)+3,\qquad u_7=S(t_7-7).
$$

Aus $J_3=u_3-4-(W-2049)$ folgt $|u_3|<1100$. Für die vier offenen Ausgänge $O=\{8,9,10,T\}$ setzen wir $X_j=w_jt_j$. Weder $u_7$ noch die Ausgangsprodukte haben an dieser Stelle eine vorausgesetzte obere Schranke.

Bei festgehaltenen Quellen und einem festen Wurzelpaar sei $t_i^0$ die innere Zeit bei $u_3=u_7=0$. Ausserhalb von $O$ gilt für jede mögliche Lösung

$$
t_i=t_i^0+\rho_i u_3/S+\mathbf1_{i=7}u_7/S.
$$

Tatsächlich hängen die frühen Zeiten an 16, 18, 19, 21 bei fester Wurzelwahl nur von den vorbereiteten Daten ab. Die übrigen $F$-Zeilen haben auf dem ganzen Bereich von $t_3$ jeweils genau eine zeitlich mögliche einfache Wurzel. Die in 100 Teilintervallen geprüfte Wurzelwahl sowie die Ableitungshüllen aus `broad` schliessen durch den Mittelwertsatz auch sämtliche Sekantensteigungen $\rho_i$ ein. Implizite Ableitung ergibt

$$
\frac{dt_j}{dt_3}
=\frac{\sum_{i\prec j}c_{ij}(t_j-t_i)\,dt_i/dt_3}
{\sum_{i\prec j}c_{ij}(t_j-t_i)}.
$$

Die Funktion `zeiten` schliesst die $t_i^0$ mit den vorgegebenen Quellen nochmals enger ein. Bei 18 und 21 umfasst die Rechnung beide Möglichkeiten, bevor das jeweils zu prüfende Paar ausgewählt wird.

## 3. Notwendige lineare Beziehungen zwischen den Produkten

Es gelten $K=2S$, $d=D/10^6$ und $\epsilon=10^{-11}$. Die Zeitdifferenz der Quellen ist $t_{20}-t_{17}=\epsilon d/K$. Die Kopplungsdifferenz $c_{20,j}-c_{17,j}$ beträgt $\epsilon$ für $j=18$ und sonst null. Anstelle der Zeile 20 verwenden wir deshalb die exakte Differenzgleichung

$$
w_{18}(t_{18}-t_{17})-\frac dK\sum_j c_{20,j}w_j=d.
$$

Der Vektor $x$ besteht in dieser Reihenfolge aus $u_3,u_7,X_8,X_9,X_{10},X_T$ und allen freien Gewichten nach Ereignisnummer. Wir erweitern ihn zum Vektor $u$ um die Konstante 1, alle $(d-d_0)v_j$, alle $u_3v_j$ und die drei Produkte $u_7w_j$ für $j=8,9,10$. Dabei ist $d_0=0{,}001941$. Für freie Gewichte gilt $v_j=w_j$, für feste Gewichte gilt $v_j=1$ und der feste Wert steht im Koeffizienten.

Nach Einsetzen der Zeitdarstellung sind die Reaktionsgleichungen von der Form $M u=b$. Jede Kante trägt am Ursprung mit positivem und am Ziel mit negativem Vorzeichen bei, soweit die jeweilige Zeile vorgeschrieben ist. Ein Ausgang als Ziel trägt $c_{ij}(X_j-w_jt_i)$ bei. Die Kanten mit Ausgang als Ursprung führen nur zu weiteren Ausgängen. Die Zeile 20 erhält direkt die Differenzgleichung. Die rechte Seite enthält die drei vorgegebenen Anfangsreaktionen, $-4-(W-2049)$ bei 3, $(a-\epsilon d)/2$ bei 17, $d$ bei 20 und $-a$ bei 22. Alle weiteren Einträge verschwinden.

Die ersten Spalten von $M$ zu den Variablen $x$ bilden eine quadratische Matrix. Die Funktion `vorschlag` aus [basis.py](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/fc3a6ebf70289bd63ba4393cd092979514601839/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/pruefung/zeugen_kontrolle.py) liefert für deren Mittelpunkt eine angenäherte Inverse $Y$. Entscheidend ist die Identität

$$
x=Yb+C u,\qquad C=[I\;0]-YM.
$$

Sie gilt für jede Lösung und jede Matrix $Y$ passender Grösse. Die Rechnung schliesst **alle** Einträge von $C$ einschliesslich der Abweichung der vorgeschlagenen Inversen ein. Zuerst werden die affinen Ausdrücke in $D$ in jeder Zeile von $Yb$ zusammengefasst. Für die Extremwerte reichen je Modus die beiden Endpunkte, ergänzt um die Beiträge der unabhängigen Intervalle für $a$ und $W$. Alle Intervalloperationen verwenden rationale Grenzen oder richten die Rundung auf dem Raster $10^{-36}$ nach aussen.

## 4. Endliche Schranke und Widerspruch

Sei $H$ die Maximumsnorm der fünf noch unbeschränkten Grössen $u_7,X_8,X_9,X_{10},X_T$. In den fünf entsprechenden Zeilen der Identität werden die Betragsobergrenzen ihrer Koeffizienten und der Koeffizienten der drei Produkte mit $u_7$ addiert. Wegen $|w_j|\le1$ ist der Beitrag höchstens $qH$ mit dem Maximum $q$ dieser Zeilensummen. Der Rest wird durch Einsetzen von null für diese fünf Grössen eingeschlossen. Seine Maximumsnorm sei höchstens $h$. In jeder geprüften Zelle gilt

$$
H\le h+qH,\qquad q<27\cdot10^{-6},\qquad h<11\,434\,000,
\qquad H\le h/(1-q)<12\,000\,000.
$$

Damit liegt jede zulässige Lösung in der Anfangsbox aus $|u_3|\le1100$, der nach oben gerundeten Schranke $h/(1-q)$ und den freien Gewichtsintervallen $[0,1]$. Der Prüfer setzt diese Box in die rechte Seite der Identität ein und schneidet das Bild mit der bisherigen Box. Jeder solche Schnitt enthält weiterhin alle zulässigen Lösungen. Ein leeres Koordinatenintervall liefert den Ausschluss. Auch eine nichtpositive Obergrenze für $X_j$ oder die erzwungene Ungleichung $X_j\le t_7w_j$ bei $j=8,9,10$ widerspricht der strikten Positivität und Zeitordnung.

Für 190 der 192 Kombinationen von geändertem Muster und Wurzelpaar genügt eine gemeinsame Intervallhülle aller Modi. Beim Muster $(7,9,9)$ mit kleinerer Wurzel an 18 wird für beide Wurzeln an 21 getrennt nach L, B und U gerechnet. In B wird das Intervall $[1901,2050]$ in vier gleich lange geschlossene Teilintervalle zerlegt. Zusammen ergeben sich $190+2\cdot6=202$ Prüfungen. Davon liefern 132 bereits mit dem ersten Schnitt einen Widerspruch, die übrigen 70 mit dem zweiten. Die zusätzliche Schranke für den Einzelkontakt $21\prec10$ prüft der Code vor dem ersten Schnitt.

## 5. Nachrechnung

Im entpackten Archiv mit Python 3.12 ausführen.

~~~sh
python3 -IBS eindeutig.py
~~~

Die vier Ergebnisspalten je Muster stehen für die Wurzelpaare $(0,0),(0,1),(1,0),(1,1)$ bei 18 und 21. Null bezeichnet die kleinere Wurzel. In `2.w4` bedeutet die 2 den zweiten Schnitt und `w4` das leere Intervall für dieses Gewicht. Bei der Aufteilung stehen die Teilprüfungen in der Folge L, viermal B mit wachsendem D und U. Einträge wie `2.t8<=t7` bezeichnen eine verletzte Zeitordnung.

Bei beiden Kontrollen ohne Kontakt schliesst dasselbe Verfahren genau die drei abweichenden Wurzelpaare aus. Für das verbleibende Paar folgen Existenz und Eindeutigkeit aus der mitgelieferten Referenz. Ein nichtleerer Intervallschnitt allein wäre dafür unzureichend.
