# Wie entsteht die Asymmetrie an Ereignis 18?

<div class="lead">

Ein gemeinsamer Leser kann den vollen A7-Unterschied erzeugen, wenn sich die beiden Uhren mindestens um die Ansprechbreite seines Vergleichsgeräts unterscheiden. Selbst ohne vorgeschriebene Impulsdifferenz lassen die stationären Gleichungen eine solche Lösung zu. Sie lassen bei denselben Randdaten auch Gleichstand zu.

</div>

<div class="finding">

**Ergebnis der gemeinsamen Prüfung**

Die lokale Auslese ist bedingt hergeleitet. Eine eindeutige kausale Erzeugung aus symmetrischen Anfangsdaten ist ausgeschlossen, solange die Vorwärtsregel deterministisch und unter Umbenennung kovariant ist. Die Stärke $10^{-11}$ und das Auswahlgesetz des Lesers bleiben Modellannahmen. Der Ausschluss der ursprünglichen Tanh-Regel gilt weiter.

</div>

<nav aria-label="Inhalt">
<a href="#begriff">01 · Was A7 verlangt</a> <a href="#satz">02 · Beweis im Paar</a> <a href="#rand">03 · Neue Lösungen</a> <a href="#trennung">04 · Impuls gegen Uhr</a> <a href="#transfer">05 · Frühere Uhren</a> <a href="#alternative">06 · Andere Kopplungen</a> <a href="#kontrolle">07 · Reproduktion</a> <a href="#referenz">08 · Forschungsentscheid</a>
</nav>

### Was an der Rechnung neu ist

Im Referenzversuch werden die beiden Quellimpulse vorgegeben. Wir lösen die Gleichungen erneut, diesmal mit der Impulsdifferenz als Unbekannter. Die Wirkungsableitungen aller vier Hilfsimpulse bleiben erhalten. Das bisherige Vergleichsgerät aus S2 bleibt unverändert.

| Prüfung | Ergebnis |
|:--|:--|
| Fünf Aufgaben mit vier festgehaltenen Ausgangszeiten | Je ein neutraler und zwei vertauschte stationäre Zustände |
| Fünf Folgeaufgaben mit allen sieben Ausgangsdaten fest | Dieselbe Mehrdeutigkeit, auch bei identischer vollständiger Randvorgabe innerhalb jeder Aufgabe |
| 22 geänderte Präparationen mit gegenläufiger Uhren- und Impulsreihenfolge | Die Impulsregel lässt Lösungen zu. Die Wahl der früheren Uhr scheitert in jedem Fall. |
| Vorhersage der Leserzeit aus sieben früheren Uhren | 22 Referenzfälle vereinbar, 44 alternative Kopplungen intern unterscheidbar |

Die beiden vertauschten Zustände sind ohne separate Kennzeichnung der Quellen isomorph. Pro Aufgabe sind damit mindestens zwei verschiedene Zustandsklassen belegt. Der Tausch liefert keine unabhängige Bestätigung.

**Geltungsbereich.** Endliche Variante A, N25 und N26, dimensionslose S1-Grössen. Interne mathematische Untersuchung. Keine Messung, keine Zeitentwicklung, kein Kontinuumsnachweis. P3 bleibt auf HOLD.

## 01 · Welche Asymmetrie ist zu erklären? {#begriff}

Wir nennen die beiden Quellen $a=17$, $b=20$, ihren gemeinsamen Leser $r=18$ und das Endereignis $T=N-1$. Die Nummern bezeichnen Orte in den Prüfdateien. A7 verlangt auf dem positiven Zweig

$$
c_{ar}=1-\varepsilon,\quad c_{br}=1,\quad
\delta=c_{br}-c_{ar}=\varepsilon=10^{-11}.
$$

Zu unterscheiden sind der Betrag $|\delta|$, die relative Orientierung gegenüber einer früheren Uhr und die feste Benennung von 17 als abgeschwächtem Eingang. Nur die letzte Aussage setzt einen von der Umbenennung unabhängigen Bezug zu einem bestimmten Arm voraus.

### Ausgangsgleichungen

Die dimensionslose S1-Wirkung enthält bei fester Ordnung und verschwindender skalarer Probe den Staub- und den Quellterm

$$
\begin{aligned}
\mathcal I_d&=-\tfrac12\sum_j w_j F_j,
& F_j&=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2,\\
\mathcal I_Z&=-\pi^\top(t_Z-\tau)+\tfrac1{2K}\pi^\top M\pi,
& M&=I_4+\mathbf1\mathbf1^\top .
\end{aligned}
$$

Für $k$ Zwischenereignisse lauten die Grundwerte $(1,-9,16,-8,0,\ldots)$ ab $k=0$. Wir behalten die drei Abzüge $\varepsilon$ an $15\to16$, $16\to18$, $18\to7$ sowie $c_{22,7}=-81/8$ und $c_{22,21}=20225/256$ bei. Zum konstanten Geometrieterm und den beiden obigen Termen kommen der zu prüfende Leserzusatz und die Steller

$$
\mathcal I_{3,7}=-2^{20}\big[(t_3-19/6)^2+(t_7-7)^2\big]+(W-2048)t_3 .
$$

$Z=(15,a,b,22)$ hat Gewicht null. Erst variieren wir alle Hilfsimpulse $\pi$, dann beschränken wir sie je nach Versuch. Hieraus folgen $t_Z=\tau+M\pi/K$ und die vier Reaktionsgleichungen $J_Z=\pi$. Für feste Linkwerte ist $J_i$ die Summe der ausgehenden Beiträge $c_{ij}w_j(t_j-t_i)$ abzüglich der eingehenden. Bei feldabhängigen Werten kommt die Kettenregel hinzu. Insbesondere gilt für $P=\pi_b-\pi_a$ und $x=t_b-t_a$

$$
x=\tau_b-\tau_a+P/K.
$$

Im Archiv sind alle 76 Sollzeitpaare gleich. Im H32-Versuch sind beide Sollwerte $39/8$, $K=2^{22}$, $W=2049$. Der Referenzimpuls $P=\varepsilon d>0$ enthält die Richtung schon vor der Lösung.

### Satz zur kausalen Erzeugung

In beiden Ordnungen haben $a,b$ nur 0 in ihrer strikten Vergangenheit. Der Tausch $a\leftrightarrow b$ erhält die Relation, die fünf übrigen Kopplungskorrekturen und alle paarneutralen Eingaben. Er fixiert $r$. Wird jeder Folgezustand deterministisch und kovariant aus diesen Daten berechnet, erhält er diese Symmetrie. Das folgt induktiv durch Anwenden des Tauschs vor und nach jedem Schritt. Eine unter dem Tausch ungerade Ausgabe erfüllt dann $P=-P$ beziehungsweise $\delta=-\delta$ und ist null.

Selbst eine gemeinsame Zufallszahl ändert diese Folgerung nicht, wenn beide Quellen sie identisch verarbeiten. Diese Aussage betrifft eine eindeutige Vorwärtsregel. Eine Menge von Lösungen kann als Ganzes invariant sein, obwohl einzelne Lösungen die Symmetrie brechen.

## 02 · Wann spaltet sich das Quellenpaar auf? {#satz}

Die beiden nominellen Leserwerte beginnen bei eins. Sei $m=(t_a+t_b)/2$, $D=t_r-m>|x|/2$ und $w=w_r$. Die übrigen Felder werden in der folgenden Teilrechnung festgehalten. $L=\sum_{b\prec j} c^{(0)}_{bj}w_j$ ist die für beide Quellen gleiche Ausgangszeile vor dem Paarzusatz. Aus S1 folgt $|L|\le67$. Für $\tau_a=\tau_b$ gilt nach stationärer Elimination der Impulsdifferenz $P=Kx$.

### Ein gemeinsames Messgerät

Die S2-Regel verteilt eine feste Messstärke auf beide Eingänge, mit Anteilen $(1+s)/2$ und $(1-s)/2$. Bei festem $x$ wählt sie $s\in[-1,1]$ durch Maximieren von $xs+h(1-s^2)/2$. Für $h>0$ ist $s$ die auf $[-1,1]$ begrenzte Zahl $x/h$. Der Zusatz zur Wirkung lautet

$$
U=\frac{\varepsilon w}{2}\left[D^2+\frac{x^2}4+D\left(xs+\frac h2(1-s^2)\right)\right].
$$

Dies ist ein gemeinsamer Vergleich der Uhren am Leser. Der Beitrag mit $h$ muss mitvariiert werden. Für $|x|\ge h$ erhält die frühere Uhr die volle Abschwächung. Wir behalten den in S2 aus dem Archiv gewählten Wert $h=\varepsilon\cdot0{,}001901/K=4{,}532337188720703125\cdot10^{-21}$ in Modellzeit bei.

**Mechanische Interpretation der Zusatzannahme.** Für $u_i=t_r-t_i$ kann man im Gerät zwei innere Verschiebungen $X_i$ mit $\kappa>0$ und gemeinsamem Budget $n_a^2+n_b^2=1$ zulassen. Die Minimierung von $\kappa w\sum_i(X_i^2-2g n_iX_i u_i)$ in $-2\mathcal I$ liefert $X_i=g n_i u_i$. Mit $s=n_a^2-n_b^2$ und $\kappa g^2=\varepsilon$ entsteht genau der obige Uhrenterm für $h=0$. Die Begünstigung gleichmässiger Aufteilung bei $h>0$ ist ein weiterer Geräteterm. Das gemeinsame Budget folgt nicht aus S1.

### Satz und Beweis

Definiere $G=\varepsilon wD$, $B=K+L-\varepsilon w/2>0$ und $h_c=G/B$. In $A=-2\mathcal I$ liefern die gleichen Grundzeilen $Lx^2/2$ und der reduzierte Quellterm $Kx^2/2$. Zusammen mit $-2U$ ergibt das bis auf eine Konstante

$$
A(x,s)=\frac B2 x^2-Gxs+\frac{Gh}{2}s^2,\qquad Bx=Gs.
$$

Im Inneren ist $s=x/h$. Somit ist $x=0$, sofern $h\ne h_c$. An den Grenzen ist $s=\pm1$ und $x=\pm h_c$, zulässig genau für $h\le h_c$. Bei $h=h_c$ erfüllt im Teilproblem jedes $|x|\le h$ die Gleichung, soweit $D>|x|/2$ gilt. Für $h<h_c$ hat der neutrale Punkt im Block $(x,s)$ die Hesse-Determinante $G(Bh-G)<0$. Für festes $s$ wird $A$ bei $x=h_c s$ minimal. Der verbleibende Term ist $G(h-h_c)s^2/2$, also minimieren für $h<h_c$ die beiden Randpunkte diesen Block. Die verwendeten Zustände erfüllen $h_c<2D$.

**Entscheidende Einschränkung.** Die Schwelle hängt von $w,D,L$ ab. $L$ enthält auch spätere Gewichte. Weder die Auswahl eines Gesamtzustands noch seine dynamische Stabilität folgt aus diesem Teilproblem.

## 03 · Die vollständige Rechnung an N25 und N26 {#rand}

In beiden Versuchsreihen bleiben H32, $W=2049$, $K=2^{22}$, die Steller und alle übrigen Kopplungen erhalten. Es gelten $t_8=8{,}55$, $t_9=12$ und $t_{10}=22{,}5$. Die vierte Ausgangszeit ist $t_T$. Die Versuche wurden nach Einsicht in die Archivfälle gewählt.

**Vier feste Randwerte.** Wir setzen $\pi_{15}=\pi_{22}=\pi_a+\pi_b=0$. Die drei Ausgangsgewichte werden mitbestimmt. Ihre Randreaktionen müssen dabei nicht verschwinden. Der Betrag $|P|$ ist ein Ergebnis.

**Sieben feste Randwerte.** Wir halten zusätzlich $w_8,w_9,w_{10}$ fest. Ihre Werte stammen vom positiven Zweig der ersten Rechnung und sind auf $10^{-12}$ gerundet. Alle vier Hilfsimpulse sind nun frei. Ihre Absolutwerte bleiben unter $4{,}65\cdot10^{-10}$. Am neutralen Punkt ist lediglich $P=0$ gefordert. Die sieben Randwerte sind innerhalb jeder Folgeaufgabe für alle drei Zweige identisch. Die Impulse sind hier Reaktionsgrössen.

| Ordnung | $t_T$ | $10^{14}\lvert P\rvert$ bei vier Werten | $10^{14}\lvert P\rvert$ bei sieben Werten | $10^{36}\Delta\mathcal I$ bei sieben Werten |
|:--|--:|--:|--:|--:|
| N25 | 10,96 | 1,990041088 | 1,990041082 | 1,05617 |
| N25 | 10,98 | 2,003292152 | 2,003292134 | 1,22142 |
| N25 | 11,00 | 2,016543215 | 2,016543209 | 1,38878 |
| N26 | 8,43 | 1,993889086 | 1,993889086 | 1,10394 |
| N26 | 8,44 | 2,005814381 | 2,005814380 | 1,25312 |

Gerundete Werte der äusseren Zweige. Jede der zehn Aufgaben hat einen neutralen Zustand und beide Orientierungen der äusseren Lösung. Alle 30 zulässigen Lösungsboxen erfüllen $1{,}046<h_c/h<1{,}061$. Bei N26 und $t_T=8{,}45$ liefert der geprüfte positive Zweig mit vier festen Zeiten $w_6<-0{,}00146$. Diese Lösung ist unzulässig. Andere Lösungen bleiben möglich.

Zur Suche diente je Ordnung ein auf sieben Nachkommastellen gerundeter Startzustand aus dem Archiv. Die beiden Quelluhren starten identisch, alle Hilfsimpulse bei null. Die drei Kandidaten $s=0,+1,-1$ werden getrennt gelöst. Die Untersuchung simuliert keinen spontanen Übergang von einem zum anderen.

### Welche Folgerung trägt?

Bei den sieben festen Werten gilt $\Delta\mathcal I=\mathcal I_+-\mathcal I_0=\mathcal I_--\mathcal I_0>0$. Die Reaktionsdifferenz $J_T^+-J_T^0$ liegt zwischen $5{,}80\cdot10^{-42}$ und $1{,}11\cdot10^{-41}$. Die Endreaktion unterscheidet in den geprüften Fällen Gleichstand und Aufspaltung mathematisch. Der Tausch der Arme lässt sie gleich.

Bei vier festen Zeiten ändert sich der gefundene Betrag mit der Endzeit, obwohl die vorgegebenen frühen Daten gleich bleiben. Eine Vorwärtsregel allein aus diesen frühen Daten kann nicht sämtliche gefundenen Ausgänge reproduzieren. Der Befund beweist keine physikalische Rückwirkung aus der Zukunft.

## 04 · Ein Versuch trennt Uhr und Impuls {#trennung}

Im Referenzarchiv haben $x$ und $P$ stets dasselbe Vorzeichen. Zwei unterschiedliche Geräte liefern deshalb jeweils dasselbe Bild. Ein Gerät liest den kleineren von zwei extern übermittelten Impulsen, das andere die frühere der beiden Uhren. Beide schwächen ihren gewählten Eingang um $\varepsilon$ ab. Die Impulsregel liest die Präparation $p$, während die Hilfsimpulse $\pi$ unabhängig variiert werden. Ein direkter Zugriff auf veränderliche $\pi$ in einer glatten Kopplung wäre eine andere Variationsaufgabe.

### Geänderter Versuch

Wir übernehmen die elf positiven Werte $P=\varepsilon d$ pro Ordnung und halten den Mittelwert der Solluhren fest. Die gezielte Änderung ergibt

$$
\tau_a=39/8+P/K,\qquad \tau_b=39/8-P/K,
\qquad x=-P/K<0 .
$$

Jetzt hat Quelle 17 den kleineren Impuls, Quelle 20 die frühere Uhr. Diese Änderung ist eine neue Präparation ausserhalb der 76 ursprünglichen Tabellenzeilen.

### Ausschluss für die frühere Uhr

Für lokal konstante Paarwerte bezeichne $\bar L$ die mit den Zielgewichten summierte mittlere Ausgangszeile der Quellen. Aus den beiden Quellreaktionen folgt durch Subtraktion

$$
\delta wD=P+\bar L x=P(1-\bar L/K)>0,
\qquad |\bar L|\le67.
$$

Die Wahl der früheren Uhr ergäbe $\delta=-\varepsilon$. Da $wD>0$ gilt, scheitert sie für jeden zulässigen Zustand. Mindestens eine der beiden Quellgleichungen hat bei exakt erfüllter Impulsvariation einen Restbetrag über $9{,}5048\cdot10^{-15}$. Die endliche S2-Regel hat für alle Versuche $|x|\ge h$ und liefert dieselben ersten Ableitungen, einschliesslich des Übergangs bei Gleichheit.

### Existenz für den kleineren Impuls

Mit $\delta=+\varepsilon$ wurden alle inneren Gleichungen erneut gelöst. Für die Existenzprüfung bleiben je Fall $t_9,t_{10},w_{16}$ wie in S1 fest. Alle übrigen freien Felder können sich neu einstellen. Gegenüber der entsprechenden alten Lösung ergeben sich folgende strikte Grenzen.

| Ordnung | Lösbare Impulsregel | Ausgeschlossene Uhrenwahl | $10^{12}(J_T^{\mathrm{neu}}-J_T^{\mathrm{alt}})$ |
|:--|--:|--:|--:|
| N25 | 11 von 11 | 11 von 11 | zwischen 1,842 und 3,366 |
| N26 | 11 von 11 | 11 von 11 | zwischen −3,467 und −1,899 |

Der Existenznachweis setzt voraus, dass der Leser die Impulse als externe Daten erhält. Bei vertauschter Präparation muss ihre Zuordnung mitwandern. Die Rechnung entscheidet, welche Modellgleichungen vereinbar sind. Welche Grösse ein reales Gerät überträgt, ist offen.

## 05 · Was sieben frühere Uhren verraten {#transfer}

Der Leser hat die strikte Vergangenheit $\{0,1,2,15,16,17,20\}$. Wir berechnen die kleinere zulässige Leserzeit aus den sieben Uhrwerten, bevor der tatsächlich archivierte Wert von $t_{18}$ verglichen wird. Das Verfahren benötigt weder die Quellreaktionen noch die Zeiten oder Gewichte späterer Ereignisse. Die Uhren selbst stammen aus stationären Lösungen.

### Übertragung einer Stärke vom früheren Messglied

Sei $u=t_{16}-t_{15}$. Die Gewichtsvariation $F_{16}=0$ bestimmt für einen konstanten Abzug am Link $15\to16$

$$
\hat e=\frac{19-8(t_{16}-t_0)^2+16(t_{16}-t_1)^2-9(t_{16}-t_2)^2+u^2}{u^2}.
$$

Wir übertragen diese Stärke auf $16\to18$ und auf die frühere der beiden Paaruhren. Schreibe $t_f<t_l$ für früh und spät. Als Prognose dient die erste Nullstelle nach $t_l$ von

$$
\begin{aligned}
F(y)={}&19-8(y-t_1)^2+16(y-t_2)^2-9(y-t_{15})^2\\
&+(1-\hat e)\big[(y-t_{16})^2+(y-t_f)^2\big]+(y-t_l)^2 .
\end{aligned}
$$

Auf jeder der 66 Eingabeboxen ist $F$ am linken Rand von $[t_l,t_l+1/4]$ positiv, rechts negativ und $F'<-1$ dazwischen. Die darin eindeutige Wurzel wurde rational eingeschlossen. Die Wahl der kleinen Wurzel ist Teil der Prognoseregel.

| Vergleich mit dem Leserwert | Fälle | Prognose minus Archiv in Modellzeit |
|:--|--:|:--|
| A7, voller Abzug | 22 | Betrag unter $2{,}05\cdot10^{-61}$ |
| Differenz $0{,}993\varepsilon$ | 22 | zwischen $-3{,}60$ und $-3{,}25$ mal $10^{-35}$ |
| Differenz $0{,}99999\varepsilon$ | 22 | zwischen $-5{,}13$ und $-4{,}64$ mal $10^{-38}$ |

Jede Reihe enthält nur elf verschiedene lokale Eingabezentren. Die Trennung beruht auf hochpräzisen Modelldaten. Die beiden absoluten Paarzeiten runden in allen 22 Referenzfällen im üblichen Binärformat mit 64 Bit auf denselben Wert 4,875.

### Weshalb die Stärke damit noch nicht erklärt ist

Im Archiv gilt $|x|$ zwischen $4{,}53$ und $5{,}01$ mal $10^{-21}$. Eine sichere Reihenfolge für alle elf Abstände erfordert bei unabhängigen, beliebig gerichteten Fehlern je Uhr eine Fehlerschranke unter dem halben kleinsten Abstand. Für die volle S2-Sättigung gibt es beim kleinsten Abstand keinen positiven Fehlerspielraum, weil dort $|x|=h$ gilt.

Eine freie gemeinsame Stärke $e$ an den abgeschwächten Messgliedern liefert bei festen Feldern eine strikt positive Wirkungsableitung, eine Summe positiver gewichteter Zeitquadrate geteilt durch zwei. Ein innerer stationärer Wert folgt daraus nicht. Der frühere Kanal liefert eine Kalibrierung unter dem angenommenen gemeinsamen Gerätegesetz.

## 06 · Die Grenze des Ausschlusses {#alternative}

### Eine notwendige Krümmung

Für zwei unabhängig ausgewertete, identische Einzelgesetze $Q(y)=y^2c(y)$ mit $y=t_r-t_i$ sei $L_-=L-w$. Alle übrigen S1-Terme und gleiche Solluhren bleiben erhalten. Differenzieren beider Paarbeiträge vor Einsetzen der Impulsbedingung ergibt bei $x\ne0$

$$
\frac{Q'(D+x/2)-Q'(D-x/2)}{x}=-\frac{2(K+L_-)}{w}.
$$

Wegen $L_->-17$, $w<1$ und $K\ge 2^{21}$ muss für ein zweimal stetig differenzierbares Gesetz irgendwo zwischen den Abständen $Q''<-4\,194\,270$ gelten. Im ursprünglichen Tanh-Vorschlag ist dagegen $Q''\ge2-3\varepsilon(N)$ für positive Abstände, wie im [Ausschlusssatz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/577) nachgewiesen. Eine schwach gekrümmte Einzelantwort scheitert. Die S2-Auslese vergleicht beide Eingänge gemeinsam.

### Glatte Gegenkonstruktion mit gemeinsamer Referenz

Ersetze in $F_{18}$ die beiden Quellzeiten durch ihr Mittel $m$ und die Paarwerte durch $1-\varepsilon/2$. Die kleinere Nullstelle, als Abstand vom Mittel gemessen, heisse $a_0$. In der gesamten Archivhülle ist $a_0$ eine einfache, glatt von den Eingangsdaten abhängige Wurzel nahe $0{,}14542329571916012388647$. Setze $b_0=\varepsilon^2$ in einer Modellzeiteinheit und

$$
c(y)=1-\varepsilon H\left(\frac{y-a_0+b_0}{2b_0}\right),\quad
H(z)=\frac{f(z)}{f(z)+f(1-z)},\quad
f(z)=\begin{cases}e^{-1/z}&z>0,\\0&z\le0.\end{cases}
$$

Der längere Abstand liegt über $a_0+b_0$, der kürzere unter $a_0-b_0$. Alle 44 strikten Ungleichungen besitzen einen Spielraum über $2{,}1661\cdot10^{-21}$. Auf diesen Boxen sind die Stufen konstant. Auch die Ableitungen über die bewegliche Referenz verschwinden. Damit reproduziert ein glattes Vergleichsgesetz die alten Lösungen. Breite und Form sind hier bewusst konstruiert.

### Können die zwei nominellen Zahlen überhaupt identifiziert werden?

Für $u_i=t_r-t_i$ und $x\ne0$ kann man beiden Eingängen denselben feldabhängigen Wert $c_*=1-\varepsilon\max(u_a^2,u_b^2)/(u_a^2+u_b^2)$ geben. Dann ist $c_*(u_a^2+u_b^2)$ exakt der Ausdruck der scharfen A7-Auswahl. Mit vollständiger Kettenregel sind die Reaktionen gleich denen der scharfen Auswahl. Die nominelle Differenz ist aber null. Diese Darstellung erklärt die Wirkung und erfüllt die wörtliche Forderung an zwei verschiedene Koeffizienten nicht. Die Aussage von S4 über gleiche konstante Kopplungen bleibt bestehen.

## 07 · Wie die Lösungen abgesichert sind {#kontrolle}

Die Rechnung verwendet die Originalrelationen, Sollwerttabellen und die ausmultiplizierte S1-Wirkung. In jeder Ordnung stimmen die beiden ausgehenden Quellenzeilen ausser am Leser überein. Mit den Grundwerten eins am Leser gilt

$$
L=16w_7-8w_8+w_{18}-9w_{21}+w_{22}+16w_{23}+b_*w_{24}
$$

mit $b_*=-8$ in N25, sonst $16$. In N25 überwiegt $16w_7$ den Term $8w_{24}=8\cdot2^{-20}$. Zusammen mit $w_{22}=0$ gilt daher $L-w_{18}>-17$.

### Beweis durch Einschliessung

Sei $g$ der Vektor aller 34 beziehungsweise 36 Pflichtableitungen, $y$ der Vektor der offenen Koordinaten des jeweiligen Versuchs und $y_0$ das berechnete Zentrum. Die Dezimalrechnung liefert nur einen Vorschlag für $C$, eine rationale Näherungsinverse von $g'(y_0)$. Geprüft werden mit Brüchen in der Maximumsnorm

$$
\begin{aligned}
e&=\|Cg(y_0)\|_\infty,\qquad \eta=\|I-Cg'(y_0)\|_\infty,\\
q&=\eta+R\max_i\sum_j|C_{ij}|L_j<1,\qquad e+qR<R .
\end{aligned}
$$

$L_j$ summiert die Absolutwerte aller zweiten Ableitungen der Zeile $g_j$ des jeweiligen Zweigpolynoms. Bei $\pi_a=-\pi_b$ ändert sich jede der beiden Originalkoordinaten höchstens um $R$. Die Schranke bleibt gültig. Aus $\eta<1$ folgt die Invertierbarkeit von $C$. Die Abbildung $y\mapsto y-Cg(y)$ kontrahiert die Box in sich. Die lokale Nullstelle ist eindeutig. In der neuen Reihe gelten $R=10^{-58}$, $e<5{,}01\cdot10^{-79}$ und $q<2{,}01\cdot10^{-48}$.

### Der neutrale Zweig braucht einen eigenen Beweis

Bei $s=0$ wird zunächst das Hilfspolynom mit dem Zusatz $\varepsilon whD/4$ zur gleichmässigen Aufteilung gelöst. Die Box und das Gleichungssystem sind tauschinvariant. Eindeutigkeit erzwingt $x=P=0$. Dort stimmen alle ersten Ableitungen mit der optimierten S2-Wirkung überein. Umgekehrt verlangt die echte S2-Gleichung im Inneren $x(B-G/h)=0$. Die strikte Schranke $h_c>h$ erzwingt in der neutralen Box ebenfalls $x=0$. Für die beiden äusseren Lösungen gilt in ihren ganzen Boxen $|x|>h$.

Die Radien der Referenzboxen betragen $10^{-64}$, die der alternativen S4-Boxen und der veränderten Sollzeiten $10^{-45}$. Die Kontraktionsschranken der beiden letzteren Reihen bleiben unter $8{,}31\cdot10^{-28}$. Die Abweichung jedes neuen Wirkungswerts oder jeder Endreaktion in Abschnitt 03 von der jeweiligen Zentrumsrechnung ist kleiner als $10^{-52}$.

Die vollständigen ersten Ableitungen wurden zusätzlich über die Kantensummen und die S2-Formel geprüft. Die Differenzen von Wirkung und Endreaktion verwenden rationale Taylor-Schranken. Die Kontrolle wiederholt auch die Existenzprüfung für die 22 Original- und 44 alternativen Archivboxen.

## 08 · Was als physikalische Herleitung offenbleibt {#referenz}

### Warum Stationarität keine Auswahl liefert

In allen 30 zulässigen Lösungen hat die freie Wirkungsvariation im Block $(w_4,t_4)$ die Einträge $\mathcal I_{w_4w_4}=0$ und $\mathcal I_{w_4t_4}=16-9t_2+t_3>0{,}08$. Die Determinante ist strikt negativ. Alle drei Zweige sind daher Sattelpunkte im vollständigen freien Variationsraum. Zeitliche Stabilität unter bereits erzwungenen Zwangsbedingungen bleibt offen. Der berechnete Unterschied der dimensionslosen Wirkungswerte begründet weder ein Auswahlprinzip noch eine Wahrscheinlichkeit.

### Rückwirkung einer ausgelesenen Stärke

Mit dem in Abschnitt 05 definierten $u$ ist $\hat e-\varepsilon=F_{16}(\varepsilon)/u^2$. Setzt man $\hat e(t)$ direkt im Leserterm ein und behält $\varepsilon$ am früheren Glied, entsteht bei voller Variation ein zusätzlicher Beitrag $w H F_{16}/(2u^2)$ zur Wirkung. Hier ist $H=(t_r-t_{16})^2+(t_r-t_f)^2$ im scharfen A7-Fall. Auf den ursprünglichen Feldern verschiebt sich die Reaktion an 16 um ungefähr $-0{,}0153$ bis $-0{,}0139$. Bei freiem Gewicht kompensiert die Umparametrisierung $w_{16}'=w_{16}+w H/u^2$ diesen Beitrag exakt. Der ursprüngliche Parameter im ersten Kanal bleibt erforderlich.

### Forschungsentscheid

1. **Belegt ist die bedingte Auslese.** Das S2-Gerät erzeugt in den äusseren Zweigen die exakte A7-Antwort ohne fest bevorzugte Ereignisnummer. Es gibt stationäre Lösungen ohne eingegebene Impulsdifferenz.
2. **Offen ist die Entstehung.** Eine autonome Regel müsste die Paarpräparation am gemeinsamen Vorgänger 0 oder vor der Auslese festlegen, ohne spätere Gewichte oder Ausgänge einzusetzen. Selbst ein austauschbares, zufällig verteiltes Paar $\{-P/2,+P/2\}$ wäre ein neues Gesetz und liesse den Betrag zu erklären.
3. **Der nächste prüfbare Versuch** ist eine unabhängige Festlegung des Quellenmechanismus mit festgehaltener Vergangenheit. Der gegenläufige Versuch in Abschnitt 04 dient dann als Unterscheidung. Eine Replikation muss auch die erforderliche Zeitauflösung und einen getrennten Zugang zu den beiden Eingängen begründen.

### Projektgrundlagen und Nachrechnung

[S1 · Wirkung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/572) · [S2 · Messglied](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/573) · [S3 · Rollen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/575) · [S4 · Paarantwort](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/576) · [Axiomenprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/577)

Fünf Agenten prüften Teilfragen. Die zentralen Ergebnisse wurden gegengerechnet. Das Prüfpaket enthält alle verwendeten Rechendaten. Im entpackten Ordner startet `python3 -IBS verify.py` die Nachrechnung mit der Python-Standardbibliothek. Referenzstand ist der [Merge 33eeb90](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/33eeb90857f771e04ac7b5ef356bcb69666ce129). Alle Ergebnisse sind projektintern. Sie begründen keine Freigabe von P3.
