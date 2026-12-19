# Was bringt die Verbindung von X6 und Kausalmengen-Software?

<div class="lead">

Lässt sich die Asymmetrie an Ereignis 18 in grösseren Ordnungen untersuchen, ohne die Ursache im Rechenverfahren vorwegzunehmen? Wir haben den Datenaustausch praktisch getestet, sämtliche Einzelerweiterungen beider Referenzordnungen geprüft und das lokale Lesermuster in einem unabhängigen Vergleichsmodell bis $N=100\,000$ gezählt.

</div>

<div class="finding">

**Ergebnis der gemeinsamen Prüfung**

Die Verbindung zu Python-causets funktioniert. Beim Vergrössern entsteht die erste Hürde bereits beim nächsten Ereignis. Eine einzelne positive Ergänzung oberhalb von Leser 18 verletzt unter dem getesteten Wirkungsgesetz stets mindestens eine alte innere Gleichung, wenn alle bisherigen Felder fest bleiben. Zusätzliche Rechenleistung würde diese Unvereinbarkeit nicht beseitigen.

</div>

<nav aria-label="Inhalt">
<a href="#daten">01 · Datenaustausch</a> <a href="#anbau">02 · Ein neues Ereignis</a> <a href="#rand">03 · Grenzen und Gegenproben</a> <a href="#zahlen">04 · Präzision</a> <a href="#motiv">05 · Bis 100’000</a> <a href="#mass">06 · Statistik und Symmetrie</a> <a href="#software">07 · Werkzeuge und Beweise</a> <a href="#pruefung">08 · Forschungsentscheid und Quellen</a>
</nav>

### Was der Versuch entscheidet

| Prüffrage | Befund |
|:--|:--|
| Bleiben die archivierten Beziehungen erhalten? | Alle 395 Relationen und 85 Links stimmen nach dem Rückimport. |
| Kann ein weiterer Leser die gleichen Quellen ohne Rückwirkung nutzen? | Für die vier möglichen passenden Vergangenheiten je Archiv ändern sich beide Quellenreaktionen. |
| Muss eine kleine Asymmetrie im Rechner verschwinden? | Nur bestimmte Rechenwege verlieren sie. Der direkte Vergleich der separat gerundeten Uhren versagt in allen 20 asymmetrischen Fällen. |
| Wie häufig ist die lokale Form von 18? | Im flachen 1+1-Diamanten haben rund 0,487 Prozent der Ordnungen mit 100’000 Punkten mindestens einen solchen Leser. |
| Wählt X6 den Zweig damit selbst? | Offen. Der Ausschluss für eindeutige symmetrische Vorwärtsregeln bleibt bestehen. |

**Stand und Reichweite.** Interne Prüfung mit fünf beteiligten Agenten. Lokale CPU, keine kostenpflichtigen Dienste, keine neue Veröffentlichung. Wir verwenden die endliche Variante A aus [#579](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/579). Die Ergänzungsregel in Abschnitt 02 und das Vergleichsensemble in Abschnitt 05 sind explizite Annahmen dieser Studie. P3 bleibt auf HOLD.

## 01 · Der Datenaustausch funktioniert {#daten}

Für X6 sind Ereignisnummern Bezeichner. In jedem Archiv gibt es 46 Relationen, die von einer höheren Nummer zu einer niedrigeren laufen, etwa $20\prec18\prec7$. Wir sortieren nach Anzahl der Vorgänger und lösen Gleichstände mit der Archivnummer auf. Diese Wahl dient nur dem Transport der Daten.

Für jedes Archiv liegen drei CSV-Dateien vor. Die Indexdatei ordnet jeder Matrixposition die alte Nummer zu. In $C$ bedeutet eine Eins in Zeile $i$, Spalte $j$ die strikte Beziehung $i\prec j$. $L$ enthält nur direkte Verbindungen. Beide Matrizen sind strikt oberdreieckig. Eine unabhängige Berechnung der transitiven Hülle von $L$ ergibt $C$.

### Zwei Wege durch die Bibliothek

Wir haben zwei unveränderte Module von [Christoph Minz](https://github.com/c-minz/Python-causets/commit/0bad894fc868e803f648165e89c26d088ce93d4f) lokal ausgeführt. Der erste Weg baut die Ordnung aus den direkten Eltern auf, mit zwei verschiedenen Beschriftungen und Einfügereihenfolgen. Der zweite Weg liest die vollständige Matrix ein. Die Gegenrechnung prüft jedes Paar und jede offene Intervallgrösse gegen die X6-Relation. Auch der Export über CSV mit Rückübersetzung in die alten Nummern stimmt.

| Archiv | $R$ | $R/\binom N2$ | $(N_0,N_1,N_2,N_3)$ | $B$ |
|:--|--:|--:|:--|--:|
| N25 | 190 | $19/30$ | $(40,29,27,29)$ | $46$ |
| N26 | 205 | $41/65$ | $(45,27,32,30)$ | $-48$ |

$R$ zählt vergleichbare Paare einmal. $N_k$ zählt Paare mit $k$ inneren Ereignissen. Wir bilden die dimensionslose Klammer der lokalen vierdimensionalen Benincasa-Dowker-Glaser-Wirkung

$$
B=N-N_0+9N_1-16N_2+8N_3 .
$$

Die Klammer enthält weder physikalischen Vorfaktor noch X6-Materie. Bei einer gleichmässigen Streuung mit festem $N$ im flachen 4D-Diamanten ist der erwartete Ordnungsanteil $1/10$. Mit Nenner $N^2$ ergibt sich $(1-1/N)/20$. Die Archivwerte beschreiben zwei ausgewählte Ordnungen. Daraus folgt keine Raumzeitdimension oder Krümmungsmessung.

### Drei gezielte Gegenproben

Beim Einlesen nur der Linkmatrix in Archivfolge erhielten wir 158 und 173 Relationen. Je 32 fehlten. Die Abfrage «isLink» allein meldete für die unvergleichbaren Quellen 17 und 20 einen Treffer. Die gerichtete Prüfung «isFutureLink» gab korrekt falsch zurück. Der Schnitt ihrer beiden Zukunftsmengen hat neun bzw. zehn Elemente. Die Sammelabfrage «FutureOf» mit Schnittoption gab jeweils die leere Menge aus. Die direkten gemeinsamen Nachfolger sind 18 und 22. Alle drei Kontrollen sind versionsgebunden und im Paket ausführbar.

## 02 · Was geschieht beim nächsten Ereignis? {#anbau}

### Bedingter Satz zur Einzelerweiterung

Wir behalten die alte Ordnung, sämtliche alten Rollen, Zeiten, Gewichte, Impulse, Parameter und Pflichtgleichungen bei. Insbesondere bleibt der alte Endort $T=N-1$ in seiner Rolle. Reaktionen an festgehaltenen Randzeiten dürfen sich ändern. Ein neuer maximaler Ort $z$ erhält eine vorgängerabgeschlossene Menge $S$ alter Ereignisse als gesamte strikte Vergangenheit. Wir verlangen $0<w_z<1$ und $t_z>t_i$ für $i\in S$.

Als **eigene Fortsetzungshypothese** ergänzen wir die alte Feldwirkung um genau einen gewöhnlichen S1-Term. Es gibt keine neuen Steller, Gegenlasten, Änderungen alter Kopplungen oder globale Neuskalierung. Für $k_i=|\{j\in S:i\prec j\}|$ und $\beta=(1,-9,16,-8,0,\ldots)$ sei

$$
\Delta\mathcal I=-\tfrac12 w_z F_z,\qquad
F_z=19+\sum_{i\in S}\beta(k_i)(t_z-t_i)^2 .
$$

**Behauptung.** In N25 und N26 kann bei freiem neuen Gewicht nur $S=\{0,1\}$ alle alten Pflichtgleichungen und $F_z=0$ erfüllen. Dazu muss die neue Zeit als Randwert vorgegeben werden. Ist auch sie frei, gibt es keine solche Einzelerweiterung.

### Beweis für den inneren Bereich

Die Zeitgleichungen der alten Orte $I=\{3,\ldots,N-2\}\setminus\{8,9,10\}$ bleiben verbindlich. Für jeden Ort $i\in S$ erhält ihre linke Seite den Zusatz

$$
\Delta J_i=w_z\beta(k_i)(t_z-t_i).
$$

Ist $S\cap I$ nicht leer, wähle ein maximales $i$ darin. Seine Nachfolger in $S$ können nur $8,9,10,T$ sein. Liegt einer der ersten drei darüber, muss der Weg über 7 laufen, also $i=7$. Der alte Endort ist mit 7 unvergleichbar. Auf der anderen Seite führen die letzten Links zu $T$ über 23, bei N26 auch über 24. Somit sind höchstens drei Nachfolger möglich. Für $0\le k_i\le3$ ist $\beta(k_i)\ne0$, also $\Delta J_i\ne0$. Die unveränderte frühere Gleichung scheitert. Das ist eine Aussage über stationäre Verträglichkeit. Daraus lässt sich kein physikalischer Signalfluss in die Vergangenheit ableiten.

Ohne inneren Vorgänger sind $8,9,10,T$ wegen ihrer eigenen Vorgänger ebenfalls ausgeschlossen. Es bleiben nur die vier Anfangsabschnitte der Kette $0\prec1\prec2$. Die folgende Seite löst sie vollständig.

| Archiv | Alle Ideale | Alte Zeitgleichung verletzt | Übrige | Davon mit $F_z=0$ |
|:--|--:|--:|--:|--:|
| N25 | 470 | 466 | 4 | 1 |
| N26 | 506 | 502 | 4 | 1 |

## 03 · Die einzige Ausnahme und zwei Gegenproben {#rand}

Setze $t=t_z$. Bei leerer Vergangenheit ist $F_z=19$. Bei $S=\{0\}$ ist $F_z=19+t^2$. Für $S=\{0,1,2\}$ gilt bei $t>t_2>2$ wegen $t_0=0$ und $t_1=1$

$$
F_z=19+16t^2-9(t-1)^2+(t-t_2)^2>0.
$$

Nur $S=\{0,1\}$ liefert $F_z=20-2t-8t^2$. Seine einzige Nullstelle oberhalb aller Vorgänger ist $t_*=(\sqrt{161}-1)/8$. Sie ist kleiner als $t_2$. Der neue Ort ist mit 2 unvergleichbar. Für freie Zeit verlangt die Stationarität zusätzlich $J_z=0$. Tatsächlich gilt

$$
J_z=w_z\sqrt{161}>0,\quad
\Delta J_0=-9w_z t_*,\quad \Delta J_1=w_z(t_*-1).
$$

Die drei Änderungen addieren sich zu null. Eine Fixierung der beiden Anfangsreaktionen schliesst auch diese Ausnahme aus. Das beendet den Beweis. Der neue Ort hat dieselbe Vergangenheit wie 2. Seine zusätzliche Randrolle muss separat begründet werden. Die Ausnahme wäre bei einer Zeit oberhalb aller alten Uhren ausgeschlossen.

### Eine beliebig grosse Ordnung mit unverändertem A7

Für $m$ untereinander unvergleichbare Kopien mit demselben Randwert $t_*$ und $S=\{0,1\}$ bleiben die alten inneren Gleichungen exakt erhalten. Jede Kopie bringt einen Link und ein Intervall mit einem inneren Punkt. Damit gilt

$$
N'=N+m,\quad R'=R+2m,\quad B'=B+9m.
$$

Die Höhe bleibt zwölf, die Breite ist mindestens $m$. Der Ordnungsanteil geht gegen null. Bei $N'=100\,000$ sind die beiden Werte von $B'$ bereits $899\,821$ und $899\,718$. Die lokale A7-Antwort wurde dabei beibehalten. Diese gezielt gewählte Familie zeigt, wie stark die Art der Vergrösserung den Vergleich bestimmt. Sie ist kein kosmologisches Wachstumsgesetz.

### Ein echter Nachfolger von Leser 18

Für $S=J^-[18]$ und $d=t_z-t_{18}$ ist $F_z$ ein quadratisches Polynom mit Leitkoeffizient $-18$. Auf allen 30 zulässigen Lösungseinschlüssen ist es für $d\ge0$ streng fallend, mit entgegengesetzten Vorzeichen bei $0{,}1567876$ und $0{,}1567877$. Selbst wenn der neue Ort seine Gewichtsgleichung erfüllt, gilt also $\Delta J_{18}>0{,}1567876\,w_z$. Zusätzlich ändern sich weitere frühere Gleichungen.

Dagegen enthalten alle vier Vergangenheiten für einen **zweiten gleich geformten Leser** je Archiv beide Quellen als direkte Eltern. Jede solche Ergänzung erhöht $J_{17}$ und $J_{20}$ strikt. Auch viele parallele Leser dieser Art können sich darin nicht ausgleichen. Andere Mischungen, zulässige Rückwirkung und neue Randgesetze sind eigene Aufgaben.

## 04 · Welche Information verliert die Rechnung? {#zahlen}

An Leser 18 seien $x=t_{20}-t_{17}$ und $P=\pi_{20}-\pi_{17}$. Die gleichen Solluhren liefern im stationären Modell $x=P/K$ mit $K=2^{22}$. Der S2-Vergleich verwendet

$$
s=\max(-1,\min(1,x/h)),\qquad
h=\frac{0{,}001901\cdot10^{-11}}{2^{22}}
   \simeq 4{,}53234\cdot10^{-21}.
$$

Die Stärke ist $\varepsilon=10^{-11}$. Unsere Vorzeichenkonvention lautet $c_{20,18}-c_{17,18}=\varepsilon s$. Die benannte A7-Richtung entspricht $s=+1$.

### Prüfung an allen vorhandenen Zentren

Die [Vorstudie](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/578) schliesst die Lösungen durch rationale Kontraktionsrechnungen ein. Für diese 31 Zentren gilt ein Koordinatenradius von $10^{-58}$. Ein kleinerer Newton-Schritt oder ein kleineres Residuum hat eine andere Bedeutung. Das Zertifikat macht die Lösung weder rational noch beliebig genau.

Zehn Randaufgaben liefern je einen neutralen und zwei vertauschte zulässige Zustände. Dazu kommt der ausgeschiedene positive Versuch N26 bei Endzeit 8,45 mit $w_6<0$. Wir behalten ihn separat im Datensatz. Für alle 20 zulässigen asymmetrischen Boxen bestätigt die rationale Rechnung $1{,}0468<|x|/h<1{,}0608$.

| Auswertung | Befund für 20 asymmetrische Boxen |
|:--|:--|
| Beide absoluten Zeiten auf binary64 runden, dann subtrahieren | 20-mal Gleichstand, damit 20 falsche Leserurteile |
| Differenz exakt bilden, dann auf binary64 runden | 20-mal richtige Richtung und volle Sättigung |
| Unabhängig aus der exakten Impulsdifferenz $P/K$ auslesen | 20-mal richtige Richtung und volle Sättigung |

Beide Einzeluhren liegen mit ihrem gesamten Fehlerradius innerhalb einer halben Gitterweite von $39/8$. Der Abstand zweier benachbarter binary64-Zahlen beträgt dort $2^{-50}\simeq8{,}88\cdot10^{-16}$. Beide runden sicher auf denselben Wert. $h$ selbst bleibt als kleine Zahl darstellbar, und $1-10^{-11}$ unterscheidet sich in binary64 von eins. In binary32 rundet dieser letzte Wert auf eins.

**Folgerung für Simulationen.** Mittel und Differenz separat mitführen, Grenzfälle durch Intervalle prüfen und die vollständige stationäre Lösung nachrechnen. Eine nachträgliche Erhöhung der Präzision kann zwei bereits identisch gerundete Uhren nicht rekonstruieren. Die erfolgreiche Auslese zertifizierter Daten ist noch kein Nachweis für die Stabilität einer langen Gleitkommaentwicklung. Die 20 Fälle bilden zehn Spiegelpaare. Die Zählung misst den Fehler des Ausleseverfahrens auf dem Archiv und liefert keine Häufigkeit in der Natur.

## 05 · Wo taucht ein Leser wie 18 wieder auf? {#motiv}

Ein neuer Punkt gilt als Treffer, wenn seine **gesamte** strikte Vergangenheit sieben Punkte enthält. Ein Anfangspunkt trägt eine Viererkette und zwei Einzelpunkte. Die Einzelpunkte sind untereinander und mit der Kette unvergleichbar. In N25 und N26 erfüllt genau 18 das Kriterium. Die Kette ist $1\prec2\prec15\prec16$, das Paar $\{17,20\}$. Die Erkennung verwendet keine Zukunft und zeichnet keinen Arm aus.

### Ein vollständig spezifiziertes Vergleichsensemble

Wir wählen $N$ unabhängige Punkte gleichmässig im flachen 1+1-dimensionalen Diamanten, ohne feste Spitzen. In Nullkoordinaten ist das Gebiet ein Rechteck. In der Sortierung der ersten Koordinate bilden die Ränge der zweiten eine gleichverteilte Permutation. Das Modell ist exakt zählbar. Es liefert einen Vergleich für das lokale Muster. Beide **vollständigen** X6-Ordnungen sind selbst keine solchen Permutationsordnungen. Der Beweis an sechs Punkten steht im Anhang.

Der $i$-te Punkt hat genau sieben Vorgänger, wenn sein Einschubrang acht ist. Deren Anordnung passt in genau drei von $7!$ Fällen. Damit hat die Zahl $M_N$ der Treffer für $N\ge8$ den Erwartungswert

$$
\mathbb E[M_N]=\sum_{i=8}^N\frac1{1680i}.
$$

Mehrere Leser können dieselbe Vergangenheit haben. Für die Wahrscheinlichkeit mindestens eines Treffers führen wir deshalb die Anordnung der sieben kleinsten bisherigen Ränge mit. Die 5’040 Anordnungen lassen sich für diese Frage auf 16 Klassen mit jeweils identischen Übergangszahlen je Zielklasse reduzieren.

| Punkte | Mindestens ein Treffer | Erwartete Zahl |
|--:|--:|--:|
| 25 | 0,063868 % | 0,00072804 |
| 26 | 0,065839 % | 0,00075093 |
| 100 | 0,134086 % | 0,00154436 |
| 1’000 | 0,251627 % | 0,00291227 |
| 4’096 | 0,323657 % | 0,00375134 |
| 100’000 | 0,486726 % | 0,00565315 |

Wir prüfen alle $8!$ und $9!$ Permutationen direkt und die Klassenrekursion bis 4’096 mit ganzen Anzahlen. Bis 100’000 schliessen wir die Wahrscheinlichkeiten durch beidseitig gerichtete Ganzzahlrundung mit Nenner $10^{32}$ ein. Die Übergänge sind nichtnegativ und verlieren Masse nur bei Treffern. Die Gesamtbreite liegt bei höchstens $16(N-6)10^{-32}$.

Für $N=100\,000$ ergibt sich $0{,}0048672623165273<\Pr(M_N\ge1)<0{,}0048672623165274$. Das ist eine Rekursion über das Ensemble. Es wurde kein X6-System mit 100’000 gekoppelten Feldern gelöst.

Bei fest vorgegebenen Spitzen und sechs inneren Zufallspunkten wäre die Wahrscheinlichkeit $1/240$. Diese andere Konditionierung ist für einen gezielten Test günstig. Keine der Zahlen misst die Wahrscheinlichkeit einer A7-Aufspaltung, einer bestimmten Markierung oder eines 4D-Universums.

## 06 · Was man zählen darf {#mass}

### Lokale Symmetrie und ganze Geschichte

Die Vertauschung $17\leftrightarrow20$ erhält in beiden Archiven die Ordnung und die fünf paarneutralen Marken. Jede eindeutige, mit diesem Tausch verträgliche Vorwärtsregel erhält einen symmetrischen Anfangszustand. Das folgt durch Induktion. Die Differenzen $P$ und $x$ wechseln beim Tausch das Vorzeichen, also verschwinden sie im fixierten Zustand. Eine Menge stationärer Lösungen kann dennoch beide Spiegelbilder enthalten.

In je 132 der 470 bzw. 506 Einzelerweiterungen liegt genau eine Quelle in der neuen Vergangenheit. Der Tausch ist dann bei festem neuen Punkt global ausgeschlossen. Der frühere Leser sieht weiter exakt dieselbe Vergangenheit. Ein Verfahren, das seine frühere Orientierung anhand dieser späteren Unterscheidung festlegt, hätte Zugriff auf die Zukunft.

Bei ununterscheidbaren Quellen sind die zwei Spiegelbilder isomorph. Ein vorher unabhängig markierter Arm ändert die Fragestellung. $|P|$ bleibt unter dem Tausch invariant. Schon ein von null verschiedener Betrag bei endlichem $N$ beweist keine spontane Symmetriebrechung im Grenzwert. Dafür wären ein Mass, eine Folge von Modellen und die Reihenfolge von Grenzübergang und Wegnahme einer äusseren Asymmetrie festzulegen.

### Warum das Entfernen von Duplikaten die Statistik ändern kann

| Ordnung | Lineare Erweiterungen | Automorphismen | Natürliche Beschriftungen |
|:--|--:|--:|--:|
| N25 | 2’139’988’236 | 4 | 534’997’059 |
| N26 | 11’713’528’128 | 8 | 1’464’191’016 |

Die Zahl der linearen Erweiterungen ist die Summe der Zahlen nach Entfernung jeweils eines maximalen Punkts. Die leere Ordnung liefert eins. Automorphismen wirken frei auf vollständigen Aufzählungen. Division durch die Gruppengrösse zählt daher die verschiedenen natürlich beschrifteten Ordnungen. Das sind kombinatorische Vielfachheiten verschiedener Grössen, keine relativen X6-Wahrscheinlichkeiten.

Klassisch summiert man die Wahrscheinlichkeiten der zu einer Klasse gehörenden Geschichten. Nur bei gleichen Einzelgewichten genügt der Faktor aus der Tabelle. In einem Quantenmass können Kreuzterme auftreten. Bei Metropolis gehört ein verworfener Vorschlag als Verweilen in der Kette zur Statistik.

### Vorab bestimmen, was ein Erfolg ist

Zwei unabhängige faire Vorzeichen $X,Y$ stimmen in der Hälfte der Fälle überein. Behält man nur passende Paare, erreicht man 100 Prozent Übereinstimmung ohne irgendeine Vorhersage. Für $A$ belegte Erfolge, $F$ belegte Fehlschläge und $U$ offene Fälle liegt der Erfolgsanteil der untersuchten Versuche zwischen $A/n$ und $(A+U)/n$ bei $n=A+F+U>0$. Eine einzige unzulässige Wurzel schliesst andere Wurzeln nicht aus. Ein Solverabbruch kann als verfehltes Rechenziel zählen, physikalisch bleibt der Fall offen. Die 31 Zentren bilden keine Zufallsstichprobe.

## 07 · Geeignete Werkzeuge und offene Prüfungen {#software}

### Python-causets · Beide Wege ausgeführt

Verwendet wurden die beiden im Paket mitgelieferten Originalmodule unter BSD-3-Clause am Stand 0bad894f. Der Aufbau aus direkten Eltern kommt ohne Zusatzinstallation aus. Für die Matrixprüfung war NumPy vorhanden. Diese zweite Implementierung prüft die Ordnung. Der X6-Code prüft weiterhin die stationären Gleichungen. Eine externe Forschungsgruppe hat die Arbeit damit noch nicht repliziert.

### CausalSetZoology · Quellen geprüft

Das [Julia-Projekt](https://github.com/causal-wagner/CausalSetZoology/tree/0eb90c289033ce8fff00a440a13c86bf6a73588e) unter GPL-3.0 bietet Vergleichsordnungen. Der zugehörige [Fachbeitrag](https://arxiv.org/abs/2605.27514) untersucht neun Klassen anhand von Linkgraden, Spektren und Intervallzahlen. Solche Daten sind als Kontrollen nützlich. Sie sind bei gleichen Ordnungen für alle drei A7-Äste gleich.

Der [Generator](https://github.com/causal-wagner/CausalSetZoology/blob/0eb90c289033ce8fff00a440a13c86bf6a73588e/src/data_generation/generate_dataset.jl#L76-L244) sucht im Modus «random» nach einer vorgegebenen Konnektivität. Daraus folgt kein X6-Wachstumsmass. Für Replikationen wären Julia, die in [Project.toml](https://github.com/causal-wagner/CausalSetZoology/blob/0eb90c289033ce8fff00a440a13c86bf6a73588e/Project.toml) angegebenen Git-Abhängigkeiten und alle Revisionen festzuhalten. Wir haben Julia hier nicht ausgeführt. Ein systematischer Auswahlfehler der Projekte ist nicht nachgewiesen.

### Cunningham · Codeprüfung und isolierte Typenprobe

Die [publizierte Beschleunigung](https://arxiv.org/pdf/1709.03013) betrifft unter anderem die Erzeugung grosser Ordnungen mit GPUs. Sie garantiert weder kostenlose Hardware noch einen X6-Feldlöser. Das [GitHub-Dokument zur Weitergabe](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/doc/LICENSE.md) enthält eine Empfängerbeschränkung. Der [Archivstand von 2018](https://data.mendeley.com/datasets/5k8wjrhgwh/1) nennt MIT. Wir übernehmen daraus keinen Code.

In der [lokalen 4D-Formel](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/inc/Operations.h#L1157-L1216) bei Glättungsparameter eins steht die Differenz $N-N_0$ vor der ersten Umwandlung in Gleitkommazahlen. Die [Zähler](https://github.com/wjcunningham7/causets/blob/25f6f090f12da79f59c44b93738d90c2b0217c22/src/Measurements.cu#L1892-L1967) sind vorzeichenlose 64-Bit-Werte. Unsere eigene C++-Probe liefert für $25-40$ den Wert $2^{64}-15$. Deshalb immer Rohzahlen vorzeichenbehaftet gegenrechnen. Dieser statische Befund betrifft den genannten Zweig. Das Fremdprogramm wurde nicht ausgeführt.

### Lean 4 · Zwei ungeprüfte Entwürfe

Die Dateien behandeln die Symmetrieinduktion und die sechs linearen Gleichungen aus #579. SymPy bestätigte sieben algebraische Identitäten und die Determinante. Lean und Lake fehlten, der Bezug der Laufzeit gelang nicht. Es liegt kein maschinell bestätigter Lean-Beweis vor. Auch nach einer Kompilierung müsste für jedes neue Verfahren belegt werden, dass es die Hypothesen erfüllt. Umbenennungskovarianz allein garantiert weder Bell-Kausalität noch Lorentz-Invarianz.

## 08 · Was X6 als Nächstes entscheiden sollte {#pruefung}

### Erste Priorität hat die Quellenbilanz

Der Gewinn liegt in einer überprüfbaren Trennung dreier Aufgaben. Wir können den Ort eines geeigneten Lesers unabhängig von den Feldwerten erkennen. Wir können die Wirkung einer späteren Ergänzung auf jede frühere Zeitgleichung vor dem numerischen Lösen bestimmen. Und wir können unterscheiden, ob eine fehlende Asymmetrie mathematisch erzwungen oder durch Rundung verursacht wurde.

Der nächste aussagekräftige Versuch ist ein vorwärts arbeitender Quellenprozess am Anfangsort 0. Bei jeder Präparation sind die beiden Zustände und eine mögliche Zufallsverteilung vor Kenntnis der Ausgänge festzulegen. Eine Änderung am Rand darf durch einen expliziten neuen Freiheitsgrad bilanziert werden. Dessen Anfangszustand, Reaktion und Energiebeitrag müssen im selben Modell erscheinen.

1. Die normale Präparation, den neutralen Kontrollfall und die vertauschte Eingabe vorab festlegen. Den Test mit derselben Präparation in beiden Fortsetzungen durchführen.
2. An jeder Geburt die alten Zeitgleichungen einschliesslich der beiden Quellenreaktionen auswerten. Alte Felder nur dann verändern, wenn diese Rückwirkung ausdrücklich Teil der untersuchten Regel ist.
3. Getrennt berichten, ob der Betrag entsteht, ob eine Orientierung relativ zu einer unabhängigen Marke vorhersagbar ist und ob der Zustand alle Bilanzen erfüllt. Sämtliche erfolglosen und offenen Versuche aufzählen.

Die bekannte Schranke $Q''<-4\,194\,270$ ist eine notwendige Bedingung **an mindestens einer Stelle** für einen asymmetrischen Zustand mit zweimal stetig differenzierbaren, identischen, getrennten Einzelantworten und den [Annahmen aus #578](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/578). Sie folgt aus dem Mittelwertsatz mit $K\ge2^{21}$, $L_->-17$ und $0<w<1$. Ein gemeinsamer Vergleich beider Uhren ist eine andere Modellklasse. Der Lean-Entwurf enthält diese analytische Schranke nicht.

### Fachquellen und Reproduktion

- [Roy, Sinha und Surya](https://arxiv.org/pdf/1212.0631), Gleichungen 11–12, erläutern die Kettenzählung für die Dimensionsdiagnostik. [Machet und Wang](https://arxiv.org/pdf/2007.13192), Gleichungen 1.4–1.5, behandeln die BDG-Wirkung. [Buck et al.](https://arxiv.org/pdf/1502.05388) untersuchen Randbeiträge.
- [Rideout und Sorkin](https://arxiv.org/pdf/gr-qc/9904062) behandeln Wachstumswege und Vielfachheiten. [Sorkin](https://arxiv.org/abs/gr-qc/9401003) führt das Quantenmass ein. [Rosenthal et al.](https://arxiv.org/abs/1910.13316) untersuchen Sprungketten und Verweilzeiten.
- Im Prüfpaket liegen die Originalstudie #579, Programme, Zahlen, Einzelzeugnisse, die ausführliche Herleitung für den 2D-Versuch und beide Beweisentwürfe. Der Offline-Aufruf «python3 -IBS verify.py» prüft den Kern. Die Option «--extra» wiederholt zusätzlich die bereits lokal ausgeführten Bibliotheks-, Algebra- und C++-Proben.
