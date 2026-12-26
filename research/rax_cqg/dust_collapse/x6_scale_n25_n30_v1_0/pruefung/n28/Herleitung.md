# N28 · Was misst die Uhr auf dem gewählten Weg?

Die nach N25 weitergeleitete Portion trägt zwei kleine Automaten. Das Rad schaltet von w nach w+1 modulo 5. Das Pendel geht von Position 0 über 1 nach 2 und zurück, mit gespeicherter Richtung. Diese Prozesse benutzen getrennte Zustände. Sie teilen aber den angenommenen Antrieb durch die Übergänge. Weder Energieversorgung noch eine zweite unabhängige physikalische Zeitquelle sind hergeleitet.

Wir erzeugen die Netze mit dem Modul aus N25 erneut. Zu jeder Randkante auf den Höhen 0 bis 4 gehört ein tatsächlich geborenes Kind. Auf jedem Schritt müssen die Anschlussregel und die bijektive Fortsetzung dasselbe Kind liefern. Dies gelingt bei 136 bzw. 140 Defekten, mit 544 bzw. 420 Spurenauswertungen. Die Tests umfassen auch die 7 bzw. 8 Fälle je Regel mit späterem Paarungsausfall. Die Zählungen beider Definitionen können sich überschneiden. Zu keinem Zeitpunkt wird aus zwei unabhängig gemittelten Anzeigen eine gemeinsame Bahn konstruiert.

## Phasen und Auflösung

Ab der bekannten Startstellung haben beide Automaten nach k Schaltungen die Phasen k modulo 5 und k modulo 4. Die Drehung und das Pendeln reproduzieren diese Werte einzeln. Durch die teilerfremden Perioden ist k genau modulo 20 bestimmt. Für jedes Paar von Schnitten bis 32 Schaltungen bestätigt die Rechnung die Komposition. Bei r = 1, 2, 4, 8 Teilzyklen je Übergang bleiben die fünf Anzeigen an den grossen Schnitten jeweils verschieden. Bei r = 8 liegen aber 32 Teilzyklen im Messfenster. Eine Lesung dazwischen verwechselt z.B. 0 und 20. Wenn nach einer Schaltung nur das Rad fortschreitet, passt die gemeinsame Anzeige auch zur fehlerfreien 16. Schaltung. Höhere Auflösung verlangt also einen Überlaufzähler oder weitere Information.

## Grenzen der Eichung

Bei gleichförmiger Eichung dauert ein Teilzyklus 1/r in der Einheit des ersten Übergangs. Die Restunsicherheit innerhalb eines bekannten Teilzyklus beträgt dann höchstens 1/(2r) bei Schätzung durch die Mitte. Ändert sich aber der gemeinsame Antrieb, erlauben die beiden Dauernfolgen (1, 1±1/2, 1∓1/2, 1) unveränderte Phasen an jedem Träger, auch bei Verfeinerung. Bei Rang zwei sind die Zeiten 1,5 und 2,5 zulässig, bei Rang eins, drei und vier stimmen die Zeiten überein. Der schlechteste Fehler ist daher mindestens 1/2. Der Wert 2 erreicht diese Grenze im festgelegten Band. Das Gegenbeispiel von N22 überlebt die Einführung beider Zähler. Es schliesst keine unabhängig geeichte physikalische Uhr aus.
