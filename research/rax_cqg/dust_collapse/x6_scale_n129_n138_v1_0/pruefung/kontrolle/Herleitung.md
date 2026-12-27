# N138 · Wann fehlt die Energie am richtigen Ort?

Interne Gegenrechnung zu Teil A des [Prüfplans](../Plan.md). Die Fragestellung, die Daten aus N119–128 und der Prüfplan waren bekannt. Der Rechenweg entstand getrennt von der Hauptrechnung. Die nachträglichen Zeugen und die zusätzliche Leitung sind explorative Kontrollen. Alle Energien stehen in Einheiten von E₀.

## Zwei getrennte Rechnungen

1. Schreibe w[j] = x[j+4]. Aus den D-Zeilen von N122 und N123 berechnet der Prüfer bei jedem Schritt j den nächsten Zeitwert direkt. Für den Befehl sind nur die acht Werte w[j−14] bis w[j−7] und die sechs letzten Befehle verfügbar. Aus diesen Daten prognostiziert er die fehlenden Werte bei angenommener Fremdlast null und setzt den nächsten prognostizierten Wert auf null. Nur die tatsächliche Strecke erhält den Impuls. Aus Ruhe folgen in beiden Sektoren sieben von null verschiedene w und genau acht Befehle c[j] bei j = 7 bis 14 für Amplitude eins. Nach dem Verschwinden der belegten Register bleibt ohne neue Eingabe alles in Ruhe.
2. Die acht Amplituden aus N121 stehen als Spaltenvektor mit zwei Speichern und zwei Dreierleitungen bereit. Der erste ankommende Platz bei A beginnt mit eins. Die Matrix M hat acht Spalten und zehn Zeilen. Die ersten acht Zeilen liefern den Folgezustand, die letzten beiden die entnommenen Wellen. Bei Entnahme wird jede neu gemischte lokale Amplitude z auf 3z/5 und 4z/5 aufgeteilt. Die letzte Komponente liefert die Gutschrift (4z/5)²/2. Ohne Entnahme bleiben z und null. In beiden Fällen prüft [test.py](test.py) alle Einträge von MᵀM = 625 I. Die reale Abbildung ist M/25. Für alle 32 Schritte stimmen verbleibende Wellenenergie und kumulierte Gutschriften zusammen exakt mit 1/2 überein.

## Welche Grenze bindet?

Gᵢ(j) bezeichnet die bis einschliesslich j gewonnene Energie in Arm i. C(j) ist die Summe der c[h]² bis einschliesslich j je Arm. Ein reiner Sektor liefert an beiden Armen betragsgleiche Befehle. Bei Amplitude a ≠ 0 erfolgt daher jede Entnahme im gleichen Zeitfenster, unabhängig vom Vorzeichen und der Grösse von a. Bei a = 0 ruht der Antrieb ohne Entnahmen. Das Quadrat der zulässigen Amplitude ist für lokale Tanks durch das Minimum von Gᵢ(j)/C(j) über beide Arme und alle acht Befehlszeiten sowie 1/c[j]² für die Kraft begrenzt. Alle Bedingungen sind gemeinsam hinreichend für die spezifizierte Paararbeit und Kraft. Die erste Verletzung beendet den Versuch.

| Sektor | lokale Betragsgrenze | bindender Ort | nur Kraft | beide Tanks ohne Laufzeit gemeinsam |
|---|---:|---|---:|---:|
| gleichsinnig | 0,000171904421 | A bei 10 | 0,000729325318 | 0,000200376384 |
| gegensinnig | 0,094945187074 | B bei 9 | 0,562948103495 | 0,099084934617 |

Alle Werte sind auf zwölf Nachkommastellen abgerundet. Die [Protokolldatei](Lauf.txt) enthält die exakten Quadrate der lokalen Grenzen und Kraftgrenzen. Bei den geplanten Amplituden 1, 1/1024, 1/4096, 1/16384 und 0 sind die ersten Abbrüche gleichsinnig 7, 7, 9, keiner, keiner und gegensinnig 7, keiner, keiner, keiner, keiner.

## Nachträgliche Gegenbeispiele

Der gleichsinnige Impuls 1/5000 und der gegensinnige Impuls 49/500 halten die Kraftgrenze ein. An jedem Schnitt reicht die Summe beider bis dahin gewonnener Guthaben für beide Kosten zusammen. Am Ende des ungestörten Referenzpfads reichen selbst beide lokalen Gutschriften für ihre jeweiligen Gesamtkosten. Trotzdem fehlt bei 10 Energie in A beziehungsweise bei 9 in B. Nach dem Abbruch bezeichnen spätere Werte nur den Vergleichspfad.

## Getrennte Variante mit einer zusätzlichen Energieleitung

Als günstige Annahme dürfen sich die Tanks verlustfrei Energie senden, mit Laufzeit drei, ohne Leistungsgrenze und ohne anfängliche Leitungsenergie in diesem Zusatzkanal. Der ursprüngliche Mischvorgang bleibt unverändert. Betrachte A bis r und B bis s mit |r−s| ≤ 3. Jede dort erhaltene Sendung muss im erfassten Teil der Gegenseite abgeschickt worden sein. Beim Zusammenzählen dieser beiden Abschnitte kann keine netto positive Energie von ausserhalb des Schnittes hinzukommen, ausser den Gutschriften aus dem ursprünglichen Speicher. Damit ist notwendig

    a² (C(r) + C(s)) ≤ G_A(r) + G_B(s).

Die Prüfung aller Paare von 6 bis 14 mit positivem Nenner ergibt die folgenden notwendigen Grenzen. Ein einzelner Transport belegt zusätzlich die Erreichbarkeit im idealen Zusatzmodell.

* Gleichsinnig binden r = 10 und s = 9. Schreibe ρ für den Quotienten der rechten Seite durch C(10)+C(9). Die Grenze √ρ beträgt abgerundet 0,000186750774. Sende in Schritt 7 die Menge G_B(9) − ρ C(9) ≈ 0,016712167375 von B nach A. Sie kommt vor der Zahlung bei 10 an. Der Betrag ist vorab fest berechenbar. Der Prüfer zeigt an allen Schnitten nichtnegative Restguthaben und erfasst auch die unterwegs befindliche Energie. Für kleinere von null verschiedene gleichsinnige Impulse reicht derselbe Transfer, weil alle Gutschriften unverändert und die Kosten kleiner sind.
* Gegensinnig binden r = 6 und s = 9. Vor der ersten möglichen Ankunft reicht das Guthaben am Ort B nur bis zur ursprünglichen lokalen Grenze. Diese Grenze ist ohne Zusatztransport erreichbar.

Beide nachträglichen Gegenbeispiele bleiben damit auch bei erlaubtem Energieaustausch mit dieser Laufzeit ausser Reichweite. Die Variante betrifft vorher festgelegte reine Einzelimpulsversuche. Ein realer Schalter, die Steuerung, die Belastung der Zeitgleichung und die Wiederverwendung der freien Massen bleiben physikalisch offen.
