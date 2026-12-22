# I1.9 · Drei Reaktionssummen bestimmen die Rolle von 13

Im Stamm N25 genügt die Bilanz bei 6, 21 und 23, um 13 aus beiden Endvergangenheiten auszuschliessen. In N26 erzwingen die Bilanzen bei 13, 11 und 21 die direkten Verknüpfungen von 13 zu beiden Enden. Die Aussagen gelten bei ausreichend kleinen Änderungen dieser drei Summen und ihrer relativen Uhren. Beide Endzeiten dürfen unabhängig variieren. Es gibt keine Mindestwartezeit über die strikte Zeitordnung hinaus.

Die Erhaltung der Summen ist eine **zusätzliche Bedingung**. Sie lässt sich am vollständigen Stamm vor dem Einsetzen der Enden auswerten. Dabei braucht man auch spätere Stammereignisse und gegebenenfalls offene Randdaten. Daraus ergibt sich keine Entscheidung, die bereits bei der Geburt von 15 verfügbar wäre.

## Welche Daten verglichen werden

Wir verwenden den [Stamm und die Referenz von I1.8](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/starre.md) mit denselben Eingaben. Der alte Ausgang T mit Gewicht $w_*=2^{-20}$, Zeit $t_*$ und Vergangenheit $P_*$ wird entfernt. Der verbleibende Stamm H umfasst auch 8, 9 und 10. Alte Zeiten heissen $t_i$, neue $t'_i$. Am jeweiligen Stamm berechnen wir die folgenden Grössen nach den [Modellgleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/p3_anfangsreaktionen_v0_1/pruefung/Nachweis.md) mit allen dortigen Sonderkorrekturen.

$$
L_i=\frac{1}{w_*}\left(
\sum_{j\in H,\ i\prec j} c_{ij}w_j(t_j-t_i)
-w_i\sum_{j\in H,\ j\prec i}c_{ji}(t_i-t_j)-J_i^{\rm soll}
\right).
$$

Alle ausgewählten Sollwerte sind null. In N26 gehen die offenen Orte 8, 9 und 10 bei 13 mit den Koeffizienten $(16,-8,0)$ und bei 11 mit $(-8,0,0)$ ein. Bei 21 und bei allen drei N25-Zeilen verschwinden diese Beiträge. In $L_i$ kommt kein Endereignis vor. Auch eine Ableitung der Reaktion wird nirgends vorgegeben.

Für das jeweilige Tripel S aus der Tabelle seien

$$
E=\max_{i\in S}|L'_i-L_i|,\qquad
D=\max_{i,j\in S}|(t'_i-t'_j)-(t_i-t_j)|.
$$

Zwei unabhängige Uhrendifferenzen liefern alle drei Differenzen. Hier bezeichnet D ausschliesslich diese Fehlergrösse. Die neuen maximalen, unvergleichbaren Ausgänge A und B haben Gewichtsanteile $\lambda,\mu>0$ mit Summe eins und $p=\min(\lambda,\mu)$. Für die ausgewählten vollständigen Reaktionen sei R eine obere Schranke des absoluten Restbetrags je Reaktion in jeder der beiden Ordnungen.

**Hinreichende Bedingung**

$$
E+16D+\frac{2R}{w_*}<pK.
$$

| Stamm | S | K aus den alten Uhren | Sichere Untergrenze | Folgerung |
|---|---|---|---:|---|
| N25 | 6, 21, 23 | $9(t_{23}-t_{21})/10$ | 1,10299 | Beide mit 23 direkt, beide ohne 13 auch indirekt |
| N26 | 13, 11, 21 | $(t_{13}-t_{11})/2$ | 0,03936 | Beide mit 13 und 11 direkt, wenigstens einer mit 23 und 24 gemeinsam |

Bei $R=7\cdot10^{-21}$ ist $2R/w_*=1{,}4680064\cdot10^{-14}$. Bei exakter Erhaltung und exakten Gleichungen genügt jeder positive Anteil. Eine Lösung erhält man durch Teilung des alten Endgewichts bei gleicher alter Endzeit und gleichem Ideal $P_*$. Die Bedingung prüft nur die angegebenen Zeilen. Weitere Feldgleichungen können die Zahl der möglichen Ideale weiter einschränken.

## Trennung aller konkurrierenden Paare

Für jede nach unten abgeschlossene Menge P in H sei $a_i(P)=0$ ausserhalb von P. Innerhalb von P ist $a_i(P)$ der Eintrag mit Index $\min(4,|\{j\in P:i\prec j\}|)$ ab null in $(1,-9,16,-8,0)$. Insbesondere bedeutet 1 eine direkte Verknüpfung. Wir beschränken die Spalten auf S und schreiben $a=a(P)$, $c=a(Q)$ für die beiden Kandidaten sowie $b=a(P_*)$. Die alten Spalten sind $(-9,-9,1)$ und $(1,1,16)$.

Der Unterschied der normierten Endbeiträge bei beliebigen zulässigen Zeiten $u,v$ lautet

$$
e_i=\lambda a_i(u-t'_i)+\mu c_i(v-t'_i)-b_i(t_*-t_i).
$$

Subtraktion der vollständigen Reaktionen liefert $\|e\|_\infty\le E+2R/w_*$. Für jedes Paar ausserhalb der unten beschriebenen Restmenge zeigen wir

$$
\|e\|_\infty+16D\ge pK.
$$

Als Hilfsort $h=h(P)$ dient ein Ereignis aus $S\cap P$ mit grösster alter Uhr. Bei leerem Schnitt ist $a=0$ und die Wahl von h bedeutungslos. Definiere

$$
U_i(P)=a_i(t_h-t_i)-b_i(t_*-t_i),\qquad
\xi_i(P)=a_i[(t'_h-t'_i)-(t_h-t_i)].
$$

Dann trägt P zu e den Vektor $\lambda[a(u-t'_h)+U(P)+\xi(P)]$ bei. Für Q gilt dieselbe Zerlegung. Wegen $h\in P$ ist der Zeitfaktor vor a positiv, sofern a nicht verschwindet. Eine unveränderte Reihenfolge der neuen Uhren innerhalb von S ist entbehrlich. Es gilt $\|\xi(P)\|_\infty\le16D$.

Für jedes auszuschliessende Paar findet [lokal.py](lokal.py) einen ganzzahligen Vektor $y\ne0$ mit

$$
y\cdot a,\quad y\cdot c,\quad y\cdot U(P),\quad y\cdot U(Q)\ \ge 0,
\qquad y\cdot[U(P)+U(Q)]\ge K\|y\|_1.
$$

Daraus folgt $\|y\|_1\|e\|_\infty\ge y\cdot e\ge(pK-16D)\|y\|_1$. Der Prüfer probiert die Kreuzprodukte von je zwei Vektoren aus a, c, b und den drei Koordinatenvektoren mit beiden Vorzeichen. Entscheidend ist der gefundene Zeuge für jedes ausgeschlossene Paar. Alle linearen Formen werden vor dem Einsetzen der rationalen [Zeithüllen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/099c00ea9983f2e765fc2cb3bee3e5f02e082606/research/rax_cqg/dust_collapse/x6_scale_i1_endentscheidung_v1_0/pruefung/starre.py) symbolisch zusammengefasst. Das deckt den Eingabebereich von I1.8 für die gespeicherten Polynome und für die separat betrachtete exakte Referenz ab.

Ideale mit gleichem Paar $(a,h)$ geben denselben Nachweis. Die folgende Zählung erlaubt gleiche Ideale und identifiziert nur den Tausch von A und B.

| Stamm | Ideale | Klassen | Getrennte Klassenpaare | Alle Paare | Ausgeschlossen | Verbleibend |
|---|---:|---:|---:|---:|---:|---:|
| N25 | 452 | 15 | 119 von 120 | 102 378 | 102 368 | 10 |
| N26 | 488 | 37 | 699 von 703 | 119 316 | 119 253 | 63 |

In N25 bleiben für jeden Ausgang genau $P_*$ und seine Ergänzungen um 11, 18 oder beide. Die zehn Paare reproduzieren bei alten Stammuhren und $u=v=t_*$ die drei alten Endbeiträge exakt.

In N26 bleiben bei jedem Ausgang 13 und 11 direkt. Wenigstens ein Ausgang A hat $a_{21}=16$. Von den 32 Idealen mit 13 und 11 direkt haben 24, 2, 4 und 2 in Zeile 21 die Koeffizienten 0, 1, $-9$ bzw. 16. Bei alten Stammuhren und $e=0$ folgt aus Zeile 13 die Gleichung $\lambda u+\mu v=t_*$. Zeile 21 ergibt damit $(c_{21}-16)(v-t_{21})=0$. Ist 21 bei B enthalten, muss $c_{21}=16$ sein. Andernfalls ist $v=t_{21}$ zulässig, da alle Vorgänger von B früher liegen. Die passende Zeit von A folgt aus der Mittelwertgleichung. Genau $3+2\cdot24=51$ Paare treffen die drei Endbeiträge in diesem Fall. Diese Zählung besagt nichts über die Erfüllung der übrigen Zeilen.

## Schärfe und minimale Zeilenzahl

Die Konstanten K sind scharf für die drei ausgewählten Endbeiträge bei unveränderten Stammuhren. Schreibe $I_j$ für j samt seiner Vergangenheit.

* In N25 wähle $P=P_*$, $Q=I_{13}$, $\mu=p$, $v=t_{23}-K$ und $u=(t_*-pv)/(1-p)$. Es gilt $v>t_{21}>t_{13}$ und $e=(0,pK,pK)$.
* In N26 wähle $P=P_*\setminus\{11,13\}$, $Q=I_{11}\cup I_{13}$, $\lambda=p$, $r=(t_{13}+t_{11})/2$, $u=t_{21}+(t_*-t_{21})/p$ und $v=r+(t_*-r)/(1-p)$. Dann ist $e=(pK,-pK,0)$.

Die Beispiele haben jeweils ein falsches Direktbit. Der Prüfer verifiziert die Gleichheit für $p=1/2$ als Identität in den alten Uhren. Die Formeln zeigen die lineare Abhängigkeit für $0<p\le1/2$.

**Zwei Zeilen.** Für jede Zweierwahl aus den 21 bzw. 22 vorgeschriebenen Reaktionen erzeugt der Prüfer bei hälftiger Teilung ein Gegenbeispiel mit exakt unveränderten Endbeiträgen in beiden Zeilen. Die Stammfelder bleiben vollständig erhalten. In N25 liegt 13 dabei in wenigstens einer Endvergangenheit, in N26 fehlt 13 in wenigstens einer. Bei 178 von 210 bzw. 206 von 231 Wahlen genügt ein gemeinsames abweichendes Ideal mit passenden Koeffizienten und $u=v=t_*$. Für die übrigen Wahlen prüft die Funktion `zweier` explizite lineare Zeitformeln und die strikte Ordnung. Damit ist drei die minimale Zeilenzahl für diese beiden Aussagen, wenn nur die gewählten vollständigen Reaktionen geprüft werden. Die Gegenbeispiele erheben keinen Anspruch auf Stationarität in den ausgelassenen Zeilen. Eine Untergrenze für Erhaltungsbedingungen bei gleichzeitiger Prüfung aller Modellgleichungen folgt daraus nicht.

**Nur die direkte Kante in N25.** In diesem schwächeren Sinn reichen bei exakter Gleichheit die zwei Zeilen 13 und 14 ohne Uhrenvergleich. Beide alten Endbeiträge verschwinden. Falls A die 13 direkt hat, ist $(a_{13},a_{14})=(1,0)$. Zur Kompensation bei 13 müsste B dort einen negativen Koeffizienten haben. Möglich sind nur $(-9,1)$ oder $(-8,16)$ in den beiden Zeilen. Damit bleibt sein Beitrag bei 14 strikt positiv. Dieselbe Folgerung gilt bei $E+2R/w_*<pg$, wenn für jedes Ende mit direktem Vorgänger 13 oder mit positivem Koeffizienten bei 14 der jeweilige Zeitabstand mindestens $g>0$ beträgt. Die Fehlerschranke E bezieht sich hier auf die beiden Zeilen. Eine einzelne Zeile 13 lässt $P=I_{13}$, $Q=I_{14}$ und bei hälftiger Teilung $v=t_*$, $u=t_{13}+9(t_*-t_{13})$ zu. Für jede andere Einzelzeile genügt ein Zweierbeispiel ohne Zeile 13.

Ohne Mindestwartezeit hat **jede** Zweierwahl Gegenbeispiele zum N25-Direktbit mit beliebig kleinem Fehler. Bei den 190 Wahlen ohne 13 trifft bereits der obige Gegenzeuge beide Beiträge exakt und hat 13 direkt. Für die übrigen 20 Wahlen mit zweiter Zeile k setze $P=I_{13}$, $Q=P_*$, $u=t_{13}+\delta$ bei hälftiger Teilung und beliebig kleinem $\delta>0$. Für $k=4,5,6$ gilt $v=2t_*-u$, sonst $v=2t_*-t_k$. Der Fehler bei k ist null und bei 13 gleich $\delta/2$. Damit braucht auch die robuste Aussage zum Direktbit ohne Zusatzschranke drei Zeilen.

## Nachrechnen

Mit `python3 -IBS lokal.py` im Verzeichnis dieses Dokuments prüft die Python-Standardbibliothek zusammen mit dem mitgelieferten Verzeichnis `ref` alle 221 694 Paare, die scharfen Beispiele und alle Zweierwahlen. Die Gewichte und Endzeiten werden beim Ausschluss kontinuierlich behandelt.
