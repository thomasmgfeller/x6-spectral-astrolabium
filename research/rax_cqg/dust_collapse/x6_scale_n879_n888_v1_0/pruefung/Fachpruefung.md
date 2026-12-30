# Kritische Fachprüfung vor N883 · 30. Dezember 2026

Geprüft wurden die [Messgrenze](Nulltest.md), die [Wandlergleichungen](Algebra.md), die beiden Rechenwege [motor.py](motor.py) und [kontrolle.py](kontrolle.py) sowie die [Referenzrechnung](referenz.py) gegen den [Prüfplan](Pruefplan.md). Diese Prüfung ist eine fachliche Durchsicht mit Abgleich der Ergebnisintervalle. Sie ist keine dritte unabhängige Simulation.

## Versuchsgrenzen

* Im passiven Aufbau genügt ein einziger Zeitpunkt für den Gegenbeweis zum geforderten ganzen Fenster. Das Messpaar der Nullbahn liegt bei 0,005 in beiden Fehlerrechtecken. Die Impulsschranke folgt aus Integration einer Beschleunigungshülle. Eine obere Schranke für die Auslenkung allein liesse sich dafür nicht differenzieren.
* Die Last der zweiten Stufe ändert die Startbeschleunigung von W auf 2,050134. Der daraus gebildete Impulsleser trennt die freien passiven Fälle. Er liefert keine neutrale Nullanzeige und betätigt den Wandler nicht.
* In der aktiven Rechnung hängt der geschlossene Ausgangsteil bei vorgegebenem Z von keiner Unterbauvariablen ab. Eindeutigkeit sichert die gemeinsame Nullbahn. Das Subtrahieren zweier unabhängig verbreiterter Intervalle allein würde diese exakte Gleichheit nicht beweisen.

## Gegenproben für den aktiven Versuch

Die Daten in [motor.json](motor.json) und [kontrolle.json](kontrolle.json) stimmen in den Fallzahlen überein. Für drei Profile und vier Nichtnullversuche wurden die Intervalle von ΔZ, beiden Uhrkontrasten und ihren Ableitungen paarweise auf Überlappung geprüft. Alle 60 Vergleiche sind vereinbar. Die beiden Rechnungen erfüllen ihre Trennbedingungen jeweils für sich.

Der Vergleich der Kontraste verlangt dieselbe Zeit. Bei entgegengesetzten Vorzeichen liefern die in der Hauptrechnung eingeschlossenen Summen den tatsächlichen Betragszuwachs. Die Gegenrechnung trennt die führenden Zeitpotenzen ab und liefert über alle Nichtnullversuche Untergrenzen über 1,41 für das Verhältnis der Uhrkontraste und über 1,77 für das der Geschwindigkeitskontraste. Für die beiden gleichgerichteten Vorgaben β = 50 und 100 reicht das Vorzeichen allein zur Unterscheidung nicht. Aus den normierten Intervallen der Gegenrechnung beträgt der Abstand bei gleichem t mindestens

    W   (4531,45 − 2337,68) · 0,005⁴ > 1,37 · 10⁻⁶
    Y   (1437369 − 751588) · 0,005⁵ > 2,14 · 10⁻⁶.

Damit bleiben auch diese Anzeigen trotz zweimal 2 · 10⁻⁷ Gesamtfehler getrennt. Der geplante Vorzeichenleser selbst meldet für beide dieselbe Richtung. Die gemeinsame Referenz ist die aktive Nullbahn. Der Versatz betrifft das Argument ihrer Näherung. Sie wird weder in die Kräfte eingespeist noch als fehlerfrei angenommen.

## Mechanische Aussage

Die Zusatzkräfte auf W, Y und die Gegenmasse summieren sich zu null. Ihre Leistung beträgt −a² − 160 a b Ω. Wärme und Rotorenergie gleichen beide Terme aus. In C nimmt der Rotor bis zum Fensterende netto Energie auf. Verstärkung betrifft die Differenz zur Nullbahn. Eine Nettoenergieabgabe des Rotors wäre eine andere Aussage. Der formal externe Z-Kraftterm verschwindet in C exakt, auch wenn die Intervallsubtraktion derselben inneren Kraft in der Lasttabelle ein nichttriviales Intervall um null ergibt. Die Stammhalter bleiben Impulspartner.

Für den Nennversuch ergibt sich kein fachlicher Einwand gegen das Erreichen der vorab festgelegten Spezifikation. Der Schluss setzt die zusätzliche ideale Wechselwirkung am W–Y-Paar, die freien Schieber, die vorgegebene Ordnung, die Stammpräparation und die gemeinsame Referenz voraus. Die angegebenen Lastschranken gelten bis 0,010. Die gleiche Signalspezifikation belegt weder Belastbarkeit durch beliebig viele weitere Empfänger noch eine experimentelle Realisierung. Der gesonderte Entscheid bleibt N883 vorbehalten.
