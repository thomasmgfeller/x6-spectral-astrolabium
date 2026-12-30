# N885 · Was bei ungenauer Präparation verloren geht

[Lokale Festlegung](Fehlerplan.md) · [Rechnung](fehler.py) · [Daten](fehler.json) · [Nennversuch](N883.md)

## Gegenbeispiel für die Neutralität

Bereits bei konstantem Z, w′(0) = 10⁻⁵ und c(0) = −10⁻⁵, sonst unverändertem Start, greift der Wandler mit der Zusatzkraft −0,032 an Y an. Die gemeinsame Referenz hat dort zu Beginn Zusatzkraft null. Am linken Fensterrand liegt die wirkliche Änderung von Y gegenüber der nominalen Nullbahn in Millionsteln in

    [−0,399684517 / −0,399684504].

Dieser Einschluss stammt aus der vollständigen Bewegung, nicht aus der Anfangsbeschleunigung allein. Er liegt auch nach Addition von 0,1373 Millionsteln Ablesefehler und 0,01 Millionsteln Speicherfehler unter −0,2. Der Leser gibt ein negatives Signal, obwohl Z konstant ist. Schon dieser zulässige Start widerlegt die volle Robustheit. Bei verschiedenen Startwerten der Ausgangsgruppe greift auch das Eindeutigkeitsargument für identische Vorgaben nicht mehr.

## Was dennoch gesichert bleibt

Es gelten unabhängige Fehler bis 10⁻⁶ in jeder freien Lage und 10⁻⁵ in jeder Geschwindigkeit einschliesslich Rotor und Gegenmasse. Die 198 Stammhalter bleiben unverändert. Die beiden zyklischen Koordinaten sind beliebig, die Startwärme liegt in [0, 10⁻⁶]. Der konstante und die drei anderen Z-Verläufe in A und B sind exakt vorgeschrieben. In C stören wir auch Z. Die unveränderte nominale Referenz hat das Fehlerbudget aus [Referenz.md](Referenz.md). Der zusätzliche Startspeicherfehler von 10⁻⁸ bleibt damit innerhalb des Gesamtbudgets von 2·10⁻⁷. Dies ist ein Test der synchronen Auslese. Fehler ganzer Kurvenspeicher aus N884 werden nicht unterstellt.

Wie in [N882](Einschluss.md) enthält jede Zeile die ganze jeweilige Gruppe. Im Störversuch bedeutet das eine gemeinsame **Hülle**, keine Gleichheit der Komponenten. Ein Term 3h² steht bei drei verschiedenen Werten für eine Summe von drei Quadraten. Jede einzelne Faltung liegt im selben Intervall, ihre Summe im Dreifachen. Ebenso werden Terme mit −27 als drei Beiträge mit −9 begrenzt. Für die ausgewählten X sind die Einzelreaktionen in den jeweiligen gemeinsamen Intervallen enthalten. Das gilt induktiv für alle Taylorgrade und den Rest. Für jede Uhr wird die Änderung durch Integration ab null geführt, während die Kräfte mit den tatsächlichen unsicheren Lagen berechnet werden. Dadurch wird der Anfangsfehler der Lage nicht zweimal gezählt.

Die übrigen sechs X erfüllen einzeln h″ = −16(M+16h²)h mit M wie in motor.py. Zweimalige Integration schliesst einen ersten Austritt aus |h| ≤ 2·10⁻⁶ aus. Die Bewegung bleibt mit allen übrigen Koordinaten in den von [kontrolle.py](kontrolle.py) geprüften unabhängigen Lageboxen. Deren Graph-, Ordnungs-, Gewichts- und Lastnachweise gelten weiter. Die neuen Geschwindigkeitskräfte und Speichergrenzen prüft der Integrator direkt. Die Zuordnung zu den drei Profilen benutzt nur die Inzidenzen und gemeinsame Fehlerschranken. Die Hüllen erfassen daher wieder alle 296 Eingaben.

Für sämtliche Nichtnullvorgaben und C folgen im ganzen Fenster mit korrektem Vorzeichen

| Untergrenze | W | Y |
|---|---:|---:|
| Betrag der Änderung gegen Referenz | 1,198·10⁻⁶ | 1,482·10⁻⁶ |
| Betrag der Geschwindigkeitsdifferenz | 0,001 | 0,00181 |

Die Geschwindigkeiten werden gegen die nominalen momentanen Werte verglichen. Ein zusätzlicher Impulsfehler von 10⁻⁵ ändert die Zeichen nicht. Der gleichzeitige physische Zuwachs beträgt mehr als 1,06·10⁻⁷ bei der Uhränderung und 0,000759 beim Tempo. Den ersten dieser beiden Zuwächse müssen zwei getrennte verrauschte Anzeigen nicht auflösen können. Die Signale selbst bleiben sicher lesbar. Die sieben Einträge je Profil in fehler.json haben die Reihenfolge von signal in motor.json. Die erste Zeile zählt die Änderung ab der tatsächlichen Z-Startlage.

Die binäre Entscheidung im freien Versuch bleibt robust. Die stärkere Anforderung einschliesslich Neutralität scheitert. Es wurde keine andere Nullbahn gewählt.
