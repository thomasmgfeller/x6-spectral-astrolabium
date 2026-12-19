# Kann X6 den A7-Zweig selbst auswählen?

<div class="lead">

Die Quellen 17 und 20 haben nur Ereignis 0 in ihrer Vergangenheit. Ab einer Zeitdifferenz $h$ schwächt Leser 18 den früheren Eingang um $\varepsilon=10^{-11}$ ab. Für A7 gilt $c_{17,18}-c_{20,18}=-\varepsilon$. Können die Quellen den nötigen Zeitvorsprung selbst erzeugen?

</div>

<div class="finding">

**Ergebnis der gemeinsamen Prüfung**

Unter symmetrischen Anfangsdaten und einer eindeutigen, umbenennungskovarianten Vorwärtsregel bleibt die Differenz null. Auch eine vorab ausgeloste Orientierung genügt nicht, wenn die spätere Uhr 8 unabhängig einstellbar bleiben soll. Wir haben diese Bedingung an allen inneren Gleichungen der Variante A geprüft.

</div>

<nav aria-label="Inhalt">
<a href="#symmetrie">01 · Was die Quellen wissen</a> <a href="#schnitt">02 · Sechs festgelegte Ausgänge</a> <a href="#rang">03 · Prüfung aller Sollzeilen</a> <a href="#versuch">04 · Die spätere Uhr variieren</a> <a href="#beweis">05 · Drei Zweige im ganzen Intervall</a> <a href="#zufall">06 · Was Zufall leisten kann</a> <a href="#kontrollen">07 · Gegenproben</a> <a href="#entscheid">08 · Forschungsentscheid und Daten</a>
</nav>

### Was sich ausschliessen lässt

| Frage | Ergebnis |
|:--|:--|
| Kann eine symmetrische, deterministische lokale Regel einen Arm bevorzugen? | Nein. Der Quellentausch lässt jede zulässige Eingangsinformation unverändert. |
| Können die bereits entstandenen Felder bei einer freien späteren Wahl an 8 unverändert bleiben? | Nein, sofern die sechs untersuchten inneren Bilanzen weiter gelten. Sie fixieren alle drei Zeiten und Gewichte an 8, 9 und 10. |
| Können spätere Zeiten selbst Ausgaben eines früheren Prozesses sein? | Ja, als Möglichkeit. Es fehlt ein Gesetz, das die frühere Aufspaltung und die dazu passende Fortsetzung erzeugt. |

### Der neue Versuch

In fünf Randaufgaben variieren wir allein die Uhr 8 über ein ganzes Intervall. Alle vier Hilfsimpulse können reagieren. Für jede Aufgabe beweisen wir in einer gemeinsamen Umgebung genau drei stationäre Lösungen pro Einstellung. Der nötige Betrag der Impulsdifferenz wächst auf beiden äusseren Lösungen streng mit der Uhr 8.

**Leseschlüssel.** Ereignisnummern sind Namen im Datensatz. Die kausale Reihenfolge enthält $17,20\prec18\prec7\prec8\prec9\prec10$. Die Endstelle $T=N-1$ ist mit 18 unvergleichbar. Deshalb ist der neue Test an 8 aussagekräftiger für die Frage einer späteren freien Einstellung.

Endliche Variante A, N25 und N26. Alle Grössen sind dimensionslos. Interne mathematische Prüfung der Studie [#578](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/578). P3 bleibt auf HOLD.

## 01 · Was die Quellen wissen {#symmetrie}

Eine Vorwärtsregel ist hier **kausal**, wenn jedes Ereignis ausschliesslich seine typisierten Eingaben und seine kausale Vergangenheit verwendet und entstandene Felder anschliessend fest bleiben. Sie ist **autonom** für die Zweigwahl, wenn weder der auszuwählende Arm noch ein vorbereiteter ungleicher Paarzustand oder eine spätere Randantwort vorausgesetzt wird. Wir unterscheiden eine eindeutige Regel und eine Verteilung über zulässige Übergänge.

### Die tatsächliche Ordnung

Schreibe $a=17$, $b=20$, $r=18$. In beiden Originalordnungen gilt

$$
J^-(a)=J^-(b)=\{0\},\qquad
J^-(r)=\{0,1,2,15,16,17,20\}.
$$

Die direkten Nachfolger beider Quellen sind **18 und 22**. Die vereinfachte Angabe eines einzigen Nachfolgers im ursprünglichen Axiomentext war falsch. Die gesamten Nachfolgermengen sind dennoch gleich. 22 und 18 sind unvergleichbar. Die Vertauschung $a\leftrightarrow b$ erhält die Ordnung, die fünf Marken, die paarneutralen Kopplungen und alle 76 Paare von Sollzeiten. Sie ist auch auf jedem vorgängerabgeschlossenen Teil mit beiden Quellen zulässig, solange die Eingaben symmetrisch sind.

### Satz 1 · Eindeutige Vorwärtswahl

Jede deterministische, mit Isomorphismen verträgliche Vorwärtsregel aus diesen symmetrischen Daten hat

$$
x=t_b-t_a=0,\qquad P=\pi_b-\pi_a=0,\qquad
\delta=c_{br}-c_{ar}=0.
$$

**Beweis.** Sind die Eingaben eines Schrittes unter dem Tausch fest, so ist seine eindeutige Ausgabe unter demselben Tausch fest. Für die unvergleichbaren Quellen liefern die isomorphen markierten Vergangenheiten dieselbe Aussage, unabhängig von der Reihenfolge ihrer Verarbeitung. Induktion entlang der Ordnung erhält die Symmetrie. Jede der drei Differenzen wechselt beim Tausch ihr Vorzeichen. Also verschwindet sie. Eine für beide identisch verwendete Zufallszahl ändert den Beweis bei festgehaltenem Zufallswert nicht.

Das Vorzeichen ist hier durch $\delta=c_{20,18}-c_{17,18}$ definiert. Der benannte A7-Fall hat $\delta=+\varepsilon$. Eine Regel für ein ungeordnetes Paar kann einen Betrag vorgeben, ohne einen Arm auszuzeichnen. Die Zuweisung der Werte an die konkreten Eingänge ist dann noch offen.

### Was die Stationarität am Anfang hergibt

In S1 gilt $t_Z=\tau+(I+\mathbf1\mathbf1^\top)\pi/K$ für $Z=(15,a,b,22)$. Die gemeinsame Verschiebung hebt sich in $x=P/K$ auf. Beschränkt man die Wirkung auf $\{0,a,b\}$ und hält die symmetrischen Anteile fest, bleibt wegen $w_a=w_b=0$ für den Differenzmodus

$$
\mathcal I_{\mathrm{Paar}}=-Px/2+P^2/(4K).
$$

Freie Variation beider Grössen ergibt $P=x=0$. Behandelt man die Quellen als offene Schnittstellen, ist eine Reaktion möglich. Dann fehlt gerade die Gleichung, die ihren Wert vorab bestimmen müsste. Eine Stationaritätsforderung auf jedem Teilstück ist keine Voraussetzung von Satz 1.

## 02 · Sechs Ausgangsdaten aus der Vergangenheit von 8 {#schnitt}

### Satz 2 · Eindeutige Fortsetzung an drei Ausgängen

Für N25 und N26 sei $H=J^-(8)$. Diese Menge hat 19 Ereignisse. Gegeben seien dort alle Zeiten, Gewichte und die lokalen Geräte- und Stellerdaten. Die sechs inneren Zeitgleichungen an

$$
I=(11,12,13,14,18,7)
$$

bestimmen in jeder zulässigen stationären Fortsetzung **höchstens ein** Tupel $(t_8,t_9,t_{10},w_8,w_9,w_{10})$. Die Fortsetzungsgeometrie und das Kopplungsgesetz bleiben fest. Die Aussage setzt die in Abschnitt 03 genannten S1/S2-Grenzen voraus.

### Beweis durch Elimination

Für feste Kopplungen trägt $-\tfrac12 c_{ij}w_j(t_j-t_i)^2$ zur Zeitgleichung an $i$ den Term $c_{ij}w_j(t_j-t_i)$ bei. Alle Vorgänger der sechs Orte liegen in $H$. Ausserhalb von $H$ haben sie nur Nachfolger aus $\{8,9,10\}$. Der S2-Geräteterm an 18 und der Steller an 7 gehören bereits zur inneren Rechnung. Die reine Kantenreaktion ist
$$
J_i=\sum_{i\prec j}c_{ij}w_j(t_j-t_i)-w_i\sum_{k\prec i}c_{ki}(t_i-t_k).
$$
In den sechs Zeilen kommen bei 7 der Term $-2^{21}(t_7-7)$ und bei 18 der Term $\varepsilon w_{18}h(1-s^2)/4$ hinzu. Die Paarwerte aus Abschnitt 05 sind dabei schon in $J_i$ enthalten.

Setze $d_j=w_jt_j$ und fasse die sechs äusseren Variablen als $z=(d_8,d_9,d_{10},w_8,w_9,w_{10})^\top$ zusammen. Sei $b_i$ die negative Zeitvariation aller innerhalb von $H$ liegenden Terme. Die Gleichungen lauten

$$
Mz=b,\qquad M_{i,:}=(R_i,-t_iR_i),\qquad
R=\begin{pmatrix}
-8&0&0\\
16&-8&0\\
16&-8&0\\
-9&16&-8\\
-9&16&-8\\
1&-9&16
\end{pmatrix}.
$$

Die Reihenfolge der Zeilen ist $I$. Die Determinante ergibt sich durch Subtraktion der Zeilen gleicher Kopplung und anschliessende Entwicklung. Das Prüfprogramm kontrolliert alle 720 Permutationen symbolisch.

$$
\det M=-950272\,(t_{13}-t_{12})(t_{18}-t_{14})(t_7-t_{11}).
$$

Alle drei Faktoren sind von null getrennt. Also ist $z$ eindeutig. Wegen $w_j>0$ gilt $t_j=d_j/w_j$. Damit ist der Satz bewiesen.

### Direkte Kontrolle an 18

Bleiben alle übrigen fünf Ausgangswerte fest, ändert eine Verschiebung $\Delta t_8$ die Zeitgleichung an 18 um $-9w_8\Delta t_8$. Schon diese einzelne Zeile verbietet eine solche Änderung bei gleichem $H$. Satz 2 schliesst darüber hinaus eine Kompensation über die fünf anderen Werte aus.

## 03 · Weshalb die Matrix regulär bleibt {#rang}

Der Nachweis gilt für die beiden vorgegebenen Ordnungen, die 76 Originalzeilen H und G, strikt geordnete Zeiten und die S1-Gewichtsgrenzen. Es gelten $0\le W\le4096$, $K\ge 2^{21}$, $|\pi_i|\le10^{-7}$, $\varepsilon=10^{-11}$ und die festen fünf übrigen Änderungen. An 18 erlauben wir für die Abstandskontrolle jede feste Aufteilung $-1\le s\le1$ mit $0\le h\le1$. Satz 2 verwendet dabei dasselbe durch den Zustand in $H$ festgelegte Gerät.

Die Grundkopplungen für null bis drei Zwischenereignisse sind $(1,-9,16,-8)$, danach null. An $15\to16$, $16\to18$ und $18\to7$ gilt $1-\varepsilon$, an $22\to7$ gilt $-81/8$ und an $22\to21$ gilt $20225/256$.

### Von den Quellzeiten zu den Nullstellen

Für jede Quelle gilt $|t_i-\tau_i|\le5\cdot10^{-7}/2^{21}$. Die Normzeilen lauten $F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2=0$ mit dem zusätzlichen S2-Term an 18. Die Rechnung verwendet exakte rationale Teststellen und überprüft Vorzeichen der Polynome auf ganzen Eingangsintervallen. An 18 und 21 werden beide Wurzeln zugelassen.

Für die Teststellen $y$ an 18 liegen $y,t_a,t_b$ zwischen 4 und 6. Die Änderung der beiden gewichteten Quadrate gegenüber der scharfen A7-Referenz ist zusammen höchstens $8\varepsilon$. Der Geräteterm $-\varepsilon(y-(t_a+t_b)/2)h(1-s^2)/2$ trägt höchstens $\varepsilon$ im Betrag bei. An allen vier Teststellen je Zeile ist $|F_{18}^{\mathrm{ref}}|>1{,}2406\cdot10^{-8}>9\varepsilon$. Beide Vorzeichenwechsel bleiben erhalten. Als quadratisches Polynom hat die Zeile damit keine weitere Wurzel.

### Schranke für die Uhr 3

Für $t_3\ge4$ wäre die lineare Normzeile $F_4(y)$ bereits bei $y=t_3$ negativ und weiter fallend. Also $t_3<4$. Aus $F_{13}=0$ folgt $5(t_{13}-t_3)^2<19$ und damit $t_4,t_5,t_6,t_{13}<6$. Wert und Steigung der nach oben geöffneten Zeilen 11 und 23 sind bei 25 bzw. 30 positiv. In N26 gilt für 24 dieselbe Schranke wie für 23. Daraus folgt

$$
|J_3|\le3\cdot6+16\cdot25+8\cdot6+2\cdot8\cdot30+26\cdot4=1050.
$$

Mit $J_3=2^{21}(t_3-19/6)-(W-2048)$ folgt $3{,}165<t_3<3{,}169$. Acht aneinandergrenzende Teilintervalle pro Sollzeile decken den Bereich ab. Für die beiden Ordnungen sind die benötigten Eingangszeilen identisch. In den 608 gemeinsamen Intervallrechnungen gilt

$$
t_{12}-t_{13}>0{,}10957,\quad t_{14}-t_{18}>0{,}60341,\quad
t_7-t_{11}>1{,}60522.
$$

Damit ist $|\det M|>100852$. Der Wert ist kein Mass für die Genauigkeit einer Messung bei kleinen Gewichten.

## 04 · Ein Eingriff an der späteren Uhr {#versuch}

Satz 2 gilt bei vollständig bekannter Vergangenheit von 8. Um zu prüfen, ob speziell das Quellenpaar betroffen ist, lösen wir die stationären Gleichungen erneut und lassen **alle inneren Felder** reagieren. Wir verwenden die fünf Aufgaben aus [#578](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/578) mit jeweils sieben gehaltenen Anschlusswerten und vier freien Hilfsimpulsen. Für jede Aufgabe variieren wir nur

$$
u=t_8\in[8{,}5499999,\;8{,}5500001].
$$

Fest bleiben $t_9=12$, $t_{10}=22{,}5$, $t_T$ und das zugehörige Tripel $w_8,w_9,w_{10}$ aus dem Archiv. Die Tripel stammen aus früheren gerundeten Lösungen. Sie werden innerhalb einer Zeile nie angepasst. Über alle Versuche gelten H32, $W=2049$, $K=2^{22}$ und $h=\varepsilon\cdot0{,}001901/K$.

### Satz 3 · Fortsetzung und lokale Vollständigkeit

Für jede der fünf Aufgaben gibt es in der in Abschnitt 05 angegebenen gemeinsamen Umgebung für **jedes** $u$ genau drei stationäre Lösungen. Eine hat $P=0$, die beiden anderen haben entgegengesetzte Impulse im Differenzmodus. Auch die Reihenfolge der beiden Uhren kehrt sich um. Die beiden äusseren Lösungen werden durch Quellentausch identifiziert. Auf ihnen gilt

$$
5{,}996\cdot10^{-14}<\frac{d|P|}{du}<6{,}026\cdot10^{-14}.
$$

| Ordnung | $t_T$ | $10^{14}\lvert P\rvert$ am Mittelpunkt | $10^{14}\,d\lvert P\rvert/du$ im Intervall |
|:--|--:|--:|--:|
| N25 | 10,96 | 1,990041 | 6,0117 bis 6,0256 |
| N25 | 10,98 | 2,003292 | 6,0038 bis 6,0177 |
| N25 | 11,00 | 2,016543 | 5,9960 bis 6,0099 |
| N26 | 8,43 | 1,993889 | 6,0056 bis 6,0195 |
| N26 | 8,44 | 2,005814 | 5,9986 bis 6,0124 |

Beträge gerundet, Ableitungsschranken nach aussen gerundet. Für $m=(t_a+t_b)/2$ gilt auf **allen drei** Lösungen

$$
-3{,}87\cdot10^{-8}<\frac{dm}{du}<-3{,}83\cdot10^{-8},
\qquad 0{,}24335<\frac{dw_{16}}{du}<0{,}24406.
$$

Die beiden Endwerte von $|P|$ unterscheiden sich damit um mehr als $1{,}1992\cdot10^{-20}$. Ein vorab fest gewählter Betrag verfehlt mindestens einen Endwert um mehr als $5{,}996\cdot10^{-21}$. Dieser Schluss gilt ohne Wahrscheinlichkeitsannahme.

Die Uhr 8 verändert bei erneuter stationärer Lösung die erforderlichen früheren Daten. Diese Abhängigkeit gilt für das Randproblem. Die Rechnung beschreibt keinen zeitlich rückwärts laufenden physikalischen Prozess.

## 05 · Beweis für das gesamte Intervall {#beweis}

### Welche Zweige sind möglich?

Setze $D=t_{18}-m$, $w=w_{18}$, $L=\sum_{a\prec j}c^{(0)}_{aj}w_j$ mit Paarwerten eins am Leser, $B=K+L-\varepsilon w/2$ und $G=\varepsilon wD$. Der Zusatz zur S1-Wirkung ist

$$
U=\frac{\varepsilon w}{2}\left[D^2+\frac{x^2}{4}
+D\left(xs+\frac h2(1-s^2)\right)\right].
$$

Die Paarwerte sind $c_{ar}=1-\varepsilon(1+s)/2$ und $c_{br}=1-\varepsilon(1-s)/2$. Die S2-Regel maximiert $U$ in $s\in[-1,1]$. Es folgt $s=\max(-1,\min(1,x/h))$. Die Quellengleichungen liefern $P=Kx$ und $Bx=Gs$. Die Intervallrechnung verifiziert in der ganzen Suchbox $B>0$ und $1{,}0468<G/(Bh)<1{,}0608$. Im Inneren erzwingt $x(B-G/h)=0$ daher $x=0$. Übrig bleiben die drei Polynomsysteme für $s=0,+1,-1$.

### Gemeinsame Suchbox und Kontraktion

Sei $f$ der Vektor der 34 bzw. 36 Pflichtableitungen bei festem $s$, einschliesslich des Geräteterms. Zentrum $y_0$ ist je Aufgabe der archivierte neutrale Näherungspunkt bei $u_0=8{,}55$. Wir verwenden für alle drei Systeme dieselbe Box $|y_i-y_{0i}|\le r d_i$ mit $r=10^{-7}$. Die Faktoren $d_i$ sind $10^{-3}$ für freie Zeiten, $10^{-2}$ für freie Gewichte ab Index 23, sonst eins. Auch $d_u=1$.

Sei $C$ eine rationale Näherungsinverse von $f_y$ am Zentrum des jeweiligen Polynoms. Verwende die nach $d_i$ gewichtete Maximumsnorm. Für $T(y,u)=y-Cf(y,u)$ gelten

$$
e=\frac{\|Cf_0\|}{r}<1{,}01\cdot10^{-7},\qquad
v=-Cf_{u,0},\quad \|v\|<0{,}245,\qquad
\|[T_y,T_u-v]\|\le q<4{,}77\cdot10^{-5}.
$$

Für die letzte Schranke addiert man zur gewichteten Zeilensumme von $I-Cf_{y,0}$ je Zeile $i$ den Ausdruck $r\sum_{k,l}|(Cf'')_{ikl}|d_kd_l/d_i$ über alle Variablen samt $u$. Die zweite Ableitung von $f$ ist konstant. $C$ ist invertierbar, da schon der lineare Fehler kleiner als eins ist. Aus $e+\|v\|+q<1$ folgen Selbstabbildung und Kontraktion für jedes $u$.

### Rückkehr zum echten Vergleichsgesetz

Eindeutigkeit und Symmetrie erzwingen bei $s=0$ Gleichstand. Die invertierbare Jacobi-Matrix garantiert lokal differenzierbare Lösungen, die wegen Eindeutigkeit zusammenpassen. Bei $s=\pm1$ folgt $x=sG/B$ und damit echte Sättigung. Die Impulse der Lösungen liegen unter $2{,}5\cdot10^{-8}$ im Betrag. Die Fixpunktgleichung liefert $\|y'-v\|\le q\max(1,\|y'\|)$, also $\|y'\|\le1$ und $\|y'-v\|\le q$. Einsetzen in $|P|=KG/B$ auf den äusseren Zweigen und in $t'_Z=(I+\mathbf1\mathbf1^\top)\pi'/K$ auf allen Zweigen ergibt die behaupteten Schranken. Zusätzlich wurden alle 30 Endpunkte separat eingeschlossen.

## 06 · Kann Zufall einen Zweig wählen? {#zufall}

### Eine Entscheidung über den Arm

Sei die Verteilung des Paarzustands unter Vertauschung invariant. Dann sind die Wahrscheinlichkeiten der beiden äusseren Orientierungen gleich. Bedingt auf volle Aufspaltung und bei positiver Wahrscheinlichkeit dafür erhält jeder benannte Arm Wahrscheinlichkeit $1/2$. Die Gesamtwahrscheinlichkeit der Aufspaltung bleibt frei. Zum Beispiel ist jede Mischung mit Gewichten $(p/2,1-p,p/2)$ auf den drei Lösungen eines festen Randproblems symmetrisch.

Für einen vorab typisierten Zweierausgang könnte der gemeinsame Vorgänger 0 die beiden Vorzeichen einer gleichverteilten Permutation von $(+1,-1)$ ausgeben. Die Projektionen dieses **zusätzlichen** Gesetzes sind auf allen 976 vorgängerabgeschlossenen Teilmengen der beiden Ordnungen und 3018 unmittelbaren Einschränkungen konsistent. Ereignis 1 muss dabei als eigener Anfangskanal markiert sein. Die Rechnung betrifft die Vorzeichen. Sie setzt einen gemeinsamen Paarmechanismus voraus und liefert keinen Impulsbetrag.

Sind stattdessen $l$ Plätze austauschbar, gibt es unter $l(l-1)$ geordneten Paaren höchstens $2\lfloor l^2/4\rfloor$ Paare mit entgegengesetzten, von null verschiedenen Werten gleicher Grösse. Denn bei $k$ positiven Werten sind es höchstens $2k(l-k)$. Eine zufällig permutierte, möglichst gleichmässige Aufteilung auf zwei Gegenwerte erreicht die Schranke. Für ein vorab bestimmtes Paar folgt bei beliebig fortsetzbarer Austauschbarkeit die Obergrenze $1/2$. Diese Zusatzbedingung ist für die zwei X6-Quellen nicht vorgeschrieben.

### Eine Entscheidung über den Betrag

Angenommen, die Uhr $U$ an 8 wird später **unabhängig** von der bereits entstandenen Präparation gewählt und hat keine Punktmassen. Fixiere eine der fünf Familien. Nach Satz 3 ist der nötige Betrag auf beiden äusseren Zweigen dieselbe streng wachsende Funktion $p_*(u)$. Zu jedem vorab gebildeten Betrag $p$ passt höchstens ein $u$. Bedingen auf $p$ ergibt daher

$$
\Pr\{ |P_{\text{früh}}|=p_*(U)\}=0.
$$

Das gilt sogar bei beliebiger gemeinsamer Zufallsquelle. Lässt man den neutralen Zweig zu, passt ein vorab erzeugtes Uhrmittel $m$ zu höchstens zwei Werten von $u$, da beide äusseren Zweige dasselbe Mittel haben und jede der beiden Funktionen streng fällt. Die exakte Trefferwahrscheinlichkeit bleibt null.

### Eine Schranke bei endlicher Toleranz

Bei gleichverteilter Uhr $U$ und erlaubtem Betragsfehler $\eta$ ist die Trefferwahrscheinlichkeit höchstens

$$
\min\!\left(1,\frac{2\eta}{(2\cdot10^{-7})(5{,}996\cdot10^{-14})}\right).
$$

Für $\eta=10^{-22}$ sind das weniger als $1{,}668$ Prozent. Dies ist ein mathematischer Test unter einer gewählten Eingriffsverteilung. X6 enthält keine solche Wahrscheinlichkeitsvorgabe. Wenn 8 selbst aus dem früheren Zustand folgt, entfällt die Unabhängigkeitsannahme.

## 07 · Gegenproben und mögliche Auswege {#kontrollen}

### Was ohne Antwort des Lesers geschieht

Entfernt man nur den Term $Gs$ aus der ungeraden Quellengleichung, bleibt $Bx=0$. Da $K\ge2^{21}$ und der übrige Beitrag zum Koeffizienten im Betrag höchstens 67 ist, folgt $x=0$. Entfernt man sämtliche Beiträge von 18 in beiden Quellengleichungen, ist der entsprechende Faktor $K+L-w>0$. Wieder folgt $x=0$. Die Uhrenregel am Leser bleibt jeweils dieselbe.

Auf den 20 früheren äusseren Lösungen liegt der Betrag der Restdifferenz des ersten Versuchs zwischen $1{,}99\cdot10^{-14}$ und $2{,}017\cdot10^{-14}$. Im zweiten Versuch bleiben an allen 60 geprüften Einzelgleichungen der 30 alten Lösungen Restbeträge über $0{,}00199$. Die Eingriffe verändern gezielt die Reaktionsgleichungen. Eine neue gemeinsame Wirkung oder eine vollständig retardierte Theorie ist damit nicht gegeben.

### Eine instabile Mitte entscheidet noch keinen Zweig

Setze $v=x/h$, $g=G/(Bh)$ und friere die übrigen Felder einer Lösung ein. Für die Hilfsiteration $v_{n+1}=g\max(-1,\min(1,v_n))$ ist null bei $g>1$ instabil und bleibt aus exakter Null exakt erhalten. Ein beliebig kleiner vorgegebener Unterschied wird verstärkt. Bei einer Verzögerung um einen Schritt und Start $v_{-1}=-1,v_0=1$ folgt sogar $-g,+g,-g,+g,\ldots$.

Das Beispiel verwendet die späteren Gewichte in $B,G$ und schreibt den Quellenzustand erneut. Ein echter Einwegleser berechnet $s$ aus den angelieferten Uhrzeiten. Er ändert ihren früheren Abstand nicht.

### Zwei Fortsetzungen mit gleichem Eingang

Wir haben zusätzlich die 22 ursprünglichen A7-Lösungen mit vorgegebenem Impuls neu eingeschlossen. In jedem der elf N25/N26-Paare sind alle Zeiten und Gewichte aus $J^-(18)$ identisch. Die Zeiten an 16 und 18 sind jeweils dieselbe einfache Nullstelle, wie die strikt negative Ableitung auf der gemeinsamen Hülle zeigt. Der Leser liefert in beiden Fällen dieselbe Zeit und dieselbe A7-Antwort. Sein Gewicht unterscheidet sich jedoch um mehr als $2{,}2252\cdot10^{-13}$.

Das schliesst für diese Paare eine eindeutige Berechnung **des ganzen Leserzustands** aus diesen Eingangsdaten aus. Es lässt die bedingte Auslese intakt. Die beiden weiteren Ausgangszeiten 9 und 10 sind in keinem Paar beide gleich gehalten. Auch andere Lösungen sind möglich.

### Kontrolle an den älteren zehn Aufgaben

Unter den drei archivierten Lösungen je Aufgabe trennen sich bei bekannter Ordnung und bekanntem Randmodus die Bereiche für $w_{16}$ verschiedener Endzeiten um mehr als $2{,}0485\cdot10^{-4}$. Diese Kontrolle betrifft die damaligen Lösungsboxen. In der Reihe mit sieben Randwerten ändern sich zwischen den Aufgaben auch drei Ausgangsgewichte. Der neue Versuch an 8 vermeidet diese Mehrfachänderung.

## 08 · Forschungsentscheid und Reproduktion {#entscheid}

### Was trägt und was offen ist

**Für die unveränderte lokale X6-Dynamik ist keine autonome A7-Auswahl hergeleitet.** Aus symmetrischem Anfangszustand verbietet Satz 1 die deterministische Auswahl eines bestimmten Arms. Ohne Armbezeichnung sind die beiden Spiegelzweige isomorph. Die Frage, warum überhaupt eine Aufspaltung statt Gleichstand entsteht, bleibt auch dann bestehen.

Für eine unveränderliche Vergangenheit von 8 sind die sechs Anschlusswerte an 8, 9 und 10 durch die Stationarität festgelegt. Das begrenzt die zulässigen Eingriffe. Insbesondere kann man die Uhr 8 nicht frei variieren, alle früheren Felder festhalten und gleichzeitig alle bisherigen inneren Gleichungen verlangen. Dieser Befund gilt auch für zufällig erzeugte frühere Zustände, wenn die Randwahl unabhängig erfolgt.

### Eine mögliche Vorwärtsrechnung

Die sechs Gleichungen lassen sich auch vorwärts lesen. Liegt eine zulässige Geschichte bis vor 8 vor, ergibt sich ein Kandidat für die drei späteren Zeiten und Gewichte aus $M^{-1}b$. In den 30 Archivzentren wurden alle 180 Werte ohne Verwendung der sechs Zielwerte rekonstruiert. Der grösste Unterschied zur gespeicherten Zeit liegt unter $4{,}68\cdot10^{-70}$, der zu einem Gewicht unter $4{,}55\cdot10^{-74}$. Das prüft die Algebra an hochgenauen Zentren. Die sechs Gleichungen allein garantieren keine vollständige zulässige Fortsetzung.

Auch die Funktion $p_*(u)$ ist lokal umkehrbar. Jeder Betrag zwischen den beiden Endwerten legt in der jeweiligen Familie genau eine passende Uhr 8 fest. Diese Umkehrbarkeit liefert noch keinen Grund für die anfängliche Wahl des Betrags. Die gesamte Fortsetzungsform der Ordnung und die übrigen Randdaten sind bei diesem zweiten Schluss vorgegeben.

Der nächste entscheidende Test wäre ein Quellenprozess am gemeinsamen Vorgänger 0 mit eigener Bilanz. Er müsste vor jeder Rechnung der Zukunft die Paarzustände und ihre Verteilung festlegen. Die Uhren und Gewichte an 8, 9 und 10 wären dann Vorhersagen. Ein vorab definierter Abbruch bei unzulässigen Gewichten müsste als Misserfolg gezählt werden. Ein stilles Verwerfen solcher Läufe würde die Anfangsverteilung nachträglich ändern.

### Daten und Nachrechnung

Grundlagen sind [S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/572), [S2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/573), [S3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/575), [S4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/576), die [Axiomenprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/577) und der [Existenznachweis auf Stand 5f42122](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/5f42122e81c9ce957783d8bf2a1b3d30e4ea1ef4). Das Paket enthält das unveränderte Prüfverzeichnis des Existenznachweises und zwei unveränderte S4-Dateien. Fünf Agenten prüften Teilfragen. Die Rechnung ist projektintern.

Im entpackten Hauptordner startet `python3 -IBS verify.py` mit Python 3.12 die vollständige Offlineprüfung. Sie vergleicht acht alte und acht neue Ausgaben bytegenau. Die allgemeinen Beweise stehen im Bericht. Die endlichen Gleichungen und Schranken werden mit rationaler Arithmetik geprüft. P3 bleibt auf HOLD.
