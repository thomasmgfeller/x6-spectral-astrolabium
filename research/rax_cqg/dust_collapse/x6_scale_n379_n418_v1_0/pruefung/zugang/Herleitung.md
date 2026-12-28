# N379–388 · Wer stiftet den ersten Kontakt?

[Programm](test.py) · [Vollzählung und Gegenproben](Lauf.txt)

Interne Strukturprüfung zu N378, Variante II mit gesetztem Λ = 0. Wir untersuchen endliche Ordnungen vor jeder Auswertung von Wirkungsableitungen. Die neue Zugangsregel ist eine Modellannahme. Die Beispiele sind keine Lösungen der X6-Bewegungsgleichungen.

## N379 · Was kann eine getrennte Komponente erfahren?

Die K Stämme haben an einer vorgegebenen Front je ein Ende. Eine lokale Aktualisierung liest nur den eigenen Zustand und Nachrichten über bestehende Anschlüsse. Neue Anschlüsse dürfen nur aus Enden entstehen, deren Daten bereits an einem Ort zusammenkommen. Der operative Kontakt meint die Möglichkeit, eine frische Entscheidung des einen Endes in die spätere Berechnung des anderen einzubringen.

Über einem Schnitt ohne Anschluss bleiben die Zustände jeder Seite von den frischen Eingaben der Gegenseite unabhängig. Dazu halte man den Anfangszustand, die lokalen Zufallsfolgen und die lokalen Verarbeitungsschritte fest. Per Induktion verändert kein einzelner Schritt diese Ununterscheidbarkeit. Auch die Regel für neue Anschlüsse greift niemals über den Schnitt. Eine Uhr oder ein gemeinsames Zufallssignal aus der Vergangenheit kann die Seiten korrelieren, aber keine frische Eingabe transportieren. Ein zusätzliches Wachstumsgesetz, das Eltern aus beiden Seiten zusammenführt, läge ausserhalb dieses Ausschlusses.

## N380 · Welche frühere Relation könnte ein Paar auszeichnen?

Wir setzen eine zweistufige Ordnung mit unvergleichbaren Eltern und darüber den K Enden an. Beide Schichten sind festgelegt. Für jeden Elternort p sei F(p) die Menge seiner direkten Nachfolger an dieser Front. Der einfache ungerichtete Graph G enthält genau die Paare {i,j}, für die F(p) = {i,j} bei wenigstens einem p gilt. Mehrfache Zeugen zählen einmal. Die Prüfung verwirft einen Rundruf an sechs Enden und private Eltern. Wiederholung eines Paarzeugen ändert G nicht.

Diese Regel identifiziert mögliche Partner anhand der gesamten Inzidenz. Dem einzelnen Ende kann bereits die Anzahl anderer Nachfolger seines Elternorts unbekannt sein. Für die Nutzung braucht es zusätzlich einen erkennbaren Anschluss und eine Übertragungsregel in die Zukunft. Keine Nachricht läuft zu einem vergangenen Ereignis zurück.

## N381 · Welche Kosten verbergen sich in dieser Vorgeschichte?

Jeder einfache Graph ist darstellbar. Man setze pro Kante einen eigenen Elternort, dessen einzige Nachfolger die beiden Enden sind. Umgekehrt kann jeder berücksichtigte Elternort nur eine Kante bezeugen. Bei m Kanten sind daher mindestens m solche Eltern und 2m Inzidenzen erforderlich und in dieser Klasse hinreichend. In einer Ordnung mit isolierten Enden bleibt deren Zugehörigkeit zur Front vorgegeben. Die Rechnung bepreist weder ihre private Vorgeschichte noch eine technische Realisierung der Übertragung.

Für eine einzelne erste Übertragung genügt unter der Zusatzannahme nutzbarer Anschlüsse ein Paarzeuge mit passender gerichteter Zustellung. Ohne einen solchen Zeugen lässt die neue Regel keine Übertragung zu. Die freie Wahl des Graphen verschiebt die physikalische Ursprungsfrage auf die Elternordnung.

## N382 · Wie dünn darf das Netz sein?

Soll jede Eingabe jedes andere Ende erreichen können, muss G zusammenhängen. Eine neue Kante senkt die Anzahl der Komponenten um höchstens eins. Von K Einzelteilen braucht man mindestens K−1 Kanten. Gleichheit bei Zusammenhang ergibt einen Baum, denn aus einem Kreis liesse sich eine Kante entfernen und die Schranke unterschreiten. Bei nutzbaren Kanälen in beiden Richtungen und zuverlässiger Weiterleitung genügt der eindeutige Baumweg für Erreichbarkeit. Das gilt auch für einen Stern und garantiert keine geringe Spitzenlast.

Bei K = 128 liefert diese Untergrenze 127 Paarzeugen mit 254 Inzidenzen. Die 8 128 Angebote von N378 sind eine andere Ressource. Die Zahlen allein belegen keine Verringerung der gesamten Wirkung.

## N383 · Sehen alle Enden den Zusammenhang?

Der Sechserring und zwei getrennte Dreiecke haben je sechs Paarzeugen. Jedes Ende sieht in seiner eigenen strikten Vergangenheit zwei unvergleichbare Eltern. Selbst die Angabe, dass jeder Elternort zwei Nachfolger hat, unterscheidet die Fälle lokal nicht. Der Erreichbarkeitstest von Ende 0 findet sechs bzw. drei Enden. Ohne weitere Information kann kein rein auf dieser lokalen Ansicht basierendes Urteil den Zusammenhang für beide Eingaben richtig bescheinigen. Der Test gestattet keine globale Identifikation von Elternnamen aus einer einzelnen lokalen Ansicht.

## N384 · Wann verträgt sich eine Baumwahl mit allen Umbenennungen?

Wir fragen nun nach einem Spannbaum ausschliesslich aus Kanten von G. Auf der Eingabeklasse mit genau einem Elternort je Kante und ohne weitere Marken wirkt auf den Enden genau die Automorphismengruppe H von G. Jede Graphsymmetrie nimmt die Eltern entsprechend mit. Eine deterministische Wahl, die mit Umbenennungen mitwandert, muss unter H als Kantenmenge fest bleiben. Das ist auch hinreichend für die Existenz einer solchen Wahl auf der Isomorphieklasse. Wähle auf einem Repräsentanten einen invarianten Baum und transportiere ihn mit einem Isomorphismus. Zwei Transporte unterscheiden sich am Ausgangspunkt nur um eine Symmetrie, also stimmen die Bilder überein.

Das ist ein Existenztest mit globalem Wissen. Ein lokales Verfahren ist dadurch noch nicht gegeben. Auf dem vollständigen Graphen mit K ≥ 3 etwa bildet die Menge aller Kanten eine einzige Bahn. Weder die leere noch die volle Auswahl ist ein Spannbaum.

## N385 · Gibt es ein exaktes Kriterium ohne Aufzählung aller Bäume?

Für jedes Ende v sei Hᵥ die Gruppe aller Elemente von H, die v festhalten. Starte separat mit jedem unter ganz H festen Ende und jeder unter ganz H als Menge festen Kante samt ihren Enden. Ergänze in jeder Runde alle noch fehlenden v, für die mindestens ein bereits erreichter Nachbar u von jedem Element aus Hᵥ festgehalten wird. Ende bei Stillstand.

**Kriterium.** Ein H-invarianter Spannbaum existiert genau dann, wenn mindestens ein Start alle Enden erreicht.

*Hinrichtung.* In einem invarianten Baum bleibt beim gleichzeitigen wiederholten Streichen aller Blätter bis auf einen oder zwei Knoten ein fester Knoten oder eine mengenweise feste Kante. Jeder übrige Knoten v hat einen eindeutigen nächsten Schritt zur Mitte. Jede Symmetrie aus Hᵥ muss diesen Nachbarn festhalten. Induktion über den Baumabstand zur Mitte beweist Erreichbarkeit.

*Rückrichtung.* Die erreichten Mengen sind unter H invariant, da die Stabilisatoren beim Transport durch h in die Stabilisatoren der Bildpunkte übergehen. Für jede Bahn neu erreichter Knoten wähle bei einem Vertreter v einen zulässigen Nachbarn u aus einer früheren Runde. Verbinde hv mit hu für alle h aus H. Die Wahl ist eindeutig transportierbar, denn zwei Abbildungen mit gleichem Bild von v unterscheiden sich um ein Element von Hᵥ. Jede Ergänzung hat genau eine Elternkante zu einem schon angebundenen Knoten. Zusammen mit der anfänglichen Kante, falls vorhanden, entsteht ein zusammenhängender, kreisfreier und invarianter Graph.

Die Gruppe ist hier vorgegeben oder vollständig berechnet. Über ihre Berechnungskosten in grossen Netzen wird keine Effizienzaussage getroffen.

## N386 · Reicht ein eindeutig erkennbares Ende?

Das Quadrat 0–1–2–3–0 erhält an 0 das Blatt 4. Der einzige Knoten vom Grad drei ist 0. Die Spiegelung vertauscht 1 und 3. Von 0, von 4 oder von der Kante {0,4} erreicht das Kriterium alles ausser 2. Beim Start 2 fehlen dagegen 0 und 4. Das Entfernen einer einzelnen Quadratkante bricht immer die Spiegelung. Die direkte Gegenrechnung findet keinen invarianten Spannbaum.

Markiert man zusätzlich 1, bleibt nur die Identität. Dann sind alle vier Spannbäume invariant. Eine unterscheidbare Portreihenfolge, ein Rang oder eine Adresse kann diese Zusatzinformation einschmuggeln. Die Nummern im Test dienen allein der Darstellung.

## N387 · Stimmen Kriterium und direkte Zählung überein?

Für K von zwei bis sechs wurden sämtliche einfachen Graphen nach Umbenennung gruppiert. Für jeden Repräsentanten prüft das Programm alle K! Permutationen samt umgekehrter Elternliste, zählt die verschiedenen Bilder und kontrolliert Bahngrösse mal Gruppenordnung. Es vergleicht N385 für jede zusammenhängende Klasse mit einer getrennten Suche über sämtliche Teilmengen von K−1 Kanten unter derselben Gruppe. Beide Wege stimmen überein. Für jeden bereits baumförmigen Repräsentanten trennt die Entfernung jeder einzelnen Kante das Netz.

| K | alle | zusammenhängend | davon mit Start | davon mit invariantem Spannbaum | schon Baum |
|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 1 | 1 | 1 | 1 |
| 3 | 8 | 4 | 3 | 3 | 3 |
| 4 | 64 | 38 | 34 | 28 | 16 |
| 5 | 1 024 | 728 | 695 | 505 | 125 |
| 6 | 32 768 | 26 704 | 25 683 | 18 438 | 1 296 |

Die Tabelle zählt beschriftete Graphen. Bei sechs Enden entfallen auf die 112 zusammenhängenden Isomorphieklassen 7 245 beschriftete Fälle mit mindestens einem Start, aber ohne erfolgreiche Baumwahl, und 1 021 ganz ohne Start. Ein physikalisches Mass über Vorgeschichten ist offen.

## N388 · Was dürfen die folgenden Versuche voraussetzen?

Wir übergeben einen bereits zusammenhängenden endlichen Baum mit vollständig bekannten lokalen Anschlüssen. Jeder Anschluss führt zu genau einem Nachbarn und erlaubt Nachrichten in beide Richtungen über jeweils spätere Ereignisse. Eine Wurzel, eine Rangfolge der Anschlüsse und ein zentraler Verteiler sind dafür entbehrlich. Zusätzliche Marken für die spätere Ausgabe dürfen nicht rückwirkend die Wahl dieses Baums begründen.

Die Folgetests gelten bedingt auf diese Eingabe. N385 betrifft die deterministische Ausdünnung eines vorgegebenen Graphen. Die Möglichkeit, mit Zyklen zu arbeiten, bleibt ebenso offen wie ein anderes physikalisches Gesetz für gemeinsame Nachfolger. Den Schluss auf eine autonome Erzeugung der ersten Verbindung brechen wir ab. Es fehlen ein solches Gesetz und die dynamische Bilanz der vorgelagerten Eltern und Anschlüsse. Kein Raumzeitgebiet, keine kalibrierte Dauer, keine Verfeinerung und kein neuer physikalischer Vertragsentscheid.
