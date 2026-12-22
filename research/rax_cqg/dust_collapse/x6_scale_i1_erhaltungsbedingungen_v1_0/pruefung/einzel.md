# I1.9 · Was ein einzelner Feldwert festlegt

Für N26 mit zwei unabhängigen Endzeiten und zwei Gewichten von je $2^{-21}$ genügt kein einzelnes inneres Gewicht und keine einzelne innere Uhr, um beide direkten Links von 13 zu erzwingen. Das gilt bereits bei **exakter** Stationarität und **exakter** Übereinstimmung des gewählten Feldwerts mit der stationären I1.6-Referenz.

Ein einziges Präparat genügt zum Gegenbeweis. Wir verwenden den Modus L mit $D=1941$, $a=0$, $s=+1$ und $W=2049$. Für jede der 44 inneren Koordinaten gibt es bei diesen Eingaben eine zulässige Lösung ohne direkten Link von 13 zu einem der beiden Enden. Dieselbe Aussage gilt einzeln für die sechs offenen Koordinaten bei 8, 9 und 10. Die Lösung darf sich mit der Wahl der Koordinate ändern. Die beiden neuen Enden gehören nicht zu den 25 Stammereignissen.

| Fall | Festgehaltener Wert | Direkte Eltern von A | Direkte Eltern von B |
|---|---|---|---|
| I | Jede einzelne Stammkoordinate ausser $w_{14}$ | 12, 23, 24 | 14, 23, 24 |
| II | $w_{14}$ | 23, 24 | 4, 5, 6, 15 |

Beide Enden sind maximal und unvergleichbar. Die jeweilige Vergangenheit ist der Abschluss der angegebenen Eltern nach unten. Im Fall I erreicht 13 nur B und dort indirekt über 14. Im Fall II liegt 13 in keiner der beiden Vergangenheiten. Der Stamm einschliesslich aller festen Kopplungen bleibt unverändert.

**Geltungsbereich.** In beiden Fällen darf sich jedes weitere freie Feld anpassen. Der Prüfer vergleicht zusätzlich mit den I1.6-Vorhersagen für $w_{16}$ und $w_{19}$. Alle 20 Zeugnisse des Falls I erfüllen beide Fehlergrenzen $2{,}2\cdot10^{-9}$ und $5{,}3\cdot10^{-11}$. Das Zeugnis für $w_{14}$ verletzt beide Grenzen. Für die engere Klasse mit diesen beiden zusätzlichen Bedingungen bleibt die Frage nach $w_{14}$ hier offen.

## Exakte Referenz und exakte Gleichheit

Die Ein-Enden-Ordnung mit direkten Eltern 11, 13, 23, 24 hat am Ende das Gewicht $2^{-20}$. Eine Aufteilung in zwei identische Hälften mit derselben Uhr lässt alle 35 Gleichungen im Stamm unverändert. Die Referenz ist die exakte Lösung des in I1.6 verwendeten Zweigs. Zur Einschliessung dient die kontraktive Referenzbox aus `aufbau15`. Der Prüfer vergleicht die zentrierten Gleichungspolynome und berechnet bei den gewählten Eingaben den Fehler der Iteration aus dem ungerundeten Residuum und der Kontraktionsschranke. Für jede freie Koordinate ist dieser Fehler kleiner als $\rho=10^{-76}$.

Sei $b$ der so berechnete Mittelpunkt des gewählten Werts. Der Prüfer ergänzt die 35 Gleichungen um die Gleichung $z=b+\rho\xi$ und führt die zweite Endzeit als 36. Unbekannte ein. Der Zusatzparameter $\xi$ durchläuft das ganze Intervall $[-1,1]$. Für jede Wahl von $\xi$ existiert eine Lösung. Insbesondere gilt das für den Parameter, der zum **exakten** Referenzwert gehört. Ein blosser Überlapp zweier Intervalle würde diese Gleichheit nicht beweisen.

Bei 8, 9 und 10 lautet die Rechenkoordinate $X_i=w_i t_i$. Für eine festgehaltene Uhr prüft das Programm zuerst

$$
\frac{\rho(1+|b_X/b_w|)}{b_w-\rho}<10^{-70}
$$

und setzt dann $X_i=(b_X/b_w+10^{-70}\xi)w_i$. So bleibt die Uhr selbst fest. Der Parameter dient ausschliesslich dem Einschluss des Referenzwerts.

## Nachweis für die geänderten Ordnungen

Ausgehend von der Referenz ersetzt der Prüfer in jeder Reaktionszeile den Endbeitrag durch die Summe der beiden neuen Beiträge. Ein zweiter Aufbau aus der vollständigen transitiven Ordnung mit 27 Ereignissen prüft die Polynomgleichheit aller 13 Feldgleichungen und aller 22 Reaktionsgleichungen.

Für die 36 Gleichungen $H=0$ verwendet `fixpunkt` eine verschobene Box mit Radius $r=10^{-30}$ in jeder Koordinate. Eine rational berechnete Matrix $P$ liefert den Operator $T(v)=v-PH(v)$. Für jede Komponente von $T$ summiert der Prüfer die Beträge der Koeffizienten nach Grad in $v$, multipliziert mit $1,r,r^2$. Die resultierenden Summen $a_i,b_i,c_i$ gelten gleichmässig für $|\xi|\leq1$. In allen 21 Boxen gilt

$$
\max_i\frac{a_i+b_i+c_i}{r}<1{,}1\cdot10^{-13},\qquad
\max_i\frac{b_i+2c_i}{r}<2{,}1\cdot10^{-13}.
$$

Damit bildet $T$ die Box kontraktiv in sich ab. Aus $\|I-PDH\|<1$ folgt die Invertierbarkeit von $P$. Der Fixpunkt erfüllt also $H=0$. Die Aussage zur Eindeutigkeit gilt jeweils innerhalb der geprüften Box.

Die vier vorgeschriebenen Nullgewichte bleiben null. Für alle weiteren Gewichte gilt $\min(w_i,1-w_i)>9{,}4\cdot10^{-8}$. Schreibt man die Zeiten als $t_i=n_i/d_i$ mit $d_i=w_i$ an 8, 9, 10 und sonst $d_i=1$, dann gilt für jede Relation $i\prec j$ die Schranke $n_jd_i-n_id_j>2{,}4\cdot10^{-5}$. Der Betrag der Differenz der beiden Endzeiten übersteigt jeweils $1{,}5$.

## Abdeckung aller Einzelwerte

Die 15 inneren Rechnungen halten jeweils $t_3$, $t_7$ oder eines der Gewichte bei 4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21, 23, 24 fest. Die übrigen inneren Gewichte und die Uhren bei 0, 1, 2, 15, 17, 20, 22 sind bereits durch die Eingaben vorgegeben.

Bei gleicher Uhr 3 folgen die 13 übrigen inneren Uhren in der Reihenfolge der genannten Gewichte. Für bereits gleiche Vorgängerzeiten ergibt die Differenz der beiden Feldgleichungen

$$
0=(t'_j-t_j)\sum_{i\prec j}c_{ij}(t'_j+t_j-2t_i).
$$

Der Prüfer schliesst null im zweiten Faktor bei jedem Schritt durch rationale Schranken aus. Damit stimmen die beiden Wurzeln auf dem geprüften Zweig exakt überein. Die sechs weiteren Rechnungen betreffen einzeln die Uhren und Gewichte bei 8, 9 und 10.

## Nachrechnen

Im Verzeichnis dieses Dokuments führt `python3 -IBS einzel.py` alle 21 Prüfungen mit der Python-Standardbibliothek und dem mitgelieferten Ordner `ref` aus. Jede Ergebniszeile enthält die gehaltene Koordinate, nach aussen auf ganze Zahlen gerundete Intervalle für $10^8 t_A$ und $10^8 t_B$ sowie das Elternpaar. Alle entscheidenden Ungleichungen werden vor der Anzeigerundung rational geprüft.
