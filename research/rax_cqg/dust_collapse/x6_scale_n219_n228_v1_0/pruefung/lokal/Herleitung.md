# N219–221 · Wie viele gleiche Angebote werden angenommen?

[Prüfer](test.py) · [Protokoll](Lauf.txt) · [Doppelweg N216–217](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1133696efe9f7ab1f4a079537ba0b2770f8ce214/research/rax_cqg/dust_collapse/x6_scale_n209_n218_v1_0/pruefung/variation/Herleitung.md)

## N219 · Was eine einzelne Kopie entscheiden kann

Ein Angebot benennt einen möglichen neuen Ort mit einem abgeschlossenen Vorgängerideal. Akzeptanz ist die Entscheidung über dieses eine Angebot. Erzeugung umfasst auch, wie viele Angebote entstehen und wie aus positiven Entscheidungen wirkliche Orte werden. Im ersten Versuch erzeugt jede Annahme einen eigenen Ort. Die Eingabe besteht nur aus der strikten Vergangenheit des Kandidaten mit ihren unveränderlichen Protokollen und dessen eigenen identischen Daten. Es gibt keinen Ausführungszähler, keine Kennung der Kopie und keine Einsicht in unvergleichbare Ereignisse.

**Ausschluss.** Eine deterministische, unter Umbenennung kovariante Einzelentscheidung nimmt bei n gleichen Angeboten entweder null oder alle n an. Die Eingaben stimmen bis auf Umbenennung überein, also sind alle Ausgabebits gleich. Dies gilt auch für eine wiederholte Anfrage nach der ersten Geburt, solange der erste Ort weiterhin ausserhalb der Vergangenheit der zweiten Kopie liegt. Chronologisch spätere Verarbeitung ändert diese Eingabe nicht. Ist der zweite Ort kausal nach dem ersten, sind die beiden Angebote dagegen verschieden. Ein allen gemeinsames Zufallsbit ändert bei gleicher Verarbeitung nichts an der Gleichheit der Entscheidungen.

Auch bei gleichzeitiger Vorlage des ganzen Bündels kann ein deterministisches Verfahren keine echte nichtleere Teilmenge gleichartiger Kopien auswählen, wenn alle Vertauschungen Symmetrien sind. Es kann aber eine Anzahl ausgeben, statt Kopien auszuwählen. Ein Generator, der genau einmal aufgerufen wird und bei jedem Aufruf einen ganzen Satz neuer Orte erzeugt, ist daher ein Gegenbeispiel zu einem pauschalen Erzeugungsverbot. Die Einmaligkeit seines Aufrufs ist eine weitere Voraussetzung. Eine gemeinsame Zufallsauswahl kann bei bekanntem n genau d von n Angeboten gleichverteilt auswählen. Auch das setzt Zugriff auf das Bündel voraus.

### Zwei mögliche Angebotszahlen

Gefordert sind d Annahmen, angeboten werden entweder d oder d+1 Kopien. Als Güte zählt die kleinere der beiden Erfolgswahrscheinlichkeiten. Für identisch und unabhängig verteilte Entscheidungen mit Annahmechance a betragen die Erfolge aᵈ und (d+1)aᵈ(1−a). Der zweite Ausdruck hat sein Maximum bei a=d/(d+1). Dort sind die beiden Werte gleich. Das Optimum gilt sogar bei Mischungen solcher Verfahren, da schon der zweite Erfolg die Schranke setzt.

Für eine grössere Vergleichsklasse verlangen wir nur eine austauschbare gemeinsame Bitverteilung auf d+1 Plätzen. Das Gesetz auf d Plätzen soll durch Weglassen eines beliebigen Platzes entstehen. Es darf sich nicht an die endgültige Zahl der Angebote anpassen. Sei Z die Gesamtzahl der Einsen bei d+1 Angeboten. Für die Erfolge A bei d und B bei d+1 gilt

    B = Pr(Z=d)
    A = Pr(Z=d+1) + B/(d+1)
    A + d B/(d+1) ≤ 1
    min(A,B) ≤ (d+1)/(2d+1).

Gleichheit ist auf diesem endlichen Horizont erreichbar. Mit Wahrscheinlichkeit (d+1)/(2d+1) wird genau ein gleichverteilter Platz abgelehnt, sonst werden alle angenommen. Die Zuordnung unterschiedlicher Ausgaben zu anonymen Kopien benötigt einen gemeinsamen Mechanismus. Dieser Grenzfall ist keine Konstruktion aus dem lokalen Ideal.

| Bedarf | Angebote | Unabhängig | Austauschbar bis d+1 |
|---|---|---:|---:|
| 1 p | 1 oder 2 | 1/2 | 2/3 |
| 2 k über einem h | 2 oder 3 | 4/9 | 3/5 |

Der Prüfer untersucht jedes Bitwort und jede Teilliste dieser Grössen. Bei einer unbegrenzt fortsetzbaren austauschbaren Folge fällt die Chance auf genau d positive Antworten für festes d ≥ 1 sogar gegen null. Für die Gesamtzahl Z∞ gilt wegen der Austauschbarkeit für jedes n

    n Pr(Bit 1 = 1 und Z∞=d) ≤ d Pr(Z∞=d).

Also liegt die Wahrscheinlichkeit jedes einzelnen Platzes, bei Z∞=d eine Eins zu tragen, bei null. Die abzählbare Vereinigung ergibt Pr(Z∞=d)=0. Die Ereignisse „mindestens d Einsen bis Platz n“ und „mindestens d+1 Einsen bis Platz n“ wachsen entsprechend gegen Ereignisse derselben Wahrscheinlichkeit. Ihre Differenz liefert die Behauptung.

## N220 · Speicher nur für eine genau definierte Aufgabe

Betrachtet wird ein deterministischer Automat mit festem Anfangszustand, der eine einzige Art von Anfrage seriell verarbeitet. Er muss an jedem endlichen Präfix der Länge n genau min(n,d) Einzelannahmen geliefert haben. Auch die Möglichkeit, bei null Angeboten keinen Ort zu erhalten, ist damit explizit. Die d+1 Restkapazitäten 0 bis d genügen. Zwei verschiedene Reste i < j müssen unterscheidbar sein. Bei weiteren i+1 Anfragen unterscheidet sich die Antwort auf die letzte. Somit sind d+1 Zustände notwendig.

Bei unabhängig wiederholbaren, bereits unterscheidbaren Anfragelisten für p und die drei h als Quellen von k ergeben sich 2·3³ = 54 erreichbare Zustände. Zwei verschiedene Vektoren unterscheiden sich an mindestens einem Schlüssel, und eine Fortsetzung nur an diesem Schlüssel trennt sie. Das Programm prüft alle Zustandspaare. Sechs Bits reichen für eine gemeinsame Binärkodierung. Vier getrennte Register fester Breite benötigen 1+3·2 = 7 Bits. Die Schlüssel selbst, deren Erzeugung und die übrigen Rollen sind dabei nicht mitgerechnet. Das ist keine Untergrenze für die Physik. Für die reine Obergrenze ohne Ausführungspflicht genügt ein Automat, der alles ablehnt.

Ein unveränderlicher Schlüssel kann Anfragen gruppieren. Um den Verbrauch zu merken, muss der Automat aber seinen Zustand ändern und konkurrierende Zugriffe zusammenhängend prüfen und verbuchen. Zwei getrennte Leser desselben freien Platzes könnten beide zustimmen. Ein solcher Automat ist eine Zusatzannahme jenseits eingefrorener Zeitprotokolle.

## N221 · Bedarf und bisheriger Verbrauch sind verschiedene Daten

Im 100er-Aufbau hat ein k genau einen direkten Elternort und 26 strikte Vorgänger. p hat sechs direkte Eltern und 25 Vorgänger. Innerhalb einer festen Elternliste sehen die beiden k dieselben Daten. Ebenso sehen p und die zusätzliche Kopie im 101er-Fall dieselben Daten. Der Prüfer bildet für diese Orte die offenen Intervalle und alle Beiträge an frühere Uhren neu. Die gerundeten Zeiten stammen aus der Gegenrechnung von N218.

| Rolle | M | Gewicht | −M²/4 | Beitrag an e des ersten Zweigs |
|---|---:|---:|---:|---:|
| p | 200,794655 | 0,380011 | −10079,623396 | +942,861002 |
| k im ersten Paar | 67,530783 | 0,127804 | −1140,101675 | −610,615278 |

Gleichheit zwischen Kopien folgt exakt. Der Term eines neuen Ortes hängt bei festen übrigen Daten nur von seinem Ideal und seiner Zeit ab. Alle strikten Zwischenorte liegen bereits in diesem Ideal. Damit sind auch die Beiträge zur Ableitung an den Vorgängern identisch. Die Zahlen betreffen den angegebenen reduzierten Anteil, die vollständige Wirkung wird in N223 geprüft. Die Summe an e kann nachträglich eine Kopie verraten. Sie ist keine beim damaligen e gespeicherte Mitteilung für den Kandidaten. Auch s sieht in beiden Fällen dieselben 59 Vorgänger.

### Eine bewusste Anpassung an die bekannte Bauform

Eine vorgeschlagene Obergrenze lässt sich sogar ohne Zeit, Gewicht oder Rollenname aus der Ordnung berechnen. Für jeden direkten Elternort y des Kandidaten bestimme dessen eigene direkten Eltern. Sind es weniger als zwei, setze a(y)=1. Sonst zähle die maximalen Elemente der gemeinsamen strikten Vergangenheit dieser Eltern und nimm mindestens eins. Als Wert des Angebots verwende das Minimum aller a(y), bei leerer Liste eins.

Für k ist y=h. Dessen zwei g haben A₇ und B₇ als maximale gemeinsame Vorfahren, also ergibt sich zwei. Für r ist y=q. Die beiden ℓ haben nur h als maximalen gemeinsamen Vorfahren. Für s liefern die r jeweils eins, auch wenn p zwei liefert. Bei den übrigen Rollen ergibt sich ebenfalls eins. In allen getesteten Doppelwegen mit 4, 6, …, 18 Zielzweigen entspricht der Wert je Elternliste der Zahl der tatsächlich eingeplanten neuen Orte. Beim 100er-Aufbau sind es 23 Orte für 20 verschiedene Listen. Die Prüfung bei 18 Zweigen ist rein kombinatorisch, das unzulässige Schlussgewicht aus N217 bleibt bestehen. Die Definition benutzt nur Ordnungsoperationen. Eine Umnummerierung in umgekehrter Reihenfolge wird zusätzlich überprüft.

**Gegenprobe.** Schon die ursprünglichen sechs e haben dieselben Eltern A₇ und B₇. Die Regel liefert eins statt sechs. Selbst im passenden Anbau bleibt der Wert bei jeder Wiederholung gleich. Ein statischer Richtwert für eine angebotene Liste kann also in dieser Familie zu allen Anbauten passen, ohne die Präparation, das Angebot der richtigen Listen, den Verbrauch oder die Erzeugung zu erklären.
