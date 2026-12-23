# I1.17 · Änderung nur der Geschwistergewichte und der Enduhren

**Zusatzsatz im erweiterten Modell.** Alle Enden haben in N26 beide Hauptkinder 23, 24 als Vorgänger. Kein Ende enthält 7 oder die Kette 8 bis 10 in seiner Vergangenheit. Wir fixieren die vollständige Ordnung, die einzelnen positiven Endgewichte, alle inneren Uhren, sämtliche übrigen inneren Gewichte und die Geschwistersumme. Für eine nichttriviale Änderung der drei Geschwistergewichte nur durch Verstellen der Enduhren braucht man dann mindestens sechs Enden. Sechs genügen. Diese Zahl ist keine allgemeine Mindestzahl für Mehrdeutigkeit. Bei veränderlichen inneren Feldern und Endverbindungen genügen [zwei](Paar.md).

## 1. Die möglichen Spalten

Die 14 möglichen Vergangenheiten eines Endes entstehen durch sieben Auswahlen zusätzlicher direkter Eltern, jeweils mit oder ohne 18. Bei gegebenen Endgewichten fasse für jede Auswahl die Änderungen von $w_\ell t_\ell$ zu $x_k$ zusammen. Für die nachstehenden Zeilen hat die Hinzunahme von 18 keinen Einfluss. Unter der gemeinsamen Hauptkindbedingung haben 4 und 5 stets dieselben Ausgangskoeffizienten. Es gilt $B=16-9t_2+t_3\ne0$, also $w_4=w_5$.

| Zeile | Keine | 11 | 13 | 11, 13 | 12 | 12, 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 23 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 11 | 0 | 1 | 0 | 1 | −9 | −9 | 16 |
| 12 | 0 | 0 | 0 | 0 | 1 | 1 | −9 |
| 13 | 0 | 0 | 1 | 1 | 0 | 1 | −9 |
| 14 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 4 und 5 je | 16 | −8 | −8 | 0 | 0 | 0 | 0 |
| 6 | 16 | 16 | −8 | −8 | −8 | 0 | 0 |
| Summe 4 bis 6 | 48 | 0 | −24 | −8 | −8 | 0 | 0 |

In den ersten fünf Zeilen ist jede Änderung null, ebenso in der letzten Zeile wegen der festen Summe. Die resultierende Matrix hat Rang sechs. Ihr Kern wird von

$$r=(-1,5,1,-5,-4,4,0)$$

erzeugt. Ist $x=0$, ändern sich auch die Ausgangssummen von 4 bis 6 nicht. Wegen $B\ne0$ müssen dann deren Gewichte gleich bleiben. Ein von null verschiedenes x im Kern benötigt hingegen mindestens einen Vertreter jedes der ersten sechs Typen. Das ist der untere Grenzwert für die Zahl der Enden. Zusätzliche Bedingungen an 18 können den Kern weiter einschränken.

## 2. Ein vollständiges Beispiel mit sechs festen Enden

Für N26, Modus L, $D=1941$, $a=0$, $s=+1$, $W=2049$ wählen wir die ersten sechs Typen, jeweils ohne 18. Das Gesamtgewicht $H=2^{-20}$ teilen wir fest nach $\lambda=(9,9,9,9,2,2)/40$ auf. Der [Prüfer](sechsenden.py) schliesst eine Ausgangslösung mit gemeinsamer Enduhr $T$ in einer rationalen Box mit Radius $10^{-30}$ ein. Nach Zusammenfassen der identischen Zeitvariablen sind es 35 Gleichungen mit relativer Bildschranke unter $1{,}53\cdot10^{-21}$ und Kontraktionszahl unter $3{,}06\cdot10^{-21}$. Das Verfahren ist in [Paar.md](Paar.md) beschrieben. Die Zulässigkeit dieser Ausgangslösung ist ein eigenständiger Nachweis. Die Felder sind andere als bei P und Q.

Für jedes $|\delta|\le1{,}25\cdot10^{-6}$ setzen wir

$$
(w_4',w_5',w_6')=(w_4+\delta,w_5+\delta,w_6-2\delta),\qquad
T_k'=T+\frac{B\,r_k\delta}{64H\lambda_k}.
$$

Die Skalarprodukte der Zeilen 4, 5 und 6 mit r sind $-64,-64,128$. Daher betragen die Änderungen der Ausgangssummen $(-B\delta,-B\delta,2B\delta)$. Diese kompensieren die geänderten Eingänge exakt. Die Änderungen der Geschwistergewichte summieren sich zu null. Folglich bleiben die ersten vier Reaktionen unverändert. Die Enduhren treten in keiner geforderten Zeitgleichung auf. Die übrigen Reaktionen bleiben wegen der Matrixbedingungen und der gleichen übrigen Endkoeffizienten fest. Der Prüfer bestätigt zudem die Gleichheit sämtlicher 35 Gleichungen als Polynomidentität. Das gewichtete Mittel der Enduhren bleibt T.

Die Grenzwerte der Geschwistergewichte bleiben zwischen 0,03 und 0,04. Jede verstellte Enduhr hat zu jedem ihrer Vorgänger mehr als 0,04 Abstand. Damit gibt es eine stetige Familie identischer innerer Daten ausserhalb der drei Geschwistergewichte. Das gesamte gezeigte Intervall ist zulässig. Aussagen über die Häufigkeit dieser Lösungen sind damit nicht verbunden.

Die [interaktive Ansicht](../X6_SCALE_I1_17.html) berechnet diesen Eingriff aus den eingeschlossenen Ausgangswerten. Die zusätzliche Freiheit bei Enden ohne Hauptkind untersucht [Asymmetrie.md](Asymmetrie.md).
