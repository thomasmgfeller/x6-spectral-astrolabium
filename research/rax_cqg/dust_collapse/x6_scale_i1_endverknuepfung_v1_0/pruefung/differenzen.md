# I1.5 · Beweis der Intervalle und der Fallunterscheidung

Die Nummern 0, 1, 2, 3 in den Differenzzeilen von Lauf.txt bezeichnen in dieser Reihenfolge die N26-Grundform, den Zusatz 11, den Zusatz 11 und 13 und den Zusatz 13. Die Parameter sind bei jedem Vergleich identisch. Bei einer bedingt zulässigen Ordnung wird die algebraische Lösung auf dem gesamten Parameterquader berechnet. Eine Aussage zu zwei zulässigen Zuständen gilt nur im Schnitt ihrer Zulässigkeitsbereiche.

## 1. Was sich ändert

Die Menge der Vorgänger von T muss nach unten abgeschlossen sein. Die Routine ordnung.py betrachtet jede Teilmenge der bisher fehlenden Vorgänger, bildet die Vereinigung mit den bisherigen Vorgängern und prüft diese Bedingung. Jeder Vorgänger i von T erhält den Koeffizienten aus der Folge 1, −9, 16, −8, 0, wobei alle Intervallgrössen ab vier den letzten Eintrag verwenden. Keine der sechs festen Sonderkorrekturen endet an T. Die Kontrolle in endtest.py vergleicht diese Spalte mit dem gesonderten Aufbau in sekanten.py.

Wenn kein Koeffizient aus dem Ideal bis 19 geändert wird, betreffen die Differenzen nur die Reaktionszeilen mit Index 4, 5, 6, 11, 12, 13, 14 oder 18. Für jeden geänderten Koeffizienten wird zur alten Zeile genau der Term

$$
\Delta c_{iT}\,w_T(t_T-t_i)
$$

addiert. Die Endzeilen $F_T$ und $J_T$ sind offen. Die übrigen Gleichungen bleiben wie in ref/feld.py. Für $i=8,9,10$ ist $X_i=w_it_i$ eine Koordinate. Diese Ereignisse haben nur ausgehende Relationen zu anderen offenen Ausgängen, soweit es solche Relationen gibt. Die Zeilen für die freien Unbekannten enthalten keine Division durch die Ausgangsgewichte.

## 2. Einschliessung eines algebraischen Kandidaten

Die normierten Parameter $\lambda=(\lambda_D,\lambda_a,\lambda_W)$ durchlaufen den Würfel $[-1,1]^3$. Für das jeweilige Modusintervall $[l,h]$ gilt $D=(l+h+(h-l)\lambda_D)/2$, $a=1{,}5\cdot10^{-9}\lambda_a$ und $W=2049+0{,}01\lambda_W$.

Das quadratische System in den 33 bzw. 35 freien Variablen wird in boxen.py zweimal zentriert. Zwei berechnete Näherungen der Grundform an den D-Endpunkten bei $a=0,W=2049$ bestimmen einen affinen Ursprung. Für die neue Ordnung wird dieser um eine Näherung der Korrektur im Zentrum verschoben. Die Vollständigkeit des Nachweises hängt allein von den nachfolgenden rationalen Ungleichungen ab.

Seien $z(\lambda)$ der endgültige Ursprung relativ zur gemeinsamen Basis und $v$ die Korrektur. Das in diesen Koordinaten geschriebene Gleichungssystem sei $H(v,\lambda)=0$. Es wird eine quadratische Abbildung $\Phi(v)=v-PH(v,\lambda)$ gebildet. Der rationale Vorfaktor $P$ approximiert die Inverse der linearen Koeffizientenmatrix. Für vorgeschlagene Radien $r_i>0$ summiert bounds in ref/old/i13/arithmetik.py die Absolutbeträge der Koeffizienten mit den jeweiligen Radien der Variablen als Faktoren. Die Parameter haben Radius eins. Die Summen $A_i,B_i,C_i$ sind nach Grad 0, 1 und 2 in den Korrekturen getrennt. Geprüft werden

$$
m=\max_i\frac{A_i+B_i+C_i}{r_i}<0{,}801,\qquad
q=\max_i\frac{B_i+2C_i}{r_i}<0{,}057.
$$

Damit bildet $\Phi$ die Box in ihr Inneres ab und kontrahiert in der Norm $\max_i|v_i|/r_i$. Für jedes feste $\lambda$ existiert ein eindeutiger Fixpunkt in dieser Box. Da $I-D_v\Phi=P D_vH$ invertierbar ist und beide Faktoren quadratisch sind, ist auch $P$ invertierbar. Der Fixpunkt löst also das ursprüngliche System. Die Gleitkommarechnung liefert nur Vorschläge für Radien. Alle obigen Tests erfolgen mit Brüchen.

Die Zusatzbedingungen für den Vergleich mit einer beliebigen zulässigen Lösung werden durch stern geprüft. Der [Sekantenbeweis](sekanten.md) schliesst weitere zulässige Lösungen ausserhalb der Box aus. Ein negatives $w_{10}$ schliesst bereits die Zulässigkeit aus. Ist hingegen $X_{10}w_8-X_8w_{10}<0$, so kann kein Zustand zugleich positive Gewichte und $t_8<t_{10}$ haben. Das genügt auch dann, wenn die Vorzeichen der einzelnen Gewichte vorab unbekannt sind.

## 3. Drei Schwellen

In den drei offenen Fällen bleiben nach direkter Prüfung der übrigen Bedingungen nur die folgenden strikten Ungleichungen.

| Modus | Zusatz | letzte Bedingung | Schranke für die Ableitung nach D |
| --- | --- | --- | --- |
| L | 13 | $f=X_9w_8-X_8w_9>0$ | $(-2{,}78,-2{,}31)\cdot10^{-6}$ |
| B | 13 | $f=X_9w_8-X_8w_9>0$ | $(3{,}59,3{,}79)\cdot10^{-7}$ |
| U | 11 | $f=w_{10}>0$ | $(0{,}77169,0{,}77171)$ |

In L und B folgt $t_8<t_{10}$ aus $t_8<t_9<t_{10}$. In U werden die kreuzmultiplizierten Zeitbedingungen ohne Division geprüft. Die Schwelle selbst ist in allen drei Fällen ausgeschlossen.

Die Korrektur ist wegen der invertierbaren Ableitung von $v-\Phi$ lokal glatt. Die Ableitung $u=\partial v/\partial\lambda_D$ erfüllt

$$u=(D_v\Phi)u+\partial_{\lambda_D}\Phi.$$

Die Funktion tangente aus ref/nachweis.py schliesst $u$ um einen konstanten Vektor ein. Das Verfahren mit einer positiven Fehlerschranke ist in Abschnitt 4 beschrieben. Für die totale Ableitung von $f$ setzt schwellen.py den Mittelpunkt des resultierenden Intervalls in $\partial_{\lambda_D} f+(D_vf)u$ ein, addiert den Beitrag der Intervallradien betragsweise und multipliziert mit $2/(h-l)$. Die Parameterabhängigkeit des Ursprungs ist bereits in $f$ enthalten.

An den beiden Grenzen der im Bericht angegebenen Schwellenintervalle haben die Testfunktionen entgegengesetzte strikte Vorzeichen, einheitlich für alle $a,W$. Die Ableitung ändert ihr Vorzeichen nicht. Für jedes feste $a,W$ gibt es daher genau eine Nullstelle pro Fall. Zusätzlich wird $f(1941)>0$ über alle $a,W$ nachgewiesen. Die 34 Halbierungsschritte bei $a=0,W=2049$ verwenden jeweils ein einschliessendes Restintervall und entscheiden nur bei eindeutigem Vorzeichen.

## 4. Kleine Differenzen bei gemeinsamem Eingang

Zwei unabhängig ausgewertete Werteintervalle würden die gemeinsame Eingabe verlieren. Deshalb berechnet vergleich.py die Differenz unmittelbar. In den Koordinaten der neuen Ordnung 1 hat die Lösung der alten Ordnung 0 den Wert $p=v_0+z_0-z_1$. Die gesuchte Differenz lautet $\delta=v_1-p$. Für die neue Abbildung $\Phi_1$ gelten exakt

$$
B=-P_1[H_1(p,\lambda)-H_0(v_0,\lambda)],\qquad
M=D_v\Phi_1((p+v_1)/2),\qquad
\delta=M\delta+B.
$$

Denn $H_0(v_0,\lambda)=0$ und $\Phi_1(p)-p=B$. Für eine quadratische Abbildung ist der Differenzenoperator auf einer Strecke genau die Ableitung in deren Mitte. Dieser Schritt enthält keine Taylor-Näherung. Um die benötigten Spalten von $-P_1$ zu erhalten, versieht der Code die geänderten Zeilen mit eigenen formalen Konstanten. Nach deren Entfernung wird die ursprüngliche Abbildung koeffizientenweise wiedererkannt.

Als Vorschlag $g$ dienen der konstante und der in $\lambda_D$ lineare Anteil von $B$. Gemeinsame Parametersymbole bleiben bis nach dem Zusammenfassen erhalten. Die beiden Korrekturen haben getrennte Boxen. Auf ihrem Produkt berechnen wir komponentenweise $E\ge|M|$ und $d\ge|Mg+B-g|$. Mit aufgerundeten Einträgen von $E$ im Raster $10^{-75}$ wird ein positiver Vektor $R$ gesucht. Entscheidend ist die abschliessende rationale Prüfung

$$d+ER<R.$$

Wäre $c=\max_i|\delta_i-g_i|/R_i\ge1$, so ergäbe sich $|\delta-g|\le d+cER\le c(d+ER)<cR$, ein Widerspruch in einer maximierenden Zeile. Damit liegt $\delta$ strikt zwischen $g-R$ und $g+R$. Das Verfahren für die Tangente nutzt dasselbe Argument mit einer anderen rechten Seite.

Für alle sechs Paare pro Modus prüft der Code die Grenzen aus ZIELE für $10^9\Delta x$ und $10^9\Delta y$. Die lokale Dreiecksmatrix aus transfer.py liefert $\Delta R_{16}=-A\Delta x-\ell\Delta y$ und $\Delta R_{19}=-B_{19}\Delta y$ mit positiven Koeffizienten, wobei $B_{19}$ hier die lokale Konstante bezeichnet. Auch die Änderung von $t_3$ wird separat von null getrennt. Die zwölf direkten Kontrollen in messung.py zählen alle Intervalle neu aus, prüfen die ursprünglichen Gleichungen bis auf ein rational begrenztes Residuum unter $10^{-39}$ und vergleichen beide Flusssummen mit der lokalen Rechnung.

## 5. Informationsbedarf

Für die vier bei $D=1941$ zulässigen Fälle haben alle sechs Paare einen positiven Abstand in x. Eine eindeutige Auswahl bei gleicher übriger Eingabe benötigt vier unterscheidbare Nachrichten, also mindestens zwei Bit bei fester Länge. Zwei Bit reichen zur Benennung der Ordnung, wenn das vollständige stationäre Lösungsverfahren verfügbar ist.

Für absolute Fehler strikt unter $e_x=2{,}2\cdot10^{-9}$ und $e_y=5{,}3\cdot10^{-11}$ verlangt eine gemeinsame Schätzung Abstände strikt unter $2e_x$ und $2e_y$. Die Variante nur mit 13 ist schon in x von jeder der drei anderen um mehr als $2e_x$ getrennt. Für die übrigen drei genügt der Grundwert in beiden Koordinaten. Somit ist ein Bit über die Endwahl notwendig und hinreichend, wenn die übrigen Daten bekannt sind. Bei einer erst später freien Wahl ist eine solche frühe Nachricht eine zusätzliche Voraussetzung. Die Rechnung begründet keinen Mechanismus, der sie überträgt.
