# N389–398 · Wie weit trägt ein einziger Baum?

[Rechnung](test.py) · [Protokoll](Lauf.txt)

Interne logische Untersuchung auf einem vorbereiteten Kommunikationsnetz. Die Variante II mit gesetztem Λ = 0 bleibt Referenz. Ein Port bezeichnet einen lokalen Anschluss, ein Wort eine Marke mit 16 Bit. K ≥ 2 ist die Anzahl der Stämme. Die Nummern im Test kennen nur der Prüfer und die Darstellung.

## N389 · Welche Zugriffe braucht die Weiterleitung?

Wir setzen einen endlichen ungerichteten Baum mit je einem unterscheidbaren Port an beiden Enden jeder Kante voraus. Jeder Stamm kennt alle seine Ports und seine feste Marke. Ein unverfälschtes Paket je Richtung wird genau einmal zugestellt. Für Fortschritt müssen alle aktivierten Sendungen irgendwann erfolgen und ankommen. Der Empfänger erkennt den Eingangsport und das Paketende. Aufbau, Zuordnung und Paketrahmen sind Zusatzannahmen.

Ein Stamm u sendet an v, sobald alle seine anderen Ports gemeldet haben. Er sortiert die eigene Marke mit sämtlichen dort empfangenen Werten einschliesslich Wiederholungen. Blätter können sofort senden. Wer an allen Ports empfangen hat, prüft seine vollständige Liste. Er verwirft bei jeder Kollision die Wahl, sonst gibt er den nächstkleineren und den nächstgrösseren vorhandenen Wert aus. Die Sendepflicht bleibt unabhängig von der eigenen Entscheidung bestehen. Es gibt weder eine gewählte Wurzel noch eine globale Teilnehmerliste im Protokoll. Der Prüfer benutzt K zur Kontrolle.

## N390 · Kommt jeder Wert genau einmal an?

Entfernt man die Kante uv, sei S(u,v) die Komponente von u. Sie zerfällt disjunkt in u und die Mengen S(w,u) aller Nachbarn w ausser v. Für ein Blatt besteht S(u,v) nur aus u. Induktion über die Grösse der Komponente zeigt, dass jedes Paket u nach v genau die Marken seiner Seite enthält und unter den Zustellannahmen schliesslich eintrifft. An einem Stamm zerlegen alle Eingangsseiten zusammen mit dem Stamm selbst den ganzen Baum. Damit liegt dort jede Herkunft einmal vor. Gleiche Werte verschiedener Herkünfte bleiben sichtbar.

Die Regel braucht den globalen Baum als Zusicherung. Aus der lokalen Portliste allein folgt die disjunkte Zerlegung nicht. Das Programm vergleicht jedes Paket mit einer separaten Suche auf der Senderseite.

## N391 · Entspricht die Wahl der vollständigen Paarprüfung?

Auf dem Zugangspfad mit Marken (3,1,2,0) empfangen die beiden Enden zuletzt die Listen (0,1,2) und (1,2,3). Die Ausgabe in Eingabereihenfolge ist (2), (0,2), (1,3), (1). Nur die mittlere der drei Zugangskanten gehört auch zum gewählten Pfad. Für verschiedene Marken gibt es zwischen zwei gegenseitig gewählten Werten keinen dritten Wert. Umgekehrt wählt sich jedes solche Paar. Das stimmt mit N369 überein. Bei einer Kollision erkennen alle dieselbe Mehrfachheit.

Die Referenzfunktion `direct` prüft kleinere und grössere Werte direkt. Die Ausgabe benennt Partner durch eindeutige Marken. Für den nächsten Weiterleitungsschritt liesse sich der Port der Liste mit dieser Marke verwenden. Eine direkte physische Verbindung zum Partner ist dadurch noch nicht gebaut.

## N392 · Wann geht die Kollisionsinformation verloren?

Auf dem Zugangspfad (9,2,2,1) verwerfen alle vier Stämme die Wahl. Im Fehlerexperiment ersetzen wir nur das letzte bei 9 empfangene Paket (1,2,2) durch die Menge mit sortierter Darstellung (1,2). Nun meldet 9 fälschlich den Nachbarn 2. Ein gesetztes Empfangsbit belegt den Eingang eines Pakets, seine inhaltliche Vollständigkeit bleibt Voraussetzung. Eine vorab bekannte Sollzahl könnte diesen speziellen Verlust erkennen. Die Ablehnung von Kollisionen ist die Regel aus N370, kein Ausschluss andersartiger Protokolle auf Bäumen.

## N393 · Ändert die Reihenfolge das Ergebnis?

Die Aktivierung einer Sendung hängt von der Menge eingetroffener anderer Ports ab. Bereits empfangene Pakete sind unveränderlich. Sortieren nach Zusammenführen liefert nach N390 dieselbe Liste in jeder zulässigen Reihenfolge. Vertauschen von Knotennamen samt Marken und Ports transportiert sämtliche Schnittseiten und damit alle Entscheidungen mit. Das betrifft die Ausgabe, nicht die konkrete zeitliche Lastfolge.

Zur Kontrolle zählt `schedules` pro beschriftetem Baum bei den Marken 0 bis K−1 alle seriellen Folgen aktivierter Übertragungen. Eine Übertragung ist hier ein unteilbares Zustellereignis. Für K von 2 bis 5 ergeben sich 2, 18, 432 und 21 600 Folgen. Alle 22 052 enden mit der direkten Wahl. Die Zählung umfasst keine getrennten Sende- und Empfangszeitstempel. Der Induktionsbeweis erlaubt auch unterschiedliche endliche Laufzeiten.

## N394 · Wie weit reicht die Vollzählung?

Der Prüfer wählt alle Mengen von K−1 Kanten aus sämtlichen Paaren und behält genau die zusammenhängenden Fälle. Nur der Prüfer hat diese Paarliste. Für K bis 4 prüft er auf jedem Baum alle Wörter der Länge K über den Werten 0 bis K−1 in parallelen Wellen. Danach prüft er für jeden Baum eine injektive Belegung. Diese Rechnungen sind von der Zählung der Zustellfolgen getrennt.

| K | Bäume | Geprüfte Belegungen über alle Bäume | Pfad gewählt | Kollision erkannt |
|---:|---:|---:|---:|---:|
| 2 | 1 | 4 | 2 | 2 |
| 3 | 3 | 81 | 18 | 63 |
| 4 | 16 | 4 096 | 384 | 3 712 |
| 5 | 125 | 125 | 125 | 0 |
| 6 | 1 296 | 1 296 | 1 296 | 0 |

Für K ≤ 4 sind genau K! Belegungen pro Baum injektiv. Die beiden letzten Zeilen liefern keine Schätzung einer Erfolgswahrscheinlichkeit.

## N395 · Genügen vollständige lokale Ports auch ausserhalb eines Baums?

Im Dreieck kennt jeder beide Ports. Für jede mögliche Sendung fehlt noch ein Eingang. Keine Sendung startet. Bei zwei getrennten Kanten mit Marken (1,3) und (2,4) kommen dagegen alle vier Pakete an. Beide Komponenten melden einen lokalen Erfolg, obwohl keine ihrer gewählten Kanten im globalen Pfad 1–2–3–4 vorkommt. Der erste Fehler betrifft den Fortschritt, der zweite die Gültigkeit der Ausgabe. Die Rechnung widerlegt die Übertragung dieser Regel ohne weitere Annahmen. Sie schliesst andere Regeln auf zyklischen Netzen nicht aus.

## N396 · Was sparen die wenigen Kontakte?

Jede Kante überträgt in den zwei Richtungen s und K−s Wörter, unabhängig von der Form des Baums. Das ergibt 2(K−1) Pakete und K(K−1) übertragene Wörter. Je Knoten mit Grad d kommen K−1 Wörter an. Die d ausgehenden Pakete enthalten zusammen dK−(K−1) = (d−1)K+1 Wörter. Eingehend und ausgehend zusammen sind es dK. Die grösste Paketlänge K−1 wird an jedem Blatt als Empfang erreicht.

Bei K = 128 genügen 127 direkte Zugänge und 254 Pakete. Deren 16 256 Marken belegen 260 096 Nutzbits ohne Rahmen und Portdaten. N372 benötigt 8 128 Paarangebote und 16 256 gerichtete Sichtungen. Die Anzahl übertragener Marken stimmt mit der Anzahl dieser Sichtungen überein. Eine Sichtung wird dabei als Zugriff auf einen fremden Wert gezählt. Die räumliche Verdünnung beseitigt den quadratischen Informationsverkehr dieses Protokolls nicht. Die Zahl der Nutzbits ist weder der ganzzahlige Vorrat aus N376 noch eine Energie.

## N397 · Wo entstehen Wartezeit und Speicherbedarf?

Bei simultaner Zustellung aller aktivierten Pakete binnen einer Runde trifft u nach v in Runde eins plus der grössten Entfernung von u in S(u,v) ein. Das folgt aus dem Maximum über die Vorgängerrunden mit Anfangswert null. Der letzte Empfang im Baum liegt somit beim Durchmesser. Die Rechnung verwendet unbegrenzte parallele Portkapazität, unabhängig von der Paketlänge. Der Test vergleicht die Rundenzahl mit separaten Breitensuchen.

| Baum bei K = 128 | Runden | Höchster Grad | Höchste gesendete Wortzahl eines Knotens |
|---|---:|---:|---:|
| Pfad | 127 | 2 | 129 |
| Binärbaum mit Elternindex ⌊(i−1)/2⌋ für i ≥ 1 | 13 | 3 | 257 |
| Stern | 2 | 127 | 16 129 |

Der Elternindex baut nur den Testbaum auf. Der Stern setzt eine zentrale Anschlussstelle voraus. Wer alle empfangenen Listen aufbewahrt, hält am Schluss mit dem eigenen Wert K Wörter, bei 128 Stämmen 2 048 Bit je Stamm und 262 144 Bit insgesamt. Hinzu kommen etwa je ein Empfangs- und Sendestatusbit pro Port, insgesamt 4(K−1) Bits, sowie Listengrenzen, Sortierarbeit, Ausgabepuffer und Kanalzustände. Das ist eine Teilbilanz einer Implementierung. Die Wellenrechnung bewahrt zu Prüfzwecken alle versandten Pakete auf. Sie misst keine Hardware.

## N398 · Wie teuer wäre die spätere Nutzung des gewählten Pfades?

Zusatzexperiment nach der Wahl. Pro gewähltem Paar soll eine einzelne Nachricht einmal entlang des eindeutigen Zugangsweges laufen, ohne Bündelung. Auf dem Zugangspfad mit K = 2m Positionen kann ein Schnitt nach i Positionen von höchstens min(2i, 2(K−i), K−1) Ausgabekanten überquert werden. Auf jeder Seite hat jede Position höchstens zwei Ausgabenachbarn. Der Gesamtweg ist die Summe der Überquerungen über alle Schnitte, also höchstens 2m²−1.

Die Schranke ist scharf. Die Marken steigen in folgender Reihenfolge der einsbasierten Positionen. Zuerst kommen m und 2m, dann für j von 1 bis m−1 jeweils j und 2m−j. Die Seiten wechseln bei jedem Schritt. Für jeden nichtmittleren Schnitt liegen alle Positionen der kleineren Seite im Inneren des Ausgabepfades und keine zwei von ihnen folgen aufeinander. Damit sind alle Schranken gleichzeitig erreicht. Für K = 2, 4, 6, 8 prüft das Programm zusätzlich jede Reihenfolge.

Bei K = 128 reichen für entlang des Zugangs aufsteigende Marken 127 Einzelschritte. Die wechselnde Reihenfolge erfordert 8 191, davon 127 am Mittelschnitt. Dies sind Weglängen eines angenommenen Folgeverkehrs zusätzlich zur Auswahl. Die Auswahl allein garantiert weder geringe spätere Last noch die autonome Entstehung eines ersten Kanals. Eine physikalische Schlussfolgerung wird zurückgestellt.
