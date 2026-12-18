# Welche Kopplungen lassen sich herleiten?

**X6-SCALE S2 · Die Markierungen im diskreten Staubmodell**

Die Wirkung aus S1 enthält sechs besondere Verbindungen. Auf N25 und N26 lassen sich alle sechs aus den stationären Feldern rekonstruieren. Die Ereignisnummern können in der Zuordnung der Messwege entfallen, wenn die drei Anfangsorte und die beiden Steller lokal gekennzeichnet sind. Die drei Kopplungsstärken bleiben Geräteparameter.

## Ein Versuch trennt zwei Erklärungen

Die Ereignisse 17 und 20 haben dieselbe kausale Vergangenheit und Zukunft. Ein Empfänger kann entweder die frühere ihrer beiden Uhren auswählen oder bei engem Abstand beide Signale gewichten. Beide Regeln ergeben an allen 22 bisherigen Lösungen dieselben Wirkungswerte und ersten Ableitungen.

Wir halbieren nun die kleinste positive Impulsdifferenz der 22 S1-Fälle. Die beiden Modelle liefern bei denselben vorgegebenen Impulsen verschiedene Aussagen über die Existenz stationärer Lösungen.

$$
p_{20}-p_{17}=9{,}505\cdot10^{-15},\qquad d=0{,}0009505.
$$

**Scharfe Wahl.** Keine zulässige Lösung in N25 oder N26. Selbst die freie Wahl der offenen Ausgänge hilft hier nicht.

**Endliche Ansprechbreite.** In beiden Ordnungen existiert eine Lösung. Der Empfänger teilt das Signal im Verhältnis 3 zu 1. Die Rechnung schliesst alle inneren Felder ein. Die früheren Lösungen dienen als Ausgangspunkte der Existenzprüfung.

## Wie gross ist der Unterschied?

Beim scharfen Vergleich würde nur Uhr 17 berücksichtigt. Das zweite Gerät gibt derselben Uhr 75 Prozent und Uhr 20 die übrigen 25 Prozent. Die veränderte Aufteilung wirkt auch auf die Gleichungen der Uhren und des Staubs zurück.

> **Entscheidung.** Die Archivdaten allein entscheiden die Gerätephysik nicht. Die Ansprechbreite wurde aus diesen Daten gewählt. Der neue Versuch trennt zwei mathematische Modellannahmen. Eine unabhängige Messung steht aus. P3 bleibt auf HOLD.

# Was im Versuch feststeht

## Ordnung, Staub und Quellen

Es gelten die beiden endlichen Ordnungen aus [S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/572) mit 25 oder 26 Ereignissen. Für $i\prec j$ zählt $r_{ij}$ die strikten Zwischenereignisse. Bei $r_{ij}=0$ sprechen wir von einem Link. Die unveränderten Schichtwerte sind $b_{ij}=(1,-9,16,-8,0)_{\min(r_{ij},4)}$, beginnend bei Index null. Wir schreiben $u_{ij}=t_j-t_i>0$ und verwenden dimensionslose S1-Einheiten.

$$
F_j=19+\sum_{i\prec j}c_{ij}u_{ij}^2,\qquad
\mathcal I_d=-\frac12\sum_j w_j F_j .
$$

Die Variation eines freien Gewichts fordert $F_j=0$. Die Zeitableitung $J_i$ ist die Summe ausgehender minus eingehender Beiträge $c_{ij}w_j u_{ij}$. Der Geometrieterm bleibt bei fester Ordnung konstant. Das Skalarfeld ist null.

## Die Randaufgabe aus Autonomie 7

Die drei Anfangszeiten sind $(0,1,2+32/s)$ mit $s=2^{21}$. Die Steller an 3 und 7 verlangen $J_3=s(t_3-19/6)-(W-2048)$ und $J_7=s(t_7-7)$. Für die vier Quellen $Z=(15,17,20,22)$ gilt $w_Z=0$. Erst nach der Variation der Hilfsimpulse gilt

$$
t_Z=\tau+(I+\mathbf1\mathbf1^\top)p/K,\qquad J_Z=p.
$$

Alle anderen inneren Zeitreaktionen verschwinden. Die Anfangsreaktionen sind frei. Am Ausgang $8,9,10,N-1$ bleiben vier Zeiten und die ersten drei Gewichte offen. Die Gewichte an den Anfangsorten und bei 3 betragen je $1/8$. Das Endgewicht ist $2^{-20}$, das Gewicht an 7 hat den festen S1-Wert. Die übrigen inneren Gewichte ausserhalb von $Z$ werden frei variiert.

Für den Vergleich wählen wir die Zeile H mit $k=32$, $W=2049$, $K=2^{22}$ und $\epsilon=10^{-11}$. Die beiden mittleren Sollzeiten sind $39/8$. Die Vorgabe lautet

$$
p=(0,-\epsilon d/2,+\epsilon d/2,0),\qquad
x=t_{20}-t_{17}=\epsilon d/K.
$$

> Der Vergleich der Uhren ist am gemeinsamen Empfänger möglich. Er liefert den Ereignissen 16 und 19 keine vorab verfügbare Information über die Impulsdifferenz.

# Messwege ohne Ereignisnummern

## Eine lokale Zuordnung mit fünf vorgegebenen Rollen

Die Präparation kennzeichnet drei geordnete Anfangsorte und zwei Steller. Jeder Ort kennt seine eigene Rolle. Eine Regel liest am Ziel nur die unmittelbaren Vorgänger und deren bereits bestimmte Rollen. Die folgenden Zahlen dienen der Kontrolle am Archiv. Die Regel selbst vergleicht keine Ereignisnummern.

**Quellen.** Ein freier Ort mit einzigem unmittelbarem Vorgänger am ersten Anfangsort gehört zum Paar (17, 20). Ein freier Ort mit dem dritten Anfangsort als einzigem unmittelbarem Vorgänger ist die Einzelquelle (15). Ein freier Ort direkt nach dem zweiten Anfangsort und beiden Paarquellen, ohne weitere direkte Vorgänger, ist die Sonde (22). „Frei“ bedeutet hier ohne Anfangs- oder Stellermarke.

**Messweg.** Ein Ort mit der Einzelquelle als einzigem unmittelbarem Vorgänger ist der Träger (16). Das erste Messglied führt von der Einzelquelle zum Träger. Ein Ort mit dem Träger und den beiden Paarquellen als genau drei direkten Vorgängern ist der Leser (18). Er nimmt das Trägersignal und das ausgewählte Paarsignal auf. Der Leser gibt eine Zeitmarke an den zweiten Steller (7) weiter.

**Sonde.** Von der Sonde führt ein Link zum zweiten Steller und ein weiterer zu einem gewöhnlichen Empfänger (21). Die Unterscheidung der Ziele folgt aus dem lokalen Stellertyp. Die Zuordnung der beiden Wirkungsarten zu diesen Zielen ist eine Modellannahme.

## Wie weit reicht die Kausalprüfung?

Für N25 gibt es 470, für N26 weitere 506 Teilmengen, die mit jedem enthaltenen Ereignis alle Vorgänger enthalten. Auf allen 976 Teilmengen liefert die Regel genau die Einschränkung des Gesamtergebnisses, jeweils bei beiden Orientierungen des Quellenpaars. Weitere Kontrollen benennen die Ereignisse zufällig um. Ein getrennter Test der Gesamtstruktur weist mehrdeutige Aufbauten zurück.

Die bauliche Gegenprobe fügt einen dritten Zwilling oder einen zweiten gemeinsamen Leser ein. Dann ist das für den Vergleich verlangte eindeutige Messgerät nicht mehr gegeben.

> Die Regel wurde anhand der beiden bekannten Ordnungen formuliert. Ihre Konsistenz auf den Teilmengen belegt die Verfügbarkeit der Rollen am Ziel. Die Lösung der stationären Feldgleichungen kann weiterhin spätere Daten benötigen.

# Warum die vier Quellen leer sein können

Die Rollenregel allein erklärt die leeren Stellen noch nicht. Eine zusätzliche Prüfung fragt deshalb, ob dort ein positives, frei zu variierendes Staubgewicht mit unverändertem eingehendem Kern überhaupt möglich wäre. Wir halten dafür die vorgesehene Uhrenpräparation fest.

## Drei streng positive Zeilen

Das Paar hat jeweils nur den ersten Anfangsort als Vorgänger. Für seine beiden Mitglieder gilt $F_j=19+t_j^2>0$. Die Einzelquelle hat die drei Anfangsorte als Vorgänger. Für $y=t_{15}>t_2>1$ folgt

$$
F_{15}=19+16y^2-9(y-1)^2+(y-t_2)^2>0.
$$

## Eine streng negative Zeile

Die Sonde hat die Vorgänger $0,1,17,20$. Ihr einziger von eins verschiedener Eingangswert ist $b_{0,22}=-8$. Mit $v=t_{22}$ erhält man

$$
F_{22}=19-8v^2+(v-1)^2+(v-t_{17})^2+(v-t_{20})^2.
$$

In sämtlichen 76 Sollzeitzeilen liegen die beiden Paaruhren selbst unter der zulässigen Impulsverschiebung über 4. Durch strikte Zeitordnung gilt $v>4$. Somit ist $F_{22}<19-5v^2<0$. Die sechs S1-Zusätze ändern keine dieser vier Eingangszeilen.

## Was damit entschieden ist

Keine der vier Stellen erlaubt unter diesen Bedingungen eine freie positive Staubdichte mit $F_j=0$. Im Modell mit der Wahl zwischen freiem positivem Gewicht und festem Nullgewicht bleibt dort nur die zweite Möglichkeit. Ein äusserer Zwang oder ein zusätzlicher Dichteterm könnte den Schluss ändern. Die Rechnung ist kein Extremumstest für eine einseitige Variation bei Gewicht null.

> Der erste Steller und die Einzelquelle haben dieselbe strikte Vergangenheit. Ihr Unterschied setzt eine von aussen erkennbare Stellerrolle voraus. Auch der Rohkern an 3 hätte eine positive Dichtezeile. Dort ist das Gewicht fest.

# Was die Felder über die Links verraten

## Inversion mit unbekannten Positionen und Stärken

Für jede Ordnung suchen wir eine Matrix, die über alle Präparationen konstant bleibt. Alle direkten Linkwerte sind unbekannt. Für die übrigen Paare bleibt $c=b$. Mit $\delta_e=c_e-1$ auf einem Link $e=(i,j)$ wird die innere Stationarität bei gegebenen Feldern linear in den Unbekannten. Die Matrixspalten lauten

$$
A_{F_k,e}=[j=k]u_{ij}^2,\qquad
A_{J_k,e}=([i=k]-[j=k])w_j u_{ij}.
$$

Rechts stehen $-F_k(b)$ und $J_k^{\mathrm{soll}}-J_k(b)$. Zunächst entfallen alle vier Quellreaktionen. Dieser Durchgang benötigt weder die Impulse noch die bekannten sechs Korrekturen. Er verwendet die vollständigen stationären Zeiten und Gewichte, einschliesslich der offenen Ausgänge, sowie die Steller.

Je Ordnung bestimmen die ersten drei Archivfälle mit $10^6d=1901,2099,1941$ den maximal erreichbaren Rang. Die übrigen acht dienen der internen Kontrolle. Die absoluten Gleichungsreste an den 16 Kontrollzentren liegen unter $10^{-66}$.

$$
\begin{array}{c|rrrr}
 &\text{Links}&\text{Rang}&\text{einzeln bestimmt}&\text{Nullspalten}\\
\hline
N25&40&30&30&10\\
N26&45&33&29&10
\end{array}
$$

In N26 bleiben zwei zusätzliche Nullrichtungen auf den sechs Verbindungen von 4, 5, 6 nach 23, 24. Vier Kombinationen dieser sechs Werte sind bestimmt. Keine der sechs S1-Korrekturen liegt in den unbestimmten Positionen.

## Genauigkeit und Empfindlichkeit

Ohne Quellreaktionen beträgt der zertifizierte maximale Fehlerradius der bestimmten Koordinaten $1{,}571\cdot10^{-35}$. Schon der Tausch der beiden Paarwerte ändert dann bei festen Feldern die Gleichungsreste um weniger als $1{,}456\cdot10^{-32}$. Mit den Quellreaktionen beträgt die Änderung mehr als $1{,}8\cdot10^{-14}$.

> Die sehr kleinen Fehlerradien beruhen auf den hochpräzisen S1-Lösungen. Die Inversion ist empfindlich gegenüber Rundung. Sie ersetzt keine unabhängige Eichung.

# Welche Gerätewirkung genügt?

## Vier kleine Änderungen aus einem Messgerät

Für die Vorzeichenrechnung verwenden wir $A_d=-2\mathcal I_d$. Ein unbelastetes Messglied mit interner Verschiebung $X$, positiver Trägheit $\kappa w_j$ und linearer Ankopplung an die Uhrdifferenz $u$ hat den Zusatz

$$
A_{\mathrm{Mess}}=\kappa w_j(X^2-2gXu)
=\kappa w_j[(X-gu)^2-g^2u^2].
$$

Die stationäre Lösung $X=gu$ liefert $\delta c=-\kappa g^2$. Bei $g=1$ und $\kappa=\epsilon$ entstehen so die vier Abzüge auf den Links $15\to16$, $16\to18$, $17\to18$ und $18\to7$ im positiven Archivzweig. Bei einer offenen Messkette können die aufeinanderfolgenden Verschiebungen unabhängig variiert werden. Die terminalen Geräteimpulse der früheren N19-Rechnung sind hier null. Die vier Quellenimpulse aus S1 bleiben erhalten.

Die zweite grosse Änderung betrifft einen anderen Messkanal. Ob auch dieser durch denselben Mechanismus entstehen kann, lässt sich bereits am Vorzeichen prüfen.

## Warum dieser Mechanismus allein scheitert

Bei festen Gewichten und einer positiv definiten Gerätematrix $H$ ergibt jede lineare Kopplung ohne direkten quadratischen Zusatz

$$
\operatorname{stat}_X\,[X^\top H X-2X^\top B t]
=-t^\top B^\top H^{-1}B t\leq0.
$$

Der rekonstruierte Zusatz nimmt für eine Zeitvariation allein an 21 den positiven Wert $(19969/256)w_{21}$ pro quadrierter Einheit an. An 16 ist er negativ. Die unbestimmten Linkrichtungen berühren diese beiden Diagonaleinträge nicht. Damit scheidet diese gesamte Geräteklasse als alleinige Erklärung aus.

Ein mögliches erweitertes Modell verwendet für $22\to7$ dasselbe lineare Prinzip mit $\kappa g^2=89/8$ und für $22\to21$ einen direkten positiven Term $\lambda w_{21}u_{22,21}^2$. Die Gesamtkopplungen sind $-81/8$ und $20225/256$.

> Die Vorzeichen folgen unter den angegebenen Annahmen. Der Betrag $\epsilon$, die Stärke $89/8$ und $\lambda=19969/256$ bleiben Eingaben. Das Vorzeichenargument bezieht sich auf den Zusatz zu $A_d$ bei festem Gewicht.

# Wie der Leser zwei Uhren unterscheidet

Bezeichne die beiden Paarquellen mit $a,b$ und den Leser mit $r$. In den Archivkoordinaten sind das 17, 20 und 18. Es gelten

$$
x=t_b-t_a,\qquad D=t_r-(t_a+t_b)/2>|x|/2.
$$

## Eine veränderliche Aufteilung

Wir verteilen eine feste Messstärke auf beide Eingänge mit Anteilen $(1+\sigma)/2$ und $(1-\sigma)/2$. Bei $|\sigma|\leq1$ ist die gewichtete Summe der quadrierten Uhrdifferenzen $D^2+x^2/4+D\sigma x$. Wir ergänzen im Gerät einen symmetrischen Term, der bei kleinen Unterschieden die gleichmässige Aufteilung begünstigt. Seine Form und die feste Breite $h$ sind neue Hypothesen. In der S1-Konvention ergibt sich

$$
\begin{aligned}
\mathcal I_{\mathrm{Paar}}&=\frac{\epsilon w_r}{2}
   \left(D^2+\frac{x^2}{4}+D\phi_h(x)\right),\\
\phi_h(x)&=\max_{|\sigma|\leq1}
   \left(x\sigma+\frac{h}{2}(1-\sigma^2)\right).
\end{aligned}
$$

Die Maximierung in $\mathcal I$ entspricht einer Minimierung des Geräteanteils in $A_d$. Wir setzen sie als Auswahlgesetz an. Bei $h>0$ ist $\sigma$ gleich $x/h$, begrenzt auf das Intervall $[-1,1]$.

$$
\phi_h(x)=
\begin{cases}
(h+x^2/h)/2 & |x|\leq h,\\
|x| & |x|\geq h.
\end{cases}
$$

Bei $h=0$ wählt das Gerät für $x\ne0$ die frühere Uhr. Bei Gleichheit liegt ein Knick vor. Die endliche Variante ist auch am Übergang stetig differenzierbar und teilt bei Gleichheit hälftig. Beim Umbenennen des Paars wechseln $x$ und $\sigma$ gemeinsam das Vorzeichen.

> Dieses Gesetz ist am Leser aus früheren Uhren auswertbar. Ihre Differenz beträgt im Archiv nur rund $4{,}53$ bis $5{,}00$ mal $10^{-21}$ in Modellzeit. Eine physikalische Auflösung dieser Grössenordnung ist nicht belegt.

# Rückwirkung und Ausschlussgrenze

## Die vollständige erste Variation

Setze $R=D^2+x^2/4+D\phi_h(x)$. Bei fester Breite und auf dem gewählten Ast folgt aus der Hüllkurve

$$
\delta\mathcal I_{\mathrm{Paar}}=\frac{\epsilon}{2}
\left[R\,\delta w_r+w_r(2D+\phi_h)\,\delta D
+w_r(x/2+D\sigma)\,\delta x\right].
$$

Die Zeitableitungen summieren sich zu null. Im Inneren der Aufteilung kompensiert die Variation des zusätzlichen Geräteterms den Beitrag aus der Änderung der Anteile. Ein blosses Austauschen zweier Linkwerte ohne den Geräteterm würde andere Gleichungen ergeben.

Vor dem Paarzusatz stimmen die ausgehenden Zeilen von $a,b$ überein. Mit $L=\sum_j c^{(0)}_{bj}w_j$, wobei nur dieser Paarzusatz fehlt, folgt

$$
(K+L)x=\epsilon w_r(x/2+D\sigma),\qquad |L|\leq67<K.
$$

Bei fest gewähltem Eingang $a$ ist $\sigma=1$. Die Gleichung erzwingt $x>0$, da $D+x/2=t_r-t_a>0$. Somit folgt auf jeder zulässigen scharfen Lösung die Auswahl des früheren Eingangs auch aus der Bilanz. Der umbenannte Fall ist symmetrisch.

## Eine Schranke für sämtliche scharfen Lösungen

Für H, $k=32$ und $2048\leq W\leq2049$ ergeben die erneut geprüften Multiplikatoren aus Autonomie 7 nach Orientierung des Paars

$$
-w_{16}+m|d|>L_0,\qquad w_{16}>0.
$$

Die Quotienten $L_0/m$ betragen abgerundet $0{,}00167039$ für N25 und $0{,}00165962$ für N26. Die offenen Ausgänge müssen hierfür nicht fixiert werden. Der Nachweis nutzt die ursprünglichen Zeitgrenzen und die Positivität der freien Gewichte.

> Damit ist die scharfe Regel für $0<|d|\leq0{,}0016596$ ausgeschlossen. Auf den Fall $d=0$ mit nicht differenzierbarer scharfer Wahl wird diese Aussage nicht ausgedehnt.

# Existenz bei endlicher Ansprechbreite

## Die grösste Breite, die alle 22 Lösungen erhält

Wir setzen $d_0=1901/10^6$ und wählen die Breite einmalig aus dem kleinsten archivierten Uhrenabstand. Während der Variation und beim Ändern von $d$ bleibt sie unverändert.

$$
h_*=\epsilon d_0/K=4{,}532337188720703125\cdot10^{-21}.
$$

Für $0<h\leq h_*$ stimmen an allen 22 Archivlösungen die Wirkung und ihre ersten Ableitungen mit S1 überein. Bei $h>h_*$ gilt am kleinsten positiven Abstand $\sigma<1$. Die Differenzbilanz ändert sich strikt, weil $w_r D>0$. Damit geht diese konkrete Lösung verloren. Das schliesst neu eingestellte Lösungen bei grösserer Breite nicht aus.

## Ein ganzes Intervall neuer Vorgaben

Bei $h=h_*$ setzen wir $z=d/d_0$ und betrachten $-1\leq z\leq1$. Dann sind $x=h_*z$, $\sigma=z$ und $\phi=h_*(1+z^2)/2$. Für $z\ne0$ kann die Differenzbilanz durch $\epsilon z$ geteilt werden. Die resultierende Gleichung lautet

$$
w_r(D+h_*/2)-d_0-(d_0/K)L=0.
$$

Wir lösen sie gemeinsam mit der Summe beider Quellzeilen und allen übrigen Pflichtgleichungen. Am Punkt $z=0$ verwenden wir die stetige Fortsetzung dieser zusätzlichen Bedingung. Das ungeteilte System hat dort eine identisch verschwindende Differenzzeile.

Die Kontrollwerte bleiben entlang der jeweiligen Familie fest. Es gelten $w_{16}=0{,}036$ und $t_{10}=35$. In N25 ist $t_9=21{,}51060938$, in N26 ist $t_9=21{,}28410561$. Die beiden Ordnungen haben also verschiedene feste Ausgangszeiten. Die Gewichtsvariation an 16 bleibt als Gleichung erhalten.

Der S1-Zeitmassstab $T_*$ gibt der Breite den physikalischen Wert $T_* h_*$. Bei festem Vierervolumen und $T_*\propto N^{-1/4}$ verlangt eine konstante physikalische Gerätebreite $h\propto N^{1/4}$. Die beiden Ordnungen allein testen dieses Gesetz nicht.

> **Beispiel mit neuer Vorgabe.** Bei $d=d_0/2$ beträgt der Impulsunterschied $9{,}505\cdot10^{-15}$. Die Anteile am Leser sind $3/4$ und $1/4$. Der nachfolgende Nachweis erlaubt die vollständige Neueinstellung der freien Felder.

# Nachweis für alle Zwischenwerte

## Warum zwei Randwerte ausreichen

Nach Einsetzen der vier Quellenzeiten ist der unbekannte Vektor $y$ aus freien Zeiten und Gewichten 30- bzw. 32-dimensional. Die beiden Paarquellen haben identische Ausgangskoeffizienten vor dem Gerätebeitrag und verschwindendes Zielgewicht. In den übrigen Staubzeilen verschwinden daher die linearen Terme in $x$ beim Summieren beider Eingänge. Die Summe zweier Zeitquadrate enthält nur einen konstanten Anteil und $x^2/2$.

In der Summe der Paarreaktionen entfällt die antisymmetrische Ableitung. Die dividierte Differenz enthält kein $z$. Der Geräteterm bringt nur $\phi$ und $x^2$ ein. Damit sind das reduzierte System $G(y,z)$ und sein Jacobian bei festem $y$ affin in $z^2$. Beide sind konvexe Kombinationen ihrer Werte bei 0 und 1. Die Zeilen sind höchstens quadratisch in $y$.

## Gleichmässige Kontraktion

Um den Archivmittelpunkt $y_0$ zum Fall $d_0$ wählen wir den Radius $\rho=10^{-24}$ in der Maximumsnorm. Für eine feste rationale Näherungsinverse $B$ der Matrix bei $z=1$ prüfen wir mit exakten Brüchen

$$
\begin{aligned}
e&=\max_{z=0,1}\|B G(y_0,z)\|_\infty,\\
q&=\max_{z=0,1}\|I-B G_y(y_0,z)\|_\infty
       +10^5\rho\|B\|_\infty .
\end{aligned}
$$

Je Zeile gibt es höchstens 25 Paare mit Betrag unter 80. Ein Zeitquadrat trägt höchstens $8|c|$, ein Strom höchstens $4|c|$ zur absoluten Summe der zweiten Ableitungen bei. Selbst die doppelte Abschätzung samt Gerätezusatz bleibt unter $10^5$.

In beiden Ordnungen sind $e\leq6{,}231\cdot10^{-31}$ und $q\leq1{,}418\cdot10^{-11}$. Es gilt $e+q\rho<\rho$. Die Abbildung $y\mapsto y-BG(y,z)$ kontrahiert die Box in sich. Zeitordnung und Positivität bleiben strikt erhalten. Aus $q<1$ folgt die Invertierbarkeit.

> Für jedes $z$ existiert genau eine Lösung des fortgesetzten Systems in der Box. Bei $z=0$ hat das ursprüngliche System dort lokal eine eindimensionale Lösungsmenge. Nach Entfernen der Zusatzzeile verbleiben genau eine Gleichung weniger und voller Zeilenrang.

# Was jetzt eine Messung entscheiden kann

## Entscheidung für den nächsten Versuch

Eine unabhängige Präparation müsste $K$, die Geräteparameter und die beiden Impulse festlegen, bevor die Felder gelöst oder abgelesen werden. Bei vertauschten Impulsen muss die Auswahl mitwandern. Der aufschlussreichste Fall liegt bei der Hälfte der bisher kleinsten positiven Differenz. Eine erneute Auswertung derselben 22 Fälle kann die zwei Regeln dort nicht unterscheiden.

Ein Nachweis eines zulässigen stationären Zustands im ausgeschlossenen Intervall würde die scharfe Regel unter den geprüften Voraussetzungen widerlegen. Ein einzelner gescheiterter Lösungslauf widerlegt die endliche Variante nicht. Die Zuordnung der dimensionslosen Zeit zur physikalischen Eigenzeit und die unabhängige Präparation der Quelle bleiben offen.

## Woher die Zahlen stammen

[Die Geräteuntersuchung N19, #390](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/390) setzt $\kappa=10^{-11}$ bei linearer Stromkopplung. [Die Zwei-Link-Sonde, #422](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/422) wählte nach numerischer Suche $-89/8$ zusammen mit dem damaligen positiven Zusatz 100. [Etappe 2.12, #520](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/520) setzte $78+1/256$ als gemeinsame Vorgabe vor der dortigen Feldrechnung. Eine unabhängige Eichung dieser drei Zahlen ist damit nicht belegt.

[Autonomie 7, #571](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/571) liefert die Feldboxen der Vorgängerstudie und die Multiplikatoren. [X6-SCALE S1, #572](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/094720b2aae754a4421242590b5a40691d0ce9a9) liefert die engere Einschliessung und die Arbeitswirkung. Der ursprüngliche [Schichtoperator](https://arxiv.org/abs/1001.2725v4) und der [Grenzwert seines Mittels](https://arxiv.org/abs/1510.04656v2) begründen keine der zusätzlichen Gerätegleichungen.

## Reproduktion

Im entpackten Verzeichnis X6_SCALE_S2 startet **python3 -IBS verify.py** die vollständige Offlineprüfung mit Python 3.12. Die Datei Inverse.md enthält die Rangbeweise. Ergebnisse.json enthält die exakten Verweise auf ausgewählte Gleichungen und die nach aussen gerundeten Fehlerschranken.

> **Stand 18. Dezember 2026.** S2 liefert eine bedingte Herleitung und einen unterscheidenden Modellversuch. Die autonome physikalische Bestimmung der Kopplungen, eine unabhängige Replikation und der Kontinuumsnachweis bleiben offen. P3 bleibt auf HOLD.
