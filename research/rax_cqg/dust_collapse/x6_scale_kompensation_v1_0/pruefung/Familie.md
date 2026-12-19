# Ein Ereignis nach 18 und zwanzig parallele Helfer

Die Bezeichnungen folgen Parallel.md. Zahlen in der Spalte «Nr» von Nachfolger_18.json sind Spaltennummern der neuen Orte, unabhängig von den alten Ereignisnummern. Alle 21 neuen Orte sind untereinander unvergleichbar. Die alten Felder und alle gewählten neuen Zeiten bleiben bei den folgenden Vergleichen gleich. Die neuen Zeitreaktionen sind offen. Die hier beschriebene Erweiterung erhält die alten Rollen als Eingaben. Die zusätzliche retrospektive Eindeutigkeit nach S2 wird verletzt.

## Lineare Familie mit exaktem Einschluss

Wähle für das Ziel $z$ die alte Vergangenheit $J^-[18]$. Die nichtverschwindenden Koeffizienten in der Reihenfolge $2,15,16,17,18,20$ sind $-8,16,-9,-9,1,-9$. Die in erweiterung.py isolierte Nullstelle erfüllt

$$
0{,}1567876<t_z-t_{18}<0{,}1567877,\qquad
-6{,}459<F'_z(t_z)/2<-6{,}458 .
$$

Sei $\widehat M$ die in Parallel.md bestimmte Matrix mit den 19 alten inneren Zeilen und einer Einsenzeile. Wir schreiben $u$ für den letzten Einheitsvektor und $\widehat f$ für den Zielvektor mit Einträgen $b_{iz}(t_z-t_i)$ und letzter Komponente eins. Das Ziel hat Gewicht $\eta$. Mit der **frei wählbaren** Gesamtgewichtssumme $L$ aller 21 Orte sind alle Lösungen der 19 inneren Gleichungen genau

$$
a=\widehat M^{-1}u,\qquad s=\widehat M^{-1}\widehat f,\qquad
w=L a-\eta s.
$$

Es folgen $\sum a_j=\sum s_j=1$. Alle Komponenten $a_j$ sind positiv. Zu prüfen sind zusätzlich die individuellen Gewichtsgrenzen. Bei $\eta=0$ nehmen wir das Ziel aus der Ordnung. Die übrigen Spalten ändern sich dadurch nicht.

Sei $A=M^{-1}$ für die rationale Mittelpunktmatrix. Aus Parallel.md sind $q<2{,}61\cdot10^{-36}$ und der Fehler für $a$ bekannt. Mit dem Mittelpunkt $f$ der Zielspalte und der Fehlerhülle $e_{f,i}=|b_{iz}|(R+r)$, in der letzten Zeile null, folgt

$$
\|s-Af\|_\infty\le
\frac{\||A|e_f\|_\infty+q\|Af\|_\infty}{1-q}<10^{-33}.
$$

Das folgt durch Multiplikation der Gleichung für $s$ mit $A$ und der Inversenschranke $1/(1-q)$. Betrag bei $A$ bezeichnet hier den komponentenweisen Betrag. Für alle $j$ ist $|s_j|>8\cdot10^{-6}$. Bei $L=1$ sind alle Helfergewichte positiv, bis die erste Komponente mit $s_j>0$ verschwindet. Die erste ist Nr. 18. Die Grenze $\eta_0$ erfüllt

$$
0{,}00009057820528<\eta_0=\min_{s_j>0} a_j/s_j<0{,}00009057820529.
$$

Die übrigen Gewichte sind kleiner als eins, weil die Summe eins und jedes Gewicht strikt positiv ist. Ein positiver Anteil des Zusatzgewichts, etwa $10^{-5}$, ist damit möglich. Die Wahl ist eine Vergleichsrechnung und keine Festlegung eines physikalischen Skalenparameters.

## Wie viele Werte müssen sich ändern?

Bei $\Delta\eta\ne0$ bleibt Helfer $j$ genau dann unverändert, wenn $\Delta L/\Delta\eta=q_j:=s_j/a_j$. Die alten Zeilen 7, 14, 24 haben keinen Zielbeitrag und enthalten bei den Hilfsspalten ausschliesslich die Paare $\{19,20\}$, $\{13,20\}$ und $\{17,20\}$. Die zwei Koeffizienten sind in jeder Zeile von null verschieden. Die homogene Gleichung gilt für $a$ und $s$ und erzwingt in jedem Paar gleiche Quotienten. Damit bilden die vier Spalten eine einzige Gruppe.

Für Mittelpunktwerte $s^0_j,a^0_j$ und gleichförmige Fehler $e_s,e_a$ besitzt $q_j$ um $q_j^0=s_j^0/a_j^0$ den Fehlerradius

$$
\frac{e_s+|q_j^0| e_a}{a_j^0-e_a}.
$$

Alle Intervalle ausserhalb der erzwungenen Gruppe sind paarweise und von dieser Gruppe getrennt. Somit können höchstens vier Werte unverändert bleiben. Bei fester Summe muss sich jeder Wert ändern, weil $q_j\ne0$ für alle $j$. Diese Aussage gilt für jede Wahl zweier zulässiger Vergleichslasten in derselben Familie.

### Schärfe vom Ausgangspunkt $L=1$ und $\eta=0$ aus

In der Vierergruppe gilt $-2394<q_{20}<-2393$. Der grösste Quotient ist $q_{18}$. Die einzige Möglichkeit, alle vier Werte zu erhalten, ist $L=1+\eta q_{20}$. Dann ist $w_j=a_j(1+\eta(q_{20}-q_j))$. Die Positivität aller Helfer ist genau für $\eta<\eta_4=1/(q_{18}-q_{20})$ gegeben. Für $\eta>0$ ist die Summe kleiner als eins. Der rationale Einschluss lautet

$$
0{,}00007443859414<\eta_4<0{,}00007443859415 .
$$

Für $\eta_4\le\eta\le0{,}00009$ kann allein eine Einzelklasse fix bleiben. Setze $L=1+\eta q_1$. Es gilt $22<q_1<23$ und $(q_{18}-q_1)0{,}00009<1$. Also sind alle Werte positiv, Helfer 1 bleibt bei $a_1<1$ und die Summe der übrigen Helfer bleibt unter $0{,}061$. Damit sind in diesem Teilintervall genau 19 Änderungen nötig und ausreichend. Die Grenzen gehören zur gewählten Basis, zur Auswahl der Uhrwurzeln und zum Ausgangspunkt. Andere Hilfsgeometrien werden durch diese Zahlen nicht erfasst.

## Kausaler Vergleich

Vergleiche zwei unabhängig einstellbare Lasten an $z$. Jeder Helfer empfängt in beiden Fällen dieselbe eigene Vergangenheit. Ohne vorab informierte gemeinsame Variable, Kommunikation oder nachträgliche Auswahl liefert eine deterministische lokale Vorschrift dieselben 20 Helfergewichte. Für stochastische Regeln lässt sich dieselbe unabhängige Zufallsrealisierung festhalten. Dann unterscheiden sich die beiden Restwerte an 18 um $(\eta'-\eta)(t_z-t_{18})$. Mindestens einer hat Betrag grösser als $0{,}0783938|\eta'-\eta|$. Dies gilt auch für andere unverändert bleibende parallele Helfer.

Sind von den 20 Helfern auch nur fünf bestimmte Werte vorher festgelegt, gibt es darunter zwei verschiedene $q_j$. Ihre zwei Gleichungen legen $L,\eta$ eindeutig fest. Eine davon unabhängige atomlose Wahl von $\eta$ trifft diese eine Möglichkeit mit Wahrscheinlichkeit null. Für $m$ gleich wahrscheinliche verschiedene Werte ist die Trefferwahrscheinlichkeit höchstens $1/m$. Eine gemeinsame Präparation mit korreliertem Zielgewicht ist eine andere Bedingung. Bei festem $L$ genügt bereits ein vorab festes Helfergewicht.

Die niedrigeren Zahlenwerte der Hilfsuhren 1, 2, 5, 6 und 8 gegenüber $t_z$ machen diese Ereignisse nicht zu kausalen Vorläufern. Die Ordnung wurde ausdrücklich als Antikette über der alten Struktur gewählt. Das Argument benutzt ausschliesslich diese Ordnung.
