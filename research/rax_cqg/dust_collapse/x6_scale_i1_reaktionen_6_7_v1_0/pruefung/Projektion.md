# I1.16 · Eine Formel für 7 ohne konkrete Endverknüpfung

**Satz.** Auf dem Stamm von N25 oder N26 sei die tatsächliche strikte Vergangenheit von 7 gegeben. Die Zeitäste des Stamms und die unten genannte Neutralität seien Modellvorgaben. Dann ist in jeder zulässigen stationären Fortsetzung die Uhr bei 7 gleich der unten berechneten Uhr. Damit ist auch die geforderte Ausgangssumme festgelegt. Die Rechnung braucht weder die Elternlisten der späteren Enden noch deren Uhren oder Gewichte. Die Frage, ob die Vorgeschichte selbst aus der Präparation entstehen kann, bleibt davon getrennt.

## Eingaben und drei Reaktionszeilen

Es gelten die offene Variante A und die [Zeit- und Kopplungsregeln aus I1.15](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Auswahl.md). Die Zahlen sind Ereignisnamen und geben keine Wachstumsreihenfolge an. Der Rechner [vorgaenger.py](vorgaenger.py) erhält die Uhren und Gewichte auf

$$P=P_7=\{0,1,2,3,4,5,6,11,12,13,14,15,16,17,18,19,20,22\},$$

das Signal $s$, die Vorgabe $j_2$ und den bei 2 festgelegten Stellwert $W$. Die letzte Zeile der frühen Präparation ergibt $j_3=S(t_3-19/6)-(W-2048)$ mit $S=2^{21}$. Ferner gilt $j_{15}=0$. Wie in I1.15 ist $w_7=786361718748578919257229775609/(2\cdot10^{32})$ fest.

Setze $G_i=\sum_{k\prec i}c_{ki}(t_i-t_k)$ und bilde für $i=2,3,15$ den bereits im Vorbereich beobachtbaren Rest

$$B_i=\sum_{j\in P,\ i\prec j}c_{ij}w_j(t_j-t_i)-w_iG_i-j_i.$$

Die Koeffizienten der zwei Zeitgleichungen für den Seitenzweig stehen in den Zeilen F21 und FK des Rechners. Für eine Zeile mit Einträgen $a_i$ setze $A=\sum a_i$, $B=\sum a_i t_i$ und $C=19+\sum a_i t_i^2$. Die Gleichung $Ax^2-2Bx+C=0$ ergibt hier $x=(B+\eta\sqrt{B^2-AC})/A$. Zuerst berechnen wir $v$ mit der Zeile für 21 und $\eta=s$. Danach berechnen wir $u$ mit der Kinderzeile und $\eta=+1$, wobei $v$ die Stelle 21 einnimmt. Alle übrigen Eingaben sind in P vorhanden. Weil die Kinder dieselbe Vorgängerspalte und denselben Ast haben, haben sie dieselbe Uhr. Die beiden Hilfswerte sind Vorhersagen aus den Gesetzen des Seitenzweigs. Die Rechnung setzt keine dort gemessenen Daten ein.

Schreibe $q=w_{21}$, $r=\sum_{k\in K}w_k$ für $K=\{23\}$ bzw. $\{23,24\}$ und $E_i=\sum_\ell c_{i\ell} w_\ell(t_\ell-t_i)$ für die Beiträge aller Enden. Ausgänge 8, 9 und 10 haben in den drei Zeilen Koeffizient null. Die vollständigen Reaktionsgleichungen lauten

$$
\begin{aligned}
0&= B_2-8q(v-t_2)+E_2,\\
0&= B_3-8r(u-t_3)+E_3,\\
0&= B_{15}-8w_7(t_7-t_{15})+16q(v-t_{15})-8r(u-t_{15})+E_{15}.
\end{aligned}
$$

Mit $\rho=(v-t_{15})/(v-t_2)$ und $\sigma=(u-t_{15})/(u-t_3)$ verschwinden beide unbekannten Gewichte aus der letzten Gleichung. Es folgt die Identität

$$
\widehat t_7=t_{15}+\frac{B_{15}+2\rho B_2-\sigma B_3}{8w_7},
\qquad
t_7-\widehat t_7=\frac{E_{15}+2\rho E_2-\sigma E_3}{8w_7}.
$$

Sind die drei Endbeiträge null, ist die Rekonstruktion exakt. Die geforderte Summe ist $A_7=w_7 G_7+S(t_7-7)$. Dafür genügen P und $t_7$. **In keiner dieser Rechnungen wurde die Reaktion bei 7 zum Lösen für die Uhr benutzt.** Die Sollreaktion selbst folgt aus dem vorgegebenen Randterm. Die gleichzeitige Realisierung aller Lasten ist eine zusätzliche Forderung.

## Wann verschwinden die Endbeiträge?

Ein Ende heisst hier neutral, wenn $c_{2\ell}=c_{3\ell}=c_{15\ell}=0$. Ein nicht vorhandener Koeffizient zählt als null. Insbesondere genügt es, dass jedes Ende mindestens ein Hauptkind in seiner Vergangenheit hat. Dann enthält jedes der drei offenen Intervalle zum Ende mindestens vier Ereignisse. Die Grundregel $1,-9,16,-8,0,0,\ldots$ erzwingt jeweils null. Das gilt auch für die zehn Ordnungen der [Abschlussprobe](Abschlussprobe.md) und die [ganze Fläche](Freiheit.md).

Der [Strukturtest](projektion.py) erzeugt alle nach unten abgeschlossenen Teilmengen des Stammes vor dem bisherigen Ende, einschliesslich der leeren Menge. Eine solche Menge ist die mögliche Vergangenheit eines neuen Endes. Die letzte Spalte zählt ungeordnete Paare neutraler Mengen mit Wiederholung, deren Vereinigung alle Hauptkinder enthält.

| Stamm und zugelassene Mengen | Alle | Neutral | Mit mindestens einem Kind | Paare |
|---|---:|---:|---:|---:|
| N25, alle | 452 | 73 | 18 | 1161 |
| N26, alle | 488 | 109 | 54 | 2133 |
| N25, ohne 7 und die Kette 8–10 | 440 | 61 | 14 | 763 |
| N26, ohne 7 und die Kette 8–10 | 468 | 89 | 42 | 1351 |

Dies sind Strukturzahlen. Sie zählen keine nachgewiesenen stationären Lösungen. Die beiden letzten Zeilen entsprechen dem Ausschluss der Ausgangskette in den vorliegenden Gegenproben.

## Grenze der Eliminationsformel

Hält man die inneren Felder fest und fordert das algebraische Verschwinden des Korrekturterms für eine beliebige Enduhr $T$ und positives Endgewicht, müssen für die betreffende Spalte sowohl der lineare als auch der konstante Koeffizient verschwinden.

$$
c_{15}+2\rho c_2-\sigma c_3=0,\qquad
t_{15}c_{15}+2\rho t_2c_2-\sigma t_3c_3=0.
$$

Ist $c_2=0$ oder $c_3=0$, müssen alle drei null sein. Andernfalls müsste

$$
|c_3/c_2|=\frac{2\rho(t_{15}-t_2)}{\sigma(t_3-t_{15})}
$$

gelten. Rechts liegt der Wert strikt zwischen 7,7 und 8. Das überprüft der Intervalltest über die [sechs I1.15-Bereiche](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Monotonie.md) und $-32\le S(t_3-19/6)\le34$ auf den gewählten Ästen. Kein Quotient der zulässigen Koeffizienten hat dort seinen Betrag. Neutralität ist also für diese Identität bei unabhängig einsetzbaren Enduhren auch notwendig. Das Argument schliesst Kompensationen bei korrelierten Uhren oder andere Rekonstruktionsformeln nicht aus.

**Konkrete Verletzung.** Im [Fall Y von I1.14](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/Gegenprobe.md) hat A die direkten Eltern 13, 23, 24 und B die Eltern 13, 15, 17, 20. Nur $c_{15,B}=1$ bleibt in den drei Zeilen übrig. Der neue Test schliesst das gemeinsame System aus 72 Gleichungen nochmals ein, kontrolliert die Vorzeichen von $G_{21},G_{23},G_{24}$ und setzt $w_B=2^{-21}$ und $t_{15}=196609/65536$ ein. Aus $10{,}376420917774<t_B<10{,}376420917775$ folgt

$$0{,}0001118233577602<t_7-\widehat t_7=\frac{w_B(t_B-t_{15})}{8w_7}<0{,}0001118233577603.$$

Der Fehler bei $A_7$ ist dieser Wert mal $S+w_7\sum_{i\prec7}c_{i7}$ und liegt zwischen 234,5105884310 und 234,5105884311. Dies widerlegt die unbedingte Anwendung genau dieser Formel. Es ist kein Vergleich zweier Lösungen mit identischem P.

## Genauigkeit

Der algebraische Beweis benutzt reelle Wurzeln. Die Implementierung rundet positive Quadratwurzeln durch ganzzahlige Wurzelziehung auf 90 Nachkommastellen ab. Die Eingaben für den Vergleich sind die 216 rationalen Näherungen aus I1.15. Der Vergleich mit deren Uhren und direkt summierten Ausgangsbeiträgen liefert Abweichungen unter $3{,}3\cdot10^{-92}$ und $6{,}8\cdot10^{-86}$. Dies sind interne Übereinstimmungen, keine Genauigkeitsgarantien für Messungen. Eine [zweite Herleitung](Sieben.md) unter der festen Paarregel benötigt keine Wurzelrechnung für den Seitenzweig.
