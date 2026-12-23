# I1.16 · Zwei unabhängig veränderliche Ausgangssummen

**Satz für zwei freie Enduhren und einen freien Anteil.** Betrachte die offene Variante A mit Stamm N26, Modus L, $D=1941$, $a=0$, $s=+1$, $W=2049$ und den drei zugehörigen frühen Reaktionen. Die direkten Eltern von Ende A sind 11, 13, 23, 24 und die von Ende B sind 23, 24. Beide Enden sind maximal und unvergleichbar. Das Gesamtgewicht $H=2^{-20}$ ist vorgegeben. Für jedes Paar

$$ (A_6,A_7)\in[-0{,}036298,-0{,}036278]\times[0{,}285434,0{,}287434] $$

gibt es eine zulässige Lösung aller 35 stationären Gleichungen mit genau diesen vorzeichenbehafteten Ausgangssummen. Das Gewicht von A liegt dabei zwischen $0{,}33H$ und $0{,}67H$. Man kann die Lösungen stetig als Funktion des Paars wählen.

Die Endverbindungen sind in diesem Satz fest. Die beiden Enduhren und der Anteil von A dürfen sich ändern. Auch innere Felder dürfen sich mit der Lösung ändern. Die Elternmengen beider Enden unterscheiden sich voneinander. Die I1.15-Paarregel verlangt dort gleiche Spalten. Bei gleichen Spalten geht nur die gewichtete mittlere Enduhr ein. Diese andere Klasse ist vom Satz nicht betroffen.

## 1. System

Die vorgesehene Reaktion bei 6 ist null, bei 7 ist sie $S(t_7-7)$ mit $S=2^{21}$. Auf einer vollständigen Lösung muss daher $A_6=w_6G_6$ und $A_7=w_7G_7+S(t_7-7)$ gelten. Variiert werden die Summen auf den linken Seiten. Beide Reaktionsgleichungen bleiben in Kraft.

[Der Prüfer](frei.py) erstellt die Ordnung und alle 13 Zeit- und 22 Reaktionszeilen aus der [Referenzkonstruktion](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/gegenprobe.py). Er kontrolliert den Austausch der Endspalten und beide Ausgangssummen zusätzlich durch Polynomvergleich. Für die offenen Uhren 8 bis 10 stehen $X_j=w_jt_j$ im System. Die drei Endvariablen sind $X_A=\lambda t_A$, $X_B=(1-\lambda)t_B$ und $\lambda$. Damit ist z. B. der erste Endbeitrag $Hc_{iA}(X_A-\lambda t_i)$. Alle Gleichungen haben höchstens Grad zwei.

Zu den 35 unveränderten Gleichungen kommen zwei Bedingungen für die 37 Unbekannten hinzu. Die Parameter $u,v$ laufen unabhängig im abgeschlossenen Intervall von −1 bis 1.

$$
w_6G_6=-0{,}036288+10^{-5}u,\qquad
w_7G_7+S(t_7-7)=0{,}286434+10^{-3}v.
$$

Diese Bedingungen wählen im Nachweis eine mögliche Lösung aus. Sie sind keine Eingaben für einen kausalen Vorhersagerechner. Der Beweis benutzt Referenzdaten zur Suche nach einem Mittelpunkt. Er kalibriert keine neue Dynamik.

## 2. Eine gemeinsame Einschliessung für das ganze Rechteck

Schreibe das System als $F(x;u,v)=0$. Zuerst wird ein rationaler Mittelpunkt $x_0$ für $u=v=0$ gesucht. Aus den beiden linearen Parametertermen des ersten Schrittes mit angenäherter inverser Ableitung gewinnt man einen affinen Mittelpunkt $y(u,v)=x_0+y_1u+y_2v$. Das verbessert nur die Einschliessung. Entscheidend ist die nachfolgende Prüfung mit exakten rationalen Koeffizienten.

Mit einer festen rationalen Matrix P und der Korrektur $h=x-y(u,v)$ bilde

$$
T(h;u,v)=h-PF(y(u,v)+h;u,v),\qquad
\|h\|_r=\max_i |h_i|/r_i.
$$

Jedes Monom wird mit dem Betrag seines Koeffizienten und dem Produkt der zugehörigen Radien bewertet. Beide Parameter haben Radius eins. Nach dem Grad 0, 1 oder 2 in h erhält man in Zeile i die Summen $a_i,b_i,c_i$. Es gilt für alle Parameter zugleich

$$
0<r_i<2\cdot10^{-9},\quad
\max_i\frac{a_i+b_i+c_i}{r_i}<0{,}801,\quad
\max_i\frac{b_i+2c_i}{r_i}<0{,}00022.
$$

Die erste Normschranke beweist die Selbstabbildung der Einheitsbox, die zweite die Kontraktion. Aus $I-D_hT=P D_x F$ folgt die Invertierbarkeit der quadratischen Matrix P. Der eindeutige Fixpunkt in jeder geprüften Box löst somit die ursprünglichen Gleichungen. Die Iterierten ab null sind stetig in den Parametern und konvergieren wegen der gemeinsamen Schranken gleichmässig. Deshalb ist der so ausgewählte Lösungszweig stetig. Es wird keine Eindeutigkeit ausserhalb der Boxen behauptet.

Alle vier Nullgewichte bleiben exakt null. Jedes andere Gewicht hat von 0 und 1 einen Abstand über $10^{-8}$. Die Zeitordnung wird mit positiven Nennern geprüft. Für jede geforderte Relation ist die Differenz der Kreuzprodukte grösser als $2\cdot10^{-5}$. Die Zeitäste bei 21, 23 und 24 sind positiv. Beide Enden sind für die [Rekonstruktion an 7](Projektion.md) neutral. Die tatsächlichen Vorgängerfelder von 7 können also nicht über dieses ganze Rechteck identisch sein.

## 3. Konsequenz für eine frühe Meldung

Wer nur die gemeinsame Präparation und die beiden Elternlisten kennt, müsste überall dasselbe Zahlenpaar ausgeben. Der grösste absolute Fehler über die Familie ist deswegen bei 6 mindestens $10^{-5}$ und bei 7 mindestens $10^{-3}$. Die Schranken folgen aus den gegenüberliegenden Intervallenden.

Auch eine einzige zusätzliche **stetige reelle** Meldung über die Lösung reicht nicht zur exakten Bestimmung beider Summen. Sei $g(u,v)$ die Meldung entlang des stetigen Lösungszweigs. Auf dem Rand des Parameterquadrats wechselt $g(p)-g(-p)$ beim Gang von einem Punkt zu seinem Gegenpunkt das Vorzeichen oder ist schon null. Also gibt es zwei gegenüberliegende Randpunkte mit derselben Meldung. Mindestens eine ihrer Koordinaten unterscheidet sich um zwei. Jede Auswertung der gemeinsamen Meldung verfehlt somit an mindestens einem der Punkte eine der beiden Summen um mindestens die zugehörige halbe Intervallbreite. Für die Auswertung selbst ist keine Stetigkeit nötig.

Der Satz betrifft eine stetige Meldung zusätzlich zur festen Präparation, ohne die später im Wachstum verfügbaren Felder. Er schliesst weder unstetige Kodierungen noch eine neue Regel aus, die nur eine Teilklasse dieser Fortsetzungen erzeugt. Eine solche Auswahlregel bleibt herzuleiten. Die [zehn diskreten Fälle](Abschlussprobe.md) benötigen keinen freien Anteil und liefern eine davon unabhängige Gegenprobe.
