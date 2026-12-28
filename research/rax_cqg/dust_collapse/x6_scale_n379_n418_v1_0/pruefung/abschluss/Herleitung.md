# N399–408 · Wer darf schon entscheiden?

[Unabhängige Gegenrechnung](test.py) · [Vollzählung](Lauf.txt)

Hier bedeutet **fertig** eine endgültige lokale Entscheidung. Bei paarweise verschiedenen Marken benennt der Stamm seine direkten Nachbarn in der sortierten Markenfolge. Bei irgendeiner mehrfach vergebenen Marke lehnt er die Wahl ab. Eine Kante zwischen zwei Stämmen ist erst beidseitig bestätigt, wenn beide entschieden und einander gewählt haben. Das allein erzeugt noch keinen physischen Kontakt. Die Rechnung untersucht die Logik des Transports im Rahmen von Variante II mit gesetztem Λ = 0. Es gibt keine kalibrierte Zeit, Energiebilanz oder Messung in dieser Teilprüfung.

## N399 · Genügen die eigenen Eingänge?

Gegeben sind ein fester endlicher Baum mit K ≥ 2 Stämmen, vollständige unterscheidbare Anschlüsse an jedem Stamm und ein sauberer Start. Jeder Stamm hat genau eine unveränderliche 16-Bit-Marke. Nachrichten sind vollständig, wahrheitsgetreu und ihrer Quelle am jeweiligen Anschluss zugeordnet. Für u→v wartet u auf die Listen aller Anschlüsse ausser v, fügt die eigene Marke hinzu und sendet die sortierte Liste einschliesslich aller Wiederholungen genau einmal. Blätter können sofort senden. Ausstehende Sendepflichten bleiben auch nach einer eigenen lokalen Entscheidung bestehen.

Schneidet man uv, so enthält u→v genau die Marken der u-Seite. Das gilt für ein Blatt direkt. Für eine grössere Seite zerfällt sie in u und die disjunkten kleineren Seiten seiner übrigen Anschlüsse. Einsetzen der dortigen Listen beweist die Aussage induktiv. Daher genügen am Ziel die eigene Marke und je eine Liste aller eigenen Anschlüsse. Das Verfahren braucht weder den Wert K noch eine gemeinsame Uhr. Es setzt die Geschlossenheit des Baums und die korrekte Portmenge voraus. Aus einem einzelnen fertigen Postfach kann man diese Netzvoraussetzungen nicht ableiten.

## N400 · Hält das bei jeder legalen Reihenfolge?

Für die Gegenrechnung trennen wir die Zustelllogik von den Zahlenwerten. Ein Bit je Richtung bedeutet, dass die erste gültige Kopie zugestellt wurde. Eine Zustellung ist möglich, sobald alle vorgelagerten Richtungen ausser der Gegenrichtung angekommen sind. Eine tatsächlich dazwischenliegende Sendepause lässt sich in die Zustellverzögerung aufnehmen. Der Prüfer zählt jede legale Folge dieser Erstzustellungen über die Summe der Anzahlen ihrer Vorgänger. Kopien und Zeitpunkte gehen nicht in diese Zählung ein.

Ein zweiter Rechenweg richtet für jeden Beobachter v probeweise alle Baumkanten auf v aus. Die so erhaltene Menge D(v) enthält K−1 Richtungen. Nach N399 hängen genau diese Richtungen voneinander bis zum Eingang bei v ab. Das lokale Kriterium muss daher in jedem erreichbaren Zustand äquivalent dazu sein, dass alle Bits von D(v) gesetzt sind. Die Wurzel v dient nur dem Prüfer.

Alle zusammenhängenden Mengen aus K−1 ungerichteten Kanten unter K beschrifteten Stämmen wurden für K = 2 bis 6 untersucht. Bei K = 6 erfüllen alle 55 308 Zustände der 1 296 Bäume die Äquivalenz. Die Zählung ergibt 1 944 000 vollständige Zustellfolgen und 30 246 Zustände mit einigen, aber nicht allen fertigen Stämmen. Zustände werden je Baum einmal gezählt. Die Anzahlen definieren kein physikalisches Mass.

## N401 · Was ist eine Kopie?

Pro Anschluss und Durchgang zählt nur die erste gültige Nachricht. Ein bereits gesetztes Empfangsbit bleibt gesetzt. Eine inhaltsgleiche Wiederholung am selben Anschluss ändert deshalb keine Abhängigkeit. Der Versuch wiederholt die linke Liste [3] ein- bis 32-mal. Bei eigener Marke 1 bleibt der rechte Anschluss offen. Erst [2] von rechts führt zur Wahl von 2. Die Liste [2, 2] von rechts erzwingt dagegen Ablehnung. Gleiche Einträge innerhalb einer Liste sind verschiedene Vorkommen. Widersprüchliche oder beschädigte Nachrichten sind ausserhalb dieses Befunds.

## N402 · Reicht ein Empfangszähler?

Am Zentrum eines Dreierbaums kann die Folge [3], [3] zweimal von links stammen oder einmal von jeder Seite. Im ersten Fall fehlt die rechte Meldung, etwa [2]. Im zweiten ist die Kollision endgültig. Die Folge der Inhalte und die Anzahl sind gleich. Wer jetzt allein aufgrund dieser Daten eine endgültige Entscheidung trifft, kann die beiden Fälle nicht zuverlässig trennen. Unterscheidbare Eingänge mit Belegungszustand umgehen das Problem. Dies ist kein allgemeiner Speicher-Minimalitätsbeweis.

## N403 · Wen blockiert eine einzelne verlorene Meldung?

Fällt nur u→v dauerhaft aus, enthält D(w) diese Richtung genau dann, wenn w auf der v-Seite des Schnitts liegt. Bei sonst garantierter Verarbeitung und Zustellung werden deshalb genau die Stämme der u-Seite fertig. Alle anderen bleiben offen. Die Gegenrechnung sperrt pro Versuch eine Richtung und setzt alle noch möglichen Zustellungen bis zum Stillstand fort. Bei K = 6 stimmen 12 960 Sperrversuche mit der Schnittvorhersage überein. Schon am Zweierbaum kann einer sicher wählen, während der andere wartet. Eine gemeinsame unwiderrufliche Freigabe ist damit nicht bewiesen.

## N404 · Welche Gruppen können gemeinsam fertig sein?

Setze für jede Richtung vorab ein Bit, ob ihr Paket im Fall einer Sendung schliesslich ankommt. Lokale Verarbeitung sei garantiert. Ein Paket kann wegen einer früheren Sperre ungesendet bleiben. Durch Induktion von den Blättern nach innen wird v genau dann fertig, wenn D(v) ausschliesslich erlaubte Richtungen enthält. Für w auf dem Weg von u nach v gilt D(w) ⊆ D(u) ∪ D(v). Daher ist die endgültige Menge F der fertigen Stämme leer oder zusammenhängend im **Zugangsbaum**. Die Aussage bezieht sich nicht auf den sortierten Ausgabepfad.

Für K bis 5 wurden alle Erlaubnismasken bis zum Stillstand ausgewertet. Bei K = 5 sind es 125 × 256 Masken. In der letzten Spalte des Protokolls bedeutet 0 bei K = 6, dass diese grössere Maskenserie ausgelassen wurde.

| Baum mit fünf Stämmen | 0 fertig | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Stern | 208 | 33 | 4 | 6 | 4 | 1 |
| Pfad | 208 | 28 | 12 | 5 | 2 | 1 |

Die Häufigkeiten zählen auch verschiedene Erlaubnisse für nie gesendete Pakete getrennt. Sie sind bei unabhängigen fairen Bits proportional zu den Wahrscheinlichkeiten.

## N405 · Was hängt von der Baumform ab?

Zusatzannahme für diesen Test ist eine unabhängige Erlaubnis mit derselben Wahrscheinlichkeit p je Richtung. Die Wahrscheinlichkeit, dass v fertig wird, ist p^(K−1). Für u und v zusammen ist sie p^(K−1+d), denn genau auf den d Kanten ihres Verbindungswegs verlangen die beiden Beobachter entgegengesetzte Richtungen. Der Prüfer vergleicht die Grösse der Vereinigungsmenge mit dieser Formel für sämtliche Paare bis K = 6.

Für eine vorgegebene nichtleere zusammenhängende Menge S mit s Stämmen und b Randkanten gilt

    P(F = S) = p^(K+s−2) · (1−p)^b.

Alle K−s Kanten ausserhalb des inneren Teilbaums brauchen die Richtung zu S und alle s−1 inneren Kanten beide Richtungen. Sobald S fertig ist, würde jede erlaubte Gegenrichtung am Rand auch den äusseren Nachbarn fertig machen. Genau diese b Gegenrichtungen müssen daher gesperrt sein. Der Zusammenhang aus N404 schliesst dann jeden weiteren fertigen Stamm aus. Die Vollzählung bis K = 5 prüft für jede nichtleere Teilmenge und jede Anzahl erlaubter Richtungen die Anzahl freier Bitbelegungen nach dieser Formel. Für unzusammenhängende Mengen ist sie null.

Ein nichtleerer fertiger Teilbaum hat einen Stamm mehr als innere Kanten. Erwartungsbildung liefert daher

    P(mindestens einer) = K p^(K−1) − (K−1) p^K
    P(alle) = p^(2K−2).

Diese beiden Wahrscheinlichkeiten bleiben bei Wechsel der Baumform gleich, die Verteilung dazwischen kann sich ändern. Bei hypothetischem p = 0,99 und K = 128 werden rund 63,34 % der Fälle mindestens einen fertigen Stamm, aber nur 7,79 % alle aufweisen. Dies sind Formelwerte. Paketlängen, korrelierte Ausfälle und Wiederholungsversuche können das angenommene Gesetz verletzen.

## N406 · Darf die verspätete 2 noch eingreifen?

Bei einem offenen Teilnehmerkreis kann jeder endliche Verlauf mit 1 und 3 durch eine erst später sichtbare 2 fortgesetzt werden. Wer im Zweierfall garantiert irgendwann die Kante 1–3 unwiderruflich festlegt, tut dies im bis dahin identischen Dreierfall ebenfalls. Dort ist die Kante falsch. Das ist die Grenze aus N372 unter identischen beobachtbaren Präfixen.

Die Gegenprobe ändert genau die verfügbare Information. Mit einzigem Anschluss links und Liste [3] wählt 1 die 3. Mit zwei bekannten Anschlüssen wartet 1 nach [3] auf rechts und wählt nach [2] die 2. Liegt die 2 tiefer hinter dem linken Anschluss, muss schon dessen Absender warten. Eine nachträgliche Erweiterung des Baums verletzt dagegen N399.

## N407 · Gibt es eine Wartefrist?

Bei endlicher, aber unbeschränkter Zustell- und Verarbeitungszeit werden sämtliche Abhängigkeiten schliesslich erfüllt. Das folgt aus derselben Induktion wie N399. Eine einheitliche obere Frist folgt daraus nicht. Bei möglichem Verlust kann kein lokales Schweigen die endgültige Abwesenheit von blosser Verzögerung unterscheiden.

Als gesonderte Taktprobe beginnen alle gleichzeitig. Jede Richtung überträgt in einem Schritt ab Verfügbarkeit aller Voraussetzungen, unabhängig von der Listenlänge und parallel zu anderen Sendungen. Nach genau dem grössten Baumabstand zu v liegen alle Listen bei v vor. Die längste Kette beginnt an einem entferntesten Blatt. Sämtliche Bäume bis K = 6 bestätigen die Schrittzahl. Für eine externe Frist benötigt man zusätzlich einen bekannten Startbezug, eine obere Schranke für die Kettenlänge und eine garantierte Dauer pro Schritt. Eine abgelaufene Frist bei Verlust rechtfertigt höchstens Abbruch oder weiteres Warten.

## N408 · Genügt das Löschen der Empfangsbits?

Nein. Verwende an Stamm 1 links die aktuelle [3]. Rechts trifft vor der aktuellen [2] eine alte [4] ein. Ohne Durchgangstrennung wählt 1 vorzeitig die 3. Mit unterscheidbarer Durchgangsnummer verwirft er die alte Liste und wählt die 2. Der Test simuliert beide Varianten. Bereits eine einzige alte Kopie widerlegt damit eine Freigabe allein aufgrund geleerter Postfächer.

Erforderlich ist hier eine gegen Verwechslung gesicherte Trennung der Läufe, etwa durch nachweislich leere Kanäle oder während der gesamten Restlaufzeit alter Kopien eindeutige Kennungen. Ein endlicher umlaufender Zähler mit unbegrenzt alten Paketen bietet diese Gewähr allein nicht. Erzeugung, Abstimmung und physische Rückstellung solcher Kennungen folgen nicht aus dem Abschlusskriterium. Die autonome Wiederverwendung bleibt offen.
