# Drei Zusatzprüfungen zur frühen Auswahl

Alle Aussagen betreffen Variante A von Autonomie 5 mit offenem Ausgang und den sechs übernommenen Kopplungsänderungen. Es gelten die Voraussetzungen und Zeitgrenzen der Untersuchung der Anfangsreaktionen. Die zusätzlichen Ungleichungen wurden mit Kenntnis der beiden Ordnungen gesucht. Die numerische Suche lieferte Vorschläge. Für die Nachweise zählen allein die rational geprüften Zertifikate. Eine neue, vor der Auswertung festgelegte Präparation wurde damit noch nicht getestet.

## 1. Wie stark muss die Zusatzreaktion vom linearen Verlauf abweichen?

Seien \(b=t_2=2+k/2^{21}\), \(t_0=0\) und \(t_1=1\). Die Anfangskette allein trägt
\[
j^s=((1-9b)/8,(b-2)/8,(8b+1)/8).
\]
Schreibe \(\delta=J-j^s\) für die zusätzlichen Beiträge an 0, 1 und 2. Für **jede zulässige einzelne Lösung** in H oder G, auf N25 oder N26, gilt
\[
\boxed{\delta_1-\frac{(b-1)\delta_0+\delta_2}{b}>0{,}155424.}
\]

Das schliesst zum Beispiel drei identische lineare Federn aus, die die drei Zeiten an dieselbe externe Marke koppeln. Allgemeiner liefert die zusätzliche Wirkung
\[
A(t_0,t_1,t_2)=\sum_{i=0}^2\left(u t_i+v t_i^2/2\right)
\]
für die Vorzeichenkonvention von Autonomie 4 die Antwort \(\delta_i=u+v t_i\). Die linke Seite verschwindet exakt, selbst bei je Präparation frei gewählten reellen \(u,v\). Der Ansatz umfasst eine gleichmässige Zusatzlast und einen externen Bezugspunkt. Die Summe seiner drei Reaktionen darf ungleich null sein. Der frühere Ausschluss geschlossener, nur von Zeitdifferenzen abhängiger Anfangswirkungen würde daher allein nicht genügen.

Der Kontrastvektor auf der linken Seite hat Einsnorm 2. Jede affine Näherung an diese drei Zusatzreaktionen hat somit in mindestens einer Komponente einen Fehler über 0,077712. Gleiches gilt für konvexe Kennlinien. Für eine zweimal stetig differenzierbare gemeinsame Antwort \(\delta_i=f(t_i)\) ergibt der Interpolationsrest an mindestens einer Stelle \(0<\xi<b\)
\[
f''(\xi)<-\frac{2\cdot0{,}155424}{b-1}.
\]
Die Aussage erlaubt weiterhin unterschiedliche Ortskopplungen, eigene Zustände und nichtlineare Quellen. Eine stationäre Lösung unter einem veränderten Gesetz müsste neu geprüft werden.

### Nachweis

In jeder Ordnung verwenden wir die Identität
\[
\sum_i y_iJ_i=\sum_j w_j D_j,\qquad
D_j=\sum_{i\prec j}c_{ij}(y_i-y_j)(t_j-t_i).
\]
Die ersten drei Multiplikatoren sind \((1-b,b,-1)\). Die übrigen Einträge von acht rationalen Vektoren stehen in `kruemmung.py`. Bei 3, 7, 8, 9, 10 und T sind sie null. Zieht man die Kanten der Anfangskette ab, entfallen rechts die Zielspalten 0, 1, 2. Für \(Z=\{15,17,20,22\}\) entfallen die Zielspalten wegen \(w_j=0\). Links bleibt
\[
(1-b)\delta_0+b\delta_1-\delta_2 + \sum_{i\in Z} y_i p_i.
\]

Für alle 152 Kombinationen aus Reihe, k und Ordnung verwendet der Prüfer pro Kombination einen einzigen Zeitquader für das ganze reelle Intervall \(0\le W\le4096\). An den vier Ausgängen genügen die unteren Zeitgrenzen, weil alle Ausgangssteigungen mindestens 0,009984 betragen und ausgehende Kanten der Ausgänge nur in weitere Ausgänge führen. Für alle verbleibenden freien positiven Gewichte sind die Koeffizienten mindestens 0,008827. Ihre positiven Beiträge dürfen entfallen. Die restlichen drei Beiträge der festen Gewichte 3, 7 und T werden nach unten abgeschätzt. Vom Ergebnis wird \(10^{-7}\sum_{i\in Z}|y_i|\) abgezogen und durch \(b>0\) geteilt. Die kleinste untere Schranke liegt in H, N26, k = 32 und übersteigt 0,155424.

## 2. Kontrolle der Schwellen für Gewichte im Präfix

Für H verwenden wir \(a=63/2500\), \(m=0\), für G dagegen \(a=23/625\), \(m=-191/100\). Sei
\[
P=a w_{16}-w_{19}+m d,\qquad d=(p_{20}-p_{17})/10^{-11}.
\]
Die Rechnung in `praefix_kontrolle.py` bildet aus dem Modell die Kantengewichte neu. Innerhalb jeder Ordnung werden gleiche Variablen vor der Minimierung zusammengefasst. Für \(\sigma=1\) in N25 und \(\sigma=-1\) in N26 wird die Identität
\[
d=w_{18}(t_{18}-t_{17})-(d/K)\sum_j c_{20,j}w_j
\]
mit \(\sigma m\) multipliziert. Die Kantenbilanz mit \(y_0=y_1=y_2=0\) wird hinzugefügt. Die beiden Zielspalten 16 und 19 erhalten die konstanten Ergänzungen \(\sigma a\) und \(-\sigma\). Damit verbleibt nach Abzug der Stell- und Markenterme links \(\sigma P\).

Die unabhängige Minimierung je Ordnung verwendet \(W\in[0,4096]\), \(p_i\in[-10^{-7},10^{-7}]\), \(d/K\in[0,1/(5\cdot2^{21})]\) und die zugehörigen Zeitquader. Alle 2’356 freien Spalten und 608 Steigungen sind positiv. Mit den unten angeführten Schwellen ergibt sich \(P>\theta\) in N25 und \(P<\theta\) in N26. Die Abstände sind abgerundete Untergrenzen, die Stellungen und Impulse dürfen zwischen den Ordnungen variieren.

| Reihe | \(\theta\) | N25, Abstand über | N26, Abstand über |
|---|---:|---:|---:|
| H | −0,005476 | 0,000003065767531125 | 0,000002992600001834 |
| G | −0,009059 | 0,000001949273248218 | 0,000001920706769319 |

Wenn die Reihe unabhängig bekannt ist und die jeweiligen Grössen tatsächlich verfügbar sind, genügt zur unveränderten Klassifikation
\[
a|\Delta w_{16}|+|\Delta w_{19}|+|m|\,|\Delta d|<\min_N\text{Abstand}_N.
\]
Wird in G nur d fehlerhaft aus den Messungen von p₁₇ und p₂₀ bestimmt, genügt ein absoluter Fehler unter \(5\cdot 10^{-18}\) je Impuls. Die Ungleichung ist hinreichend, ihre Schärfe ist offen. Der Schwellentest unterscheidet stationäre Lösungen. Die autonome Erzeugung der früheren Gewichte und die physikalische Verfügbarkeit der Reihe bleiben zusätzliche Voraussetzungen.

## 3. Existenz in einer Umgebung beider Lösungen

Für H, k = 32 seien \(s=2^{21}\), \(p^*=(0,-10^{-14},10^{-14},0)\) in der Reihenfolge 15, 17, 20, 22. Die beiden in Autonomie 5 nachgewiesenen Anfangstripel bleiben je Ordnung fest.

| Ordnung | \(J_0\) | \(J_1\) | \(J_2\) |
|---|---:|---:|---:|
| N25 | −0,15303505 | 3,40154929 | 0,44458061 |
| N26 | −0,15129794 | 3,39691264 | 0,46230185 |

Für alle gleichzeitigen Änderungen im Bereich
\[
|W-2048|\le 0{,}1,\qquad s\le K\le 10s/9,\qquad
\|p-p^*\|_\infty\le10^{-21}
\]
gibt es für jedes dieser beiden **verschiedenen** Tripel genau eine zulässige Lösung im zugehörigen nachgewiesenen Quader. Darin sind die Zeitabstände der Ordnung grösser als 0,09. Alle positiven Gewichte haben von 0 und 1 mehr als \(9\cdot10^{-8}\) Abstand. Die beiden Zeiten an 21 liegen um mehr als 0,000127 auseinander. Die Impulsumgebung ist klein. Für ganzzahlige W enthält das Intervall nur den Ausgangswert. Geprüft ist die lokale Fortsetzbarkeit der stationären Lösungen. Eine Kausalregel zur Auswahl der Tripel oder eine dynamische Stabilität gegen zeitliche Störungen folgt daraus nicht.

### Rationale Kontraktionsprüfung

Der Prüfer `stabil.py` ersetzt die Zeile 20 durch die Differenz der Zeilen 20 und 17, geteilt durch \(\epsilon=10^{-11}\). Dies ist bei beibehaltener Zeile 17 äquivalent. Die resultierende Gleichung lautet
\[
w_{18}(t_{18}-t_{17})-\alpha\sum_j c_{20,j}w_j-d=0,
\qquad \alpha=d/K.
\]
Für die Einschliessung werden \(\alpha,d,W,p_{15},p_{17},p_{22}\) und die vier festgehaltenen Zeiten als zusätzliche unabhängige Parameter behandelt. Schreibe \(P_0=10^{-21}\), \(h=1/10\), \(d^*=1/500\). Aus \(0\le1-s/K\le h\) folgen die Radien
\[
r_d=2P_0/\epsilon,\qquad r_\alpha=(r_d+h d^*)/s,
\qquad r_{t_i}=(5P_0+h|p_i^*|)/s\quad (i\in Z).
\]
Die übrigen Parameter haben die unmittelbar gegebenen Radien. Der damit vergrösserte Quader enthält jeden tatsächlichen Parametersatz.

Sei \(R(x,u)\) das verbleibende quadratische System mit freien Variablen x und Parametern u. Aus den Originalzentren wird eine rationale Testmatrix B ermittelt. Für \(T(x,u)=x-BR(x,u)\) werden die Ableitungsbeträge \(A_{ij}=|\partial_jT_i|\) am Zentrum durch exakte zentrale Differenzen berechnet. Für die konstanten Hesse-Matrizen \(H_i\) werden die Beiträge aller Monome von \((BR)_i\) vor der Betragsbildung zusammengefasst. Für jedes freie i wird der Radius
\[
r_i=2\left(|(BR)_i|+\sum_{j\in u} A_{ij}r_j\right)
\]
am Zentrum nach oben auf das Raster \(10^{-35}\) gerundet. Alle Radien sind positiv. Der Prüfer bildet
\[
q=\max_i\frac{\sum_{j\in x}A_{ij}r_j+
\sum_{j,k\in x\cup u}|(H_i)_{jk}|r_jr_k}{r_i}.
\]
Es gilt \(q<0{,}364\) in N25 und \(q<0{,}373\) in N26. Für jedes feste u ist q eine obere Schranke des Lipschitzfaktors von T in der gewichteten Maximumsnorm. Der Abstand des Bilds vom Zentrum beträgt in dieser Norm höchstens \(1/2+q<1\), denn der quadratische Rest ist durch die volle Hesse-Summe überdeckt. Der Quader wird in sich abgebildet. Aus \(\|I-BR_x\|<1\) am Zentrum folgt insbesondere die Invertierbarkeit der quadratischen Matrix B. Der eindeutige Fixpunkt im Quader löst das ursprüngliche System für die ursprünglich gekoppelten Parameter. Die Lösung hängt lokal stetig von den Parametern ab, wie aus der gleichmässigen Kontraktion folgt. Der jeweilige Radius an 21 ist kleiner als \(1{,}55\cdot10^{-18}\).

## Reproduktion

Im Hauptordner liegen die drei Prüfer und die neuen Zertifikate in `Praefix.json`. Nach dem manuellen Entpacken des Originalarchivs gilt der folgende Aufbau. Der Unterordner `X6_Anfangsreaktionen` enthält die unveränderten Quelldateien. Der Parameter `--zeiten` aktiviert für die zweite Prüfung den Abgleich mit der bestehenden Zeitrechnung.

```sh
python3 -IBS kruemmung.py X6_Anfangsreaktionen
python3 -IBS praefix_kontrolle.py X6_Anfangsreaktionen/Modell.json Praefix.json --zeiten
python3 -IBS stabil.py X6_Anfangsreaktionen
```
