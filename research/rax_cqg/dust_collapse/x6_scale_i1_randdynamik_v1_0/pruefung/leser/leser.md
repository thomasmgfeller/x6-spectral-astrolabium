# I1.11 · Ein klassischer Zeiger für die frühe Entscheidung

**Ein einziges Ja oder Nein genügt.** Am gemeinsamen Kind 23 sind die beiden Wirkungsantworten aus I1.10 aus der Vergangenheit berechenbar. Ein zusätzlicher klassischer Zeiger kann dort anzeigen, ob beide Werte zur ursprünglichen Fortsetzung passen. In der unten definierten Kopplung bleibt jede stationäre Lösung erhalten. Auch die umgekehrte Richtung gilt. Das Gerät erzeugt keine zusätzlichen stationären Lösungen des Staubmodells. Seine Anfangsdaten dürfen ein Rechteck positiver Fläche durchlaufen.

Die Konstruktion benötigt die vorherige Kalibrierung von I1.6 und eine neue Wechselwirkung. Die [Wirkung S1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/b1fb13e8db8ccab0aac32fc7ca206c15d17cd632/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/pruefung/X6_SCALE_S1_Wirkung.md) allein enthält keinen solchen Schreiber. Insbesondere hat ihr optionales Skalarfeld auf fester Ordnung keine direkte Kopplung an Zeiten und Gewichte. Die folgende Rechnung ist ein klassisches Modell in Einheiten der dimensionslosen S1-Wirkung. Sie trifft keine Aussage über die praktische Realisierbarkeit der verlangten Präzision.

## 1. Was ein Zeiger an den Gleichungen ändert

Es gelten die Eingaben, Ordnungen und zulässigen Felder aus [I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/kausal.md). Bei $E=0$ gilt die ursprüngliche Paarregel. Bei $E=1$ sind alle 221 694 Paare in beiden Stämmen zugelassen, mit hälftigen Gewichten und unabhängigen Endzeiten. G bezeichnet die ursprünglichen Eltern an beiden Enden. Für $E=0$ setzen wir G immer als erfüllt.

Die beiden Antworten heissen hier $r_3,r_{19}$. Bei der virtuellen Verschiebung aus I1.10 werden nur Ausdrücke in einer Rechenkopie ausgewertet. Auch bei symbolisch belassenen Anfangsuhren gilt

$$
r_3=\frac{27t_1-4t_2-23t_3}{128},\qquad
r_{19}=-\lambda w_{19},\qquad \lambda=\frac{23}{128}.
$$

Hier sind $w_3=1/8$ und $w_{15}=0$ fest. Die zweite Differenz hebt den Term von 16 exakt auf. Andere Uhren oder Gewichte treten in den Antworten nicht auf.

**Zusätzliche Dynamik.** Ein Zeiger mit Anfangskoordinate $Q_0$ und vorbereitetem Impuls $P_0$ erhält zum Schreiben einen eigenen Parameter $0\le \xi\le1$. Die Modellfelder sind dabei Parameter im Hamiltonian H. Ergänzt wird

$$
\mathcal I_{\rm L}=\int_0^1\big(P\dot Q-H(Q,P,\xi,r)\big)\,d\xi-P_0 Q(1).
$$

Wir halten $Q(0)=Q_0$ fest und lassen $Q(1)$ frei. Die Variation liefert die Hamilton-Gleichungen und $P(1)=P_0$. Für die unten verwendeten, von Q unabhängigen Hamiltonfunktionen ist $P(\xi)=P_0$ identisch. Die Randvorgabe ist dann genau die Präparation des Anfangsimpulses. Die Auslese $Q(1)$ wird niemals als Bedingung eingesetzt.

Bei der Feldvariation trägt der Schreiber $-B_3\,\delta r_3-B_{19}\,\delta r_{19}$ bei, mit $B_i=\int_0^1\partial_{r_i}H\,d\xi$. Mehrere Zeiger addieren ihre Beiträge. Die ursprünglichen Restwerte an einer Lösung der **erweiterten** Gleichungen sind folglich

| ursprüngliche Zeile | Restwert |
|---|---:|
| $J_1-J_1^{\rm soll}$ | $27 B_3/128$ |
| $J_2-J_2^{\rm soll}$ | $-4 B_3/128$ |
| $J_3-J_3^{\rm soll}$ | $-23 B_3/128$ |
| $F_{19}$ | $2\lambda B_{19}$ |

Die Zeitvariation des Staubterms ergibt $J_i$, die Gewichtsvariation ergibt $-F_i/2$. Das erklärt den Faktor zwei in der letzten Zeile. Die Anfangszeiten sind fest. Die ersten beiden Zeilen zählen die Belastung ihrer Randreaktionen mit, wenn wie in I1.10 die **gesamte** Anfangsreaktion vorgeschrieben ist. Hält man stattdessen die reinen Staubreaktionen an 1 und 2 fest, sind deren Restwerte null. Dieselben Betragsgrenzen gelten dann erst recht.

Alle übrigen vorgeschriebenen F- und J-Zeilen bleiben exakt. Es gibt insbesondere keinen Beitrag bei 0, 7, 15, 16, 17, 20, 22, den Kindern oder den offenen Enden. Die Variation der Hilfsimpulse, die feste Präparation und sämtliche bisherigen Vorzeichen- und Ordnungsbedingungen bleiben bestehen. Die Kalibrierung ist eine feste Geräteeinstellung und wird nicht mitvariiert.

## 2. Grenze einer kontinuierlichen Ablesung

Betrachte zuerst einen einzelnen skalaren Eingang r und einen glatten Hamiltonfluss $\Phi_r$ auf einem kanonischen Paar $z=(Q,P)$. Für die folgende allgemeine Aussage sind die Anfangsdaten fest, der Endwert frei aus dem Fluss berechnet. Schreibe $Y=Q(1)$ und $B=\int_0^1 H_r\,d\xi$, jeweils als Funktionen der Anfangsdaten und von r. Es gilt

$$
\boxed{\partial_r Y=\{Y,B\}_{z(0)}.}
$$

Sei J die kanonische Matrix mit erster Zeile $(0,1)$ und zweiter Zeile $(-1,0)$. Für $M=\partial_{z(0)}z(\xi)$ und $v=\partial_r z(\xi)$ liefern die linearisierten Gleichungen

$$
\frac d{d\xi}(M^{-1}v)=M^{-1}J\nabla_z H_r=J M^\top\nabla_z H_r.
$$

Die letzte Gleichheit folgt aus $M^\top JM=J$. Integration ab $v(0)=0$ ergibt $v(1)=M(1)J\nabla_{z(0)}B$. Die erste Komponente ist die behauptete Klammer. Verschwindet die Rückwirkung B für eine offene Menge von Anfangsdaten bei einem gegebenen Signal, so verschwindet dort auch die lineare Empfindlichkeit. Auf einem ganzen Signalintervall mit derselben offenen Präparation bleibt Y dann konstant.

**Scharfe Flächengrenze.** Angenommen $\partial_rY\ge g>0$ und $|Y-gr|\le ge$, $|B|\le b$ auf einer Präparationsmenge. Ihr Bild im Endphasenraum habe bei festem Y jeweils einen zusammenhängenden Schnitt in $P(1)$. In diesen Koordinaten ist die Klammer $\partial B/\partial P(1)$. Jeder Schnitt ist daher höchstens $2b/g$ lang. Wegen der Breite $2ge$ in Y und der Flächentreue ist die Präparationsfläche höchstens $4eb$.

Die Wahl $H=P^2/2+grP$ erzielt Gleichheit auf $|Q_0+P_0|\le ge$, $|gP_0|\le b$. Hier sind $Y=Q_0+P_0+gr$ und $B=gP_0$. Die ideale Präparation $P_0=Q_0=0$ schreibt r mit Verstärkung g exakt. Bei $P_0=0$ und unbekanntem $Q_0$ ist die Auslese verrauscht, die ursprünglichen Gleichungen bleiben exakt. Die Präparation mit verschwindendem Impuls hat Fläche null.

Wenn das gesamte jeweilige Antwortbudget e aus I1.10 für den Ablesefehler und das gesamte Restbudget $\rho=7\cdot10^{-21}$ für die Rückwirkung verfügbar wären, ergäben sich die folgenden Obergrenzen.

| Antwort | e | b | $4eb$ kleiner als |
|---|---:|---:|---:|
| 3 | $1{,}7\cdot10^{-23}$ | $128\rho/27$ | $2{,}2566\cdot10^{-42}$ |
| 19 | $1{,}79\cdot10^{-18}$ | $64\rho/23$ | $1{,}3947\cdot10^{-37}$ |

Weitere Mess- oder Modellfehler mindern das verfügbare Budget. Diese Aussage betrifft genau die angegebene Klasse klassischer Geräte. Sie ist keine quantenmechanische Unschärferelation.

## 3. Ein gemeinsamer Schreiber mit endlicher Präparationsfläche

Bei der Geburt von 23 liegen die vollständigen Ketten bis 3 und bis 19 vor. Das Gerät braucht Zugriff auf beide Aufzeichnungen. Es muss keine frühere Uhr verstellen. Die kalibrierten Antworten $\widehat r_i$ verwenden die unveränderten Polynome aus I1.6 für dasselbe q. Sie werden vorab festgelegt. Setze

$$
d_3=10^{-23},\quad d_{19}=10^{-18},\qquad
x_i=(r_i-\widehat r_i)/d_i .
$$

Sei S gleich null für $v\le0$, gleich eins für $v\ge1$ und dazwischen $S(v)=10v^3-15v^4+6v^5$. Definiere

$$
L(x)=S(2|x|-1),\qquad f=1-(1-L(x_3))(1-L(x_{19})).
$$

Die Funktion ist zweimal stetig differenzierbar. Beide Beträge bis $1/2$ ergeben $f=0$. Schon ein Betrag ab 1 ergibt $f=1$. In beiden Fällen ist der gesamte Gradient null. Wegen $S'(v)=30v^2(1-v)^2$ im Übergang gilt $|\partial_{r_i} f|<4/d_i$.

Der lokale Schreiber hat

$$
H=P^2/2+P f,\qquad |P_0|\le10^{-52},\qquad |Q_0|\le1/8 .
$$

Es gilt $H\ge-1/2$, $Q(1)=Q_0+P_0+f$ und $B_i=P_0\partial_{r_i} f$. Das Bit ist eins für $Q(1)>1/2$, sonst null. Alternativ kann jedes der m gemeinsamen Kinder einen Zeiger mit Kopplung $P f/m$ und Schwelle $1/(2m)$ tragen. Der wirksame Impuls ist dann der Mittelwert der m Anfangsimpulse, und alle zeigen dasselbe Bit. Wegen $1/8+10^{-52}<1/(2m)$ sind auch diese beiden Anzeigen eindeutig. Das vermeidet eine Auswahl unter den beiden gleichartigen Kindern in N26.

**Satz.** Die Projektion der zulässigen stationären Lösungen des erweiterten Problems auf die alten Felder ist für jede erlaubte Zeigerpräparation genau die ursprüngliche Lösungsmenge. Das Bit ist null genau bei G. Der Schreiber misst die Abweichungsklasse. Er löst keine zwei benachbarten reellen Antworten innerhalb derselben Klasse auf.

**Erster Schritt.** Liegen beide $|x_i|<1$, dann sind die Abstände der Felder zu den exakten Referenzwerten höchstens $d_i/\lambda+e_i$ mit $e_3=1{,}71\cdot10^{-24}$ und $e_{19}=4{,}6\cdot10^{-25}$ aus [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/vorlauf.py). Das liegt strikt unter $10^{-22}$ bzw. $10^{-17}$. Bei ursprünglicher exakter Stationarität gilt dann nach [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md) G und die Stammfelder stimmen mit der Referenz überein. Weil $\lambda e_i<d_i/2$, liegt das ursprüngliche Paar im inneren Bereich. Ausserhalb des äusseren Rechtecks ist f ohnehin eins. Damit ist auf jeder ursprünglichen Lösung der Gradient null. Jede Lösung lässt sich mit unveränderten Feldern um den Zeiger ergänzen.

**Rückrichtung.** Eine zusätzliche Lösung könnte nur bei nichtverschwindendem Gradienten auftreten, also innerhalb des äusseren Rechtecks. Aus der Tabelle in Abschnitt 1 und der Impulsschranke folgen dann ursprüngliche Restbeträge unter $\delta=10^{-29}$. Bei 17 und 20 bleiben beide Reste exakt null, auch die skalierte Differenz ist null.

Die stärkere Restprüfung von I1.9 benötigt die Mindestgewichte der Kinder ausschliesslich zum Ausschluss eines bei beiden Enden fehlenden Kindes. Hier bleibt dessen J-Zeile exakt. Bei Fehlen wäre $J_j=-w_j G_j$ mit $G_j>19$ und $w_j>0$. Das ist unmöglich. Daher genügen die ursprünglichen strikten Vorzeichen. Die weitere Intervallprüfung aus I1.9 gilt unverändert. Sie erzwingt G und den Referenzzweig bei 18 und 21. Für $E=0$ kann man den einen Ausgang durch zweimal dasselbe Ideal mit derselben Zeit und halbem Gewicht ersetzen. Die gesamte Stammwirkung einschliesslich der Zeigerkräfte bleibt bis auf feldunabhängige Geometrieterme gleich. Bei G führt umgekehrt das Zusammenfassen mit mittlerer Endzeit zur gleichen Rechnung. Die strikte Zeitordnung bleibt bei dieser Mittelung erhalten.

Es fehlt noch der Ausschluss einer leicht verschobenen Lösung **mit** G. Dazu dient die folgende zusätzliche Abschätzung.

## 4. Abstand bei unveränderten Eltern

Vergleiche mit der exakten Referenz. Sei $z$ der Vektor der Änderungen aller freien Gewichte, der drei Produkte $w_jt_j$ für $j=8,9,10$, der beiden skalierten Uhren $2^{21}t_3,2^{21}t_7$ und der mit $2^{-20}$ multiplizierten mittleren Endzeit. Er hat 21 bzw. 22 Komponenten. Es gilt

$$
\|z\|_\infty<3{,}57\cdot10^{-19}.
$$

**Nachweis.** [leser.py](leser.py) verwendet die Referenzhüllen und die Matrix aus [kegel.py](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.py) mit genau einer Endzeitspalte. Für alle inneren Uhren ausser 7 gibt die dort geprüfte Rekursion bereits $|\Delta t_i|<10^{-12}$. Nur $F_{19}$ darf einen Rest haben. Für die Mittelwerte der Uhren setze $m_{ij}=c_{ij}(\bar t_j-\bar t_i)$. Dann gilt exakt

$$
\Delta t_j=\frac{\sum_{i\prec j}m_{ij}\Delta t_i+\mathbf1_{j=19}F_{19}/2}{\sum_{i\prec j}m_{ij}}
=\alpha_j\Delta t_3+\beta_j F_{19}.
$$

Die Nenner sind von null getrennt. Die festen Uhren haben beide Koeffizienten null, die Uhr 3 hat $(1,0)$. Uhr 7 kommt in keiner dieser F-Zeilen vor.

Für jede Flussdifferenz verwendet die Rechnung die Identität

$$
\Delta(w_j d)=d^*\Delta w_j+w_j^*\Delta d+\Delta w_j\Delta d .
$$

Hier ist $d=t_j-t_i$. Bei offener Zieluhr oder am Ende steht das Produkt der Zielzeit mit dem Gewicht separat und man setzt $d=-t_i$. Der Anteil von $\Delta t_7$ wird vollständig mit dem neuen Gewicht in der vorhandenen Spalte von 7 berücksichtigt. In den übrigen Anteilen erweitert der Prüfer die Gewichtskoeffizienten für den letzten Summanden um $10^{-9}$. Dies überdeckt $2\cdot10^{-12}$ mal die jeweilige absolute Kopplungssumme. Die Zeile 20 ist wie in I1.9 die skalierte Differenz der Zeilen 20 und 17. Nur die Änderung von Uhr 18 trägt dort als Zeitänderung bei.

Ergänzt man die Spalten für Gewicht 19 und die skalierte Uhr 3, erhält man $Az=b$ mit $\|b\|_\infty\le31\delta$ einschliesslich der Beiträge von $\beta$. Für eine gerundete rationale Inverse V der Matrixmitte schliesst der Prüfer $|I-VA|$ komponentenweise durch D ein. Mit $u_i=1+2\sum_j D_{ij}$ bestätigt er

$$
\|V\|_\infty<25\,000\,000,\quad 1\le u_i<23,\qquad
\max_i (Du)_i/u_i<1/2 .
$$

Aus $|z|\le |Vb|+D|z|$ folgt in der mit u gewichteten Maximumsnorm die behauptete Schranke $23\cdot2\cdot25\,000\,000\cdot31\delta$. Damit gelten

$$
\lambda(\|z\|_\infty/2^{21}+e_3)<d_3/2,\qquad
\lambda(\|z\|_\infty+e_{19})<d_{19}/2.
$$

Der Zeiger läge im flachen inneren Bereich. Das widerspricht einem nichtverschwindenden Gradienten und beendet den Beweis.

## 5. Kausale Aussage und Grenzen

Wird das Bit vor der Entscheidung E geschrieben und unverändert gespeichert, dann genügt bei der [normierten späten Wahl aus I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/786afb4687d52abb7b1ba475a6c14ed132e1e270/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/kausal.md) die Erhaltung seiner Verteilung. Bei einem Ausgang ist das Bit sicher null. Nach der Teilung folgt daher G fast sicher, und damit die Erhaltung von Uhr 3 und Gewicht 19. Ein gesetztes Bit erkennt eine abweichende Fortsetzung, ohne ihre Eltern oder Endzeiten als Eingabe zu verwenden.

Vorausgesetzt sind die kalibrierte Referenz, der Zugang zu beiden lokalen Vergangenheiten, die zusätzliche Zeigerdynamik und die späte freie Wahl ohne nachträgliches Ausfiltern. Die stationäre Wirkung ordnet den Schreibvorgang und die Entscheidung nicht von sich aus zeitlich. Die Frage nach einem Ort für die Entscheidung behandelt die [Ordnungsprüfung](../orte/schalterorte.md). Auch der Parameter $\xi$ des Schreibers definiert keine gemeinsame physikalische Zeit der Staubereignisse.

## Nachrechnung

Aus dem Verzeichnis I1.11 prüft `python3 -IBS leser/leser.py` die neuen Kopplungen, Toleranzen und Sekanten. Mit `--paare` wiederholt der Prüfer zusätzlich alle acht Kombinationen aus Stamm und Wurzelzweig über die Elternpaare. Beide Aufrufe nutzen ausschliesslich die Standardbibliothek und die mitgelieferte Referenz.
