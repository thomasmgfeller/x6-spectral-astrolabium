# I1.9 · Zwei direkte Feldbindungen genügen

## Geltungsbereich

Die Eingaben, Quellen, Kopplungen und offenen Zeilen sind diejenigen von [I1.7, Abschnitt 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md). Für jede der sechs Kombinationen aus Modus L, B, U und Schalter −1 oder +1 betrachten wir den ganzen dortigen abgeschlossenen Parameterquader. Die exakte Referenz ist die stationäre Lösung auf der Ordnung von [I1.6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_wachstumsregel_v1_0/pruefung/herleitung.md). Ein Stern bezeichnet diese Lösung. Die Existenz und die globalen Eindeutigkeitsvoraussetzungen stammen aus den mitgeprüften Vorstufen. Das Ausgangsgewicht ist $w_*=2^{-20}$, die alte Endzeit $T=t_{N-1}^*$.

Wie in [I1.8](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/starre.md) entfernen wir den bisherigen Ausgang und lassen **jedes Paar** von nach unten abgeschlossenen Vorgängermengen des verbleibenden Stamms zu. Dazu gehören leere Mengen, identische Mengen und Vorgänger aus 8 bis 10. Die zwei neuen Ausgänge A und B sind maximal und unvergleichbar. Jeder trägt $w_*/2$. Ihre Zeiten müssen zur Ordnung passen, sind ansonsten unabhängig. Es gibt keine zusätzliche Endgleichung. Auf dem Stamm bleiben die Ordnung und dieselben von aussen festgelegten Daten erhalten. Insbesondere verlangt der Satz keine alten Werte an 8, 9 oder 10. Die Bezeichnung N25 oder N26 bezieht sich auf die Grösse vor der Teilung.

**Satz.** Bei exakter Stationarität reichen die Bindungen $t_3=t_3^*$ und $w_{19}=w_{19}^*$ aus. Beide Vorgängermengen sind gleich der ursprünglichen. Alle Stammfelder stimmen mit der Referenz überein, und $(t_A+t_B)/2=T$. Jede zur Ordnung passende Aufteilung dieser mittleren Zeit ist möglich. Die [Einzelfeldgegenbeispiele](einzel.md) zeigen, dass zwei die minimale Anzahl sind, wenn man ursprüngliche einzelne Zeit- oder Gewichtswerte auswählt und eine Garantie über beide Stämme verlangt. Dies behauptet weder die Einzigkeit des Paars noch ein Minimum an Informationsbits. Andere Funktionen, neue Regeln und andere Teilungsverhältnisse sind eine andere Klasse.

## Eine stärkere numerische Prüfung

Schreibe $R_i=J_i-J_i^{\mathrm{soll}}$, $\varepsilon=10^{-11}$ und $r=7\cdot10^{-21}$. Auch unter den folgenden **gemeinsamen** Schranken sind die alten Vorgängermengen erzwungen. Für die Felder selbst folgt in dieser Fassung keine exakte Gleichheit.

- Alle alten strikten Vorzeichen- und Ordnungsbedingungen bleiben gültig. Quellen und Präparation bleiben exakt.
- Die Abstände von der exakten Referenz erfüllen $|t_3-t_3^*|\le10^{-22}$ und $|w_{19}-w_{19}^*|\le10^{-17}$.
- Jede vorgeschriebene F- und J-Zeile hat Restbetrag höchstens $r$. Zusätzlich gilt $|R_{20}-R_{17}|/\varepsilon\le r$.
- Jedes gemeinsame Kind, also 23 und in N26 auch 24, trägt mindestens $10^{-20}$. Diese Hilfsschranke wird ausschliesslich im ersten Ausschluss benötigt. Bei exakten Gleichungen genügt Positivität.

Die zusätzliche Kontrolle entspricht $|R_{20}-R_{17}|\le7\cdot10^{-32}$. Die ursprünglichen Einzelgrenzen allein reichen [nachweislich nicht aus](paarrest.md). Wir behaupten keine Optimalität der neuen Toleranzen. [vorlauf.py](vorlauf.py) rechnet aus den ursprünglichen Fixpunktoperatoren die Fehler der I1.6-Polynome für $t_3,w_{19}$ neu aus. Sie sind kleiner als $1{,}71\cdot10^{-24}$ und $4{,}6\cdot10^{-25}$. Wer nur die Polynomwerte kennt, kann deshalb als hinreichende Grenzen gegenüber diesen Werten $9\cdot10^{-23}$ und $9\cdot10^{-18}$ nehmen. Aus den alten Polynomen folgt für die doppelte Referenz auch $|R_{20}-R_{17}|/\varepsilon<5\cdot10^{-31}$ über alle sechs Quader. Dazu werden die Beträge sämtlicher Koeffizienten des unten angegebenen Differenzausdrucks addiert. Abziehen in gewöhnlicher Maschinengenauigkeit würde für diesen Test nicht genügen.

## 1. Uhren und Abdeckung

Der [Prüfer](kegel.py) schliesst Referenzwerte durch die Koeffizienten der I1.6-Polynome mit einem Zuschlag von $6\cdot10^{-20}$ ein. Der für die drei Modi gemeinsame Einschluss verwendet jeweils das Minimum und Maximum der äusseren Intervalle. Uhren von 8 bis 10 werden nicht benötigt.

Die Gleichungen $F_j=19+\sum_i c_{ij}(t_j-t_i)^2$ bestimmen die zulässigen Wurzeln nacheinander für 4, 5, 6, 11, 12, 13, 14, 16, 19, 18, 21 und die gemeinsamen Kinder. Die Eingänge besitzen für jeden dieser Orte dieselben Kopplungen wie zuvor. Die Lösung der linearen oder quadratischen Gleichung schliesst den Rest ein, indem der konstante Term um $[-r,r]$ vergrössert wird. Die Quadratwurzel wird rational von beiden Seiten eingeschlossen. Verworfen wird nur eine Wurzel, deren Obergrenze nicht grösser ist als die Untergrenze eines Vorgängers. Genau an 18 und 21 bleiben zwei getrennte Möglichkeiten. Wir testen alle vier Kombinationen. Bit 0 des Wurzelindex bezeichnet die Abweichung bei 18, Bit 1 diejenige bei 21.

Sei $u$ die rechnerische Vergleichsuhr für die gewählte Wurzel mit exaktem $t_3^*$ und Rest null. Sie stimmt mit der Referenz überein ausser an den umgeschalteten Stellen und gegebenenfalls bei den Kindern von 21. Für $\delta_i\ge |t_i-u_i|$ liefert Subtraktion der Quadrate mit $m_i=c_{ij}(t_j+u_j-t_i-u_i)$ die Rekursion

$$
\delta_j=\frac{r+\sum_i\sup|m_i|\delta_i}{\inf|\sum_i m_i|}.
$$

Alle Nenner sind von null getrennt. Bei 3 beginnt die Rechnung mit $10^{-22}$, bei festen Uhren mit null. Die freie Uhr 7 kommt in keiner dieser F-Zeilen vor. Für jedes Kind j gilt $G_j=\sum_i c_{ij}(t_j-t_i)>19$. Fehlt j an beiden Ausgängen, dann wäre $|J_j|=w_jG_j>r$ im numerischen Fall bzw. strikt positiv im exakten Fall. Damit scheiden 94 395 Paare in N25 und 110 361 in N26 aus.

## 2. Lineares Vergleichssystem

Im Folgenden wird nur die notwendige Verträglichkeit der verbleibenden Zeilen geprüft. Sei $a_i(P)$ der Schichtwert des Ideals P aus [I1.8](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/starre.md), null ausserhalb des Ideals. Jede Endspalte hat nach Division durch $w_*/2$ Einträge $a_i(P)(t_{\rm Ende}-u_i)$. Die Referenzspalte geht mit Faktor −2 und den alten Uhren ein.

Die übrigen Spalten gehören zu den Änderungen der freien Gewichte ausser 19, der drei Produkte $X_j=w_jt_j$ bei 8, 9, 10 und von $S t_7$, jeweils dividiert durch $w_*/2$, $S=2^{21}$. Insgesamt sind das 18 bzw. 19 Spalten und 21 bzw. 22 Zeilen. Für eine innere Gewichtsspalte j lautet der Eintrag in Zeile i bei $i\prec j$ gleich $c_{ij}(u_j-u_i)$, auf der Diagonale gleich $-G_j(u)$, sonst null. Bei offenen j ersetzt man den Beitrag durch $c_{ij}(\Delta X_j-u_i\Delta w_j)$. Für die Spalte von $S\Delta t_7$ gilt ausserhalb der Zeile 7 der Eintrag $c_{i7}w_7/S$. In Zeile 7 selbst lautet er

$$
\frac{-S-w_7\sum_i c_{i7}-\sum_{j\succ 7}c_{7j}w_j^{\rm neu}}{S}.
$$

Die negative letzte Summe liegt in $[-18,10]$, denn die offenen Gewichte geben $-w_8+9w_9-16w_{10}$ und beide Enden zusammen höchstens $16w_*$ im Betrag. Im Endterm ist $u_7=t_7^*$ eingesetzt. Damit ist auch der Fall erfasst, dass 7 in einer neuen Endvergangenheit liegt.

**Differenzzeile.** Ersetze Zeile 20 durch die Differenz 20 minus 17, geteilt durch $\varepsilon$. Setze $d=(t_{20}-t_{17})/\varepsilon=D/(10^6\cdot 2S)$. Bei den unveränderten Stammspalten kürzen sich die gleichen Kopplungen. Ein Gewicht j erhält den Koeffizienten

$$
\mathbf 1_{j=18}(u_{18}-t_{17})-d c_{20,j}.
$$

Dies folgt aus $c_{20,18}-c_{17,18}=\varepsilon$. Die Differenz der Sollwerte geteilt durch $\varepsilon$ ist $2S d$. Für jede neue Endspalte mit $a_{17}=a_{20}$ erscheint $-d a_{20}$. Bei ungleichen Beiträgen ist genau einer der beiden Orte im Ideal, wie der Prüfer für jede Spalte feststellt. Für diesen Ort j schreibe $t_{\rm Ende}=t_j+\varepsilon x$ mit $x\ge0$. Die Differenzzeile hat Steigung $a_{20}-a_{17}$ und keinen konstanten Term. Alle anderen Zeilen haben Steigung $\varepsilon a_i$. Für symmetrische Spalten wird die Endzeit ab einer sicheren unteren Schranke gemessen. Ein leeres Ideal trägt identisch null bei.

**Störungen.** Die durch den Wurzelwechsel nötige Korrektur ist die Änderung der Stammreaktionen bei den alten Gewichten. Jede Zeitänderung wird mit der zugehörigen linearen Kombination von Gewichten multipliziert. Der Prüfer fasst hierzu erst die gemeinsamen Polynome zusammen und addiert die Fehler der Referenzfelder. Bei beweglichen Zeilenmultiplikatoren kommen deren Intervallradien mal absolute Gewichtsschranken hinzu. Für die restlichen Zeitfehler kostet eine Kante höchstens $|c_{ij}|(\delta_i+\delta_j)$ vor Skalierung, da $w_j<1$. Die Enden kosten zusätzlich $16w_*\delta_i$, die Quelle an 3 kostet $S\delta_3$. In der normierten Differenzzeile genügt $\delta_{18}$. Die zugelassene Abweichung bei 19 wird mit dem Betrag der betreffenden Gewichtsspalte multipliziert. Abschliessend wird die Resttoleranz addiert. Alle Beiträge bleiben auch bei verschieden grossen Endzeiten gültig.

## 3. Ausschluss über drei verbleibende Gleichungen

In der Schreibweise $A z+f=0$ enthält A alle freien Stammspalten. Ergänze drei ausgewählte Einheitsvektoren E zu $B=[A,E]$. Die letzten drei Zeilen Y von $B^{-1}$ müssen $Yf=0$ erfüllen. Für den Zweig mit umgeschaltetem 18 verwenden wir zusätzlich die Positivität der Gewichte bei 4, 5, 14 und 16. Die entsprechenden Zeilen y der Inversen erfüllen $yf=-2\Delta w_i/w_*<2w_i^*/w_*$. Die Matrix enthält die unsichere Spalte bei 7 vollständig. Der Prüfer bildet einen rationalen Näherungswert V und schliesst $R=I-VB$ ein. Es gilt $\|R\|_\infty<1/2$. Die drei rechten Spalten von R sind exakt null. Die ersten zwei Terme von $B^{-1}=V+RV+R^2 B^{-1}$ werden direkt eingeschlossen, der Rest über komponentenweise Beträge und die Normschranke. Die Hilfsroutine **kern** prüft diese Bedingungen für jede Wurzelkombination.

Bei einem Ideal gleich der strikten Vergangenheit von 8, 9 oder 10 ist die ganze Endspalte eine Linearkombination der beiden zugehörigen freien Stammspalten. Die ausgewählten Positivitätszeilen betreffen andere Orte. In der Projektion ist ihr Beitrag deshalb null.

Für jedes Paar ergeben sich mit $x,y\ge0$ und $0\le z\le1$ die Bedingungen

$$
x U+y V'+(1-z)B_0+z B_1=0
$$

in den ersten drei projizierten Zeilen. Die weiteren Zeilen verlangen nach Abzug der Positivitätsgrenze nur ein nichtpositives Ergebnis. $B_0,B_1$ entsprechen den Intervallenden der alten Endzeit. Weil die vier Faktoren nichtnegativ sind, muss in jeder Gleichungszeile die untere Intervallsumme nichtpositiv und die obere nichtnegativ sein. Das liefert gewöhnliche lineare Ungleichungen, die **impossible** durch Elimination von x und y und anschliessenden Intervallschnitt für z prüft. Alle nach aussen gerundeten Grenzen werden hier als ganze Zahlen in Einheiten von $10^{-26}$ verwendet.

## 4. Sieben Nachprüfungen und Existenz

| Stamm | Paare | nach Kinderabdeckung | Nachprüfung im Referenzzweig | Nachprüfung je anderem Zweig | mögliche Eltern je Ende |
| --- | ---: | ---: | ---: | ---: | --- |
| N25 | 102 378 | 7 983 | 4 | 0 | 23 |
| N26 | 119 316 | 8 955 | 3 | 0 | 11, 13, 23, 24 |

Im Referenzzweig wird das Sollpaar gesondert behandelt. Für die sieben übrigen Paare nimmt **scharf** beide Endzeitspalten in die Matrix auf und ergänzt eine einzige Hilfsspalte. Ihre Koordinate müsste null sein. Für eine Näherung z und eine rationale Vorbedingung V wird die strikte Einschliessung
$|V(b-Bz)|+|I-VB|u<u$ mit $u>0$ geprüft. Sie ergibt Kontraktion in der gewichteten Maximumsnorm und eine eindeutige Lösung in der eingeschlossenen Box. Beide Grenzen der alten Endzeit werden einzeln geprüft. Für jede feste Matrix ist die Lösung affin in dieser Zeit. Die Intervallhülle erfasst somit auch alle Zwischenwerte. Die Hilfskoordinate ist in allen sieben Fällen grösser als $2{,}49\cdot10^{-7}$. Die Werte sind [protokolliert](Lauf.txt). Sie betreffen eine Hilfsvariable und sind kein universeller physikalischer Abstand.

Bei der doppelten Referenz ergibt die Wahl zweier alter Endzeiten sofort eine Lösung. Beide Endspalten wirken dann gleich und die Summe der Beiträge ist der alte Endbeitrag. Bei exakter Stationarität und exakt gebundenen Feldern verschwinden sämtliche Störterme. Die Projektion der gemeinsamen Steigung ist von null getrennt. Daher gilt zwingend $(t_A+t_B)/2=T$. Weil A vollen Spaltenrang hat, verschwinden auch alle übrigen Stammänderungen. Die Produktkoordinaten bestimmen bei positiven Gewichten die offenen Uhren eindeutig. Für die erweiterte numerische Prüfung liefert eine weitere Projektionszeile den Fehler $|(t_A+t_B)/2-T|<5\cdot10^{-11}$. Ein Wert für die Differenz beider Endzeiten folgt aus diesem Argument nicht.
