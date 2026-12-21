# Was verlässt Adresse 18?

**Ein vorbereiteter Träger kann den vollständigen mechanischen Zustand aufnehmen und aus dem Gerät tragen.** Dabei bleibt der Arbeitsblock für den nächsten Einsatz bereit. Im erweiterten Modell gelingt das für jede vorab festgelegte endliche Zahl von Störfenstern an denselben zwei Geburten.

<!--ABLAUF-->

## Was der Träger mitnimmt

Ein Stoss kann die Adresse beschleunigen oder abbremsen. Ein Träger bringt 2,5 mechanische Energieeinheiten mit. Bei positiver Arbeit verlässt er das Gerät mit mehr Energie. Bei negativer Arbeit verlässt er es mit weniger. In beiden Fällen tragen drei innere Lage-Impuls-Paare den früheren Zustand. Eine vierte Achse beschreibt den Flug.

| Versuch | Arbeit am Gerät | Energie am Ausgang |
|:--|--:|--:|
| Archiv nach vier Stössen aus #587 | +0,551197 | 3,051197 |
| Archiv nach der Dreistossfolge | −0,066921 | 2,433079 |
| Arbeitsblock nach der neuen Vierstossfolge | −0,003513 | 2,496487 |

Die Zahlen sind auf sechs Nachkommastellen gerundet. Die ersten beiden Zeilen verwenden die erste S1-Box. Der letzte Wert gilt im gesamten zugelassenen Bereich der Kernlage.

## Warum der Betrieb eine Versorgung braucht

> Dieselbe Folge aus vier Stössen kann bei jedem weiteren Einsatz mehr als 0,0035 Einheiten entziehen. Selbst mit beliebig viel leerem Speicher reicht ein endlicher Energievorrat deshalb nicht für alle zulässigen Folgen über unbeschränkt viele Einsätze.

Das Ergebnis gilt für eine eigens konstruierte Mechanik mit lokalen, geschwindigkeitsabhängigen Kopplungen und vorbereiteten Trägern. Die Wirkungsweise ist rechnerisch geprüft. Eine Herleitung aus der kausalen Ordnung, weitere Geburten und der physische Aufbau bleiben offen. **P3 bleibt auf HOLD.**

# Ausgangslage und Prüfauftrag

[Studie #587](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/587) liess zwei Störspuren im Gerät zurück. Die erste lag ab Schalterstellung 5 im Archiv $A$, die zweite ab 9 im Arbeitsblock $W$. Der neue Versuch fügt für jede Spur einen Träger mit einer eigenen räumlichen Koordinate hinzu.

## Belastung und freie Entwicklung

Die mechanische Zeit $\tau$ ist unabhängig von den X6-Feldzeiten. Auf der konstruierten Bahn gilt $s=\tau$. Das erste Fenster ist $[1,3]$. Ab dem zweiten sind die Fenster $[6+5j,8+5j]$ für ganze $j\geq0$. Pro Fenster wirken stückweise stetige Kräfte $p$ und endlich viele Stösse $P_i$ allein über die äussere Adresse $x$. Vorzeichen und Zeitpunkte sind frei.

$$
J=\int |p|\,d\tau+\sum_i|P_i|\leq \tfrac12,\qquad
\mathcal W=\int p\dot x\,d\tau+\sum_i P_i\,\frac{\dot x_i^-+\dot x_i^+}{2}.
$$

Ausserhalb der Fenster bleibt der Anschluss kraftfrei. Die beiden Geburten, die alten Feldgleichungen und die Kernbahn stammen aus der Vorarbeit. Nach dem zweiten Kontakt bleibt der Kern im bisherigen Haltezustand $c=C$. Die 832 Fälle umfassen 52 Zeitboxen, vier zweite Anschlüsse und je zwei Lasten pro Geburt.

| Kernlage | Untergrenze | Obergrenze |
|:--|--:|--:|
| Erste Lage $c_1$ | 0,001224903404 | 0,002449806810 |
| Bleibende Lage $C$ | −0,221901641688 | −0,077783407202 |

## Drei Achsen je Speicherblock

Für $q=(y,d,r)$ bezeichnen $y$ die Lage innerhalb einer weichen Wand, $d$ die Federlage und $r$ einen freien Zeiger. Schreibe $\mu=1/16$, $M=\mathrm{diag}(\mu,\mu,4)$ und $\|v\|_M^2=v^\mathsf{T}Mv$. Die beiden Blöcke und der innere Teil jedes Trägers folgen im freien Zustand denselben Gleichungen.

$$
V_0(q)=32\max(|y|-1/2,0)^4+2d^2,\qquad L_0(q)=\tfrac12\|\dot q\|_M^2-V_0(q).
$$

Die Energie $H_0$ ist die Summe aus kinetischer und potentieller Energie. Der Zeiger mit Geschwindigkeit eins trägt zwei Einheiten. Der vom Fenster belastete Block hat bei der Übergabe $H_0=2+\mathcal W$. Das erste Archiv ist dabei $A=-Z$ mit dem fortentwickelten Erstblock $Z$. Die Spiegelung beider Phasenkoordinaten erhält die Energie.

# Ein räumlich begrenzter Kontakt

Zu Beginn $t=5$ für $A$ und $t=9,14,19,\ldots$ für $W$ sei $u=s-t$. Der Träger hat die Masse eins. Seine Bahn ist $z=u-1/8$ mit $\dot z=1$. Sein freier innerer Zustand ist $B=(0,0,4+u)$ mit $\dot B=(0,0,1)$. Diese Vorbereitung kommt für alle Geburtswerte und alle Störfolgen unverändert zum Einsatz.

## Wirkung in den festen Messachsen

Seien $U$ die am Gerät befestigten und $V$ die am Träger befestigten Achsen. Wir verwenden die Rampe $g(v)=35v^4-84v^5+70v^6-20v^7$ auf $[0,1]$, links konstant null, rechts konstant eins. Mit $f=g(2z)$ setzen wir

$$
a=\frac{1-f^2}{1+f^2},\quad b=\frac{2f}{1+f^2},\quad
\kappa=\frac{4g'(2z)}{1+f^2},\quad \Omega=\kappa\dot z.
$$

Die freien Rechenkoordinaten $Q=aU-bV$ und $B=bU+aV$ liefern während des Kontakts die Lagrangefunktion

$$
L_K=\tfrac12\dot z^2+\tfrac12\|\dot U-\Omega V\|_M^2+
\tfrac12\|\dot V+\Omega U\|_M^2 - V_0(Q)-V_0(B).
$$

Vor dem Eintritt ist $(U,V)=(Q,B)$. Nach dem Austritt ist $(U,V)=(B,-Q)$. Da $V_0$ gerade ist und $\kappa$ an den Grenzen verschwindet, gilt ausserhalb $0<z<1/2$ in den festen Achsen genau $L_F=\dot z^2/2+L_0(U)+L_0(V)$. Beide Leser bleiben physisch an ihrem Ort bzw. ihrem Träger.

## Freigabe durch den laufenden Schalter

Der freie Träger wird einmal zur Gesamtwirkung addiert. Für den jeweils beteiligten Block ergänzen wir $\lambda(u)(L_K-L_F)$ mit

$$
\lambda(u)=g(16u)-g(16u-11).
$$

Die Freigabe erreicht eins bei $u=1/16$ und bleibt dort bis $11/16$. Der nominelle Kontakt dauert von $1/8$ bis $5/8$. Während $\lambda$ wechselt, verschwindet die Differenz samt ersten Ableitungen. Der Schalter erfährt keine zusätzliche Reaktion. Die Zeitbereiche verschiedener Träger sind disjunkt.

Die Kinetik ist bei voller Kopplung positiv definit, weil die Geschwindigkeitsabbildung mit $\dot z$ umkehrbar ist. Dazwischen liegt eine konvexe Mischung positiver Formen. Die neue Kopplung greift nur am jeweils frei gewordenen Block an. Im ursprünglichen Vergleich aus #587 enthält der Anschluss dann keine Geschwindigkeit dieses Blocks. Deshalb bleibt auch die dortige kinetische Abschätzung gültig.

# Was am Ausgang messbar ist

Im Kontakt ist $a^2+b^2=1$. Durch Einsetzen von $U=aQ+bB$ und $V=-bQ+aB$ folgt exakt $L_K=\dot z^2/2+L_0(Q)+L_0(B)$. Die Euler-Lagrange-Gleichungen sind damit in den Rechenkoordinaten entkoppelt. Bei Eintritt, Austritt und wechselnder Freigabe stimmen die Übergänge bis zu den benötigten Ableitungen überein.

## Der Ortsimpuls im Kontakt

Für $p_Q=M\dot Q$, $p_B=M\dot B$ gilt $P_U=ap_Q+bp_B$ und $P_V=-bp_Q+ap_B$. Der Impuls der Flugkoordinate hat einen Zusatzterm.

$$
P_z=\dot z+\kappa(P_V\cdot U-P_U\cdot V).
$$

Damit sind die kanonischen Einsformen in beiden Systemen gleich. Ihre äusseren Ableitungen zeigen, dass der Übergang symplektisch ist. Die Geschwindigkeit bleibt eins, obwohl $P_z$ im Kontakt stark abweichen kann. Die Energie dort ist $\dot z^2/2+H_0(Q)+H_0(B)$. Wer nur die freien Energien der Messachsen addiert, lässt die Kopplung ausser Acht.

## Den ganzen Zustand zurücklesen

Die feste Messfläche bei $z=5/8$ liegt hinter der Kontaktzone. Der Träger passiert sie einmal bei $s=t+3/4$. Bezeichne mit $\Phi_\ell$ den freien Fluss von $H_0$ über die Zeit $\ell$. Mit $q_t,p_t$ als Zustand des abgebenden Blocks beim Start und $V_*,P_*$ als Messwerten gilt

$$
(V_*,P_*)=-\Phi_{3/4}(q_t,p_t),\qquad
(q_t,p_t)=\Phi_{-3/4}(-V_*,-P_*).
$$

Die zweite Schreibweise bedeutet, dass man beide gemessenen Vektoren spiegelt und danach rückwärts entwickelt. Für den ursprünglichen Erstblock $Z$ kommt die Spiegelung von $A=-Z$ hinzu. Verschiedene Kraftverläufe können denselben Endzustand erzeugen.

## Energie über die Messfläche

Im freien Auslauf ist der Energiestrom des Punktträgers an der Ortskoordinate $\ell$ gleich $\dot z E_{\mathrm{aus}}\delta(\ell-z)$. Das Zeitintegral über den Durchgang liefert $E_{\mathrm{aus}}$. Die Einlaufenergie enthält den Flug und den vorbereiteten Zeiger.

$$
E_{\mathrm{ein}}=\tfrac12+2,\qquad E_{\mathrm{aus}}=\tfrac12+2+\mathcal W,\qquad
E_{\mathrm{aus}}-E_{\mathrm{ein}}=\mathcal W.
$$

Bei negativer Arbeit bleibt die absolute Energie positiv. Aus den Grenzen von #587 folgen für den ersten Ausgang $[0{,}91064,7{,}28565]$ und für jeden späteren $[2{,}22573,4{,}91949]$, nach aussen gerundet.

# Der dritte Einsatz am selben Anschluss

Nach der ersten Abfuhr läuft das Archiv auf der störungsunabhängigen Bahn $(0,0,4+u)$ weiter. Das ist ein gewählter neutraler Zustand. Die historische ungestörte Archivlage $-c_1$ muss dafür nicht rekonstruiert werden. Die Arbeitsachsen sind seit $s=5$ bereit und während dieser Abfuhr vom Archiv getrennt.

## Die Kernlage lokal übernehmen

Nach jeder späteren Abfuhr steht der Arbeitsblock $(Y,D,R)$ zunächst bei $(0,0,4+u)$. Für die nächste Öffnung wird $Y=C$ benötigt. Während $3/4\leq u\leq1$ liegt die Adresse geschlossen bei $x=c-e$ mit der unbelasteten Reserve $e=0$. Setze $k(s)=g(4u-3)$. Ersetze nur die Kinetik der ersten Arbeitsachse für diesen Abschnitt durch

$$
T_Y=\tfrac{\mu}{2}\big(\dot Y-k'(s)c\dot s\big)^2 .
$$

Auf $Y=kC$ verschwindet die Klammer identisch. Auch die Wandkraft verschwindet, denn $|Y|\leq |C|<9/40$. Die Euler-Lagrange-Zeile für $Y$ sowie die zusätzlichen Beiträge für $c$ und $s$ sind null. Die Kinetik bleibt durch eine invertierbare dreieckige Geschwindigkeitsabbildung positiv. Es gibt hier keine Abfrage einer künftigen Geburt.

> Bei $s=t+1$ ist der Arbeitsblock exakt auf $(C,0,5)$ mit Geschwindigkeiten $(0,0,1)$. Das gilt erstmals bei 10, dann bei 15 und jeweils fünf Einheiten später.

## Warum sich der Schritt wiederholen lässt

Beginne mit $S=5,10,15,\ldots$ und $\sigma=s-S$. Über $0\leq\sigma\leq4$ gilt mit $\alpha=g(\sigma)-g(\sigma-3)$, $\beta=1/4$ und $h=g(R-7)$

$$
x=(1-\alpha)(c-e)+\alpha(Y-\beta hD).
$$

Die beiden ergänzenden Koordinaten sind wie in #587 $(1-\alpha)Y+\alpha e$ und $-D$. Die Inversion hat den Nenner $\alpha^2+(1-\alpha)^2\geq1/2$. Im Fenster $1\leq\sigma\leq3$ ist $\alpha=1$ und $\alpha'=0$. Selbst ein Randtreffer belastet nur den Arbeitsblock. Bei $\sigma=4$ stimmen Lage und Geschwindigkeit mit dem Kern überein.

Der folgende Transport und die lokale Kopie liefern bei $S+5$ dieselben Anfangsdaten. Induktion ergibt jede endliche Zahl von Einsätzen mit frischen Trägern. Die Störfenster bei $[11,13]$ und später sind neue Belastungen derselben beiden Geburten.

# Wie die Adresse Energie abgeben kann

Die Vorzeichenfrage entscheidet, ob ein energiearmer Auslauf für alle Störungen ausreichen könnte. Zwei kurze Rechnungen zeigen die Entnahme. Im zweiten Beispiel verschwindet sogar die Summe der Impulse.

## Erstes Fenster mit drei Stössen

Setze $P=3/100$ bei 1 und $-3/100$ bei 2. Für diese Rechnung gilt wie in #587 am Anschluss $x=(1-h)y-hd$ mit $h=g(r-2)$. Die erste Lage steigt mit Geschwindigkeit $16P$ auf $y=c_1+12/25<1/2$ und kommt zur Ruhe. Die beiden Arbeiten heben sich auf. Der dritte Stoss mit $P_3=1/8$ trifft bei $5/2$. Das gesamte Budget beträgt $37/200$.

Zu diesem Zeitpunkt sind $d=0$, $r=s$, $g(1/2)=1/2$. Die Anschlussgeschwindigkeit beträgt vor dem Stoss $-\zeta$ mit $\zeta=35y/16$. Die Beiträge der beiden kleinen Massen und des Zeigers liefern

$$
\mathcal W_1=-\zeta P_3+(4+\zeta^2/8)P_3^2
             =\tfrac1{16}-\tfrac{\zeta}{8}+\tfrac{\zeta^2}{512}.
$$

Die rechte Seite fällt auf dem zugelassenen Intervall. Für alle **832** Kombinationen ergibt die Auswertung der Randwerte $-0{,}067245<\mathcal W_1<-0{,}066920$. Damit wird jeweils mehr als $1/16$ entzogen. Die Wand kann erst nach dem letzten Stoss erreicht werden und ändert die freie Gesamtenergie nicht.

## Spätere Fenster mit zwei entgegengesetzten Stössen

Im zweiten Fenster genügen $+1/4$ bei $7+21/40$ und $-1/4$ bei $7+9/16$. Die Lage $Y$ verschiebt sich um $3/20$ und bleibt wandfrei. Setze $h=g(21/40)$, $H=g(9/16)$ und $\theta=3/10$. Der erste Stoss setzt die Feder in Bewegung. Beim zweiten sinkt der Zeigerimpuls um $b=h g'(9/16)\sin(\theta)/128$.

$$
\mathcal W_2=\frac{h^2+H^2-2hH\cos\theta}{32}-b+\frac{b^2}{8}.
$$

Der erste Term ist die verbleibende Federenergie einschliesslich Bewegung. Die letzten beiden Terme bilden die Änderung der Zeigerenergie. Mit $\cos\theta\geq1-\theta^2/2$ und $\sin\theta\geq\theta-\theta^3/6$ folgt wegen $0<b<4$ bereits $\mathcal W_2<-37/25000$. Engere rationale Grenzen liefern rund $-0{,}001487937$.

> Für beide Versuche wäre ein Träger ohne verfügbare innere Energie bei unveränderter Flugenergie und vollständiger lokaler Energierückstellung unzureichend. Der vorbereitete Zeiger stellt hier die nötige Energie bereit.

# Die Grenze des Dauerbetriebs

Die nächste Folge entzieht mehr als doppelt so viel Energie wie das Zweistossbeispiel. Sie benötigt das erlaubte Impulsbudget $1/2$ und hat Gesamtimpuls null. Die Zeiten sind für Fenster 2 angegeben und werden für jedes weitere Fenster um fünf verschoben.

| Stellung $s$ | Impuls | $Y-C$ beim Treffer | Arbeit des Stosses |
|:--|--:|--:|--:|
| 7,50 | +0,18 | 0 | +0,26325000 |
| 7,60 | −0,20 | 0,288 | −0,25794116 |
| 7,75 | +0,07 | 0,240 | +0,01272298 |
| 8,00 | −0,05 | 0,440 | −0,02154498 |

## Zwei Wege zur Nettobilanz

Zwischen den Stössen bewegt sich $Y$ frei, die Feder mit Kreisfrequenz 8 und der Zeiger gleichförmig. Die Lage bleibt für jedes $C\in[-9/40,0]$ innerhalb der flachen Wand. Am Stoss gilt mit $h=g(R-7)$ und $h'=g'(R-7)$

$$
\Delta\dot Y=16P,\quad \Delta\dot D=-4hP,\quad
\Delta\dot R=-h'DP/16.
$$

Die Rechnung verwendet den tatsächlichen Zeigerstand. Beim letzten Stoss ist $R-7$ noch rund $0{,}99966209$. Rationale Intervalle für Sinus und Kosinus der Winkel $4/5$, $6/5$ und $2$ schliessen den Verlauf ein. Die direkte Summe der Arbeiten und der unabhängige Vergleich der Energien vor und nach der Folge liefern

| Rechenweg | Untergrenze | Obergrenze |
|:--|--:|--:|
| Stossarbeiten am Anschluss | −0,003513168396 | −0,003513168379 |
| Änderung der Blockenergie | −0,003513168424 | −0,003513168302 |

Ohne die Zeigerenergie ergäbe sich ein falsches Vorzeichen von rund $+0{,}000017626$. Der Träger läuft mit rund **2,496487** statt der mitgebrachten 2,5 Energieeinheiten aus.

## Ausschluss für einen endlichen Vorrat

Wenn ein System für jede Wiederholung dieselbe Anschlussreaktion liefern muss, kann man diese Folge $K$-mal wählen. Zähle alle Nebenachsen, Träger, Vorräte und bereits abgeflossenen Energien zur Bilanz. Mit $j$ als Zählindex der Wiederholungen, einer festen unteren Energieschranke $E_{\min}$ und ohne weitere Quelle folgt

$$
E_{\mathrm{Start}}-E_{\min}\ \geq\ -\sum_{j=1}^K\mathcal W_j\ >\ K\,\frac{7}{2000}.
$$

Die erste positive Stossarbeit ist eingerechnet. Die Schranke ist ein notwendiger Vorrat für diesen Test, kein bewiesenes Optimum. Sie schliesst eine universelle, unbegrenzte Wiederholung mit endlichem Vorrat aus.

# Wie viel Speicher bleibt nötig?

Die lokale Rückstellung verschiebt die Information nach aussen. Für $n$ unabhängige Fenster im beschriebenen Protokoll sind mindestens $6n$ reelle Ausgangskomponenten nötig, wenn alle anderen Zustände am festen Endtermin vorgegeben sind und die Weiterentwicklung differenzierbar umkehrbar ist.

## Warum der Rang mit jedem Fenster wächst

In #587 erzeugen sechs variierte Impulse im ersten Fenster einen Endzustand von Rang sechs. Für das zweite Fenster gilt dasselbe um eine Referenz mit festem Vorstoss. Die dort eingeschlossenen Determinantenbeträge sind grösser als $5{,}81\cdot10^{-6}$ bzw. $3{,}87\cdot10^{-12}$. Der zweite Nachweis lässt sich durch Zeitverschiebung auf jede Wiederholung anwenden.

Nach der Übergabe entwickelt sich der auslaufende Block unabhängig weiter. Der nächste Block startet bei identischen Geburtsdaten im festen Sollzustand. Die Ableitung aller auslaufenden Zustände nach den unabhängigen Impulslisten ist deshalb blockdiagonal. Jeder Block besteht aus dem Rang-sechs-Nachweis, freier Entwicklung und Spiegelung. Die letzten beiden Schritte sind umkehrbar.

> Für drei Fenster tragen neun innere Lage-Impuls-Paare insgesamt 18 unabhängige reelle Komponenten. Die drei zusätzlichen Flugachsen tragen bei fester Flugbahn keine Information über die Störung am Ausgang. Die Zahl der nötigen Bauteile für andere Anschlussregeln ist damit offen.

## Vollständige Energiebilanz

Das Grundgerät aus #587 enthält beim gewählten Energiebezug 15,68 Einheiten. Mit $n$ vorab angesetzten Trägern beträgt die Bilanz nach allen Ausleitungen

$$
E_{\mathrm{ges}}=\tfrac{392}{25}+\tfrac52 n+\sum_{i=1}^n\mathcal W_i.
$$

Der ortsfeste Teil kehrt energetisch zu 15,68 zurück. Die auslaufenden Träger tragen die übrige Energie. Für drei Fenster starten Gerät und Träger zusammen bei **23,18**. Die Herstellung der Ordnung, die technische Erzeugung des Kontaktgesetzes und das Einsammeln der Träger sind in dieser Modellenergie nicht enthalten.

## Weshalb einfaches Dämpfen nicht genügt

Für die geschlossene Dämpfungsgleichung $M\ddot q+\nabla V_0(q)+\Gamma\dot q=0$ mit konstanter, endlicher Dämpfung ist die Divergenz des Phasenflusses $-\mathrm{tr}(M^{-1}\Gamma)$. Der Betrag der Flussdeterminante nach Zeit $T$ ist $\exp[-T\,\mathrm{tr}(M^{-1}\Gamma)]>0$. So erreicht eine offene Menge bei endlichem $T$ keinen gemeinsamen Zustand. Der Ausschluss betrifft diese Gleichung. Ein Kanal mit eigenen Zuständen kann Information übernehmen.

# Sieben Flüge und ein drittes Fenster

Die numerische Gegenrechnung entwickelt im Kontakt alle 14 kanonischen Komponenten einschliesslich $z$ und $P_z$. In den festen Messachsen gilt mit $L=P_V\cdot U-P_U\cdot V$

$$
H=\tfrac12(P_z-\kappa L)^2+\tfrac12\|P_U\|_{M^{-1}}^2+
\tfrac12\|P_V\|_{M^{-1}}^2+V_0(aU-bV)+V_0(bU+aV).
$$

<!--FLUG-->

## Kontrolle am Leser

Zwei Nullversuche, die beiden Belastungen aus #587, die Dreistossfolge sowie die beiden späteren Entnahmefolgen verwenden die Mittelpunkte der ersten S1-Box für $N=25$, $X=\{3,4\}$ und beide Lasten $1/64$. Die freie Entwicklung vor und nach dem Kontakt wird separat integriert. Ein fest montierter Leser ist als ideale, rückwirkungsfreie Auswertung definiert.

| Vergleich mit der analytischen Lösung | Grösste Abweichung unter |
|:--|--:|
| Energie des Kontaktsystems, Flugort und Geschwindigkeit | $10^{-8}$ |
| Lokaler Zustand am Leser | $10^{-9}$ |
| Energiedifferenz und Rekonstruktion des abgegebenen Zustands | $10^{-10}$ |

Klassisches Runge-Kutta-Verfahren mit 2’560 und 5’120 Schritten je Einheit. Der grösste Unterschied aller aufgezeichneten Spalten bleibt unter $10^{-5}$. Die Tabelle bezieht sich auf den feineren Lauf und die grösste absolute Einzelabweichung. Die Auswertung erfolgt zur nominellen Durchgangszeit. Der Flugort wird mitgeprüft.

## Fortsetzung mit dem berechneten Restfehler

Nach einem leeren, positiv belasteten oder durch vier Stösse abgebremsten zweiten Einsatz übernimmt die Schreibrechnung den ungerundeten lokalen Restzustand. Bei vorgegebenem $c=C$ und $s=\tau$ folgt die Vierstossfolge im dritten Fenster $[11,13]$. Die Abweichungen vom Soll bei 10 und 15 bleiben unter $10^{-9}$. Diese Stichprobe integriert die Hilfsmechanik. Das Verschwinden der zusätzlichen Kernreaktion auf der Sollbahn folgt aus der Variation.

# Was die Prüfung absichert

## Prüfbarkeit und Herkunft

Das Paket enthält die Rechnung, sieben Ergebnisdateien und das unveränderte [Vorarchiv auf main](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/2de62cc10f2301b25fef25c207994a580a7546fc/research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0). Nach dem Entpacken im Paketordner mit Python 3.12 ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Standardlauf prüft das Manifest, rechnet die verketteten Vorarbeiten nach und vergleicht alle sieben neuen Dateien byteweise. Die Prüfungen erfordern keine Netzwerkverbindung. Der Archivstand von #587 ist durch den SHA-256-Wert im Prüfer festgelegt.

| Gegenstand | Umfang und Aussage |
|:--|:--|
| Eingangswerte | 832 Fälle mit rationalen Grenzen der ersten Entnahme. Der Vorgängerlauf berechnet die Zeitboxen und Rangzertifikate neu. |
| Kontakt | 44 lokale Zustände, darunter 11 mit vorgegebenen Restkräften. 308 Variationszeilen, 308 Impulse und 44 Energievergleiche. |
| Symplektische Struktur | 44 vollständige Jacobi-Matrizen mit 4’004 unabhängigen Paarungen. In allen 28 inneren Proben weicht der kanonische Ortsimpuls vom Flugtempo ab. |
| Schreiben und Freigabe | 296 lokale Schreibzustände mit 888 Variationszeilen und 2’227 Proben der zeitlichen Freigabe. |
| Gezielte Fehler | Fehlende Geschwindigkeitskopplung, starres Potential, fehlende Impulskorrektur, falsches Schaltertempo im Schreibterm, zu früher Eintritt und Phasenversatz werden erkannt. |
| Flug und Arbeit | Sieben numerische Durchgänge und drei Fortsetzungen. Die Entnahme ist zusätzlich mit rationalen Intervallen belegt. |

## Nächste offene Frage

Die Flugbahn darf bei gleichem Tempo um bis zu $1/16$ verschoben sein, solange der innere Zeiger unabhängig synchron bleibt. Dann liegt die gesamte räumliche Kopplung weiterhin innerhalb der vollen Freigabe. Am festen Messort ändert sich die Durchgangszeit entsprechend. Ein Phasenfehler des Zeigers selbst verschiebt dagegen die nächste Bereitschaft.

> Der nächste Test betrifft die Versorgung. Lässt sich ein ankommender Träger mit unbekannter Zeigerphase allein am Gerät synchronisieren, während die verworfene Phase und die dafür benötigte Energie vollständig bilanziert bleiben?

Die Ortsbindung bezieht sich auf den Kontakt in der mechanischen Flugkoordinate. Sie beweist keine Lokalität in der X6-Ordnung. Die Zuordnung zur physikalischen Eigenzeit, ein Aufbau im Labor und eine unabhängige Replikation fehlen. Es liegt keine vollständige Lean-Prüfung vor. **P3 bleibt auf HOLD.**
