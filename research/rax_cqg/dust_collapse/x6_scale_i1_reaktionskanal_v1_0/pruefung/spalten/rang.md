# I1.12 · Wie viele unabhängige Randantworten lässt die Wirkung zu?

**Rang eins legt die Einzelregel nicht fest.** In N26 liefert selbst eine zweite exakt stationäre Ordnung zwei aktive, gleichgerichtete Antworten. Erst ein Vergleich mit der Einzelregel unterscheidet sie. Schon die gemeinsame Antwort beider Enden genügt dafür.

## Welche Ableitung wird geprüft?

N25 und N26 zählen die Ereignisse vor der Teilung. Der Stamm entsteht durch Entfernen des einzelnen Endes. Die beiden neuen maximalen, unvergleichbaren Enden haben je Gewicht $w_*/2$ mit $w_*=2^{-20}$. Ihre strikten Vergangenheiten A und B sind beliebige Ideale des Stamms. Die maximalen Elemente eines Ideals sind die direkten Eltern.

Für ein Ende mit Ideal P und Uhr T lautet der Staubterm aus S1 in der offenen Variante A

$$
 I_P(T)=-\frac{w_P}{2}\left[19+\sum_i c_i(P)(T-t_i)^2\right].
$$

Ausserhalb von P ist $c_i(P)=0$. Innerhalb von P zählen wir die strikten Nachfolger von i in P. Bei 0, 1, 2, 3 bzw. mindestens 4 Nachfolgern ist der Wert $1,-9,16,-8,0$. Die sechs Sonderkopplungen liegen im Stamm. Ändert man dessen Uhren virtuell in Richtung v, bei festen Endzeiten, Gewichten und fester Ordnung, so folgt

$$
 D_v\partial_T I_P=w_P a_P\cdot v,\qquad a_P=(c_i(P))_{i\in K}.
$$

K umfasst entweder alle Stammuhren oder die Achsen $L=\{4,5,6,7,11,12,13,14,16,18,21,23\}$ aus I1.11, in N26 ergänzt um 24. Die volle Probe schliesst auch vorgeschriebene Uhren als formale Variablen ein. Untersucht wird der Rang der Matrix mit Spalten $a_A,a_B$ **vor** erneuter Lösung der stationären Gleichungen. Der Rang gibt die Zahl unabhängiger linearer Antworten auf diese Testvariationen an. Welche Variationen sich tatsächlich erzeugen lassen, bleibt eine eigene Frage.

## Alle Paare einschliesslich Wiederholung

[Der Prüfer](rang.py) liest die ursprünglichen Ordnungen aus dem Referenzarchiv. In topologischer Reihenfolge erweitert er jedes bisherige Ideal um den nächsten Ort, falls alle dessen Vorgänger enthalten sind. Die Alternative des Weglassens bleibt erhalten. Induktion über die Reihenfolge liefert jedes Ideal genau einmal. Die berechneten Spalten stimmen mit I1.11 überein. Der Prüfer vergleicht bei jedem ungeordneten Paar zwei ganzzahlige Rangverfahren. Er zählt die verschiedenen Geraden der von null verschiedenen Spalten und prüft unabhängig die Gram-Determinante.

| Stamm | Achsen | Ideale | Stumm | Geraden | Rang 0 | Rang 1 | Rang 2 |
|---|---|---:|---:|---:|---:|---:|---:|
| N25 | alle | 452 | 1 | 451 | 1 | 902 | 101 475 |
| N25 | L | 452 | 30 | 129 | 465 | 14 224 | 87 689 |
| N26 | alle | 488 | 1 | 487 | 1 | 974 | 118 341 |
| N26 | L | 488 | 30 | 165 | 465 | 15 340 | 103 511 |

Rang null bedeutet zwei stumme Ausgänge. Rang zwei schliesst eine lokale differenzierbare Übertragung über nur ein veränderliches skalares Signal bei festen Hilfszuständen aus. Für Rang eins sind vier disjunkte Fälle zu unterscheiden.

| Stamm | Achsen | Genau einer stumm | Gleiches aktives Ideal | Verschiedene Ideale, gleiche aktive Spalte | Ungleiche parallele aktive Spalten |
|---|---|---:|---:|---:|---:|
| N25 | alle | 451 | 451 | 0 | 0 |
| N25 | L | 12 660 | 422 | 1 042 | 100 |
| N26 | alle | 487 | 487 | 0 | 0 |
| N26 | L | 13 740 | 458 | 1 042 | 100 |

Bei voller Probe ist jedes Ideal die Abwärtshülle des Trägers seiner Spalte, weil alle direkten Eltern Koeffizient 1 haben. Proportionale aktive Spalten bestimmen deshalb dasselbe Ideal. Auf L können Informationen verloren gehen. Die von $\{16\}$ und $\{16,3\}$ erzeugten Ideale liefern beide $e_{16}$, das von $\{19\}$ erzeugte liefert $-9e_{16}$. Diese Beispiele betreffen die Geometrie allein.

## Was eine Abdeckung der Kinder leistet

Sei $H=\{23\}$ in N25 und $H=\{23,24\}$ in N26. Die Abdeckung $H\subseteq A\cup B$ ist notwendig, wenn jedes h in H positives Gewicht und eine einfache Wurzel seiner Uhrengleichung hat. Ohne Anschluss an beide Enden im Sinn von $h\notin A\cup B$ gilt nämlich $J_h=-w_h G_h$ mit $2G_h=\partial_{t_h}F_h\ne0$. Dann scheitert Stationarität. Bei möglicher Doppelwurzel müsste man dies gesondert prüfen. Die quantitative Schranke aus I1.9 benutzt dort eine Bindung von $t_3$.

| Stamm | Achsen | Rang 0 | Rang 1 | Davon beide aktiv | Rang 2 |
|---|---|---:|---:|---:|---:|
| N25 | alle | 0 | 36 | 18 | 7 947 |
| N25 | L | 0 | 558 | 18 | 7 425 |
| N26 | alle | 0 | 36 | 18 | 8 919 |
| N26 | L | 0 | 558 | 18 | 8 397 |

Jedes h ist maximal im Stamm. Daher ist $c_h(P)=\mathbf1_{h\in P}$. Bei Abdeckung und zwei aktiven proportionalen Spalten müssen beide Ideale ganz H enthalten, der Proportionalitätsfaktor ist eins. Für diese 18 Ideale ist bereits die Projektion auf L injektiv. Ausserhalb der Abwärtshülle von H liegen nur $7,8,9,10,11,12,13,14,18$. Die zusätzlichen direkten Eltern sind am Wert 1 erkennbar. Die ausgelassenen Orte 8, 9, 10 bilden mit 7 eine Kette, deren höchster enthaltener Ort durch $c_7=1,-9,16,-8$ bestimmt ist. Bei leerer Kette gilt $c_7=0$. Also folgt $A=B$ in beiden Proben. Die 18 Möglichkeiten sind geometrische Kandidaten. Ihre Zulässigkeit als stationäre Lösung folgt daraus noch nicht.

## Ein stationäres Gegenbeispiel

Ein Doppelende mit $A=B=P$ trägt an jeder Stammzeile i den Term $w_*c_i(P)((T_A+T_B)/2-t_i)$ bei. Es lässt sich zu einem Einzelende mit derselben Vergangenheit und der mittleren Zeit verschmelzen. Umgekehrt kann man jedes zulässige Einzelende durch zwei identische Kopien mit halbem Gewicht ersetzen. Die strikte Ordnung bleibt gewahrt, weil die beiden Enden unvergleichbar sind. Die Endzeiten erfordern keine eigenen Gleichungen $\partial_T I=0$.

In N26 hat die Grundform G nur die Eltern 23 und 24, die Einzelregel Z aus I1.6 zusätzlich 11 und 13. Bei gleichem vollständigem Eingang lassen sich beide Einzelmodelle in allen drei Parameterquadern L, B und U lösen. Der Prüfer wiederholt die Intervallnachweise aus I1.5 und I1.10, einschliesslich des Vergleichs beider Ordnungen mit den tatsächlich ausgewerteten Spalten. Für die Differenz Z minus G gilt

$$
 1{,}83\cdot10^{-10}<\Delta t_3<1{,}88\cdot10^{-10},\quad
 3{,}5\cdot10^{-11}<\Delta w_{19}<3{,}8\cdot10^{-11},\quad
 1{,}57\cdot10^{-9}<\Delta w_{16}<1{,}67\cdot10^{-9}.
$$

Somit haben die Doppelenden $(G,G)$ und $(Z,Z)$ beide exakt stationäre Realisierungen mit zwei aktiven Antworten und Rang eins. Sie unterscheiden sich bereits bei den frühen Feldern. Beim gemeinsamen Einheitsimpuls auf $4,5,6,11,13,18$ beträgt die Antwort pro Gewicht 48 für G und $-6$ für Z. Die in I1.10 untersuchten Gegenproben V0 und V1 haben dagegen beide Rang zwei auf L und bei voller Probe.

## Eine hinreichende Bedingung an die Summe

Vergleiche die Wirkung der Teilung bei $T_A=T-u$, $T_B=T+u$ mit der ursprünglichen Einzelwirkung für Z. Halte u bei der Variation fest. Eine mögliche **Zusatzannahme** verlangt Erhaltung der gemischten zweiten Ableitungen nach T und den Stammuhren auf L. Das bedeutet für $X=a_Z$

$$
 \partial_{t_i}\partial_T(I_A+I_B-I_Z)=0\quad(i\in L)
 \quad\Longleftrightarrow\quad
 (a_A+a_B)/2=X.
$$

Die Menge $\{-9,-8,0,1,16\}$ enthält keinen Mittelpunkt zweier verschiedener eigener Elemente. Daher gilt koordinatenweise $a_A=a_B=X$. Die h-Komponenten erzwingen bereits die Abdeckung, und die Injektivität ergibt $A=B=Z$. Umgekehrt unterscheidet sich die geteilte Wirkung dann nur um $-w_* u^2\sum_i c_i(Z)/2$ von der Einzelwirkung. Dieser Term ist bei festem u unabhängig von Stammuhren und T. Nach Verschmelzen liefert die Eindeutigkeit der Einzelregel alle Stammfelder und die mittlere Endzeit. Die Differenz der Endzeiten bleibt innerhalb der strikten Ordnung frei.

Sogar bei unbekannter Gesamtverstärkung genügt $a_A+a_B=\kappa X\ne0$, **wenn beide Spalten aktiv sind**. Die h-Komponenten lassen nur $\kappa=1,2$ zu. Der vollständige Paarvergleich liefert bei 1 genau die Paare aus Z und einem stummen Ideal, je eines bei voller Probe und je 30 auf L. Bei 2 bleibt allein das Referenzpaar. Dieser Test braucht keine vorherige Rangannahme. Er setzt eine Eigenschaft der gemeinsamen Antwort relativ zu einer festgelegten Einzelregel voraus. Weder die Wahl dieser Regel noch die Erhaltung der gemeinsamen Antwort folgt aus S1 allein.
