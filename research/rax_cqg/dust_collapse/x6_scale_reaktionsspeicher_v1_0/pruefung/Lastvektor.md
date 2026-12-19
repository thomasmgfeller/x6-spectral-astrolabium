# Lastvektor eines direkten Nachfolgers von 18

## Welche Vergangenheit gemeint ist

Genau ein gewöhnlicher Ort $z$ kommt hinzu, mit alter Vergangenheit $S=J^-[18]$ und 18 als einzigem direkten Vorgänger. Die Annahme über $S$ ist stärker als die blosse Existenz des Links von 18 nach $z$. In beiden Archiven ist $S=\{0,1,2,15,16,17,18,20\}$. Alle alten Rollen und Kopplungen bleiben erhalten.

Es gelten $T=t_z$, $0<w=w_z<1$ und die Fortsetzung aus der Kompensationsprüfung. Die zusätzliche dimensionslose Feldwirkung und ihre Zeitableitungen sind

$$
I_+=-\frac{w}{2}F,\quad F=19+\sum_{i\in S}b_i(T-t_i)^2,\qquad
g_i=\frac{1}{w}\partial_{t_i}I_+=b_i(T-t_i),\quad
g_z=\frac{1}{w}\partial_TI_+=-\sum_{i\in S}g_i.
$$

Dabei ist $b_i=\beta(|S\cap\mathrm{Fut}(i)|)$ mit $\beta=(1,-9,16,-8,0,\ldots)$. Der normierte Vektor $g$ bezeichnet die zusätzliche **Last**. Eine vollständige Gegenlast hat das entgegengesetzte Vorzeichen. Die alten Gewichts- und Impulsableitungen ändern sich um null. Die neue Gewichtsableitung ist $-F/2$. Die folgende Auswertung setzt $F=0$. Diese Gleichung alleine stellt noch keine stationäre Lösung dar.

| Zeitort | $b_i$ | $g_i$ gerundet | Alte Rolle oder Ziel |
|---|---:|---:|---|
| 2 | $-8$ | $-25{,}41756538$ | Offener alter Anfangsrand |
| 15 | $16$ | $34{,}83513076$ | Quelle |
| 16 | $-9$ | $-10{,}59256351$ | Innerer Ort |
| 17 | $-9$ | $-2{,}71989838$ | Quelle |
| 18 | $1$ | $0{,}15678764$ | Leser |
| 20 | $-9$ | $-2{,}71989838$ | Quelle |
| $z$ | | $6{,}45800726$ | Neuer Ort |

An 0 und 1 verschwinden die Koeffizienten wegen sieben beziehungsweise vier Zwischenorten. Alle anderen alten Zeiten gehören nicht zu $S$ und erhalten ebenfalls null. Trotz gleicher gerundeter Zahlen gilt exakt $g_{17}-g_{20}=9(t_{17}-t_{20})$. Im alten Problem ist eine Reaktionsänderung an 2 zulässig. Die fünf betroffenen alten Pflichtzeiten und die freie Zielzeit müssen dagegen einzeln ausgeglichen werden. Für ein ausschliesslich paarweises internes System mit Gesamtsumme null ergibt sich der Ausgleich an 2 automatisch aus den übrigen sechs.

## Einschluss für 52 Zustände

Die 22 Zeitboxen aus Zeugen.json haben Radius $10^{-64}$, die 30 zulässigen aus Zentren_neu.json Radius $10^{-58}$. Für die Negativkontrolle 26_8.45_4_+1 prüft das Programm das falsche Vorzeichen von $w_6$ und lässt diese Box weg. Die frühere Zertifizierung der alten Lösungen ist Voraussetzung. Die Eingangsdateien sind über SHA-256 gebunden.

Mit $u=T-t_{18}$ und $m_i=t_{18}-t_i$ gilt

$$
F=-18u^2+2Bu+C,\qquad B=\sum b_i m_i,\qquad C=19+\sum b_i m_i^2.
$$

In jeder Box sind $B<0$, $C>0$ und $F(1)<0$, wobei das Argument hier $u$ bezeichnet. Die eindeutige positive Wurzel ist $u=(B+\sqrt{B^2+18C})/18$. Die Zielreaktion erfüllt $g_z=18u-B=\sqrt{B^2+18C}$. Die Abstände $m_i$ besitzen Fehlerradius $2R$ bei Radius $R$ der alten Zeiten, für $i=18$ gilt exakt null. Mit diesen Intervallen prüft lasten.py entgegengesetzte strikte Vorzeichen der Parabel an rationalen Endpunkten im Abstand $2\cdot10^{-53}$. Die Zahlen werden vor dem Quadrieren in Einheiten $10^{-78}$ als ganze Zahlen dargestellt.

Über alle 52 Boxen gelten

$$
0{,}1567876358240094<u<0{,}1567876358240111,\qquad
2028{,}2675016698008<Q:=\sum_i g_i^2<2028{,}2675016698016 .
$$

Die Quadratsumme umfasst alle alten Zeiten einschliesslich 2 **und** das Ziel. Jedes verwendete Intervall ist vorzeichenfest oder exakt null. Es genügt daher, für jedes Quadrat das kleinere beziehungsweise grössere Quadrat der Intervallenden zu wählen.

| Gewicht | Gesamte Quadratsumme $w^2Q$ gerundet | Hälfte gerundet | Zeitmoment |
|---|---:|---:|---:|
| $1/64$ | $0{,}495182495525$ | $0{,}247591247762$ | $19/64$ |
| $1/32$ | $1{,}980729982099$ | $0{,}990364991050$ | $19/32$ |

## Was der Begriff Kanal zählen kann

**Ein fester alter Zustand.** Bei unveränderten Zeiten und variierendem Gewicht liegt jede Last auf derselben Geraden $wg$. Ein einziger reeller Wert kann die Stärke beschreiben, sobald das Muster $g$ verfügbar ist. Daraus folgt kein Transportmechanismus.

**Feste lineare Ausgabemuster über sämtliche Fälle.** Wegen $\sum_i g_i=0$ haben die sieben aktiven Komponenten höchstens Rang sechs. Schon die sechs neueren A7-Fälle von N25 mit positivem Ast haben Rang sechs nach Weglassen von 2. Der Prüfer nimmt je Box die Komponenten $(15,16,17,18,20,z)$ als Zeile. Für die rationale Mittelpunktmatrix $M$ wird $A=M^{-1}$ exakt geprüft. Sind die absoluten Zeilenfehlersummen durch $e_i$ beschränkt, so gilt für jede wahre Matrix $\widehat M$

$$
\|A(\widehat M-M)\|_\infty\le\max_j\sum_i |A_{ji}|e_i<1{,}446\cdot10^{-6}.
$$

Somit ist $\widehat M$ invertierbar. Sechs feste lineare Muster sind notwendig und hinreichend. Diese Aussage betrifft eine exakte Darstellung im selben Koordinatensystem. Die Streuung jeder normierten Komponente liegt unter $6{,}12\cdot10^{-15}$. Eine Näherung mit vorgegebener Toleranz ist eine andere Aufgabe. Für zustandsabhängige oder nichtlineare Ausgaben ergibt der Rang allein keine Untergrenze an die Zahl gespeicherter Skalare.

**Paarweise konservative Anschlüsse.** Ein Kanal zwischen zwei Orten trage dort $f$ und $-f$ bei. Ohne äussere Einspeisung und ohne weitere unabgeglichene Speicherorte muss jede zusammenhängende Komponente des Kanalgraphen Lastsumme null haben. Keine der 126 nichtleeren echten Teilmengen der sieben aktiven Orte erfüllt das. Der normierte Betrag jeder Teilsumme übersteigt $0{,}1567876$. Alle sieben Orte müssen somit in derselben Komponente liegen. Dafür sind mindestens sechs paarweise Anschlüsse nötig, auch bei nur einem festen Zustand. Ein offener alter Ort 2 als einziger möglicher Randanschluss ändert die Schranke nicht.

Die sechs direkten Verbindungen $2\to15$, $15\to16$, $16\to18$, $17\to18$, $20\to18$, $18\to z$ bilden einen Baum. Für die Darstellung von $g$ mit Plus am Ursprung und Minus am Ziel jeder Kante genügt auf jeder Kante die Summe aller $g_i$ des nach ihrer Entfernung am Ursprung liegenden Teilbaums. Zur Kompensation sind diese Beiträge mit $-w$ zu multiplizieren. Diese algebraische Konstruktion benötigt beide Vorzeichen. Schon die Last auf der Kante von 2 nach 15 hängt vom späteren Gewicht ab. Aus der Baumdarstellung folgt daher keine kausale Ausführung.

## Lokaler Zugriff und Vergleich zweier Lasten

Bei der Geburt darf $z$ aus seiner gesamten markierten Vergangenheit die Koeffizienten und Vorgängerzeiten lesen. Die Auflösung der Gleichung $F=0$ benötigt nur $t_{18},B,C$. Für die getrennten Reaktionen sind zusätzliche Angaben über die Einzelzeiten nötig. Wer allein die Uhr von 18 liest, erhält daraus im Allgemeinen weder $B,C$ noch die Zuordnung der Zeiten von 17 und 20. Die Gesamtheit der Reaktionswerte lässt sich am Ziel berechnen. Das begründet keine Änderung eines bereits abgeschlossenen Vorgängers. Ein nur am Link von 18 nach $z$ verankerter Zusatz, der tatsächlich allein von diesen beiden unabhängig variierten Zeiten abhängt, hat an 15, 16, 17 und 20 identisch verschwindende Ableitungen.

Ist eine vorab bestimmte Gegenlast unabhängig von der Wahl $w=1/64$ oder $w'=1/32$, dann unterscheiden sich die Restwerte an 15 um $(w'-w)g_{15}$. Mindestens ein Restbetrag ist grösser als $0{,}27214945$. Die Schranke folgt aus der Dreiecksungleichung. Sie setzt dieselbe alte Lösung und dieselbe vorherige Antwort voraus. Eine mit dem Gewicht vorab korrelierte Präparation sowie ein mit dem neuen Gewicht aktualisierter Zustand sind andere Fragestellungen.

## Integrabilität und verbleibende Wirkung

**Nur alte Zeiten nach Elimination des Ziels.** Die folgende Aussage setzt unabhängige kleine Variationen der alten Zeiten auf einer offenen Umgebung voraus. Da $g_z>0$, liefert der implizite Funktionensatz auf $F=0$ die Ableitung $\partial_j T=-g_j/g_z$. Für verschiedene alte Indizes gilt deshalb

$$
\partial_j g_i-\partial_i g_j=\frac{b_i b_j(t_j-t_i)}{g_z}.
$$

Bereits bei $i=15,j=16$ ist dies ungleich null. Bei festem positivem $w$ kann also kein zweimal stetig differenzierbares Potential allein der alten Zeiten mit diesen Gegenableitungen existieren. Beim vollständigen Differential gehört die Zielreaktion dazu. Tatsächlich gilt auf der Wurzelfläche $\sum_{i\in S}g_i\,dt_i+g_z\,dT=0$. Die Eliminierung eines Ziels mit nichtverschwindender Teilableitung ist keine stationäre Reduktion.

**Volle Kompensation auf einem offenen Gebiet.** Verlangt ein Zusatzpotential $V$ bei festen übrigen Parametern für alle Zeiten und alle Gewichte $\partial_t V=-wg$ einschliesslich der Zielzeit, so ist lokal $V=wF/2+C(w)$, bei festem Rand gegebenenfalls mit Abhängigkeit von diesem Rand. Das ursprüngliche Wechselwirkungsglied hebt sich auf. Soll zugleich $\partial_w V=0$ im ganzen Gebiet gelten, ist das wegen der Zeitabhängigkeit von $F$ unmöglich.

**Kompensation nur auf der Wurzelfläche.** Nehme an, dass bei fixiertem Rand alle freien Zeitableitungen und die Gewichtsableitung der glatten Gesamtzusatzwirkung auf einem offenen Teil der Fläche $F=0$ für ein ganzes Gewichtsintervall verschwinden. Wegen $\partial_TF\ne0$ ist $F$ selbst eine lokale Koordinate. Alle Tangentialableitungen verschwinden dort, also ist die Einschränkung lokal konstant. Die verschwindende Normalableitung und die Taylorformel liefern für die Gesamtzusatzwirkung lokal $C+F^2 H$. Das lässt zweite Ableitungen, zusätzliche Beobachtungsgrössen und nichtstationäre Speicherdynamik offen. Die Aussage folgt weder aus einzelnen Treffern in 52 Boxen noch bei beliebig wechselnden Speicherparametern.

## Zeitmoment und Speicherenergie

Die Identitäten aus der Kompensationsprüfung sind $\sum_i wg_i=0$ und $\sum_i t_i wg_i=w(19-F)=19w$ auf der Wurzel. Die Zusatzwirkung selbst ist dort null. Das Zeitmoment folgt aus dem quadratischen Paarterm und der konstanten 19. Eine physikalische Energie wurde damit nicht hergeleitet.

Eine Wahl $E(p)=\|p\|_2^2/2$ für Speicherwerte $p$ ist eine zusätzliche Definition. Bei einem Sprung $p^+=p^- -wg$ gilt dann

$$
E(p^+)-E(p^-)=-w\,p^-\cdot g+\frac12w^2Q .
$$

Die Tabellenwerte der halben Quadratsumme beschreiben insbesondere den Start bei null. Bei wiederholten Sprüngen im selben Speicher muss der Kreuzterm mitgerechnet werden. Die unveränderte Addition der Tabellenwerte setzt getrennte leere Register oder verschwindende Kreuzterme voraus. Ein in die stationäre Wirkung eingefügtes Glied $w^2 Q/2$ hätte bei unabhängigen Zeiten die zusätzliche Gewichtsableitung $wQ>0$. Das einfache Einfügen dieses Glieds würde die alte Wurzelbedingung verändern.
