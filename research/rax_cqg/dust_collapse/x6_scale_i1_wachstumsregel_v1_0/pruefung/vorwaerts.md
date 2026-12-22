# I1.6 · Wie der Vorwärtslauf seine Daten erhält

**Was der Lauf zeigt.** Mit einer festgelegten Anfangspräparation, einem Schalter bei 2, vorgegebenen Rollen und einer vorberechneten Tabelle kann jedes Ereignis seine Werte bei der Geburt festlegen. Kein späterer Schritt überschreibt sie. Die Tabelle stammt aus der globalen stationären Rechnung. Wie die Natur eine solche Tabelle, die Rollen oder die Übertragung der Daten bereitstellen würde, bleibt offen. **P3 bleibt auf HOLD.**

## 1. Ein Beispiel zum Ausprobieren

Im entpackten Verzeichnis mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS wachstum.py U 1941 1 --W=2049 --seed=11
~~~

Hier gelten Modus U, $D=1941$, $a=0$, $s=+1$ und $W=2049$. Die Eltern des Endereignisses T sind 11, 13, 23 und 24. Die beiden Empfänger bei 18 und 21 lesen jeweils $s=+1$ und $W=2049$ zurück. Mit `--seed=0` darf sich die Geburtsfolge ändern. Die Ordnung und alle Feldwerte bleiben gleich. Der Aufruf mit $s=-1$ erzeugt N25 mit 23 als einzigem Elternteil von T.

[wachstum.py](wachstum.py) benötigt zur Laufzeit nur [Felder.json](Felder.json) und [abschluss.py](abschluss.py). Die Zahlen im Programm bezeichnen festgelegte Aufgaben im Stamm. Die Warteschlange wählt unter den Ereignissen, deren Eltern bereits vorliegen. Die Reihenfolge in der Warteschlange und die Werte der Modelluhren sind verschiedene Dinge. Für unvergleichbare Ereignisse ist keine zeitliche Sortierung der Rechenschritte nötig.

## 2. Welcher Ort erfährt was?

| Ort | Verfügbare Daten und Aufgabe |
| --- | --- |
| 0 und 1 | 0 bereitet Modus, D und a vor. 1 gibt diese Daten an 2 weiter. Auch 17 und 20 erhalten die Präparation direkt von 0. |
| 2 | Hier stehen zusätzlich das Schalterergebnis s und der eingestellte Wert W fest. 3 erhält alle fünf Angaben. Auf dem Weg über 15 gehen zwei Beträge ab. |
| 15, 16 und 19 | 15 reicht beide Beträge weiter. 16 setzt sein Gewicht und gibt den zweiten Betrag an 19. Dort entsteht das zweite Gewicht. |
| 17 und 20 | Beide tragen den Modus und zeigen je eine präparierte Zeit an. |
| 18 | Liest die Uhren von 17 und 20 und das Gewicht von 16. |
| 22 und 21 | 22 liest dieselben beiden Uhren, gibt Modus und D weiter und setzt seine eigene Uhr. 21 liest diese Uhr und das Gewicht von 19. |
| Gemeinsame Kinder und T | 21 fordert ein oder zwei gemeinsame Kinder mit den Geschwistern 4, 5 und 6 an. Die [Paarregel](abschluss.md) bildet die Elternmenge von T aus eingetroffenen Meldungen. |

Der übrige Stamm ist im Programm als `STAMM` vorgegeben. Auf der Linie ab 3 werden die fünf Angaben weitergereicht. Treffen mehrere vollständige Datensätze zusammen, verlangt das Programm Übereinstimmung. Die Endregel darf die Ordnung der eigenen Vergangenheit und die darin überlieferte Schaltermarke benutzen. Sie braucht keine Nachricht über das Ausbleiben künftiger Ereignisse.

Warum bleibt das Ergebnis bei einer anderen Geburtsfolge gleich? Für feste Eingaben erhält zuerst 0 seine festen Daten. Sobald die Eltern eines Ortes dieselben Werte tragen, liefert dessen Rechenvorschrift wieder dasselbe Ergebnis. Das gilt bei 21 auch für die Zahl der gemeinsamen Kinder. Für T sichert die Paarregel zusätzlich, dass jede vollständige Kombination von Meldungen dieselbe Elternmenge bestimmt. Damit gilt die Aussage schrittweise für jede erlaubte Geburtsfolge.

Der Ort 3 liegt ausserhalb der Vergangenheit von 16 und 19. Ein erst bei 3 frei gewähltes W könnte die hier benutzte Vorbereitung bei 2 nicht leisten. Ebenso wenig stehen die Uhren von 17 und 20 bei 16 zur Verfügung. Die frühe Kenntnis von D und a und die W-Wahl bei 2 sind zusätzliche Voraussetzungen.

## 3. Zwei Beträge auf dem Weg über 15

Für die beiden Gewichte $x=w_{16}$ und $y=w_{19}$ wertet 2 die vorberechneten Polynome $P_x,P_y$ mit den fünf bekannten Angaben aus. Sei $G_j=\sum_{i\prec j}c_{ij}(t_j-t_i)$, $A=-G_{16}$, $B=-G_{19}$ und $\ell=t_{19}-t_{16}$. Die dafür benötigten Zeiten einschliesslich der beiden konstanten Tabellenwerte für 16 und 19 stehen als Kalibrierung fest. Die drei Faktoren $A,B,\ell$ sind positiv. Ereignis 2 sendet

$$
C_{16}=A P_x,\qquad C_{19}=(B+\ell)P_y.
$$

16 setzt $x=C_{16}/A$ und leitet $C_{19}$ unverändert weiter. 19 setzt $y=C_{19}/(B+\ell)$. Im obigen Beispiel lauten die Werte gerundet

| Betrag bei 2 | Gewicht nach der Division |
| --- | --- |
| $C_{16}=0{,}0409484683063949$ | $x=0{,}0409534675085620$ |
| $C_{19}=0{,}0130678341413015$ | $y=0{,}0065359108021056$ |

Zum Nettoeingang $-C_{19}$ aus 0, 1, 2 und 15 kommt bei 19 der [innere Beitrag von 16 nach 19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/9b2189bf54b4f48ba5503856d3948cf7bca0db15/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/basisfall.md) hinzu. Die Summe lautet $-C_{19}+\ell y=-By$. Die Division ist für die Tabellenwerte exakt. Die stationären Gleichungen erfüllt der Tabellenlauf bis zum geprüften Rest. Die beiden Beträge enthalten dieselbe Information wie das vorberechnete Gewichtspaar. Sie sind zusätzliche Zahlensignale. Eine physische Deutung als transportierte Masse folgt daraus nicht.

## 4. Wie die Empfänger s und W zurücklesen

Mit $K=2^{22}$ und $\tau_{17}=\tau_{20}=39/8$ bilden 18 und 22 jeweils $p_j=K(t_j-\tau_j)$. Dann gilt

$$
D=10^{17}|p_{20}-p_{17}|,\qquad a=p_{17}+p_{20}.
$$

21 gewinnt a aus $K(\tau_{22}-t_{22})$. Damit kennt jeder Empfänger Modus, D und a. Für die verbleibenden Angaben s und W genügt bei 18 zusätzlich x, bei 21 zusätzlich y. [Der Inversionsnachweis](ruecklesen.md) zeigt, dass die Werteintervalle der beiden Zweige getrennt sind. Aus den beiden Randwerten je Zweig ermittelt `lese` den einzigen passenden Zweig. Innerhalb dieses Zweigs steigt das betreffende Gewicht streng mit W.

Für rationale Eingaben findet `wiederfinden` den **genauen ursprünglichen Stellwert** des Tabellenlaufs. Für das gelesene Gewicht g wird $P(z)-g=0$ mit $z=100(W-2049)\in[-1,1]$ gelöst. Nach Beseitigung der Nenner hat dieses Polynom ganzzahlige Koeffizienten. Sei h der Betrag seines führenden Koeffizienten. Nach dem rationalen Nullstellensatz liegt jede rationale Nullstelle auf dem Gitter $k/h$. Eine binäre Suche unter den ganzen Zahlen von $-h$ bis $h$ genügt, weil das Polynom streng steigt. Die Auswertung erfolgt mit ganzen Zahlen. Das Ergebnis ist $W=2049+z/100$.

Die exakte Umkehr betrifft den vom selben Polynom erzeugten Wert. Bei gerundeten Signalen kann eine rationale Nullstelle fehlen. Auch ein exakt ausgelesener Stellwert macht die vorberechneten Polynome nicht zu exakten stationären Lösungen.

## 5. Weshalb 29 Nachkommastellen scheitern und 30 genügen

Dies ist ein **separater Genauigkeitsversuch**. In U seien s und W bekannt. Nur das auf gleich viele Dezimalstellen gerundete Uhrenpaar von 17 und 20 verrate D und a. Gesucht sind Gewichte mit absoluten Fehlern unter $2{,}2\cdot10^{-9}$ und $5{,}3\cdot10^{-11}$. Der eigentliche Vorwärtslauf arbeitet mit ungerundeten Brüchen.

**Untere Grenze.** Schon bei $a=0$ liegen die beiden Zeiten symmetrisch um $39/8$. Bei p Nachkommastellen ab vier ist der skalierte Mittelpunkt ganzzahlig und gerade. Bei Rundung zur nächsten Zahl mit gerader letzter Stelle im Gleichstandsfall bestimmt deshalb eine einzige ganze Zahl beide Anzeigen,

$$
r_p(D)=\operatorname{round}\!\left(\frac{10^p D}{2K\cdot10^{17}}\right).
$$

Für $p=29$ liefert das U-Intervall $[1940{,}9995,1941{,}002]$ genau 299 verschiedene Paare. Bei weniger Stellen gibt es höchstens so viele. Doch die [Nachrichtenschranke](quellen.md) verlangt bei festem a bereits 519 unterscheidbare Nachrichten in N25 und 523 in N26. Damit scheitert jede ausschliesslich auf diesen Anzeigen beruhende Prognose mit höchstens 29 Nachkommastellen.

**Obere Grenze.** Bei 30 Stellen beträgt der Fehler jeder Uhr höchstens $10^{-30}/2$. Die Summe und die Differenz ergeben nach der Rückrechnung

$$
|\Delta D|\le 4{,}194304\cdot10^{-7},\qquad
|\Delta a|\le 4{,}194304\cdot10^{-24}.
$$

Wenn nötig begrenzt man die rekonstruierten Werte auf die erlaubten Intervalle. Das vergrössert keinen der beiden Fehler. Die Ableitungsschranken und der Fehler der Polynome vierten Grades liefern zusammen weniger als $3{,}79\cdot10^{-10}$ in x und $9{,}32\cdot10^{-12}$ in y. Selbst die zusätzliche Fehlerschranke der linearen Näherung passt noch in beide Toleranzen.

Für die **umgekehrte** Aufgabe ergibt sich bei bekanntem Zweig und sonst unverfälschtem Gewicht ein W-Fehler unter 0,000131. Dazu projiziert man das Gewicht auf das erreichbare Intervall der rekonstruierten Parameter und invertiert die stetige Kennlinie. Diese Schranke verwendet die unteren Steigungen aus dem Inversionsnachweis. Das ist eine Fehlerabschätzung für die reelle Umkehr. Die exakte Gittersuche setzt unverfälschte rationale Signale voraus.

Die Grenze von 30 Stellen gilt für das beschriebene Anzeigenformat und die Gewichtsprognose. Andere Darstellungen können effizienter sein. Bei gewöhnlicher Rundung der absoluten Zeiten auf binary64 fallen im Beispiel mit $a=0$ beide Anzeigen auf 4,875 zusammen.

## 6. Was die Rollen bei 4, 5 und 6 bedeuten

Die drei Geschwister sehen dieselbe Vergangenheit und haben dieselbe Zeit. Dennoch benötigt die stationäre Lösung etwa bei $D=1941$ zwei verschiedene Gewichte. [Der Geschwisternachweis](geschwister.md) erklärt, weshalb eine rein vergangenheitsbestimmte, deterministische Regel ohne Rollen dort scheitert.

Eine **stochastische Variante** kann die Symmetrie in der Verteilung wahren. Bei 3 wählt man für die drei neuen Plätze gemeinsam und gleichverteilt einen einzelnen Platz aus. Dieser erhält das Gewicht der Rolle 6. Die übrigen beiden erhalten das gemeinsame Gewicht der Rollen 4 und 5. Anschliessend bindet man die Elternwahl an dieselbe Ziehung.

- 11 erhält das Paar als Eltern.
- 12 erhält den einzelnen Ort und 11 als Eltern.
- 13 und die mit 21 gemeinsamen Kinder verwenden alle drei Geschwister.

Jede Permutation der Plätze vertauscht die drei gleich wahrscheinlichen Ergebnisse. Die gemeinsame Verteilung von Gewichten und späteren Verbindungen bleibt invariant. Jede einzelne Realisierung ist eine Umbenennung des vorgegebenen Stamms. Unabhängige Einzelziehungen würden die Aufteilung eins zu zwei nicht sicherstellen. Der Parameter `--seed` des Programms steuert ausschliesslich die Geburtsfolge. Die hier beschriebene Rollenwahl ist eine mögliche Ergänzung. Sie setzt eine koordinierte Ziehung und die beiden Gewichtswerte voraus.

## 7. Was die Kontrolle abdeckt

~~~sh
python3 -IBS kontrolllauf.py
python3 -IBS uhren.py
~~~

[kontrolllauf.py](kontrolllauf.py) kopiert die drei Laufzeitdateien in ein temporäres Verzeichnis. Für 174 Eingaben und je drei Startwerte prüft es die Geburtsfolge, die übermittelten Beträge, die Rückgewinnung der fünf Angaben und die Übereinstimmung der erzeugten Ordnungen und Felder. Erst danach vergleicht es die Ergebnisse mit der Referenz. Die 5 916 direkt ausgewerteten Gleichungsreste liegen im Betrag unter $7\cdot10^{-21}$.

Diese 522 Läufe sind Stichproben. [zertifikat.py](zertifikat.py) prüft die Polynome auf den gesamten Parameterbereichen. [uhren.py](uhren.py) kontrolliert die Anzahl der Anzeigen und die Fehlerrechnung unter Verwendung der Schranken aus [quellen.py](quellen.py), [ruecklesen.py](ruecklesen.py) und dem Zertifikat. Alle Teilprüfungen zusammen startet `python3 -IBS pruefung.py`.
