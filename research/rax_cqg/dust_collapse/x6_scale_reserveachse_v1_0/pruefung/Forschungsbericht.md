# Wie lange hält die Rückstellung?

**Zwei Einsätze mit dem bisherigen Gerät, mindestens 512 mit einer zusätzlichen Kopplung.** Das ist die garantierte Zahl vollständig freigegebener Übergaben, wenn die Lage und das Tempo jeder neuen Reserveachse unabhängig um höchstens $1/16\,384$ abweichen. Der Versuch betrifft die mechanische Erweiterung von X6-SCALE an Adresse 18.

Im Beispiel der [Vorstudie #593](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/593) führte ein gleichbleibender Fehler beim vierten Einsatz zur verfrühten Abschaltung. Wechselt das Vorzeichen zwischen den ersten beiden Trägern, kann der Schalter bereits im dritten Einsatz zu früh abschalten. Diese Grenze ist für die bisherige Kopplung und die untersuchte Eingangsmenge scharf.

## Was die zusätzliche Kopplung leistet

| Prüfgrösse | Ergebnis für 512 Einsätze |
|:--|:--|
| Schalterstand beim nächsten Anlauf | Fehler kleiner als 0,01021 Zeiteinheiten |
| Schaltertempo nach dem Tausch | Abweichung unter 0,002263 bei Solltempo 1 |
| Vorlauf am spätesten freien Austritt | Unter 0,00800 bei einer Reserve von 1/112 |
| Zusätzliche Trägheitskraft | Unter 30 je Komponente in normierten Einheiten |

Die neue Kopplung verschiebt den Stand von Schalter und Archivuhr abhängig vom jeweiligen Impuls. Sie braucht keine weitere Uhr, keine zusätzliche Speicherachse und keinen gemessenen Fehler. Die gekoppelten Impulse und Geschwindigkeiten lassen sich im Kontakt jedoch nicht überall eindeutig ineinander umrechnen. Eine technische Realisierung bleibt offen.

> Eine vollständig freigegebene Übergabe kann mit einem Zeitfehler enden. Eine exakte wiederholte Rückstellung beider Schalterwerte ist bei der bisherigen Belegung der Ausgänge und beliebigen Reservefehlern ausgeschlossen.

**Interne Modellprüfung · P3 bleibt auf HOLD.** Die Bilanz umfasst alle Modellachsen und die äussere Arbeit bis zum freien Auslauf. Einen geschlossenen Kreislauf zur Wiederaufbereitung der Träger setzt sie nicht voraus.

# Was als erfolgreiche Übergabe zählt

Der Bezugstermin des $i$-ten Trägers ist $t_i=9+5(i-1)$. In der mechanischen Zeit $T=\tau-t_i$ sollen Schalter und Archivuhr den Stand $T$ bei Tempo 1 anzeigen. Phasen sind reelle Lagen. Die Kontakte werden durch Positionen ausgelöst. Die Termine bestimmen feste Abstände des Geräts.

## Die unabhängig veränderlichen Eingänge

Der Zulauf hat Flugbahn $z=cT-1/8+\varepsilon$ und Zeigerbahn $4+\delta+vT$. Wir übernehmen die Bereiche aus [#592](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/592). Bei R+ kommt die Anlaufenergie aus einem Vorrat, bei L aus der Bewegung.

| Fall | Flugtempo $c$ | Ortsfehler $\varepsilon$ | Phase $\delta$ | Tempo $v$ |
|:--|:--|:--|:--|:--|
| R+ | 7/8 bis 9/8 | ±1/16 | ±1/32 | −5/4 bis 5/4 |
| L | 31/32 bis 33/32 | ±1/64 | ±1/64 | 127/128 bis 129/128 |

Bei $T=-3/4$ sind die Fehler des Schalters $(\sigma,\alpha)$ und der Anlaufachse $b$ bei Sollzustand $(29/8,0)$ gleich $(\rho,\beta)$. Für den ersten Schalter und jedes neue $b$ beträgt die Grenze je Wert $e=1/16\,384$. Später läuft der Schalter vom letzten Ausgang weiter.

Bei $T=1/2$ hat die Archivuhr die Fehler $(s,\gamma)$. Die Reserveachse $a$ steht auf $7/8+x$ und bewegt sich mit Tempo $y$. Beide Fehler erfüllen $|x|,|y|\le r$. Die Achsen $a$ und $b$ sind verschieden. Schalter, Archiv und beide Achsen haben jeweils Masse 4. Die Archivuhr beginnt für den direkten Vergleich exakt.

## Die Freigabe

Nach dem Anlauf läuft der Schalter auf $u=\phi+(1+p)T$. Der Hauptkontakt muss vollständig innerhalb $1/16\le u\le11/16$ liegen. Der früheste Eintritt ist $T=1/12$, der späteste Austritt $T=19/28$. Beim langsamsten und spätesten R+-Anflug ist die obere Grenze genau dann verfehlt, wenn

$$
F=\phi+\frac{19}{28}p>\frac{11}{16}-\frac{19}{28}=\frac1{112}.
$$

Wir prüfen die freie Fortsetzung. Bei einer Überschreitung endet der Vergleich. Für den Zustand nach Beginn der Abschaltung wäre die teilweise geschlossene Kopplung zu integrieren.

# Ein Vorzeichenwechsel genügt

Der R+-Träger fliegt mit $c=7/8$ und $\varepsilon=-1/16$. Anfänglich liegen alle vier Gerätefehler bei $+e$. Jede weitere Anlaufachse $b$ wiederholt ihre beiden Fehler. Die Archivuhr startet genau. Beim ersten Träger gilt $x=y=-e$.

<!--WECHSEL-->

Die Grafik zeigt den Vorlauf $F$. Die beiden Reihen ohne Korrektur haben dieselben ersten beiden Werte. Die Reserve des zweiten Trägers verändert erst den Schalterlauf des dritten Einsatzes. Das erklärt, weshalb ein Vergleich nur bis zum zweiten Kontakt diese Schwäche übersieht.

| Reservefolge | 2. Einsatz | 3. Einsatz | 4. Einsatz |
|:--|--:|--:|--:|
| Stets $-e$, bisher | −0,003744 | 0,006228 | 0,009997 |
| Wechsel, bisher | −0,003744 | 0,015811 | offen |
| Wechsel mit Korrektur | 0,001042 | 0,001100 | 0,001021 |

Die Zahlen sind gerundete Bahnwerte. Für die alte Kopplung schliesst die nichtlineare Intervallrechnung den Vorlauf beim dritten Einsatz nach dem Wechsel zwischen 0,015811149 und 0,015811150 ein. Selbst die Untergrenze übersteigt die verfügbare Zeit von rund 0,008929 deutlich.

> Die Vorzeichen wechseln gemeinsam in beiden Fehlern der Reserve. Ein einziges zulässiges Muster widerlegt eine Garantie für alle Folgen. Daraus folgt keine Ausfallwahrscheinlichkeit.

# Wie genau muss die Reserve sein?

Mit genauer Archivuhr und unverändertem zyklischem Tausch aus #593 ergeben sich fünf scharfe Grenzen. Für jeden Zeilenwert dürfen Lage- und Tempofehler der Reserve bei jedem Träger neu gewählt werden. Die übrigen Gerätefehler bleiben auf $e$ begrenzt.

| Grenze je Wert | Sicher | Erste mögliche Verfehlung | Vorlauf vorher höchstens | Vorlauf im Gegenbeispiel mindestens |
|:--|--:|--:|--:|--:|
| 1/16’384 | 2 | 3 | 0,005957 | 0,015811149 |
| 1/32’768 | 3 | 4 | 0,008550 | 0,010323704 |
| 1/65’536 | 6 | 7 | 0,007948 | 0,008929350 |
| 1/131’072 | 14 | 15 | 0,008856 | 0,009295086 |
| 1/262’144 | 28 | 29 | 0,008760 | 0,008929316 |

Die vorletzte Spalte ist eine obere Schranke über alle garantierten Einsätze. Die letzte ist eine untere Schranke eines einzelnen zulässigen Gegenbeispiels beim darauffolgenden Einsatz. Die kleinste hier entscheidende Differenz ist kleiner als eine Millionstel Zeiteinheit. Deshalb wird vor dem Vergleich nicht auf vier Dezimalstellen gerundet.

## Wie die Grenzen zustande kommen

Für $m$ sichere Einsätze verwenden wir bei den ersten $m-1$ Reserven jeweils $x=y=-r$. Die Reserve im Einsatz $m$ erhält $x=y=+r$. Alle anderen Einstellungen entsprechen dem langsamen, verspäteten Anflug in Abschnitt 3. Die letzte Freigabe scheitert bei $m+1$, bevor dessen Reserve den Schalter korrigieren kann.

Die Garantie folgt aus einer Rechnung mit unabhängigen Fehlergrössen. Sie berücksichtigt auch Werte zwischen den Eckpunkten. Der Gegenbeweis verwendet eine separate Rechnung entlang der gewählten Bahn. Beide Rechnungen enthalten die Rückwirkung des Ladens auf die Archivuhr.

Auch bei einer sechzehnfach genaueren Reserve bleibt die alte Konstruktion ohne Zusicherung für beliebig viele Übergaben. Im nächsten Abschnitt wird der gemeinsame Rechenschritt für die beiden Uhren hergeleitet.


# Wie sich die Fehler fortpflanzen

Beide Anläufe verwenden dieselbe Rampe. Schreibe die Eingänge zunächst als $(s,\gamma,x,y)$ und den freien Ausgang als $(f,p_a,d,q)$. Im Schalteranlauf werden die Eingänge durch $(\sigma,\alpha,\rho,\beta)$ und die ersten Ausgänge durch $(\phi,p)$ ersetzt. Die Zeit des Archivmoduls ist um $5/4$ verschoben.

## Von der ruhenden zur laufenden Achse

Die unabhängige Variable $\xi$ der Rampe wächst von $-1/2$ bis $-1/4$. Für $X=4\xi+2$ und Ableitungen nach $\xi$ setzen wir

$$
b_0=X^5(126-420X+540X^2-315X^3+70X^4),\quad
K=\frac{(b_0')^2}{1-b_0^2}.
$$

Der Grenzwert von $K$ rechts ist null. $D$ ist die Abweichung der anlaufenden Achse von ihrer Sollbahn mit Steigung $b_0$. $P$ misst den Gangfehler der antreibenden Uhr, $Q$ die Tempoabweichung der Achse von $b_0$ und $L$ den Zeitversatz beim Erreichen von $\xi$. Mit $\Delta=(1/4-s)/(1+\gamma)$ gilt

$$
(D,P,Q,L)_0=(x+y\Delta,\gamma,y,\Delta-1/4).
$$

Das Potential $2(1-b_0^2)-4b_0'D+2KD^2$ aus #592 ergibt

$$
(1+P)\begin{pmatrix}D'\\P'\\Q'\\L'\end{pmatrix}
=\begin{pmatrix}Q-b_0P\\(b_0''+K b_0)D-K'D^2/2\\-KD-b_0'P\\-P\end{pmatrix}.
$$

Am Ende sind $p_a=P$, $q=Q$, $f=-L+p_a(1/4-L)$ und $d=D-L+q(1/4-L)$. Die Archivuhr hat dann den freien Stand $T+f+(T-5/4)p_a$. Die Reserve zeigt $T+d+(T-5/4)q$.

Der zyklische Tausch gibt die Archivuhr an den Schalter, die geladene Reserve an das Archiv und den früheren Schalter an den Träger weiter. Bei fünf Zeiteinheiten Abstand folgen ohne weitere Korrektur

$$
(\sigma',\alpha')=(f+3p_a,p_a),\qquad
(s',\gamma')=(d+17q/4,q).
$$

# Warum eine genauere Reserve allein nicht reicht

Im unveränderten Modell genügt ein beliebig kleiner, wiederholter Lagefehler für eine vorzeitige Abschaltung nach endlich vielen Einsätzen. Das gilt ebenso für einen reinen Tempofehler mit dem gewählten Vorzeichen. Archivuhr und Schalter starten hier exakt. Wir verwenden die langsame, späte R+-Bahn, unbelastete Übergaben und ein genaues $b$.

## Eine gerichtete Drift

Für $0<r\le 1/262\,144$ und $0\le s\le 0{,}01$ gelten folgende Schranken. Die letzte Spalte bezieht sich auf den **nächsten** Hauptkontakt. Sein Vorlauf hängt vom Archivstand vor der jetzigen Ladung ab.

| $(x,y)$ | $0\le\gamma/r\le$ | $(s'-s)/r$ | $\lvert F_{i+1}-s\rvert /r$ unter |
|:--|--:|:--|--:|
| $(-r,0)$ | 13 | 45 bis 63 | 61 |
| $(0,-r)$ | 5 | 13 bis 21 | 20 |
| $(-r,-r)$ | 17 | 58 bis 82 | 80 |

Zur Prüfung setzen wir $\gamma=r g$ und teilen $D,P,Q,L+s$ durch $r$. Die ersten drei Grössen am Start sind dann $x/r+(y/r)\Delta,g,y/r$. Die vierte ist $-g\Delta$. $L$ wirkt auf keine rechte Seite zurück. Der nichtlineare Restantrieb enthält mindestens zwei Fehlerfaktoren. Die auf $r$ bezogenen Restschranken für den grössten Wert gelten deshalb auch für kleinere Werte.

Die Werte in der Tabelle stammen aus nach aussen gerundeten Rechnungen mit 4’096 Teilintervallen. Sowohl der früheste als auch der späteste mögliche Einsatz mit verfehltem Fenster lässt sich für dieses Beispiel eingrenzen. Bei den Driftgrenzen $a r,b r$ und dem Fehlerbetrag $c r$ aus der Tabelle gilt

$$
3+\left\lfloor\frac{1/(112r)-c}{b}\right\rfloor
\le n\le 2+\left\lceil\frac{0{,}00935}{ar}\right\rceil .
$$

Die Schranken schliessen $\gamma'$ wieder ein. Sobald $s$ den Wert 0,00935 erreicht, gilt $F_{i+1}>0{,}00935-80/262\,144>1/112$. Selbst zwei maximale Zuwächse ab der Schwelle bleiben innerhalb der geprüften Box. Jeder erfolgreiche Schritt erhöht $s$ um einen festen positiven Mindestbetrag.

> Bei jeweils $r=1/262\,144$ wird die Freigabe numerisch mit reinem Lagefehler beim 46., mit reinem Tempofehler beim 142. und mit beiden Fehlern beim 36. Einsatz verfehlt. Die bewiesenen Bereiche sind 39 bis 57, 113 bis 191 und 30 bis 45.

# Ein zusätzlicher Kontakt im Auslauf

Die Korrektur nutzt die kurze Strecke vom Ende des Dreiertauschs bei $z=9/4$ bis zum Leser bei $z=19/8$. Je stärker die Uhr zu schnell läuft, desto weiter wird ihr Stand vor dem nächsten Anlauf zurückgenommen. Eine zu langsame Uhr wird entsprechend vorgerückt. Der Effekt entsteht durch die Kopplung an den jeweiligen Impuls.

## Bewegungsgesetz

Auf $0\le X\le1$ sei $g(X)=35X^4-84X^5+70X^6-20X^7$, davor null, danach eins. Mit $j=g(8z-18)$ und $j'=dj/dz$ definieren wir

$$
k_u=4{,}9,\quad k_h=4{,}8342,\quad
G=\frac{k_u(P_u-4)^2+k_h(P_h-4)^2}{8}.
$$

Die freien Impulse der beiden Uhren sind $P_u=4(1+p_a)$ und $P_h=4(1+q)$. Der autonome Hamiltonian des Moduls lautet

$$
\mathcal H=\frac{(P_z-j' G)^2}{2}
            +\frac{P_u^2+P_h^2+P_a^2}{8}.
$$

Die Differenz zum freien Hamiltonian wird durch die Schaltermaske aus #593 begrenzt. Sie ist während der Scherung vollständig aktiv. Für die Fluggeschwindigkeit gilt $w=P_z-j'G$ und $\dot P_z=w j''G$, also $\dot w=0$. Beide Uhrenimpulse bleiben konstant. Mit $r_i=P_i/4-1$ folgt

$$
\dot x_i=1+r_i-w j' k_i r_i,\qquad
x_i=x_{i,\mathrm{frei}}-j k_i r_i,\qquad i\in\{u,h\}.
$$

Am Ende ist jede Lage um $-k_i r_i$ verschoben. Die früheren Schalterwerte auf der auslaufenden Achse bleiben erhalten. Die Rückstellung für den nächsten Durchgang ergibt sich nun als

$$
\sigma'=f+(3-k_u)p_a,\qquad s'=d+(17/4-k_h)q.
$$

Die erzeugende Funktion zweiter Art $z W+u\Pi_u+h\Pi_h+j(z)G(\Pi_u,\Pi_h)$ führt auf freie Koordinaten. Aus ihr folgen $P_z=W+j'G$ und die um $j k_i r_i$ vorgerückten freien Lagen. Die Abbildung ist kanonisch und ihre Inverse eindeutig.

Die beiden Gangfehler bleiben $\alpha'=p_a$ und $\gamma'=q$. Die festen Parameter schwächen den Einfluss des Lagefehlers auf die aufeinanderfolgenden Zeitfenster. Eine optimale Einstellung wurde nicht vorausgesetzt.

# Warum die Korrektur über viele Einsätze wirkt

Die Archivlage schwankt, wenn sich die beiden Reservefehler ändern. Für die langsame Verschiebung des gesamten Ablaufs ist eine bestimmte Kombination von Lage und Tempo aussagekräftiger. Wir verwenden die reine Rechengrösse

$$
J=\frac{s+c_0\gamma}{1+\gamma},\qquad c_0=0{,}32265.
$$

Das Gerät benötigt dafür keine Messung. Schreibe $V=(x+y\Delta,\gamma,y)^\mathsf{T}$. Mit $D_*,P_*,Q_*,L_*$ als Zeilen des linearen Rampenflusses und $R_i$ als Resten gilt am Ausgang etwa $Q=Q_*V+R_Q$ und

$$
L=-\frac{s+\gamma/4}{1+\gamma}+L_*V+R_L .
$$

## Den gemeinsamen Fehler nur einmal zählen

Mit $h=9/2-k_h+c_0$ folgt direkt aus der neuen Archivlage

$$
J'-J=\frac{D+h q}{1+q}-L_*V-R_L
      +(1/4-c_0)\frac{\gamma}{1+\gamma}.
$$

Die lineare Zeile ist $D_*+hQ_*-L_*+(0,1/4-c_0,0)$. Die beiden Parameter $k_h,c_0$ wurden so gewählt, dass die ersten beiden Koeffizienten der linearisierten Abbildung nahe null liegen. Die Rechnung schliesst die Beträge der drei Koeffizienten durch 0,010557, 0,000821 und 0,091114 ein. Der Tempofehler der Reserve wirkt weiterhin.

Auf der Box $|J|\le0{,}0068$, $|\gamma|\le0{,}00116$ und $|x|,|y|\le e$ ergibt sich

| Beitrag je Einsatz | Betrag höchstens |
|:--|--:|
| Linearer Anteil | 0,0000073229 |
| Nichtlinearer Rest einschliesslich der Nenner | 0,0000055385 |
| Gesamt, nach oben gerundet | 0,0000128620 |

Für den Rest werden die nichtlinearen Rampenfehler durch die Majorante aus #592 auf 16’384 Zellen eingeschlossen. Bei den Quotienten genügt zusätzlich $|a/(1+a)-a|\le |a|^2/(1-|a|)$. Die beiden kleinen Beiträge stammen aus derselben Box und dürfen addiert werden.


# Die Garantie für 512 Übergaben

Sogar ein kleiner anfänglicher Archivfehler ist zulässig. Für $|s_1|+5|\gamma_1|\le e$ gilt $|J_1|\le e$. Aus der Box in Abschnitt 8 folgt $|\gamma'|\le0{,}001116<0{,}00116$. Für die ersten 512 Übergaben ergibt die Induktion

$$
|J_{513}|\le e+512\cdot0{,}000012862<0{,}006647<0{,}0068 .
$$

Die gleiche Grenze gilt für alle Zwischenschritte und beliebige Vorzeichenwechsel. Die Zahl 512 ist ein gewählter Prüfumfang. Die reine Abschätzung von $J$ lässt mit ungerundeten Grenzen sogar 523 Schritte zu.

## Durch zwei aufeinanderfolgende Rampen

Für $b_1=13/4-k_u$ gilt vor dem neuen Hauptanlauf

$$
\frac{\sigma'}{1+p_a}
=J+(1/4-c_0)\frac{\gamma}{1+\gamma}-L_*V-R_L
  +b_1\frac{p_a}{1+p_a}.
$$

Für den Hauptanlauf bezeichne $V_B=(\rho+\beta\Delta_B,p_a,\beta)^\mathsf T$ mit $\Delta_B=(1/4-\sigma')/(1+p_a)$. Am freien Zeitpunkt $t$ ergibt sich

$$
\frac{\phi+t p}{1+p}
=\frac{\sigma'+p_a/4}{1+p_a}-L_*V_B-R_{L,B}
  +(1/4+t)\frac{p}{1+p}.
$$

Der gleiche Fehler $p_a$ geht in beide Formeln ein. Wir sammeln seine linearen Beiträge vor der Betragsbildung. Eine unabhängige Abschätzung von Stand und Tempo ergäbe am Austritt nur 0,014793. Die gemeinsame Rechnung garantiert dort weniger als 0,00800. Beim Eintritt sind es weniger als 0,00877. Beide Grenzen liegen innerhalb des verfügbaren Fensters. Für den ersten Hauptanlauf gilt bereits #592.

## Was nach der Korrektur übrig bleibt

Am Folgestart sind $|\sigma'|<0{,}01021$ und $|\alpha'|<0{,}002263$. Beim festen Lesetermin $T=3$ gilt $|u-3|=|\sigma'-1{,}25\alpha'|<0{,}01304$. Bei der Kopie des Arbeitszeigers bleibt die Abweichung vom Stand 5 bei tatsächlichem $u=1$ unter 0,00651. Seine eigene Gangabweichung bleibt unter 0,00125.

# Auch die Korrektur hat eine Grenze

Wir lassen jede Reserve exakt bei $7/8$ starten, geben ihr aber ein kleines positives Tempo $0<y=r\le e$. Das Archiv und der Schalter beginnen auf Soll. Jede Anlaufachse $b$ ist exakt. Der Träger kommt stets langsam und verspätet an. Zwischen den Einsätzen wirkt keine Last.

## Langsame Verschiebung bei fast richtigem Tempo

Für $|J|\le 0{,}01$ und $|\gamma|\le5r$ gilt $|s|\le 0{,}01(1+5r)+5c_0r$. Da $x=0$, ist die erste Komponente von $V$ jetzt nur $r\Delta$. Die gesonderte Restrechnung liefert

$$
|\gamma'|<5r,\qquad 0{,}076r<J'-J<0{,}105r,\qquad
|F_{i+1}-J_i|<0{,}37r.
$$

Der für die Abschaltung entscheidende Vorlauf wächst langfristig trotz kleiner Gangabweichung. Aus $J_1=0$ folgt für den ersten verfehlten Einsatz $n$ mit $\lambda=1/112$

$$
3+\left\lfloor\frac{\lambda/r-0{,}37}{0{,}105}\right\rfloor
\le n\le
2+\left\lceil\frac{\lambda/r+0{,}37}{0{,}076}\right\rceil .
$$

Die obere Schwelle samt zweier Schrittreserven bleibt unter 0,01. Damit ist die Rechnung bis zur ersten Verletzung abgesichert. Die Restabschätzung für kleinere $r$ nutzt wieder die Skalierung aus Abschnitt 6.

| Bei $r=e$ | Ergebnis |
|:--|:--|
| Bewiesener Bereich für die erste Verletzung | 1’392 bis 1’932 |
| Numerisch bei 128 und 256 Schritten je Anlauf | Einsatz 1’625 |
| Vorlauf beim Einsatz 1’624 | 0,008925009 |
| Vorlauf beim Einsatz 1’625 | 0,008930511 |

> Unmittelbar vor dem letzten Anlauf beträgt der Schaltergangfehler rund $-1{,}87\cdot10^{-9}$. Dennoch ist die Uhr so weit vorgelaufen, dass sie vor der räumlichen Trennung abzuschalten beginnt.

# Kräfte und mechanische Voraussetzungen

Im Auslauf gilt $z=wT-1/8+\eta$ mit $7/8\le w\le9/8$ und $-0{,}071\le\eta\le1/16$. Die Scherung liegt zwischen $T=37/18$ und $2571/875$. Die Ortsmaske $g(10(u-1))-g(10(u-3))$ bleibt auf ihrem Plateau. Die freie Zeit bis zur Last ab $T=3{,}30$ genügt.

Für $|r_u|,|r_h|\le1/400$ gilt $0\le j'\le17{,}5$ und $|j''|<481$. Die letzte Grenze folgt aus dem Maximum von $420X^2(1-X)^2|1-2X|$ bei $X(1-X)=1/5$ und der Ortsstreckung um 8. Beide Uhren laufen mit Tempo über 0,75 vorwärts.

| Geprüfte Komponente | Obere Grenze |
|:--|--:|
| Scherung, $4\lvert \ddot x_i\rvert =4w^2\lvert j'' k_i r_i\rvert$ | 30 |
| Scherung, $\lvert \dot P_z\rvert =w\lvert j''\rvert G$ | 0,066 |
| Scherung, $\lvert \dot P_u\rvert ,\lvert \dot P_h\rvert ,\lvert \ddot z\rvert$ | 0 |
| Beide Anläufe, je Achse | 40 |
| Zyklischer Tausch, Trägheitskraft je Achse | 18 |
| Vorzone mit Zentrum 4 aus #592 | 41’808 |
| Hauptkontakt aus #592 | 42’523 |

Es sind normierte Einzelkomponenten. Die höchste Grenze stammt aus der früheren Drehung. Die Scherung erhöht sie nicht. Die kanonische Kraft und das Produkt aus Masse und Beschleunigung sind wegen der Impulskopplung verschieden.

## Welche Mechanik vorausgesetzt wird

Die Hamiltonfunktion ist glatt im Innern und nach unten beschränkt. Im Impulsblock hat die Hesse-Matrix nach Elimination des Flugimpulses für jede Uhr den Eintrag $(1-wj'k_i)/4$. Dieser ist am Rand positiv und in der Mitte negativ. Dazwischen verschwindet er. Die Hamilton-Gleichungen bleiben regulär, die Umrechnung von Impulsen in Geschwindigkeiten wird singulär.

**Die Erweiterung setzt eine allgemeinere Kopplung als die positive quadratische Kinetik aus #593 voraus.** Ob ein Gerät mit durchgehend regulärer positiver Kinetik die gleiche Garantie erreichen kann, bleibt offen.

# Energiebilanz bis zum freien Auslauf

Die Reserve startet auf dem flachen Teil eines Potentials mit zwei Energieeinheiten. Ihr Lagefehler kostet dort keine zusätzliche Modellenergie. Bei Tempofehler $y$ enthält sie zusätzlich $2y^2$. Beim Laden gilt unter Einbezug der Archivuhr

$$
2(1+\gamma)^2+2+2y^2=2(1+p_a)^2+2(1+q)^2.
$$

Der Dreiertausch vertauscht drei gleich schwere Achsen. Im anschliessenden Kontakt enthält die Hamiltonfunktion gegenüber dem freien Ausdruck den Term $-P_z j'G+(j'G)^2/2$. Er verschwindet an beiden Rändern. Die zusätzliche Lageverschiebung ändert die Endenergie nicht. Der gekoppelte Ausdruck ist im Innern erforderlich.

## Gerät, Träger und Last

Für den lokalen Anteil zählen wir beide Uhren und den vollständigen Arbeitsblock W. Der konstante Sockel $392/25-6$ darf auf beiden Seiten ergänzt werden. Der Anlaufvorrat $R$ ist 2 bei R+ und 0 bei L. Mit dem auslaufenden Flugtempo $w$, dem Betrag des alten Zeigertempos $|\nu|$ nach der Ladestufe und der alten W-Spur gilt

$$
E_{\mathrm{ein}}=c^2/2+2v^2+2\beta^2+R+2+2y^2,\qquad
E_{\mathrm{aus}}=w^2/2+2\nu^2+E_{\mathrm{Spur}}+P_a^2/8.
$$

Die Arbeit am Anschluss ist $\mathcal W=\int F_{\mathrm{Last}}\dot x_W\,d\tau$. Negative Arbeit entzieht dem Gerät Energie. Die Tabelle zeigt die korrigierte Wechselfolge mit zwölf Übergaben und 44 Lastpulsen.

| Anfang und Arbeit | Energie | Ende | Energie |
|:--|--:|:--|--:|
| Gerät | 6,000244148 | Gerät | 6,001182314 |
| Zwölf Eingänge | 90,093750179 | Zwölf Ausläufe | 90,079993892 |
| Äussere Arbeit | −0,012818121 | | |
| Summe | 96,081176206 | Summe | 96,081176206 |

Der ungerundete Rest beträgt rund $3{,}5\cdot10^{-10}$. Ohne die Anfangsbewegung der Reserven fehlen in dieser Reihe $24e^2\approx8{,}94\cdot10^{-8}$. Die zwölf vorbereiteten Reserven bringen 24 Einheiten plus die Restbewegung ein. Ihr irreversibler Verbrauch ist damit nicht bestimmt.


# Wo die früheren Werte bleiben

Der Träger enthält nach dem Austritt sechs Lage-Impuls-Paare. Flug und alte Zeigerbewegung belegen je eines, der frühere Arbeitsblock belegt drei und der alte Schalter das letzte. Das Gerät behält W, Schalter und Archivuhr. Bei bekannter mechanischer Durchgangszeit entspricht der Zeitstempel an der festen Lesefläche zusammen mit dem Flugimpuls einem freien Flugpaar.

## Rückwärts vom letzten Ausgang

Zur Messzeit $T_*$ bei $z=19/8$ liefert die auslaufende Achse $p=P_a/4-1$ und $\phi=a_*-(1+p)T_*$. Der örtliche Zeiger vervollständigt die vier Endwerte der ersten Rampe. Die Rückintegration liefert $\sigma,\alpha,\rho,\beta$.

Aus den Schalter- und Archivwerten bei $T=3$ werden die freien Achsenabschnitte $\chi,\zeta$ und die Gangfehler $p_a,q$ bestimmt. Die Eingänge des rückwärts laufenden Archivmoduls sind

$$
f=\chi+(5/4+k_u)p_a,\qquad d=\zeta+(5/4+k_h)q .
$$

Mit $p_a,q$ ergeben sie durch Rückintegration auch $s,\gamma,x,y$. Die alte Spur wird unter der bekannten Last zurückentwickelt. So genügt beim letzten Termin der lokale Endzustand zusammen mit sämtlichen Ausläufen, Flugtypen, geeichten Zeitstempeln und der Lastgeschichte. Ein unbekannter Lastverlauf ist daraus im Allgemeinen nicht eindeutig bestimmbar.

## Warum exaktes Zurückstellen hier scheitert

Fixiere ein genaues Anfangsarchiv und alle Eingänge ausser den beiden Reservepaaren zweier aufeinanderfolgender Einsätze. Unterstelle, der Schalter komme beide Male exakt zurück. Dann wäre auch der zweite Hauptanlauf fest. Die sechs Auslaufpaare pro Träger tragen bei der vorliegenden Kanalbelegung nur die oben beschriebenen, nun festen Daten. Auch der Endzustand von W ist fest.

> Vier unabhängige Reservewerte müssten am gemeinsamen Endtermin in einem einzigen Archivpaar erhalten bleiben. Der Rang 4 der Eingaben passt nicht in den Rang 2 des noch veränderlichen Ausgangs. Ein invertierbarer Hamilton-Fluss schliesst dies aus.

Das Argument gilt für diese Belegung ohne weitere variable Ausgänge. Die tatsächlich berechnete Korrektur lässt Schalter und Archiv variieren. So bleibt die Rückrechnung möglich.

# Wie die Nachweise geprüft wurden

Die Garantie aus Abschnitt 4 verwendet für jede neue Fehlergrösse eine eigene Spalte. Schalter- und Archivfehler aus demselben Einsatz behalten ihre gemeinsamen Spalten. Erst beim Auswerten eines Zeitfensters werden die Beträge der Koeffizienten addiert. Je ein Intervall pro Rest erfasst die übrige Abweichung.

## Nach aussen gerundete Rechnung

Für die lineare Rampe werden 128 Zellen mit Taylorpolynomen bis Grad 7 und einem Rest der Ordnung 8 benutzt. Die nichtlineare Restmajorante aus #592 läuft auf 4’096 Zellen. Die Gegenbeispiele werden direkt mit den nichtlinearen Gleichungen, Grad 11 und Restordnung 12 berechnet. Strikte Intervallinklusion sichert die Bahn innerhalb jeder Zelle. Die Rechnungen nutzen ganzzahlige Intervalle mit Schritt $2^{-70}$.

Die Garantie der korrigierten Variante benutzt 16’384 Zellen und einen eigenen Einschluss von $J$. Beim Anflug L wird die Bremszeit $I_z$ über die Sekante der konvexen Funktion $(c^2-g/8)^{-1/2}$ eingeschlossen. Mit dem Mittelwert $1/2$ von $g$ gilt

$$
I_z\le(1/c+1/w)/32,\qquad
\eta\ge-25/32+49w/(64c)>-0{,}0685 .
$$

Der Nulldurchgang des Schalters verschiebt sich um weniger als 0,0095. Wegen $1/8+0{,}0685+(31/32)0{,}0095<13/64$ bleibt die Vorzone bei L rechtzeitig verlassen. Die Rampe der Archivuhr liegt auf dem offenen Teil der Maske. Die übrigen Abstände werden im Prüfcode als rationale Ungleichungen kontrolliert.

## Getrennte Kontrollen

An 486 rationalen Zuständen werden alle 2’916 Hamilton-Gleichungen der Scherung und die Erhaltung der kanonischen Zweiform geprüft. Ohne Kopplungsenergie weichen 336 der Zustände von der Energie der vollständigen Rechnung ab.

Sieben durchgehende Folgen mit 53 abgeschlossenen Einsätzen und 184 glatten Lastpulsen verwenden zwei Schrittweiten. Nach je vier Pulsen mit Kraftspitze 4 folgt ein neuer Träger. Die Lasten aus #592 sind vorgegeben. Der Betrag des Energierests, der Gitterunterschied und die Rekonstruktionsfehler bleiben unter $10^{-8}$. Die Scherung wird in diesen Folgen durch ihre exakte Endabbildung eingesetzt.

# Nachrechnen und weiterprüfen

Das Prüfarchiv enthält den [unveränderten Stand von #593](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/1e1c313232beaaa0ddf25f9e0a11da75d32280a3/research/rax_cqg/dust_collapse/x6_scale_schalterrueckstellung_v1_0/), den Bericht, die Programme sowie acht Ergebnisdateien. Im entpackten Ordner genügt CPython 3.12 mit der Standardbibliothek. Der Standardlauf verifiziert die Prüfsummen, rechnet die Vorarbeiten nach und prüft die neuen Ausgaben byteweise.

~~~sh
python3 -IBS verify.py
~~~

| Fragestellung | Datei im Verzeichnis daten |
|:--|:--|
| Sichere Einsatzanzahl und erster möglicher Fehler | Garantie.json |
| Beliebig kleine systematische Fehler | Drift.json |
| Reichweite und spätes Gegenbeispiel | Ausgleich.json |
| Impulskopplung, Kräfte und Umkehrbarkeit | Scherung.json |
| 53 Einsätze mit Arbeit und Auslesedaten | Lastfolge.csv und Lastfolge.json |
| Zwölf Versuche mit 4’247 Einträgen | Zeitreihe.csv und Zeitreihe.json |

Die Tablet-Ansicht in Abschnitt 3 zeigt die zwölf Versuche. Sie endet bei der ersten verfehlten Freigabe oder am gewählten Ende der Reihe. Die Zeitreihen verfolgen die Uhrengleichungen. Die getrennten Lastfolgen integrieren zusätzlich die Bewegung des Arbeitsblocks und seiner Ausläufe. Die Intervallrechnung deckt auch nicht simulierte Fehlerfolgen innerhalb der festgelegten Grenzen ab.

## Was noch fehlt

Die Bilanz endet am freien Auslauf. Eine physische Auslese mit Rückwirkung, das Einsammeln, Löschen und Wiederaufladen der Achsen sowie die Herstellung der vorgeschriebenen Anfangszustände sind offen. Es gibt keine Herleitung der Zusatzkopplung aus der diskreten X6-Ordnung und keine externe Replikation.

**Der nächste Versuch** sollte eine freie Ausgangsgrösse für die Reservefehler schaffen und die Kopplung auf eine überall reguläre positive Kinetik beschränken. Entscheidend bleibt, ob die Phase dann für beliebig lange Folgen begrenzt bleibt.

**P3 bleibt auf HOLD.**

