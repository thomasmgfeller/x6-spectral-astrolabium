# Wohin gehen die Reservefehler?

**Eine zusätzliche Achse kann Lage- und Tempofehler der Reserve bei jedem Einsatz vollständig mitnehmen.** Im untersuchten Modell lassen sich beide Werte am Auslauf wieder ablesen. Für die langfristige Genauigkeit des Schalters entscheidet die Vorbereitung der Achse, die diesen Platz am Ausgang bereitstellt.

Die bisherige Korrektur aus [#594](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/594) sicherte 512 Übergaben, hatte aber eine stellenweise singuläre Beziehung zwischen Impuls und Geschwindigkeit. Hier ersetzen wir sie durch eine räumlich oder durch den Archivstand ausgelöste Drehung. Beide neuen Konstruktionen haben überall positive, reguläre Kinetik.

Die neue Achse kommt mit dem Träger an und verlässt das Gerät wieder mit ihm. Ihre Ausgangslage und ihr Ausgangsimpuls bilden zusammen den siebten Auslaufkanal. Die bisherigen sechs tragen weiterhin den Flug, den früheren Zeigerlauf, die drei Wertepaare des Arbeitsblocks und den bisherigen Schalterlauf.

## Drei verschiedene Zusagen

| Vorbereitung des zusätzlichen Kanals | Aussage für das Gerät |
|:--|:--|
| A · Achse exakt geparkt, Archivuhr anfangs genau | Schalterstand und Tempo stimmen nach jedem Tausch exakt. |
| A · Unabhängige Parkfehler bis je 1/16’384, Archivuhr anfangs genau | Zwei Freigaben sind sicher. Schon die dritte kann zu früh enden. |
| B · Frische laufende Referenz mit zwei Fehlern bis je 1/1’024 | Jede Freigabe bleibt vollständig. Der Schalter übernimmt die Fehler der aktuellen Referenz. |

Für beide positiven Aussagen dürfen die zwei ursprünglichen Reservefehler bei jedem Träger unabhängig bis je $1/256$ reichen. In A genügt für die Freigabe auch eine ausreichend kleine Summe der Parkfehler. Der Betrag $1/256$ ist ein geprüfter Bereich, keine maximale Toleranz.

> Dauerhaft bedeutet hier, dass dieselben Grenzen für jede vorab festgelegte Anzahl von Einsätzen gelten. Jeder Träger stellt einen neuen Ausgang und einen vorbereiteten Eingang bereit. Eine Wiederaufbereitung mit endlichem Vorrat ist offen.

**X6-SCALE · Interne Modellprüfung an Adresse 18 · P3 bleibt auf HOLD.**

# Welche Übergabe geprüft wird

Die Versuche setzen nach der Kernbildung an. Für Träger $i$ gilt $t_i=9+5(i-1)$ und $T=\tau-t_i$. Der Geräteschalter soll den Stand $u=T$ bei Tempo 1 haben. Alle Grössen sind normiert. Phasen sind reelle Zeigerlagen. Die festen Versätze gehören zur Anordnung. Die Mechanik misst keine Fehler und liest keine äussere Uhr zur Steuerung ab.

## Eingangsbereiche aus der Vorstudie

Der Flug beginnt mit $z=cT-1/8+\varepsilon$, der ankommende Zeiger mit $4+\delta+vT$. Die Vorstudie [#592](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/592) liefert die folgenden Bereiche. R+ führt zwei Energieeinheiten zum Anlauf mit. L stellt diese aus der Bewegung bereit.

| Typ | Flugtempo $c$ | Ort $\varepsilon$ | Phase $\delta$ | Tempo $v$ |
|:--|:--|:--|:--|:--|
| R+ | 7/8 bis 9/8 | ±1/16 | ±1/32 | −5/4 bis 5/4 |
| L | 31/32 bis 33/32 | ±1/64 | ±1/64 | 127/128 bis 129/128 |

Bei $T=-3/4$ sind Schalterstand und Tempo $T+\sigma,1+\alpha$. Die Anlaufachse $b$ hat Lage $29/8+\rho$ und Tempo $\beta$. Für den ersten Schalter und jedes frische $b$ gilt je Wert $e=1/16\,384$ als Fehlergrenze. Später bestimmt der vorige Tausch den Schalterstart.

Die Reserve $a$ hat bei $T=1/2$ Lage $7/8+x$ und Tempo $y$. Der zusätzliche Kanal $C$ bringt eine eigene Achse mit. Beide Achsen, der Schalter und die Archivuhr haben Masse 4, der Flug Masse 1. Nach der Ladestufe ist $z=wT-1/8+\eta$ mit $7/8\le w\le9/8$ und $-0{,}071\le\eta\le1/16$.

## Das Zeitfenster

Nach dem Anlauf läuft der Schalter auf $U=\phi+(1+p)T$. Der gesamte Hauptkontakt muss in $1/16\le u\le11/16$ liegen. Frühester Eintritt ist $T=1/12$, spätester Austritt $T=19/28$. Für einen langsamen, späten R+-Träger scheitert die obere Bedingung genau bei

$$
F=\phi+\frac{19}{28}p>\frac{11}{16}-\frac{19}{28}=\frac1{112}.
$$

Der nachfolgende Tausch wirkt auf den nächsten Einsatz. Er kann eine zu kurze Freigabe oder einen schon kopierten Zeigerfehler nicht nachträglich beheben.

# Was im dritten Einsatz geschieht

Wir wählen $c=7/8$, $\varepsilon=-1/16$, zuerst vier Gerätefehler $+e$ und danach für jede Anlaufachse beide Fehler $+e$. In A startet die Archivuhr genau. Beim ersten Träger sind beide Parkfehler $+e$. Beim zweiten bleiben sie so oder wechseln gemeinsam auf $-e$. In B geht die neue Referenz bei jedem Träger um $1/1\,024$ vor und läuft um denselben Betrag zu schnell.

<!--WECHSEL-->

Die Grafik zeigt den Schaltervorlauf $F$ am geplanten Austritt. Der gestrichelte Grenzwert liegt bei rund 0,008929. Die folgenden Werte sind gerundet.

| Vorbereitung | 2. Einsatz | 3. Einsatz | 4. Einsatz |
|:--|--:|--:|--:|
| A · Parkfehler wechseln | −0,003744 | 0,015811 | offen |
| A · Parkfehler konstant | −0,003744 | 0,006228 | 0,009997 |
| A · Genau geparkt | 0,001061 | 0,001061 | 0,001061 |
| B · Laufende Referenz | 0,007666 | 0,007666 | 0,007666 |

Der Wechsel beim zweiten Träger erscheint erst in der Freigabe des dritten. Die zwei ursprünglichen Reservefehler sind in allen vier Reihen gleich gewählt und wechseln bis zum Betrag $1/256$. Ihr Verlauf ändert keine dieser Zahlen.

> Hinter der ersten Überschreitung endet die Rechnung. Der ausgewiesene Vorlauf ist eine freie Fortsetzung bis zum geplanten Austritt. Der tatsächliche Endzustand bei teilweise geschlossener Kopplung bleibt offen.

# Der mechanische Kontakt

Wir drehen die beiden festen Messachsen um ihre Bezugslagen. Setze $X=(a-7/8,C-7/8)^\mathsf T$, $J(X_1,X_2)=(-X_2,X_1)$ und $X=R(\theta)Y$, wobei $R$ die gewöhnliche Drehmatrix ist. Die Drehung hängt von einer dynamischen Koordinate $h$ mit Masse $M$ ab. In A ist das der Archivstand $H$, in B der Flugort $z$.

Für $0\le t\le1$ sei $g(t)=35t^4-84t^5+70t^6-20t^7$, links davon null, rechts eins. Die Winkelprofile lauten

$$
\tan(\theta_A/2)=g(16H-11),\qquad
\tan(\theta_B/2)=-g(2z-5/4).
$$

Mit $\kappa=d\theta/dh$ ist der kinetische Anteil für diese drei Achsen

$$
K=\frac{M}{2}\dot h^2+2\|\dot X-\kappa\dot h JX\|^2 .
$$

Weil $\dot X-\kappa\dot h JX=R\dot Y$, sind $h,Y$ im freien Bereich des Kontakts geradlinige Lösungen. In den Messachsen folgen aus der Variation

$$
P_X=4R\dot Y,\qquad P_h=M\dot h-\kappa JX\cdot P_X.
$$

Damit beträgt die kinetische Energie in Impulsen

$$
\mathcal H_K=\frac{(P_h+\kappa JX\cdot P_X)^2}{2M}
+\frac{\|P_X\|^2}{8}.
$$

Die Rückwirkung auf die auslösende Achse ist wesentlich. Ihr kanonischer Impuls kann sich ändern, obwohl $\ddot h=0$ bleibt. Beide Randwerte von $\kappa$ und $\kappa'$ sind null.

## Warum keine Singularität auftritt

Die Abbildung $B$ von $(\dot h,\dot X)$ auf $(\dot h,\dot X-\kappa\dot h JX)$ ist dreieckig mit Determinante eins. Die Geschwindigkeits-Hesse ist $B^\mathsf T\mathrm{diag}(M,4,4)B$. In der Reihenfolge $a,C,h$ sind ihre führenden Minoren $4,16,16M$. Damit ist sie für jede endliche Lage positiv definit. Dies ist eine punktweise globale Aussage.

# A · Eine geparkte Achse

Bei $T=1/2$ gilt $H=1/2+s$, $\dot H=1+\gamma$. Der Archivstand ist $H=R_A-(t_i-1)$ mit dem mechanischen Archivzeiger $R_A$ aus [#593](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/593). Die neue Achse steht bei $7/8+l$ mit Tempo $m$. Für $\Delta T=T-1/2$ lauten die beiden freien Eingänge relativ zur Bezugslage

$$
Y=(x+y\Delta T,\ l+m\Delta T)^\mathsf T.
$$

Die Vierteldrehung zwischen $H=11/16$ und $H=3/4$ endet mit $X=(-Y_2,Y_1)^\mathsf T$. Damit gelangen genau $(-l,-m)$ als effektive Fehler in die Archivladung. Der Auslauf $C$ trägt $x,y$ unvermischt. Der Vorrat von zwei Einheiten liegt während der Drehung auf einer flachen Potentialstufe.

## Laden, weitergeben und neu beginnen

Bei $3/4\le H\le1$ lädt die Archivuhr die Achse $a$ über die Rampe der Vorstudie. Danach laufen Archiv und Reserve auf den freien Geraden

$$
H=T+f+(T-5/4)p_a,\qquad A=T+d+(T-5/4)q.
$$

Im Bereich $5/4\le z\le9/4$ tauscht die Mechanik die drei Geraden zyklisch. Der Schalter erhält $H$, das Archiv erhält $A$ und die Achse $a$ erhält den früheren Schalter $U$. Bei Trägerabstand 5 ergeben sich die nächsten Eingangswerte

$$
(\sigma',\alpha')=(f+3p_a,p_a),\qquad
(s',\gamma')=(d+17q/4,q).
$$

Für $s=\gamma=l=m=0$ ist die vorbereitete Lösung der Rampe exakt. Alle vier neuen Fehler verschwinden. Induktion zeigt die exakte Rückstellung nach jedem Einsatz, unabhängig von $x,y$. Bei einem konstanten anfänglichen Archivversatz $s$ und $\gamma=l=m=0$ bleibt dieser Versatz erhalten.

> Der Schalter erhält seinen Zeitbezug vom Archiv. Eine exakt geparkte Achse besitzt für sich allein keine absolute Zeitinformation.

# A · Wie viel Parkfehler ist zulässig?

Setze $D_i=|s_i|+5|\gamma_i|$ und $r_i=\max(|l_i|,|m_i|)$. Für alle Folgen mit beliebigen Vorzeichen genügt zur vollständigen Freigabe

$$
D_1+168\sum_{i\ge1}r_i\le e,\qquad e=1/16\,384.
$$

Für einen endlichen Versuch genügt die Summe bis zum letzten benötigten Tausch. Bei anfangs genauem Archiv ist etwa $r_i=e/[168\,i(i+1)]$ zulässig. Wegen $1/[i(i+1)]=1/i-1/(i+1)$ bleibt die Summe beschränkt. Dafür muss die Vorbereitung immer genauer werden.

## Beweis der gleichmässigen Grenze

Im Bereich $D_i\le e$ und $r_i\le e$ gelten für die nichtlineare Rampe die folgenden oberen Grenzen. Beide Spalten werden mit der jeweiligen Eingangsgrösse multipliziert und addiert.

| Betrag am Ausgang | Faktor für $\lvert\gamma_i\rvert$ | Faktor für $r_i$ |
|:--|--:|--:|
| Gang der Archivuhr $p_a$ | 1,15 | 17 |
| Gang der geladenen Achse $q$ | 0,19 | 17 |
| Phasenänderung $f-s_i$ | 0,80 | 7 |
| Phasenänderung $d-s_i$ | 0,76 | 10 |

Somit gilt $D_{i+1}\le |s_i|+2{,}5175|\gamma_i|+167{,}25r_i\le D_i+168r_i$. Ausserdem sind $|\sigma'|\le D_i+58r_i$ und $|\alpha'|\le D_i+17r_i$. Die Voraussetzung hält damit beide neuen Schalterfehler und $D_{i+1}$ unter oder auf $e$.

Die erste Rampe schliesst dann den Eintrittsfehler unter 0,000601 und den Austrittsfehler unter 0,001228 ein. Die zulässigen Werte sind $1/48$ und $1/112$. Archivladung und Tausch finden in ihren vollständig offenen Bereichen statt. Damit schliesst sich die Induktion.

**Die Zahl 168 ist eine hinreichende Abschätzung.** Die Rechnung behauptet weder ihre Optimalität noch eine exakte Rückkehr zur Sollzeit bei beliebigen Restfehlern.

# Wie die Rampengrenzen entstehen

Die Ladung ist derselbe mechanische Anlauf wie in [#594](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/594), mit den effektiven Fehlern $u_0=-l,v_0=-m$. Für $\xi=H-5/4$ läuft $b$ als Rampenprofil von null auf eins. Mit $t=4\xi+2$ und Ableitungen nach $\xi$ ist

$$
b=t^5(126-420t+540t^2-315t^3+70t^4),\quad K_b=\frac{(b')^2}{1-b^2}.
$$

Der rechte Grenzwert von $K_b$ ist null. $D$ misst hier die Abweichung der Achse von der Sollbahn mit Steigung $b$, $P,Q$ die Gangabweichungen und $L$ den Zeitversatz. Mit $\Delta=(1/4-s)/(1+\gamma)$ gilt

$$
(D,P,Q,L)_0=(u_0+v_0\Delta,\gamma,v_0,\Delta-1/4).
$$

Aus dem Potential $2(1-b^2)-4b'D+2K_bD^2$ folgt

$$
(1+P)\begin{pmatrix}D'\\ P'\\ Q'\\ L'\end{pmatrix}=
\begin{pmatrix}Q-bP\\ (b''+K_b b)D-K_b'D^2/2\\ -K_bD-b'P\\ -P\end{pmatrix}.
$$

Am Ende gilt $p_a=P$, $q=Q$, $f=-L+P(1/4-L)$ und $d=D-L+Q(1/4-L)$.

## Einschliessung statt Stichprobe

Die Rechnung transportiert drei lineare Spalten auf 4’096 Intervallzellen mit nach aussen gerundeten dyadischen Grenzen. $L_0$ beeinflusst keine rechte Seite. Für $t_*=\max(|\gamma|,r_i)/e$ sind die linearen Anteile von $D,P,Q$ höchstens $t_*$ mal so gross wie in der vollen Box. Die nichtlinearen Antriebe sind mindestens quadratisch, der untere Nennerwert nimmt beim Verkleinern zu. Daher bleibt auch die mit $t_*$ multiplizierte Restschranke gültig.

Die vier Restgrenzen geteilt durch $e$ liegen unter 0,014, 0,038, 0,075 und 0,0061. Mit $\Delta<0{,}251$, $L_0+s=-\gamma\Delta$, $|L|<0{,}00025$ und $t_*e\le|\gamma|+r_i$ folgen die Koeffizienten in Abschnitt 6.

# A · Wo die Wiederholung scheitert

Die Abbildung $(l,m)\mapsto(-l,-m)$ trifft jeden Wert der bisherigen Fehlerbox. Das schliesst die Gegenbeispiele aus #594 ein. Bei genauer Archivuhr zu Beginn gelten deshalb für die geparkte Achse folgende scharfe Grenzen. Die Tabelle bezieht sich auf die zyklische Kopplung ohne die frühere Impulskorrektur.

| Parkfehler je Wert | Sicher | Erster möglicher Ausfall | Vorlauf dort mindestens |
|:--|--:|--:|--:|
| 1/16’384 | 2 | 3 | 0,015811149 |
| 1/32’768 | 3 | 4 | 0,010323704 |
| 1/65’536 | 6 | 7 | 0,008929350 |
| 1/131’072 | 14 | 15 | 0,009295086 |
| 1/262’144 | 28 | 29 | 0,008929316 |

Für $n$ sichere Einsätze wählt man in den ersten $n-1$ Kontakten beide Parkfehler positiv am Rand und im Kontakt $n$ beide negativ. Beim dritten Einsatz der ersten Reihe ergibt die gesonderte Intervallrechnung $0{,}015811149\le F\le0{,}015811150$.

## Auch eine kleine konstante Abweichung kann genügen

Jetzt beginnen beide Uhren und $b$ genau. Der späte R+-Träger kommt ohne Last. Für $l=m=r$ mit $0<r\le2^{-18}$ ergibt die skalierte Rampenrechnung bis zur Entscheidung

$$
58r<s_{i+1}-s_i<82r,\qquad |F_{i+1}-s_i|<80r .
$$

Bei $s_i\ge0{,}00935$ wird das Fenster sicher verfehlt. Der Bereich der Abschätzung reicht bis $s_i=0{,}01$. Für $r=2^{-18}$ liegt der erste Ausfall damit zwischen Einsatz 30 und 45. Die numerische Bahn erreicht ihn bei 36, bei reinem Lagefehler bei 46 und bei reinem Gangfehler bei 142.

> Die ursprünglichen Reservefehler verlassen weiterhin das Gerät. Die neue Drift stammt aus der wiederholt ungenauen Vorbereitung des Zusatzkanals. Die Zahlen sind Gegenbeispiele und keine Ausfallwahrscheinlichkeiten.

# B · Eine laufende Referenz

In dieser Anordnung bringt jeder Träger die freie Bahn $C=\chi+(1+r)T$ mit, wobei $|\chi|,|r|\le1/1\,024$. Die Reserve bleibt bei $a=7/8+x+y(T-1/2)$ mit $|x|,|y|\le1/256$. Beide Paare dürfen unabhängig und von Einsatz zu Einsatz beliebig innerhalb ihrer Grenzen wechseln.

Die Archivuhr bleibt unbeteiligt. Das Ladepotential der Reserve entfällt in dieser Bauart vollständig. Der Zeitbezug und die entsprechende Bewegungsenergie treffen mit dem Träger ein.

## Vom Flugort ausgelöst

Zwischen $z=5/8$ und $9/8$ dreht die Mechanik in der Gegenrichtung. Es folgt $X=(Y_2,-Y_1)^\mathsf T$, also

$$
a=\chi+(1+r)T,\qquad C=7/8-x-y(T-1/2).
$$

Die Achse $C$ läuft danach frei. Der Zweiertausch aus #593 zwischen $z=5/4$ und $9/4$ überträgt die neue Referenz von $a$ auf den Schalter und den alten Schalter gespiegelt auf $a$. Für $j=g(z-5/4)$ ist die Übergangsmatrix in den um 2 verschobenen Lagen

$$
M_2=\begin{pmatrix}1-j&j\\-j&1-j\end{pmatrix},\qquad
\det M_2=(1-j)^2+j^2\ge1/2.
$$

Am Ende gilt $u=\chi+(1+r)T$, $a=4-U$. Der folgende Schalterstart erfüllt daher

$$
|\sigma'|=|\chi+17r/4|\le21/4096,\qquad |\alpha'|=|r|\le1/1\,024 .
$$

Die neu ausgewertete Einschliessung aus #593 ergibt für diese Box einen Eintrittsfehler unter 0,006480 und einen Austrittsfehler unter 0,007713. Beide passen in das Zeitfenster. Der nächste Start hängt ausschliesslich von der frischen Referenz ab. Damit gilt die Zusage für jede Folgenlänge.

**Der Preis ist ein vorbereiteter Zeitbezug pro Träger.** Die ursprüngliche Reserve liefert hier keine Zeitinformation mehr. Wer die beiden festen Ausgänge neu zuordnen darf, könnte die Reserve auch frei mitführen und die Referenz direkt tauschen.

# Reguläre Kinetik im ganzen Gerät

Für die Gesamtmechanik ist wichtig, wie die Kontakte zusammengesetzt sind. Wir betrachten die dynamischen Achsen nach der Kernbildung. Die Impulskorrektur aus #594 entfällt. Potentialrampen verändern die Geschwindigkeits-Hesse nicht.

## Auch für Lagen ausserhalb der Sollbahn

Die Vorzone $-17/64<z<-13/64$, der Hauptkontakt $1/32<z<13/32$ und der späte Tausch $5/4<z<9/4$ sind für denselben Flug getrennt. Die Vorzonen verschiedener Träger nutzen jeweils eigene Achsen. Die Bereiche des gemeinsamen Schalters für Hauptkontakt, Schreiben und späten Tausch liegen in $(0,3/4)$, $(3/4,1)$ und $(1,3{,}1)$. Die Terminversätze haben Abstand 5.

Die aktiven kinetischen Blöcke sind Quadrate invertierbar transformierter Geschwindigkeiten. Beim Schreiben wird die Wandgeschwindigkeit durch $\dot Y_W-4C_W g'(4u-3)\dot u$ ersetzt, mit fester Wandverschiebung $C_W$. Im Dreiertausch ist die Matrix $(1-j)I+jP$ mit zyklischer Permutation $P$ invertierbar, denn ihre Determinante ist $(1-j)^3+j^3\ge1/4$. Teilweise geöffnete Masken mischen freie und gekoppelte Kinetik konvex.

Für die Erweiterung werten wir die gesamte positive Kinetik einschliesslich der freien Zusatzachse bei den durch $B$ aus Abschnitt 4 ersetzten Geschwindigkeiten aus. Die Hesse wird so zu $B^\mathsf T G_{\mathrm{alt}}B$. Dies bleibt auch bei unerwarteten Überschneidungen positiv. Auf den zugelassenen Bahnen sind die beiden zu drehenden Achsen im betreffenden Fenster kinetisch frei.

## Reihenfolge im Versuch

In A beginnt die Drehung bei eingehaltenem Archivbudget nach $T=19/28$. Bis $H=3/4$ ist die Archivenergie konstant 2. Für $z\le1/2$ haben beide Potentialzweige diesen Wert. Danach ist im Drehfenster die Archivmaske ganz offen. Die Drehung selbst hängt nur von $H$ ab. In B liegt das Fenster zwischen Hauptkontakt und Zweiertausch. Gleichzeitiges Schreiben betrifft andere Achsen.

# Welche Kräfte auftreten

Wir prüfen die Trägheitskraft $m_i|\ddot q_i|$ und die kanonische Kraft $|\dot P_i|$ in den Messachsen. Die Grenzen gelten auf allen zugelassenen Bahnen. Unbeschränkte Anfangsimpulse gehören nicht zum Versuch.

Für $V=\dot Y$ und $\lambda=\dot h$ konstant ergeben die Ableitungen der Drehung

$$
\ddot X=\lambda^2(\kappa'J-\kappa^2 I)X+2\lambda\kappa J R V,
$$

$$
\|\dot P_X\|=4|\lambda\kappa|\|V\|,\quad
|\dot P_h|=4|\lambda\kappa'|\cdot|JY\cdot V|,\quad \ddot h=0.
$$

Es gilt $\max g'=35/16$ und $\max |g''|=420/(25\sqrt5)$. Daraus folgen $|\kappa|\le70$, $|\kappa'|<5\,500$ in A und $|\kappa|\le35/4$, $|\kappa'|<86$ in B.

| Kontakt und Eingangsbereich | $4\lVert\ddot X\rVert$ | $\lVert\dot P_X\rVert$ | $\lvert\dot P_h\rvert$ |
|:--|--:|--:|--:|
| A · beide Paare bis $e$ | 3,31 | 0,025 | 0,00017 |
| A · Reserve bis $1/256$ | 212 | 1,56 | 0,68 |
| B · Reserve bis $1/256$ | 455 | 40 | 2,083 |

Alle Zahlen sind obere Grenzen. A setzt hier $D_i\le e$ voraus. Mit $R_0$ als grösstem Eingangsfehler beider Paare sind $\|X\|\le1{,}8R_0$ und $\|V\|\le1{,}42R_0$. Selbst für die Gegenbeispiele mit $|s|\le0{,}01$, $|\gamma|\le0{,}002$ genügen 213, 2 und 1. In B sind $679/1125\le T\le1321/875$, $\|X\|<0{,}64$ und $\|V\|<1{,}002$.

## Abschätzung im laufenden Fall

In B bleibt $JY\cdot V=x(1+r)+y(3/8-\chi-r/2)$ konstant. Der Betrag ist höchstens $(11/8+5/2048)/256$. Die Norm des Operators $\kappa'J-\kappa^2 I$ ist $\sqrt{(\kappa')^2+\kappa^4}<116$. Mit $w\le9/8$ ergibt sich direkt $4\|\ddot X\|<454{,}748$. Die Kraftgrenzen gelten unabhängig von der Gesamtlänge der Folge.

> Die bisherige Grenze von **42’523 normierten Einheiten je Komponente** genügt dem gesamten Versuch. Der Hauptkontakt bestimmt diese Grenze. Sie ist kein Messwert in Newton. Die Lastpulse haben Spitze 4. Die vier glatten Pulse pro Zwischenraum liegen bei $3{,}30\le T\le3{,}90$. Die Mechanik benötigt keine Kraftstösse.

# Energie vom Eingang bis zum Leser

Im Gerät zählen wir Schalter und Arbeitsblock W, in A zusätzlich die Archivuhr. Der unveränderte Sockel beträgt $392/25-6$ in A und $392/25-4$ in B. Er wird auf beiden Seiten gleich ergänzt. Pro Träger gilt mit $R_0=2$ bei R+ und $R_0=0$ bei L

$$
E_{\mathrm{ein}}=c^2/2+2v^2+2\beta^2+R_0+2y^2+
\begin{cases}2+2m^2&\mathrm{A},\\2(1+r)^2&\mathrm{B}.\end{cases}
$$

In A enthält der letzte Summand zwei potentielle Einheiten zur Archivladung. In B ist die laufende Referenz bereits in der Formel enthalten. Am freien Ausgang gilt

$$
E_{\mathrm{aus}}=w^2/2+2\nu^2+E_{\mathrm{Spur}}+P_a^2/8+P_C^2/8 .
$$

Dabei ist $\nu=v$ bei R+ und $\nu=\sqrt{v^2-31/32}$ bei L. Die Spur enthält den bisherigen W-Block, $P_a^2/8=2(1+p)^2$ den früheren Schalterlauf und $P_C^2/8=2y^2$ die gesamte Bewegungsenergie der alten Reserve. Ein reiner Lagefehler kann bei gleicher Energie verschiedene Ausgänge erzeugen.

## Zwei Rechnungen mit je acht Trägern

Die Lastarbeit $\mathcal W=\int F_W\dot x_W\,d\tau$ wird mit Vorzeichen gezählt. Die zwei Folgen «Wechsel» haben unterschiedliche Eingänge. Die Werte sind gerundet und lassen den gemeinsamen Sockel weg.

| Bilanzposten | A · geparkt | B · laufend |
|:--|--:|--:|
| Gerät anfangs | 5,99975587 | 4,00024415 |
| Summe der Eingänge | 45,21276866 | 45,21302801 |
| Arbeit der 28 Pulse | −0,00845607 | −0,00838406 |
| **Anfang, Eingänge und Arbeit** | **51,20406846** | **49,20488810** |
| Gerät zuletzt | 6,00390425 | 3,99962965 |
| Summe der Ausgänge | 45,20016421 | 45,20525845 |
| **Ende und Ausgänge** | **51,20406846** | **49,20488810** |

Bei jedem geprüften Zwischenstand bleibt der Bilanzfehler kleiner als $10^{-8}$. Ohne die neue Spur fehlten in B am Ende genau $1/4096$ Einheiten.

# Wie sich die Eingänge zurücklesen lassen

Der Leser steht bei $z_*=19/8$. Er erfasst die kalibrierte Durchgangszeit $T_*$ und die sechs bisherigen auslaufenden Paare sowie das zusätzliche Paar $(C_*,P_C)$. Typ und Lastfolge sind bekannt. Der Vergleich bei $T=3$ folgt nach allen Kontakten und vor der nächsten Last. Die 14 Auslaufwerte umfassen $T_*$ als Ersatz für den auf der Lesefläche festen Flugort.

## Zwei Messwerte genügen für die Reserve

Setze $\epsilon_C=+1$ in A und $\epsilon_C=-1$ in B. Dann gilt

$$
y=\epsilon_C P_C/4,\qquad
x=\epsilon_C(C_*-7/8)-(T_*-1/2)y .
$$

Die Rückrechnung nutzt keinen der beiden Eingangsfehler. Die Abbildung bewahrt bei festem Lesetermin die Zweiform $4\,dx\wedge dy$. Ein Detektor, der allein Energie misst, würde das Vorzeichen von $y$ und die ganze Information in $x$ verlieren.

## Die übrigen sechs Paare

Der Flug ergibt $w=P_z$ und $\eta=5/2-wT_*$. Die Achse $b$ liefert $\nu=-P_b/4$ und den alten Zeigerabschnitt $4-b_*-\nu T_*$. Bei L folgen die inversen Ladestufen. Drei Paare der gespiegelten Spur ergeben durch freie Rückentwicklung den früheren W-Zustand. Aus $a_*,P_a$ folgt die bisherige Schalterbahn mit

$$
(U_*,\dot U)=
\begin{cases}(a_*,P_a/4)&\mathrm{A},\\
(4-a_*,-P_a/4)&\mathrm{B}.\end{cases}
$$

Mit der letzten lokalen Zeigerbahn kann man die erste Rampe umkehren. In A liefern letzter Schalter und Archiv die Ausgänge der zweiten Rampe. Ihre Umkehr bestimmt $s,\gamma,-l,-m$. In B ist der letzte Schalter die zuletzt zugeführte Referenz. Die Umkehr der bekannten Last zwischen den Einsätzen erschliesst den jeweils vorigen Zustand.

> Die Informationsbilanz ist eine umkehrbare Zuordnung mechanischer Zustände. Ohne kalibrierte Zeiterfassung oder mit unbekannter Lastgeschichte wäre die Rekonstruktion im Allgemeinen mehrdeutig. Eine Bitzahl erfordert zusätzlich eine Messauflösung und eine Statistik.

# Warum der freie Eingang zählt

Pro Träger kommt ein Paar aus Lage und Impuls hinzu. Kann man damit zwei unabhängige fehlerhafte Paare aufnehmen und zugleich alle bisherigen Werte exakt wiederherstellen?

## Grenze der exakten Rückstellung

Halte alle Eingänge ausser den Reserve- und Zusatzachsen fest. Verlange, dass Schalter, W und alle sechs bisherigen Auslaufpaare von diesen Fehlern unabhängig sind. Das Archiv darf am Schluss noch ein veränderliches Paar enthalten. Wir vergleichen an einem gemeinsamen Termin, einschliesslich der Fluglagen. Eine zeitliche Verschiebung eines Trägers wäre ein zusätzlicher Informationsweg.

Bei $n$ Einsätzen mit je zwei unabhängigen offenen Fehlerpaaren hat die Eingangsfamilie Dimension $4n$. Die $n$ neuen Auslaufpaare und das Archiv besitzen zusammen $2n+2$ Dimensionen. Für $n\ge2$ ist das zu wenig. Ein glatter umkehrbarer mechanischer Fluss hat injektives Differential.

Schon **eine** unabhängige Fehlerrichtung auf jeder Zusatzachse genügt. Dann hat der Eingangstangentialraum Dimension $3n$. Seine eingeschränkte symplektische Form hat einen Kern der Dimension $n$. Dieser muss im symplektischen Orthogonalraum des Bildes liegen. In einem Ausgaberaum von $m$ Paaren folgt $n\le2m-3n$, also $m\ge2n$. Die $n+1$ verfügbaren Paare reichen wiederum ab dem zweiten Einsatz nicht aus.

## Zwei ungenaue Achsen mit genauer Beziehung

Für exakt korrelierte Eingänge $(l,m)=3(x,y)/4$ entfällt die unabhängige Zusatzrichtung. Wählt man in A $\tan(\theta/2)=g/2$, so sind am Ende $\cos\theta=3/5$ und $\sin\theta=4/5$. Der effektive Ladefehler verschwindet. Der Auslauf trägt $5(x,y)/4$. Energie und Zweiform erhalten denselben Faktor $25/16$ des ursprünglichen Reservebeitrags. Die Ableitungsgrenzen der Drehung bleiben gültig.

Die Genauigkeit liegt hier in der Beziehung beider Achsen. Jede unabhängige Abweichung von ihr geht mit dem Faktor $-4/5$ in die Ladung ein. Die Ranggrenze betrifft exakte Rückgabe bei festgelegten Ausgängen. Sie erlaubt die dauerhafte Toleranz aus B.

# Was geprüft wurde und was offen bleibt

Die unbegrenzte Wiederholung folgt aus den Einschliessungen und der Rückkehr in den zulässigen Startbereich. Die Kontrollbahnen prüfen zusätzlich die Implementierung und die Auslese.

| Prüfung | Umfang und Ergebnis |
|:--|:--|
| Rationale Variation | 594 Zustände in A und 792 in B. Je drei Bewegungsgleichungen, Impulse, Energie und Umkehr. 84 Prüfungen der Hesse und der symplektischen Form. |
| Fehlerkontrollen | Acht Gegenproben zu Drehsinn, fehlender Kopplung, festem Auslösetempo und ausgelassener Impulskorrektur. |
| Lastfolgen | 32 vollständige Einsätze in A und 16 in B mit zusammen 164 glatten Pulsen. Zwei Auflösungen mit 8’192 und 16’384 Hauptschritten je Zeiteinheit. |
| Rückrechnung | 16 Paarvergleiche mit veränderter Reserve. Gerät und sechs alte Ausläufe jeweils gleich. Fehler der Reserve unter $10^{-13}$. Eingangsdaten aus den gespeicherten Messspalten unter $10^{-9}$. |
| Langzeitvergleiche | Neun Reihen mit 4’327 Zeilen, darunter viermal 1’024 Einsätze. Differenz bei 128 und 256 Rampenschritten unter $10^{-8}$. |

Die Lastfolgen verwenden die analytische Endabbildung der zusätzlichen Drehung. In A wird sie auch numerisch integriert. In B prüfen wir die Bewegung der Drehung separat durch rationale Variation. Alle 16 Eckkombinationen der beiden neuen Fehlerpaare sind im Lastversuch B vertreten.

## Reproduktion und Reichweite

Der folgende Befehl prüft das entpackte Paket mit CPython 3.12.

~~~sh
python3 -IBS verify.py
~~~

Das Programm prüft die SHA-256-Liste, die eingebettete Vorstudie und zehn neu berechnete Datendateien. Die Rechnung endet am freien Auslauf. Vorbereitung, Sammlung, reale Messrückwirkung und Wiederverwendung sind offen. Ebenso offen ist die Herleitung der Kontakte aus der diskreten X6-Ordnung.

**Nächste prüfbare Frage** ist die Rückführung der benutzten Achsen mit explizitem Speicher und Energievorrat. Dann muss sich zeigen, welcher andere Ausgang die bisherigen Fehler dauerhaft aufnimmt. P3 bleibt auf HOLD.
