# I1.11 · Wo kann die späte Wahl stattfinden?

**Ereignis 23 liegt in beiden Stämmen nach den Aufzeichnungen bei 3 und 19. In N26 erfüllt auch 24 diese Bedingung.** Von dort führt je eine direkte Elternkante zum ursprünglichen Ausgang und zu jeder seiner beiden Kopien. Die vorhandene Ordnung erlaubt also einen späten Schalter. Ob der Schalter frei bedient werden kann und wie seine Markierung die Geburt der Ausgänge steuert, muss das Wachstumsgesetz zusätzlich regeln.

## Orte und Wege

Ein Schaltort liegt hier strikt nach beiden Aufzeichnungen und strikt vor jedem Ausgang, den er über die Ordnung steuern soll. Wir untersuchen Ereignisse des unveränderten Stamms vor den Ausgängen. Der frühe Schalter $s$ bei 2 bestimmt die Stammgrösse bereits vor den Aufzeichnungen. Er ist vom späten Teilungsbit $E$ zu unterscheiden.

| Stamm | Gemeinsame strikte Zukunft $C$ von 3 und 19 im Stamm | Davon vor dem Einzelende $T$ | Direkte Eltern von $T$ |
|---|---|---|---|
| N25 | 7, 8, 9, 10, 23 | 23 | 23 |
| N26 | 7, 8, 9, 10, 23, 24 | 23, 24 | 11, 13, 23, 24 |

Der [Prüfer](schalterorte.py) entfernt das Ende aus der ursprünglichen Ordnung und rekonstruiert die Hauptmeldungen und die reinen Meldungen der Paarregel I1.6. Die Hauptmeldungen kommen von $H=\{23\}$ bzw. $H=\{23,24\}$. Bei beiden Hauptorten sind 4, 5, 6 und 21 die direkten Eltern. Die zusätzlichen Meldungen 11 und 13 in N26 müssen für die Paarregel vorliegen, können aber 19 noch nicht kennen. Die Kette ab 7 erreicht keinen der ursprünglichen Ausgänge. Ein hoher Uhrenwert oder eine späte Position in einer Geburtsfolge genügt dafür nicht.

Die möglichen Wege über direkte Elternkanten zu jedem $j\in H$ sind vollständig bestimmt. Von 3 führt je ein Weg über 4, 5 oder 6 zu $j$. Von 19 führt der einzige Weg über 21 zu $j$. Wer beide Aufzeichnungen wirklich an einen Hauptort übertragen will, benötigt bei ausschliesslicher Übertragung entlang dieser Kanten vier verschiedene Kanten. Für beide Hauptorte zusammen beträgt das Minimum sechs. Die Übertragungen von 3 nach 4 und von 19 nach 21 können dann beiden Hauptorten dienen. Die freie Wahl selbst erfordert keine Übertragung der Aufzeichnungswerte. Von keinem Hauptort führt ein gerichteter Weg zurück zu 3 oder 19.

## Wie ein Bit beide Ausgänge erreicht

Für die unveränderte Paarregel lässt sich die Teilung durch eine zusätzliche Markierung der Hauptmeldungen umsetzen. Jeder Hauptort $j$ hängt ein Bit $x_j$ an seine Meldung an. Sobald alle für das ursprüngliche Ende erforderlichen Meldungen vorliegen, bildet die Abschlussregel

$$
 E=\left(\sum_{j\in H}x_j\right)\bmod 2.
$$

Das vollständige Angebot erzeugt einmalig $1+E$ Ausgänge mit denselben Eltern und je $2^{-20}/(1+E)$ Gewicht. Mit gleicher Endzeit wie zuvor bleiben die Beiträge zu allen Gleichungen des Stamms erhalten. Das Auswerten des Angebots gehört zur Geburtsregel. Es wird dabei kein zusätzlicher Knoten eingefügt. Die Regel benötigt keinen Rückweg und keine Absprache zwischen den beiden neuen Ausgängen.

- **Bedienbare Wahl.** Bei ruhenden übrigen Eingängen $x_i=0$ kann ein Eingriff $x_j=e$ an einem beliebigen Hauptort beide Einstellungen erzwingen. Die Auswahl des bedienten Orts und die Möglichkeit des Eingriffs sind zusätzliche Voraussetzungen. In N26 vertauscht eine Symmetrie der unmarkierten Referenzordnung 23 und 24. Aus dieser Ordnung allein lässt sich daher keiner der beiden eindeutig auszeichnen. Auch liegt kein gemeinsamer später Ort vor den beiden Hauptorten, der ihnen eine einheitliche Wahl vorgeben könnte.
- **Zufallswahl.** Frische, untereinander und vom frühen Zustand unabhängige faire Bits ergeben ein faires, vom frühen Zustand unabhängiges $E$. Bei zwei Eingängen ist die Parität die einzige symmetrische faire Boolesche Funktion mit Ausgabe null für zwei Nullen. Ein einzelner Eingriff bei weiterhin zufälligem zweitem Bit erzwingt keine Einstellung. Auch zwei gleiche Eingaben liefern stets null. Diese Zufallsregel allein begründet keine freie Bedienbarkeit.

Die Konstruktion zeigt die Verträglichkeit der späten Wahl mit den vorhandenen Wegen. Die Kopie der Elternmengen ist hier eine ausdrücklich gewählte Realisierung. Sie kann nicht als Beweis dafür dienen, dass andere Elternmengen ausgeschlossen sind.

## Prüfung ohne vorgegebene Endverknüpfung

Für eine beliebige Teilung seien $A,B$ die vollständigen Vorgängermengen der beiden Ausgänge. Ein einzelner später Ort kann beide erreichen, falls $C\cap A\cap B$ nicht leer ist. Soll derselbe Ort auch den ungeteilten Ausgang erreichen, gilt die engere Bedingung $H\cap A\cap B\ne\varnothing$. Dabei bedeutet Erreichbarkeit nur das Vorhandensein gerichteter Wege. Ob ein entsprechendes Signal im Modell tatsächlich übertragen wird, bleibt eine eigene Frage.

| Stamm und Auswahl | Paare | Ort vor beiden | Ort vor beiden und vor $T$ |
|---|---:|---:|---:|
| N25, alle | 102 378 | 239 | 171 |
| N26, alle | 119 316 | 1 309 | 1 161 |
| N25, jedes Hauptkind erreicht mindestens einen Ausgang | 7 983 | 203 | 171 |
| N26, jedes Hauptkind erreicht mindestens einen Ausgang | 8 955 | 867 | 819 |

Der Prüfer enumeriert alle 452 bzw. 488 nach unten abgeschlossenen Teilmengen und alle ungeordneten Paare mit Wiederholung. Die letzten beiden Zeilen verwenden nur die notwendige Abdeckung $H\subseteq A\cup B$ aus I1.9. Bei je 171 Paaren liegen sämtliche Hauptorte vor beiden Ausgängen. In N26 verteilen sich die beiden Hauptorte bei 324 Paaren auf verschiedene Ausgänge, sodass keiner der Hauptorte beide erreicht. Die Zahlen zählen Ordnungen. Sie geben weder stationäre Lösungen noch Wahrscheinlichkeiten an.

Zwei aus den Vorstufen exakt stationär belegte Fälle zeigen die Grenzen. In V0 und V1 aus I1.10 erreichen 23 und 24 beide Ausgänge, obwohl die Elternmengen von der Referenz abweichen. Im Gegenbeispiel für Gewicht 14 aus I1.9, Typ II, hat ein Ausgang nur 4, 5, 6 und 15 als Eltern. Kein Ort seiner Vergangenheit liegt nach beiden Aufzeichnungen. Die Annahme eines gemeinsamen Schaltorts würde diesen Fall bereits einschränken.

## Weshalb freie Wahl und Normierung eigene Bedingungen bleiben

Ein Ort in der gemeinsamen Zukunft kann auf die früheren Daten reagieren. Aus seiner Lage folgt keine Unabhängigkeit. Zudem kann eine Auswahl am Ende die Statistik früherer Aufzeichnungen ändern. Betrachte ein frühes Bit $X$ und ein unabhängig gewähltes spätes Bit $E$, beide fair. Behalte nur Läufe mit $X=E$. Für jedes $E$ bleibt die Hälfte der Läufe übrig, doch unter den behaltenen Läufen ist $X=E$ sicher. Dieses abstrakte Auswahlbeispiel benötigt kein rückwärts gerichtetes Signal. Die Normierung für jeden frühen Zustand in I1.10 verhindert genau diesen Verlust.

## Nachrechnung

`python3 -IBS schalterorte.py` liest die unveränderte Vorstufe im benachbarten Ordner `ref` oder eine Ebene höher. Alternativ kann man den Pfad zum Originalarchiv von I1.10 als einziges Argument angeben. Der Prüfer kontrolliert die SHA-256-Werte der Referenz und der Modellquelle. Er rechnet die Ordnungen, Wege, Markierungsregeln und das Auswahlbeispiel nach. Die stationären Existenzbeweise stehen im I1.10-Archiv unter `zeugen.md` und `ref/einzel.md`, die Kinderabdeckung unter `ref/kegel.md`.
