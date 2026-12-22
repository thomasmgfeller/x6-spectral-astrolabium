# I1.11 · Ein mechanischer Teiler für den offenen Rand

## 1. Was aus S1 folgt

Wir betrachten den Staubsektor der [Arbeitswirkung S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) in der offenen Variante A. Es gelten die sechs Eingabequader und die Endklasse aus [I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/kausal.md). Die Einzelregel I1.6 bleibt fest. Der frühe Schalter s gehört zum gegebenen Eingang $q=(m,D,a,s,W)$. Erst die spätere Bedienung E entscheidet über einen oder zwei Ausgänge. Bei zwei Ausgängen sind ihre beiden Vorgängermengen A und B beliebige Ideale des Stamms ohne Einzelende, ihre Gewichte $w_*/2$, ihre Uhren frei innerhalb der strikten Ordnung. Dabei ist $w_*=2^{-20}$. Die Bezeichnungen N25 und N26 gelten jeweils vor Teilung. Keine Enduhr wird frei variiert mit der Forderung, ihre Ableitung sei null.

Für ein mögliches Ende j mit Vorgängermenge P und Zeit t gilt
$$
c_i(P)=\begin{cases}
 b(\#\{k\in P:i\prec k\}) & i\in P,\\
 0 & i\notin P,
\end{cases}
\qquad b(0,1,2,3)=(1,-9,16,-8),\quad b(k\ge4)=0.
$$
Keine der sechs Sonderkopplungen betrifft einen Ausgang. Der Randterm und sein konjugierter Impuls in dimensionslosen Grössen sind
$$
 I_j=-\frac{w_j}{2}\left[19+\sum_i c_i(P)(t-t_i)^2\right],
 \qquad \Pi_j=\partial_t I_j=-w_j\sum_i c_i(P)(t-t_i).
$$
Bei festgehaltener Topologie, Gewichten und Endzeit ergibt die virtuelle Änderung $t_i\mapsto t_i+\epsilon v_i$ die Antwort
$$
 D_v \Pi_j=w_j\,a_P\cdot v,\qquad a_P=(c_i(P))_{i\in L}.
$$
Wir benutzen auf dem Stamm die Achsen $L=\{4,5,6,7,11,12,13,14,16,18,21,23\}$ und in N26 zusätzlich 24. Weder die Uhr bei 3 noch ein Feld bei 19 wird dazu variiert. Der Term ist linear, der Vergleich gilt auch bei verschiedenen unbekannten Grundwerten der Stammuhren. Eine solche Einspannung testet die Kopplung vor einer erneuten stationären Lösung. S1 gestattet die Ableitung. Ob sich diese Variationen an einem realen System unabhängig anregen lassen, bleibt offen.

## 2. Satz über einen einzigen Eingang

Sei Z das ursprüngliche Ideal der Einzelregel und $x=a_Z$. Die Zusatzannahme betrifft den Aufbau des Verteilers. Er empfängt für die Kalibrierung ausschliesslich den einen veränderlichen Impuls $\Pi_Z$ der Einzelregel. Hilfszustände, Endzeiten und Stellgrösse bleiben bei der Probe fest. Es gibt keinen zweiten veränderlichen Messweg vom Stamm. Beide Ausgangsimpulse reagieren differenzierbar und mit nichtverschwindender Steigung. Die Ausgangsantworten müssen zu den S1-Kopplungen der jeweils tatsächlich angebundenen Enden passen. Die ursprüngliche Schnittstelle wird vor der Aufteilung ausgewertet. Sie ist kein zusätzlich eingesetzter Ort in der Ordnung.

**Folgerung.** Für jeden exakten stationären Verlauf gilt $A=B=Z$, der gesamte Stamm ist der Einzelstamm, insbesondere $t_3=t_3^*$ und $w_{19}=w_{19}^*$. Die mittlere Endzeit ist $T^*$. Dieser Satz setzt weder die zu erhaltenden Werte noch ihre Aufzeichnungen ein.

**Beweis.** Aus der Kettenregel folgt für jedes erreichbare Ende P und für alle Richtungen v
$$
 w_P a_P\cdot v=g_P w_* x\cdot v,\qquad g_P\ne0.
$$
Demnach muss $a_P$ ungleich null und parallel zu x sein. Die Verstärkung darf vom Arbeitspunkt abhängen. Die Aussage wäre falsch für eine weitere, mit v veränderliche Quelle. Wir prüfen alle Ideale. In topologischer Folge wird jedes schon erzeugte Ideal um den aktuellen Ort ergänzt, falls es sämtliche Vorgänger enthält. Weglassen bleibt immer möglich. Induktion über die Folge liefert alle Ideale genau einmal. Die Gram-Determinante
$$
 D_P=\|x\|^2\|a_P\|^2-(x\cdot a_P)^2
     =\sum_{i<j}(x_i a_{P,j}-x_j a_{P,i})^2
$$
verschwindet für die gesuchten Spalten. [antwortkanal.py](antwortkanal.py) bildet die Intervalle neu und prüft beide Darstellungen ganzzahlig.

| Stamm | Ideale | Antwort null | $D_P>0$ | $D_P=0$ mit Antwort | Eltern des Treffers |
|---|---:|---:|---:|---:|---|
| N25 | 452 | 30 | 421 | 1 | 23 |
| N26 | 488 | 30 | 457 | 1 | 11, 13, 23, 24 |

In beiden Zeilen ist der Treffer Z. Der geometrische Teil ist bei fester Ordnung feldunabhängig. Für jedes i addieren sich die zwei Endbeiträge zu $w_*c_i(Z)((t_A+t_B)/2-t_i)$. Die mittlere Zeit ist weiterhin strikt später als alle Vorgänger. Nach Verschmelzen gilt das gesamte System der Einzelregel einschliesslich der offenen Randbedingungen. Die Eindeutigkeit der zulässigen Lösung aus I1.5/I1.6 liefert die Behauptung. Für die Umkehrung genügt die Konstruktion in Abschnitt 4. Dieser Beweis benutzt die Eindeutigkeit des Einzelmodells. Er braucht keine Feldbindung aus I1.9 und keine Verteilungsannahme aus I1.10.

**Fehlergrenze der Richtungsprüfung.** Bei unbekannter Verstärkung ist der kleinste relative quadratische Anpassungsfehler $\min_g\|a_P-gx\|^2/\|a_P\|^2=D_P/(\|x\|^2\|a_P\|^2)$. Unter den falschen, nicht stummen Spalten ist das Minimum in N25 genau $21189/126814$ bei Eltern 18 und 23, in N26 genau $1/325$ bei 11, 13, 18, 23, 24. Eine zertifizierte Obergrenze strikt darunter schliesst alle solchen Alternativen aus. Eine Untergrenze gegen Stummheit ist gesondert nötig. Diese Schranken gelten für die spezifizierten Achsen und Normen. Sie sind keine Fehlergrenzen für eine reale Uhr.

## 3. Ein mechanischer Grund für die gemeinsame Antwort

Ein unabhängiges klassisches Randgerät trägt zwei kanonische Paare. Wir wählen als Gerätekoordinaten $Q=\sqrt w\,t$, $P=\Pi/\sqrt w$. Bei festem w erhält diese Skalierung die Form $\Pi\,dt=P\,dQ$. Die Buchstaben Q und P bezeichnen in diesem Abschnitt Koordinate und Impuls. Die Verwendung eines frei beweglichen Apparats ist eine Erweiterung. Das Staubmodell kennt am offenen Rand lediglich die Ableitung der Wirkung.

Mit der Gerätezeit $\tau$ sei
$$
 H_e=\omega H_0+e\frac{\omega}{8}J,\qquad
 H_0=\tfrac12\sum_{i=1}^2(Q_i^2+P_i^2),\quad
 J=Q_1P_2-Q_2P_1,\qquad e\in\{0,1\},\quad \omega>0.
$$
Es gilt $|J|\le H_0$. Daher ist $H_e\ge 7\omega H_0/8$. Die Oszillatorbewegung und die gemeinsame Drehung beider Moden kommutieren. Nach $\tau=2\pi/\omega$ ist die erste Bewegung eine volle Periode. Bei e = 0 bleibt die Eingabe stehen und der zweite Modus im Gerät. Bei e = 1 drehen sich jeweils die beiden Q und die beiden P mit
$$
 R=\frac{1}{\sqrt 2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}.
$$
Die Abbildung ist orthogonal und symplektisch. Ein einziger veränderlicher Eingangsimpuls liefert zwei gleiche Antworten mit Faktor $1/\sqrt2$ in den Gerätevariablen. In den unskalierten Randimpulsen beträgt der Faktor $1/2$. Damit liegt der Fall des Satzes vor. Ein mechanischer Kanal lässt sich so an die S1-Randdaten anschliessen. Eine dynamische Erzeugung des Apparats oder der Übergänge zwischen verschiedenen Ordnungen aus der Wirkung ist damit nicht gezeigt.

### Eine gemeinsame Anregung genügt im verlustfreien Versuch

Bei $\delta Q=0$ und variationsfestem zweiten Modus bleibt die quadratische Grösse $H_0(\delta Q,\delta P)$ erhalten. Es geht um die Energie der kleinen Antwort. Die rohe Differenz zweier Energien enthält zusätzlich lineare Kreuzterme. Definiere $U=\{4,5,6,11,13,18\}$, $v_i=1$ auf U und sonst null, $r_P=\sum_{i\in U}c_i(P)$. Im Idealfall reicht die einzige Bedingung
$$
 \eta=\frac{r_A^2+r_B^2}{2 r_Z^2}=1.
$$
Diese Bedingung kann unabhängig von der stärkeren Vorgabe einzelner Verstärkungen getestet werden. Die Gewichte sind über die Skalierung berücksichtigt. Der Test der Gesamtantwort über alle ungeordneten Paare mit Wiederholung ergibt

| Stamm | $r_Z$ | Paare | Treffer | Kleinster positiver Wert von $\lvert\eta-1\rvert$ |
|---|---:|---:|---:|---:|
| N25 | −27 | 102 378 | 1 | 53/1458 |
| N26 | −6 | 119 316 | 1 | 1/72 |

Der Treffer ist jeweils $(Z,Z)$. Die Abstände betreffen den gesamten kombinatorischen Suchraum, einschliesslich stationär unmöglicher Paare. Mit gemessenem Wert $\hat\eta$ und sicherem Gesamtfehler b genügt $|\hat\eta-1|+b$ strikt kleiner als der jeweilige Abstand. Bei einer blossen Forderung $\eta\le1$ gibt es weitere kombinatorische Treffer. Der Quotient einer Mischung vieler Ordnungen ist kein Einzelfalltest.

U wurde nach Auswertung der Ordnungen ausgewählt. Die Prüfung ist ein entworfener Kalibrierversuch. In der begrenzten Klasse gleich starker Ein/Aus-Anregungen aus 4, 5, 6, 7, 11, 12, 13, 14, 16, 18, 21 mit identischer Wahl für beide Stämme und gleicher Behandlung von 4 und 5 wurden alle 722 Möglichkeiten mit höchstens sechs Orten geprüft. Erst bei sechs gelingt es. Auch 4, 5, 11, 13, 18, 21 funktioniert. Dies beansprucht keine globale Minimalität. Die nicht beteiligten festen Uhren und der Ort 3 werden bei diesem Versuch nicht gebraucht. Ort 18 liegt ausserhalb der Referenzvergangenheit. Ein Signal dort testet gerade einen möglichen zusätzlichen Anschluss.

### Vier Uhren bei verschiedenen Anregungen

[vier.py](vier.py) erlaubt ungleiche Amplituden. Uhren 6, 11, 13 und 18 erhalten Verschiebungen im Verhältnis $(1,6,4,4)$, alle übrigen null. Ersetze $r_P$ oben durch $c_6+6c_{11}+4c_{13}+4c_{18}$. Die Referenzspalten auf diesen Achsen sind $(-9,0,0,0)$ und $(-8,1,1,0)$.

| Stamm | $r_Z$ | $2r_Z^2$ | Einzige Lösung für $\eta=1$ | Abstand zur nächsten Alternative |
|---|---:|---:|---|---:|
| N25 | −9 | 162 | beide Male 23 | 5/162 |
| N26 | 2 | 8 | beide Male 11, 13, 23, 24 | 1/8 |

Für die stationär zugelassenen N26-Beispiele [V0 und V1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/zeugen.md) sind die Paare der Antworten $(-62,60)$ und $(-50,60)$. Daraus folgt $\eta=930{,}5$ bzw. $762{,}5$. Beide widersprechen dem verlustfreien Test klar. Der Test wurde anhand der bekannten Modellordnungen entworfen. Unter den 1 296 positiven ganzzahligen Mustern von 1 bis 6 **auf genau diesen vier Achsen** maximiert dieses Muster eindeutig den kleineren der beiden relativen Abstände. Das gilt bei exakten Richtungen ohne eine Unsicherheit der Verstärkungen.

**Untergrenze.** Über alle Ideale und alle gemeinsamen, vorab festgelegten Teilmengen der Indizes 0 bis 23 scheitert jede Wahl von höchstens drei Uhren. Der Prüfer findet in jedem der $1+24+276+2024=2325$ Fälle mindestens einen Stamm mit einem fremden Ideal, dessen Spalte an sämtlichen gewählten Stellen mit Z übereinstimmt. Zwei Kopien dieses Ideals antworten auf jede dort getragene Anregung wie die Referenz. Das gilt auch für mehrere solche Versuche. Vier ist folglich minimal für diese gemeinsame Aufgabe. Die Aussage schränkt weder Verfahren mit je Stamm verschiedenen Achsen noch eine vorangehende Auswahl bereits stationär zugelassener Ordnungen ein.

## 4. Existenz, freie Einstellung und Normierung

Sei $C=\sum_i c_i(Z)$, also −27 oder −4, und T die Einzeluhr. Am Gerät werden
$$
 (Q_1,P_1)=(\sqrt{w_*}T,\Pi_Z/\sqrt{w_*}),\quad
 (Q_2,P_2)=(\sqrt{w_*}u,-C\sqrt{w_*}u)
$$
vorbereitet. Die zweite Eingabe reagiert nicht auf die Probeanregung. Bei $u=0$ ist sie leer. Für ungleiche Zeiten ist sie ausdrücklich präpariert. Nach der Drehung ergibt die Rückrechnung $t_A=T-u$, $t_B=T+u$ und
$$
 \Pi_A=(\Pi_Z+w_* C u)/2,\qquad
 \Pi_B=(\Pi_Z-w_* C u)/2.
$$
Dies sind exakt die beiden S1-Ableitungen mit den vom Antworttest erzwungenen Eltern. Die relative Komponente ist die Ableitung des Terms $-w_* C u^2/2$ nach u, mit entsprechender Skalierung. Der [Geometriezuwachs](mass/endmass.md) hängt bei festen Ordnungen von keinem Feld ab. Wir gleichen die Randdaten ab und fügen den Impuls nicht als zweite Kraft zur S1-Wirkung hinzu. Eine mikroskopische Realisierung müsste diesen Abgleich dynamisch und energetisch leisten.

Alle $|u|\le1$ sind für jede Referenzlösung möglich. Die rationalen Zeitintervalle aus I1.8 geben für T minus die grösste Vorgängeruhr mehr als 1,9. Der neue Abstand ist also grösser als 0,9. [teiler.py](teiler.py) prüft die Intervalle, die Drehung und für 168 Eingaben die Reste eines ungeteilten und fünf Varianten der Teilung bei $u=-1,-1/128,0,1/128,1$. Es gelten die zertifizierten Polynomfehler der Vorstufen. Die 34 272 Rechnungen vergleichen rationale Reste, nicht exakte reelle Nullstellen. Der Schluss über die reellen Lösungen folgt aus der Identität und der Einzelreferenz.

**Kausaler Ort.** [Die Ordnung](orte/schalterorte.md) erlaubt 23 und in N26 auch 24 als Träger einer späten Stellgrösse. Die Meldung braucht keine Werte von 3 oder 19. In N26 können symmetrisch zwei Bits über ihre Parität ausgewertet werden. Ein steuerbares Bit bei ruhendem zweitem reicht. Die Bedienung erfolgt erst nach den frühen Aufzeichnungen. Ein externer Schalter wählt die Kopplung im Hamiltonian. Die Richtung der Zeit im Gerät sowie die Freiheit, den Schalter unabhängig von der Vorbereitung zu setzen, werden physikalisch vorausgesetzt. Ein steuerbarer Anschluss folgt nicht aus der Lage der Ereignisse. Der [Zeiger](leser/leser.md) ist eine ergänzende Kontrolle. Seine Kalibrierung und seine Speicherbedingungen sind im Beweis über die Endantwort entbehrlich.

**Kein Aussortieren.** Beim festen q liegt die frühe Referenz fest. Zusätzliche unveränderliche Speicherinhalte dürfen mitgeführt werden. Für jeden so erzeugten Zustand x sei $\rho_x$ ein beliebiges Wahrscheinlichkeitsmass auf $[-1,1]$. Für e = 0 bleibt der zweite Modus im Gerät, für e = 1 erzeugt er die Differenz der Uhren. Der Fluss und das Auslesen aller Ausgänge ergeben eine überall definierte Abbildung $F_e(x,u)$. Aus der expliziten Existenz für jedes u folgt
$$
 K_e(x,B)=\int_{-1}^1 1_B(F_e(x,u))\,\rho_x(du), \qquad K_e(x,\Omega)=1.
$$
Die Normierung gilt auch für deterministische Vorbereitung. Sie beruht auf der vollständigen Abbildung eines normierten Eingangs ohne Nachauswahl. Volumenerhaltung allein würde bei einer nachträglichen Schranke oder Umgewichtung nicht ausreichen. Das Gerät arbeitet auf der vorbereiteten Menge, nicht auf beliebigen, mit der Einzelregel unverträglichen Vorzuständen. Der [Gegenversuch](mass/endmass.md) zeigt den Unterschied zur global normierten Auswahl zwischen zwei vollständigen Ordnungen.

## 5. Was offen bleibt

Die reinen S1-Daten bestimmen weder ein Gesetz für die Wahl der Ordnung noch eine isolierte mechanische Schnittstelle oder ein statistisches Experiment. Die exakten Zeugen in I1.10 und die zwei symmetrischen Familien belegen diese Lücke im betrachteten stationären Modell. Das neue Gerät erklärt, warum ein **nachgeschalteter** einzelner Eingang im kalibrierten Modell die Erhaltung garantiert. Es liefert keine physikalische Auswahl der I1.6-Paarregel, keinen Energieerhaltungssatz für das Universum, keine Messung und keine freie Entscheidung aus der Wirkung.

Eine schärfere nächste Prüfung wäre die Ableitung des Eingangs aus der X6-Umgebung. Man müsste eine lokale Randwirkung einschliesslich der Schalterarbeit angeben, die Hilfsvariablen eliminieren und die Antwort auf Variationen bestimmen, ohne vorher ihre Dimension festzulegen. Eine zweite unabhängige Antwort widerlegt die einfache Geräterealisierung. Das wäre kein Beweis gegen die Erhaltung durch andere Mechanismen.

Zur allgemeinen Mechanik des Zusatzmodells siehe D. Tong, [Classical Dynamics, Kapitel 4](https://davidtong.org/teaching/classical-dynamics/dynhtml/S4). Die Kopplung, Auswahl der Anregungen und Rechnungen für N25/N26 sind Gegenstand dieses Tests.
