# S1 · Unabhängige Kontrolle der 22 Beispiele aus Autonomie 7

Mit Python 3.12 und Standardbibliothek im Verzeichnis von `kontrollweg.py` ausführen. Das Argument ist der entpackte A7-Ordner mit `Zeugen.json` und `X6_Anfangsreaktionen_Pruefpaket.zip`.

~~~sh
python3 -IBS kontrollweg.py X6_Autonomie_7
~~~

Das Skript liest die Zeugen und aus dem inneren Archiv ausschliesslich `Modell.json`. Es prüft beide Dateien per SHA-256. Aus den strikten Vergangenheiten und Zukünften zählt es für jedes Paar die Zwischenereignisse. Es verwendet die Koeffizienten 1, −9, 16, −8, 0 und die sechs Änderungen nach [Autonomie 7, § 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/pruefung/Nachweis.md). Das alte Feld `fixed` aus der Modelldatei enthält andere Randwerte. Massgeblich sind die offenen A7-Bedingungen. Kein früheres Prüfprogramm wird geladen.

## Wirkung und Zeilen

Mit $s=2^{21}$, $Z=(15,17,20,22)$ und $F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2$ wird das folgende Polynom in allen Zeiten, Gewichten und vier Hilfsimpulsen aufgebaut.

$$
\begin{aligned}
S={}&-\tfrac12\sum_j w_jF_j
-\tfrac s2[(t_3-19/6)^2+(t_7-7)^2]+(W-2048)t_3\\
&-\pi^{\mathsf{T}}(t_Z-\tau)
+\frac{\pi^{\mathsf{T}}(I+\mathbf{1}\mathbf{1}^{\mathsf{T}})\pi}{2K}.
\end{aligned}
$$

Das Programm differenziert alle Monome und vergleicht den Wert und sämtliche ersten Ableitungen am gespeicherten Mittelpunkt mit einer zweiten Rechnung aus den Flüssen $f_{ij}=c_{ij}w_j(t_j-t_i)$. Dabei ist $J_i$ der ausgehende minus der eingehende Fluss. Die Gewichtskomponenten sind $-F_j/2$. Die Zeitkomponenten sind $J_i$ abzüglich der jeweiligen Stellerkraft oder des Hilfsimpulses.

| Zeilen | Bedingung |
|---|---|
| Zeiten ausser $A=(0,1,2)$ und $B=(8,9,10,T)$ mit $T=N-1$ | $J_3=s(t_3-19/6)-(W-2048)$, $J_7=s(t_7-7)$, $J_Z=p$, alle übrigen inneren $J_i=0$ |
| Gewichte bei 4, 5, 6, 11, 12, 13, 14, 16, 18, 19, 21 und 23 bis $T-1$ | $F_j=0$ |
| Vier formale Ableitungen nach $\pi$ | Bei vorgegebenem $\pi=p$ gilt separat $t_Z=\tau+(p+\mathbf{1}\sum p_i)/K$ |
| Verbleibende 7 Zeit- und 13 Gewichtskomponenten | Reaktionen ohne Nullbedingung |

Die vier Zeitvorgaben werden gleichzeitig mit den vier Impulsbilanzen erzwungen. Die Impulse sind vorgegeben. Da $\sum p_i=0$ in sämtlichen Beispielen gilt, prüft das Programm den gesamten Block $S_{\pi\pi}=(I+\mathbf{1}\mathbf{1}^{\mathsf{T}})/K$ zusätzlich. Die Ausgänge erhalten weder F- noch J-Vorgaben. Für die Existenzprüfung am jeweiligen Punkt werden $t_9,t_{10},w_{16}$ zusätzlich festgelegt. Die Dichtezeile bei 16 bleibt erhalten.

## Exakte Einschliessung

Sei $g$ der Vektor der 34 beziehungsweise 36 Pflichtzeilen. Die Jacobi-Matrix nach den verbleibenden unbekannten Zeiten und Gewichten ist eine quadratische Teilmatrix der Hesse-Matrix von $S$. Das Skript berechnet ihre Inverse $D$ am gespeicherten Mittelpunkt $x$ durch ganzzahlige Gauss-Jordan-Elimination. Auch die kleine Rundung der vorgegebenen Zeit bei 22 wird im System erfasst.

Sei $L_j$ eine obere Schranke für die Summe der Beträge aller zweiten Ableitungen von $g_j$. Die dritten Ableitungen des kubischen Polynoms sind konstant. Für $r=10^{-64}$ liefert die Rechnung in der Maximumsnorm

$$
e=\|Dg(x)\|_\infty<5\cdot10^{-73},\qquad
q=r\max_i\sum_j |D_{ij}|L_j<8\cdot10^{-47}.
$$

Somit gilt $e+qr<r$. Die Abbildung $y\mapsto y-Dg(y)$ kontrahiert den abgeschlossenen Würfel in sich. Ihr Fixpunkt ist dort die eindeutige Lösung bei den zusätzlich festgelegten Grössen. Alle positiven Gewichte bleiben strikt unter eins und über null. Die Zeitordnung bleibt strikt. Taylor-Schranken über denselben Würfel sichern die Reaktionsvorzeichen. Der Fehler der Wirkung gegenüber ihrem Mittelpunktwert ist kleiner als $10^{-58}$.

## Ergebnis und Grenze

Bei jedem der 22 Beispiele haben alle 20 Reaktionskomponenten des Gradienten Betrag über $10^{-4}$. Es gilt $J_9<0<J_{10}$ und $J_0+J_1+J_2>2{,}6$. Bei N25 ist $J_T>0$ und $F_T<0$, bei N26 umgekehrt. Eine zusätzliche Nullbedingung auf einer dieser Reaktionen würde den jeweiligen Zeugen ausschliessen. Die Existenz anderer Lösungen bei geänderten Randbedingungen bleibt offen.

Für die reinen Kantenreaktionen prüft das Skript zusätzlich $\sum_i J_i=0$ sowie $\sum_i t_iJ_i=19\sum_j w_j-\sum_j w_jF_j$. Beide Identitäten folgen für beliebige Daten, weil jede Kante mit entgegengesetzten Vorzeichen an beiden Enden eingeht und zur zweiten Summe $-c_{ij}w_j(t_j-t_i)^2$ beiträgt. Sie liefern eine Vorzeichenkontrolle. Eine physikalische Deutung als Energieerhaltung oder eine Aussage zu grösseren Ordnungen folgt daraus nicht.
