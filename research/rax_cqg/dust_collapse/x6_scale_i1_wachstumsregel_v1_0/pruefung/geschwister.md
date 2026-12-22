# I1.6 · Können die drei Geschwister aus derselben Vergangenheit ihr Gewicht bestimmen?

**Ergebnis.** Die offenen stationären Gleichungen verlangen immer $w_4=w_5$. Für $D=1941$ sind alle 15 Kombinationen aus Modus und Endverknüpfung zulässig. Bei jeder ist $|w_4-w_6|>0{,}00306$. Eine deterministische, umbenennungskovariante Einzelregel mit ausschliesslich den gemeinsamen Vergangenheitsdaten kann darum keine dieser 15 Präparationen exakt erzeugen. In L bei N26 gibt es eng begrenzte Ausnahmen für andere D. Sie erlauben keine solche Regel für das ganze Präparationsintervall.

## 1. Voraussetzungen und Symmetrie

Wir übernehmen I1.5 mit $S=2^{21}$, $K=2S$, Reihe H, $k=32$, $w_T=2^{-20}$, $|a|\le1{,}5\cdot10^{-9}$ und $|W-2049|\le0{,}01$. Die Modi L, B und U haben für $D=10^6 d$ der Reihe nach die Intervalle $[1938{,}81,1948{,}07]$, $[1901,2050]$ und $[1940{,}9995,1941{,}002]$. In N25 betrachten wir die Grundform, in N26 die Grundform und die Zusätze 13, 11 oder beide zum letzten Ereignis. Von diesen 15 Kombinationen sind zwölf durchgehend und drei bedingt zulässig. Die übrigen 48 Kombinationen der Klasse I1.5 wurden dort ausgeschlossen.

In jeder dieser Ordnungen bilden 4, 5 und 6 die gesamte Gruppe mit strikter Vergangenheit $\{0,1,2,3\}$. Ihre einzigen direkten Vorgänger sind jeweils 3. Die Kopplungen von 0, 1, 2, 3 lauten für alle drei $(-8,16,-9,1)$. Bei gemeinsamer Kandidatenzeit u ergibt sich

$$
F(u)=19-8u^2+16(u-1)^2-9(u-t_2)^2+(u-t_3)^2,
\qquad
F'(u)=2G,\quad G=-16+9t_2-t_3.
$$

Der quadratische Term verschwindet. Es gilt $1{,}1665<-G<1{,}1666$. Die drei vorgeschriebenen Nullstellen sind somit dieselbe Zeit, $t_4=t_5=t_6$. Diese Aussage vergleicht Geschwister **innerhalb einer Lösung**. Zwischen verschiedenen Endverknüpfungen darf sich $t_3$ ändern.

Alle sechs Permutationen der Geschwister erhalten die Ordnung und die Kopplungen auf dem Teilbereich bis einschliesslich 4, 5 und 6. Die Vergangenheitsdaten, die eingehenden Kopplungen und die jeweilige Eigenzeit sind identisch. Eine deterministische Regel, die unter Isomorphismen dieser Eingaben gleich bleibt, muss dreimal dasselbe Gewicht liefern. Das gilt auch für eine deterministische gemeinsame Ausgabe, die bei jeder solchen Permutation entsprechend mitvertauscht werden soll. Ein gemeinsames Zufallssignal mit identischem Wert an allen drei Orten hilft einer solchen Einzelregel nicht. Ein individueller Ausgangsport oder eine unterschiedliche Reihenfolge der Verarbeitung wäre bereits Zusatzinformation.

Die **eingehenden Flusswerte** $f_{ij}=c_{ij}w_j(t_j-t_i)$ gehören nicht zu den hier gleichgesetzten Eingaben. Sie enthalten schon das gesuchte Gewicht. Würde man sie als Geburtsdaten vorgeben, wäre die benötigte Unterscheidung bereits eingeführt.

## 2. Wozu die Stationarität zwingt

Da 4 und 5 auch in der vollständigen Ordnung mit denselben Kopplungen zu denselben Zielen beitragen, stimmen ihre ausgehenden Summen exakt überein. Die Differenz von $J_4=0$ und $J_5=0$ liefert $G(w_4-w_5)=0$. Daher gilt $w_4=w_5$ unabhängig von den Näherungsfehlern. Für 6 sind die ausgehenden Beiträge anders. Schreibe $f=w_4-w_6$ und $z=t_4$. Die Differenz der Zeilen 4 und 6 ergibt

$$
G f = w_{11}(t_{11}-z)-10 w_{12}(t_{12}-z)-24 w_{14}(t_{14}-z)
 +8w_7(t_7-z)+(c_{4T}-c_{6T})w_T(t_T-z).
$$

Der Vergleich mit den vollständigen stationären Lösungen ergibt folgende strikte Schranken auf den jeweils zulässigen Teilen der Intervalle.

| Modus | N25, Grundform | N26, alle vier Endformen |
| --- | --- | --- |
| L | $f<-0{,}01246$ | Je eine Nullstelle bei festem a und W |
| B | $f<-0{,}00189$ | $f>0{,}03071$ |
| U | $f<-0{,}06154$ | $f>0{,}00302$ |

Bei $D=1941$ ergibt die gesonderte Auswertung über sämtliche zulässigen a und W sogar $(2N-51)f>0{,}00306$ in jeder der 15 Kombinationen.

## 3. Die vier Ausnahmen in L bei N26

Für jedes feste a und W gilt auf jedem der vier algebraischen Lösungsäste

$$
0{,}0070498<\partial_D f<0{,}0070503.
$$

Die folgende Tabelle nennt für jede Endform zwei offene Einschliessungen der jeweils einzigen Nullstelle. Dort stimmen alle drei Gewichte überein. Unterhalb der Nullstelle ist $w_6>w_4$, oberhalb ist $w_6<w_4$.

| Zusatz zu T | D für beliebige feste a und W | D bei a = 0 und W = 2049 |
| --- | --- | --- |
| Keiner | 1940,5367 bis 1940,5378 | 1940,53724084 bis 1940,53724086 |
| 13 | 1940,5367 bis 1940,5378 | 1940,53725588 bis 1940,53725590 |
| 11 | 1940,5473 bis 1940,5486 | 1940,54788743 bis 1940,54788745 |
| 11 und 13 | 1940,5641 bis 1940,5656 | 1940,56473188 bis 1940,56473190 |

Die Variante nur mit 13 ist in L bedingt zulässig. Alle Bedingungen werden deshalb zusätzlich auf $1940\le D\le1941$ geprüft. Dieses Intervall enthält sämtliche Nullstellen. Die übrigen drei N26-Varianten sind in L durchgehend zulässig.

Die ersten beiden Hüllen überlappen. Bei gleichen Eingaben gilt jedoch stets

$$
1{,}04\cdot10^{-7}< f_{\varnothing}-f_{\{13\}} < 1{,}13\cdot10^{-7}.
$$

Am Nullpunkt der Grundform ist das andere f somit noch negativ. Der Mittelwertsatz mit den Ableitungsschranken liefert $0{,}000014<D_{\{13\}}-D_{\varnothing}<0{,}000017$. Die vier Stellen sind also streng getrennt. Für festes a und W kann auch eine freie Auswahl unter den vier Endformen nur an vier einzelnen D-Werten Gleichheit erzielen. Selbst eine von D abhängige Anpassung von a und W bliebe auf die drei angegebenen Fenster mit zusammen 0,0039 D-Einheiten beschränkt. Die Rechnung beansprucht keine Erreichbarkeit jedes Werts in diesen Fenstern.

## 4. Minimale Unterscheidung und Fehler

Für $f\ne0$ müssen zwei Rollen unterschieden werden, die Zweiergruppe und der einzelne Ort. Sind die beiden Zahlen gegeben, reicht ein binäres Rollenmerkmal je Geschwister zur Zuordnung. Die vollständige Ordnung liefert eine umbenennungsinvariante Beschreibung. Genau 4 und 5 haben einen direkten Nachfolger, dessen direkte Eltern genau zwei Mitglieder der Geschwistergruppe enthalten. Dieser Nachfolger ist 11. Bei 6 hat der entsprechende Nachfolger 12 die direkten Eltern 6 und 11. Selbst die Anzahl direkter Nachfolger und die Liste ihrer Elternzahlen stimmen bei allen Geschwistern überein. Die entscheidende gemeinsame Elternschaft ist eine Information über die spätere Verknüpfung.

An drei bereits unterscheidbaren Plätzen hat die Wahl des einzelnen Orts drei Möglichkeiten. Eine gemeinsame Nachricht, die jede dieser Zuordnungen benennen soll, benötigt daher drei Symbole oder zwei Bits fester Länge. Bei unbenannten Ereignissen kann eine solche Zuordnung durch eine mit dem weiteren Wachstum gekoppelte Zufallswahl entstehen. Ein entsprechendes Wachstumsgesetz ist hier weder vorausgesetzt noch hergeleitet. Die minimale Rollenzahl betrifft ausschliesslich die Zuordnung der zwei Gewichte und erklärt nicht deren Zahlenwerte.

Für einen gemeinsamen Schätzwert c gilt

$$
\min_c\max(|c-w_4|,|c-w_6|)=|f|/2.
$$

Die Dreiecksungleichung gibt die Untergrenze und der Mittelpunkt erreicht sie bei bekannten Zielwerten. Muss die Summe der drei Gewichte erhalten bleiben, ist $c=(2w_4+w_6)/3$ erzwungen und der maximale absolute Fehler beträgt $2|f|/3$. Bei $D=1941$ folgen die strikten Untergrenzen 0,00153 bzw. 0,00204. Über den ganzen Versuchsraum verhindert die Gleichheit in Abschnitt 3 jede gleichmässig positive Untergrenze.

## 5. Nachrechnung

Im entpackten Archiv mit Python 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -IBS geschwister.py
~~~

[geschwister.py](geschwister.py) baut die 15 Boxen aus `ref/boxen.py` neu auf und prüft die Symmetrien, die letzte Kopplungsspalte und die Vorzeichen durch rationale Ungleichungen. Die in I1.5 bewiesene globale Aussage verwendet `ref/sekanten.py`. Jede zulässige Lösung stimmt mit dem algebraischen Kandidaten überein. Die Zeithüllen dieser Kandidaten werden beim Aufbau erneut kontrolliert. An den drei bedingt zulässigen Kombinationen werden die Positivität und die Zeitordnung bei $D=1941$ zusätzlich direkt getestet. Für Ausgangszeiten wird erst mit den geprüften positiven Gewichten multipliziert.

Für den normierten Parameter $u=(2D-l-h)/(h-l)$ des L-Intervalls $[l,h]$ ist f die Summe eines affinen Terms und der Differenz zweier Korrekturen. Die Ableitungen der Korrekturen folgen aus der differenzierten Fixpunktgleichung mit der rationalen Einschliessung aus `ref/ref/nachweis.py`. Nach der Addition der affinen Steigung wird mit $2/(h-l)$ multipliziert. Entgegengesetzte Vorzeichen an den Grenzen jeder Hülle und die strikt positive Ableitung sichern Existenz und Eindeutigkeit der Nullstelle. Im engeren Referenzschnitt werden die beiden Vorzeichen mit dem vollständigen Residuum und der Kontraktionsschranke eingeschlossen.

Der enge Vergleich der Grundform mit dem Zusatz 13 folgt dem Verfahren aus `ref/differenzen.md`, Abschnitt 4. Die Lösung der Grundform wird in die Koordinaten des anderen Systems umgerechnet. Wegen des höchsten Polynomgrads zwei ist die Differenz der Lösungen exakt durch $v=Mv+B$ beschrieben. M ist die Ableitung der zweiten Fixpunktabbildung in der Streckenmitte und B die vorbedingte Differenz der vier geänderten Gleichungszeilen. Für einen affinen Vorschlag g prüft das Programm komponentenweise $|Mg+B-g|+|M|R<R$ mit positiven Radien R. Dies schliesst v zwischen $g-R$ und $g+R$ ein. Die gemeinsame Abhängigkeit von D bleibt bis zur Subtraktion der Komponenten für 4 und 6 erhalten.
