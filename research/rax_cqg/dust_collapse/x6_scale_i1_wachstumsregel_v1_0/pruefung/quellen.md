# I1.6 · Welche Quellenangaben müssen vor 16 vorliegen?

Die [Paarregel](abschluss.md) legt für $s=-1$ die N25-Grundform und für $s=+1$ die N26-Ergänzung $\{11,13\}$ fest. Damit ist die Endwahl bei bekanntem Schalterergebnis geklärt. Die Angaben zur Präparation bleiben wichtig. In U liefert Ereignis 2 bei allen $D$ dieselben beiden Impulse je Zweig. Trotzdem unterscheiden sich die stationären Gewichte an den beiden Rändern des U-Intervalls um weit mehr als die erlaubten Fehler.

## 1. Bedingter Informationsbedarf der Paarregel

Seien $x=w_{16}$ und $y=w_{19}$. Gefordert sind die beiden strikten absoluten Fehlergrenzen $e_x=2{,}2\cdot10^{-9}$ und $e_y=5{,}3\cdot10^{-11}$. Sender und Empfänger kennen Modus, $s$, den Modellvertrag und die Paarregel. In jeder Spalte variiert **nur die betreffende Grösse**. Die beiden übrigen sind fest und beiden Seiten bekannt. Gesucht wird die kleinste Zahl unterscheidbarer Nachrichten an den Empfänger vor 16. Eine Nachricht mit nur einem möglichen Wert kostet null Bit.

| Modus | Ende | D mit bekanntem Impuls $P_{15}$ | a | W als unabhängige Einstellung |
| --- | --- | ---: | ---: | ---: |
| L | N25 Grundform | 1 | 9 | 15 |
| L | N26 mit 11 und 13 | 1 | 10 | 15 |
| B | N25 Grundform | 1 | 9 | 14 |
| B | N26 mit 11 und 13 | 1 | 10 | 14 |
| U | N25 Grundform | 519 | 9 | 15 |
| U | N26 mit 11 und 13 | 523 | 10 | 15 |

Bei fester Codelänge entsprechen 519 oder 523 Nachrichten zehn Bit. Für $a$ und für eine frei einstellbare Grösse $W$ sind es je vier Bit. Diese Einzelaufwände dürfen nicht einfach zu einem Ergebnis für mehrere gleichzeitig unbekannte Grössen addiert werden.

- **Präparation.** In L und B ist $P_{15}=\mu(D)-s\delta(D)$ bei bekanntem $s$ affin mit von null verschiedener Steigung. Der exakte Impuls identifiziert $D$. Wer beide Impulse erhält, kann auch die Mitte $(J_2+P_{15})/2$ verwenden. In U sind $J_0,J_1,J_2,P_{15}$, die Reserve und beide Auslesen von $W$ aus I1.4 bei festem $s$ unabhängig von $D$. Die Bedingung eines exakten reellen Impulses stellt selbst eine Informationsannahme dar.
- **Zusatzimpuls.** In allen drei Modi tritt $a$ in der Vorbereitung bei 17, 20 und 22 auf. Die Schalterdaten enthalten ihn nicht. Wegen $p_{15}=0$ und $\sum_i p_i=0$ ist auch $t_{15}$ unverändert. Die drei anderen Quellen liegen ausserhalb der Vergangenheit von 16.
- **Einstellung.** Die letzte Spalte setzt eine weitere, unabhängig einstellbare Grösse $2048{,}99\le W\le2049{,}01$ voraus. Beim bekannten festen Gesetz $W=2049$ entfällt diese Nachricht. Gleiches gilt, falls die Auslese samt allen Eingaben bereits bekannt ist. Eine erst bei 3 frei getroffene Wahl steht dem Ort 16 ohne zusätzliches Modell der Informationsübertragung nicht zur Verfügung.

Die Rechnung verwendet $D=10^6d$ in den geschlossenen I1.5-Intervallen, $|a|\le1{,}5\cdot10^{-9}$, $K=2S$ und $w_T=2^{-20}$. Es gelten die Quellen und Kopplungen aus [I1.5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/README.md). Die Zeichen $D$ und $d$ bezeichnen dieselbe Präparation in verschiedenen Skalen. Ableitungen und Intervalllängen unten verwenden $d$.

### Nachweis der exakten Nachrichtenanzahlen

Die [Fixpunktprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/differenzen.md) schliesst für jeden Modus und jeden festen Zweig eine zulässige Lösung ein. Der [Sekantensatz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/sekanten.md) sichert globale Eindeutigkeit. Für die jeweilige unbekannte Grösse $p$ liefert die Differentiation der zentrierten Fixpunktgleichung $v=\Phi(v,p)$

$$
(I-\Phi_v) v_p=\Phi_p.
$$

Die Funktion `spalte` aus [I1.4](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_vorbereich_v1_0/pruefung/nachweis.py) schliesst diese Tangente mit rationalen Fehlerschranken ein. Bei $p=d$ kommt die Steigung des affinen Ursprungs hinzu. Die Ableitungen von $x,y$ nach $a,W$ sind positiv. In U sind beide Ableitungen nach $d$ negativ. Sei $m_i\le|\partial_p i|\le M_i$ für $i=x,y$, und sei $L_p$ die Intervalllänge. Für jede in der Tabelle genannte Zahl $k>1$ prüft das Programm

$$
L_p m_i>2(k-1)e_i\quad\text{für mindestens eine Koordinate},\qquad
L_p M_i<2k e_i\quad\text{für beide Koordinaten}.
$$

Die erste Ungleichung schliesst $k-1$ Nachrichten aus. Das Bild einer stetigen monotonen Koordinate ist ein Intervall, und jede feste Schätzung deckt davon höchstens die Länge $2e_i$ ab. Umgekehrt genügen $k$ gleich breite Eingangsintervalle und die jeweilige Antwort am Mittelpunkt. Die Bestimmung dieser Antwort setzt ein verfügbares stationäres Lösungsverfahren voraus. Für **exakte** Ausgaben kann bei jeder der stetig und streng monoton wirkenden unbekannten Grössen keine endliche Zahl von Nachrichten genügen.

## 2. Könnte ein anderes Ende die fehlende Angabe ausgleichen?

Wir lockern hier lediglich die Wahl der Endverknüpfung. Wie in I1.5 bleiben alle alten Relationen und sämtliche Kopplungen aus dem Ideal bis 19 erhalten. In N25 ist allein die Grundform zulässig. In N26 können höchstens die vier Varianten Grundform, 11, 11 und 13 gemeinsam oder 13 allein auftreten. Die Wahl darf an den beiden verglichenen Parameterrändern verschieden sein. Die anderen Parameter bleiben gleich.

Relativ zur Paarregel liegen die möglichen Änderungen nach den [geprüften Differenzintervallen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/vergleich.py) in Einheiten $10^{-9}$ für $x$ zwischen $-1{,}67$ und $7{,}77$, für $y$ zwischen $-0{,}038$ und $0{,}090$. Die grösstmögliche Verringerung des Randabstands ist durch die jeweilige **Breite** dieser Intervalle begrenzt. Von $L_p m_i$ kann man somit für N26 höchstens $9{,}44\cdot10^{-9}$ beziehungsweise $1{,}28\cdot10^{-10}$ abziehen. Für N25 entfällt der Abzug. Daraus folgen gemeinsame strikte Untergrenzen.

| Einzige veränderte Grösse | Bereich | Abstand in x grösser als | Abstand in y grösser als |
| --- | --- | ---: | ---: |
| D | U von 1940,9995 bis 1941,002 | $2{,}22\cdot10^{-6}$ | $5{,}49\cdot10^{-8}$ |
| a | L, B, U von $-1{,}5\cdot10^{-9}$ bis $+1{,}5\cdot10^{-9}$ | $3{,}0\cdot10^{-8}$ | $5{,}4\cdot10^{-10}$ |
| W | L, B, U von 2048,99 bis 2049,01 | $4{,}85\cdot10^{-8}$ | $1{,}30\cdot10^{-9}$ |

Alle Abstände übersteigen die doppelte Toleranz der jeweiligen Koordinate. Eine einzige unveränderte Prognose scheitert bereits bei 16. Für 19 ist zu beachten, dass 16 selbst in seiner Vergangenheit liegt. Aus den Zahlen folgt keine Behauptung gleicher Eingaben an 19 nach Auslesen des wahren Gewichts bei 16.

## 3. Getrennter Versuch mit steuerbarem Ende in N26

**Dieser Versuch ändert die Paarregel.** Nur in diesem Abschnitt kennt ein Sender den genauen Wert von $D$ in U und darf gemeinsam die Endvariante und die Nachricht bestimmen. Der Empfänger kennt $a,W,s$ und die Regel des Senders. Er erhält vor 16 nur die Nachricht. Die vereinbarte Endwahl muss später tatsächlich ausgeführt werden können. Wir zählen hier ausschliesslich die Nachrichten an den Gewichtsempfänger. Die Weitergabe der Endwahl an das Endereignis ist eine eigene Aufgabe.

Für die zwei Fehlergrenzen sind mindestens 367 und höchstens 389 Nachrichten erforderlich. Die **minimale feste Codelänge ist damit neun Bit**. Die genaue minimale Anzahl der Nachrichten in diesem Zusatzversuch ist offen.

### Untere Schranke

Wir rechnen in Milliardsteln und setzen $z=10^9(d-d_{\min})\in[0,2{,}5]$, $X=10^9x$, $Y=10^9y$. Die Ableitungen von $X,Y$ nach $z$ entsprechen den ursprünglichen Ableitungen nach $d$. Für die Grundform erhält man

$$
899<-X_0'<899{,}014,\qquad 22{,}1477<-Y_0'<22{,}1481.
$$

Die erneute Differenzprüfung über das gesamte U-Intervall liefert folgende offene Grenzen gegenüber der Grundform.

| Zusatz | $X-X_0$ | $Y-Y_0$ |
| --- | ---: | ---: |
| 11 | (0,5974 bis 0,6095) | (0,02307 bis 0,02338) |
| 11 und 13 | (1,63054 bis 1,66164) | (0,036668 bis 0,037438) |
| 13 | (9,06024 bis 9,06037) | (0,118963 bis 0,118967) |

Für jede einzelne Nachricht betrachte alle $z$, deren gewähltes Ende zur gemeinsamen Schätzung passt. Teile sie in Gruppe A mit Grundform, 11 oder 11 und 13 und Gruppe B nur mit 13. Beide Gruppen dürfen beliebig unzusammenhängend sein. Ihre Intervallhüllen überdecken sie. Fehlende Zulässigkeit von 11 kann die Menge nur verkleinern.

Wenn beide Gruppen vorkommen, liegen alle Punkte der Gruppe B rechts von allen Punkten der Gruppe A. Denn die stets grössere Verschiebung in $X$ übersteigt den erlaubten Paarabstand $4{,}4$. Damit die Grundform genügend abfällt, muss zwischen beiden Gruppen eine Lücke von mindestens

$$
g=\frac{9{,}06024-1{,}66164-4{,}4}{899{,}014}>0
$$

liegen. Andererseits begrenzt die $Y$-Koordinate die Spannweite von der linken bis zur rechten Aussengrenze auf $(0{,}106+0{,}118967)/22{,}1477$. Von dieser Strecke ist die Lücke abzuziehen. Wenn nur Gruppe A vorkommt, beträgt die obere Längenschranke $(0{,}106+0{,}037438)/22{,}1477$. Für Gruppe B allein ist sie $(0{,}106+0{,}118967-0{,}118963)/22{,}1477$. Selbst 366-mal das Maximum dieser drei Schranken ist kleiner als $2{,}5$. Die zugehörigen Intervalle können den gesamten Bereich also nicht überdecken.

Auch im Zusatzversuch scheitert eine exakte Lösung mit endlich vielen Nachrichten. Bei festem $a,W$ fällt $X$ in jedem der vier algebraischen Äste strikt mit $z$. Ein einziger exakter Schätzwert kann somit höchstens vier Eingaben treffen.

### Obere Schranke

Teile das Intervall in 389 gleich breite Zellen. Der Sender teilt die Zellnummer mit. In der ersten Hälfte einer Zelle gilt die Grundform, in der zweiten Hälfte die Ergänzung um 11 und 13. Beide sind in U durchgehend zulässig. Die Zellen und die Hälften dürfen an ihren Berührungspunkten eindeutig einer Seite zugeordnet werden.

Der Empfänger nimmt den Grundwert am Zellmittelpunkt und addiert in den obigen Einheiten den konstanten Vektor $(1{,}63054,0{,}036668)/2$. Für jede Koordinate sei $M$ die obere Ableitungsgrenze und $[l,h]$ das Verschiebungsintervall der Ergänzung. In der ersten Hälfte liegt die Änderung gegenüber dem Grundwert am Mittelpunkt zwischen null und $M\cdot2{,}5/(2\cdot389)$. In der zweiten liegt sie zwischen $l-M\cdot2{,}5/(2\cdot389)$ und $h$. Nach Abzug von $l/2$ ist der absolute Fehler höchstens

$$
\max\left( l/2,\ M\cdot2{,}5/(2\cdot389)-l/2,\ h-l/2\right).
$$

Die rationale Prüfung ergibt strikt weniger als $2{,}2$ für $X$ und $0{,}053$ für $Y$. Die zusätzliche Entscheidungsfreiheit reduziert also die benötigte feste Codelänge an diesem Empfänger um ein Bit. Sie liefert keine eigenständige Dynamik für die Entstehung der Gewichte.

## Nachrechnung

Mit Python 3.12 und Standardbibliothek im entpackten Verzeichnis ausführen.

~~~sh
python3 -IBS quellen.py
~~~

Der Prüfer berechnet die Ableitungen der sechs Hauptfälle und die drei speziellen Zusatzdifferenzen in U neu. Für die Klassifikation der zulässigen Enden und die allgemeinen Differenzschranken in Abschnitt 2 wird I1.5 verwendet. Deren vollständiger Nachweis lässt sich im Unterverzeichnis `ref` mit `python3 -IBS verify.py` wiederholen.
