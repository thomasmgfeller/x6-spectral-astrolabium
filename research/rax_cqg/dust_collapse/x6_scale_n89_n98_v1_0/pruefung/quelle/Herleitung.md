# N93 und N95 · Löst die eigene Uhr die Pulse aus?

Die [Intervallkontrolle](../ablesung/Herleitung.md) arbeitet mit fest gewählten Sendeindizes. Hier steuert die lokale Uhr selbst die Auslösung. Wir verlangen drei Pulse bei exakt den Anzeigen 0, 2, 4. Der Sender und der Empfänger sind baugleich und starten bei null. Die Lösung ist ein konstruiertes Gegenbeispiel zur Eindeutigkeit. Ihre Schaltschwellen wurden nach Sichtung der Gewichte gewählt.

## Auslösung ohne Zugriff auf künftige Eingaben

Wir verwenden die vollständige [Ordnung mit d = 3](../signal/Herleitung.md) mit m = 1, 2 oder 3. Alle Stationen lesen V = 256 w/k am aktuellen Ort. Zwischen zwei Ereignissen addiert die Uhr beim Eintreffen des zweiten Ereignisses den Betrag

    h(V) = 2−r   für V = 17654,
           r     für V = 17782,
           1     sonst.

Der frei wählbare Geräteparameter erfüllt 0 < r < 2. Damit ist die Anzeige streng wachsend. Die Tabelle der unabhängigen Gegenrechnung zeigt, dass die erste Ausnahme nur an Ort 3 gilt und die zweite ab Ort 4. Die ersten Anzeigen lauten somit 0, 1, 2, 4−r, 4, 4+r, 4+2r, 4+3r. Die exakten Gleichheitstests sind idealisiert. In dieser endlichen Familie sind die drei Klassen durch positive Lücken getrennt. Beispielsweise wäre auch die Aufteilung bei 16000 und 17718 für die Schritte ab Ort 1 möglich.

Die Schwellen 0, 2, 4 werden an den Orten 0, 2, 4 erstmals erreicht, ohne Überschreiten. Der Kanal ändert nichts am Taktabstand von drei Orten. Die Ankünfte an 3, 5, 7 haben Anzeigen 4−r, 4+r und 4+3r. Beide Empfangsintervalle sind genau 2r. Folglich ist das Periodenverhältnis Z in beiden Messungen r und das Frequenzverhältnis 1/r. Dreht man die Richtung um, gilt dasselbe. Die Uhren stimmen an gleichen Indizes jederzeit überein.

## Statistische Variante mit einem Bit

Als zweite Zusatzregel speichert die Station beim ersten Schritt b = 1 genau dann, wenn V₁ ungleich 9337 ist. Das entspricht m ≠ 2. Ein Wert unter 8000 oder über 11000 würde hier dieselbe Auswahl leisten. Setze r = 1+s b/3 für s aus −1, 0, +1. Alle drei Regeln liefern bei m = 2 exakt denselben gesamten Ablauf. Bei der symmetrischen Präparation mit Varianz p ergeben sich hingegen

    E Z = 1 + s p/3,      E(ν_empf/ν_send) = 1 − p + 3p/(3+s).

Bei p = 1 ist der Frequenzfaktor für beide möglichen Armzahlen exakt 3/2, 1 oder 3/4, je nach s. Das Signalmodell und die X6-Felder sind in allen drei Fällen identisch. Das Bit liest eine Spur der Armzahl, ohne X auszulesen. Auch bei gegebenem b ist das Vorzeichen der Reaktion eine Zusatzwahl. [test.py](test.py) prüft die drei Parameter mit und ohne Bit, [18 Fälle](Lauf.txt).

## Reichweite

Diese drei Pulse testen ein endliches Zeitfenster. Für jedes spätere Paar mit Sendeindizes ab 3 sind die verglichenen Zuwächse gleich und Z = 1. Bei beliebigen Schwellen kann eine diskrete Uhr Schwellen überspringen. Wir nehmen weder eine kontinuierliche Interpolation noch eine unendliche Quelle an. Das Beispiel trennt eine reproduzierbare Änderung von Pulsabständen durch das Anlaufen einer Uhr von einer Änderung der Geometrie. Für eine selbständige Vorhersage fehlen eine physische Begründung der Ableseregel sowie ein dynamischer Sender, Kanal und Empfänger samt Energie- und Rückwirkungsbilanz.
