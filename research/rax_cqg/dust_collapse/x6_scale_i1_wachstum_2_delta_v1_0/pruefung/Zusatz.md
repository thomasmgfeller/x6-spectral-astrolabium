# I1.18 · Wie weit trägt eine frühe Vorgabe des Kontrasts?

Eine frühe Zusatzregel kann den Kontrast erzeugen und mit sämtlichen stationären Gleichungen verträglich sein. Das gelingt sowohl für Gleichteilung als auch für die direkte Übertragung eines bereits vorbereiteten Quellenunterschieds. Für beide Regeln bleiben ganze Intervalle benachbarter Kontraste zulässig. Die Stationarität zeichnet daher keine der beiden Regeln aus.

## Zwei Vorgaben vor der Rechnung

Wir betrachten Modus L und das feste Vorzeichen $s=+1$. Die Geschwister 4 und 5 sind austauschbar. Für die zweite Vorgabe muss die Sonderrolle von 6 schon bei der Präparation bezeichnet sein.

1. Gleichteilung setzt $\Delta=w_4-w_6=0$.
2. Übertragung setzt $\Delta=(j_{20}-j_{17})/\varepsilon=D/10^6$. Hier sind $j_{17}=(a-D/10^{17})/2$ und $j_{20}=(a+D/10^{17})/2$ vorbereitete Quellen und $\varepsilon=10^{-11}$ ist die vorhandene Kopplung. Die Auswertung braucht nur $D$. Es fliesst kein späterer Uhrenwert ein.

Die Übertragung mit Faktor eins ist ein neues Postulat. Die Skala stammt aus dem Modell. Es wurde kein Faktor an ein gesuchtes Gewicht angepasst. Die folgenden Anschlussmuster wurden durch eine Suche nach verträglichen Fortsetzungen gefunden. Sie liefern Existenzbeispiele, keine unabhängige Vorhersage der Anschlüsse.

## Feste Anschlüsse und ganze Kontrastbänder

Der Stamm umfasst die Ereignisse 0 bis 24 des N26-Modells. Zwei unvergleichbare Enden A und B ersetzen das eine Ende, jedes mit Gewicht $H/2=2^{-21}$. Ihre Eltern bestimmen jeweils die volle abwärts abgeschlossene Vergangenheit. A erfasst beide Hauptkinder, B keines. Beide Enduhren bleiben frei. Damit gilt die Erweiterung aus [I1.17](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/ba91aa07a289e1541642b675e36f79f78c2a3f93/research/rax_cqg/dust_collapse/x6_scale_i1_geschwister_4_5_6_v1_0/pruefung/Asymmetrie.md), in der einzelne Enden ohne Hauptkind erlaubt sind. Eine zusätzliche obere Schranke für die Enduhren wird nicht verlangt.

| Vorgabe | Eltern von A | Eltern von B | Zertifiziertes Band |
|---|---|---|---|
| Gleichteilung | 12, 18, 23, 24 | 12, 15, 22 | $[-10^{-4},10^{-4}]$ |
| Übertragung | 14, 18, 23, 24 | 12, 16 | $D/10^6+[-10^{-4},10^{-4}]$ |

Für jede Wahl $|D-1941|\le 0{,}01$, $|a|\le 1{,}5\cdot10^{-9}$ gilt das ganze jeweilige Band. Im ersten Band liegt auch die unabhängige Vorgabe $\Delta=H$. Die Bilanz setzt $W=2049$. Zusätzlich prüft das Zertifikat die Robustheit für frei gestörtes $|W-2049|\le0{,}01$.

Die folgenden Näherungen gelten für $D=1941$, $a=0$, $W=2049$ in der jeweiligen Bandmitte.

| Grösse | Gleichteilung | Übertragung |
|---|---:|---:|
| $t_3$ | 3,166665282442 | 3,166665283823 |
| $w_4=w_5$ | 0,032921516015 | 0,033731686005 |
| $w_6$ | 0,032921516015 | 0,031790686005 |
| $M=w_4+w_5+w_6$ | 0,098764548044 | 0,099254058014 |
| $T_A$ | 11,57346629 | 11,58264238 |
| $T_B$ | 238,50473118 | 50,05205552 |

## Zertifikat und Grenze des Ergebnisses

`python3 -IBS zusatz.py` baut für jedes Muster 13 F-Gleichungen und 22 J-Gleichungen auf. Im Modus L gilt $J_2^{\rm Soll}=0{,}388394+0{,}00640040(D-1941)$. Die vorgegebene Differenz ergänzt das System auf 36 Gleichungen für 20 Uhren beziehungsweise Uhrenprodukte und 16 Gewichte. Der Start setzt alle freien Gewichte, beide Enduhren und die drei Uhrenprodukte bei 8 bis 10 auf null. Die übrigen Startwerte folgen aus $t_3=19/6$, $t_7=7$ und den F-Zweigen. Die Suche nach geeigneten Anschlussmustern nutzte frühere Lösungen zur Orientierung. Der eigenständige Nachweis für die beiden festen Muster braucht keine früheren Lösungsgewichte.

Das Programm zertifiziert die Bandmitte separat mit Radius $10^{-30}$. Jeder ausgegebene ganzzahlige Unterwert $k$ schliesst die entsprechende Grösse strikt zwischen $k/10^{15}$ und $(k+1)/10^{15}$ ein. Für das ganze Band werden vier unabhängige normierte Parameter für $D,a,W$ und die Abweichung vom Ziel eingeführt. Um den affinen Mittelpunkt aus der linearen Antwort beweisen rationale Polynomschranken die Selbstabbildung mit $m<0{,}801$ und die Kontraktion mit $q<0{,}00015$. Alle Radien sind kleiner als $10^{-6}$. Die Lösung ist in der jeweiligen Box eindeutig. Die F-Zweige behalten ihr Vorzeichen, alle vorgeschriebenen Nullgewichte bleiben null, alle anderen Gewichte liegen zwischen $10^{-7}$ und 1. Für jede Ordnungsrelation übersteigt die nach Beseitigung positiver Nenner geprüfte Uhrendifferenz $3\cdot10^{-6}$.

Die identischen Eingänge und $16t_1-9t_2+t_3>1$ erzwingen gleiche Geschwisteruhren. Weil auch die Ausgänge von 4 und 5 übereinstimmen, folgt aus der Differenz ihrer J-Gleichungen $w_4=w_5$. Mit bekanntem $M$ wären damit $w_4=w_5=(M+\Delta)/3$ und $w_6=(M-2\Delta)/3$ früh berechenbar. Hier entstehen $M$ und $t_3$ erst in der gemeinsamen stationären Rechnung. Die Beispiele vergleichen daher dieselben Präparationsparameter, aber verschiedene Werte von $t_3$ und $M$. Eine autonome Wahl der Anschlüsse, des Gesamtgewichts und der Zusatzregel bleibt offen.
