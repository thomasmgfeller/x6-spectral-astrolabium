# N892 · Zwei positive Vorgaben können dieselbe Y-Anzeige liefern

[Prüfplan](Pruefplan.md) · [Mechanik](Algebra.md) · [Rechnung](zeugen.py) · [Daten](zeugen.json)

**Explorative Zusatzfolgerung nach Sichtung der primären Daten.** Die folgende Wahl von Störungen dient als Gegenbeispiel innerhalb der festgelegten Fehlerbox. Fälle, Modell, Zeitfenster, Toleranzen und Entscheidungsregeln bleiben unverändert. Eine überlappende Intervallhülle allein hätte diesen Schluss nicht erlaubt.

## Vorgaben und zulässige Präparationen

Für denselben Unterbau mit einem gemeinsamen Elternort wird Z = T + 0,50 + βt² vorgegeben. Die Abgriffe erfolgen synchron am linken Fensterrand t = 0,005. In lokalen Koordinaten benutze für eine Gruppe das Vorzeichen σ und die Grenzen ε = 10⁻⁶ und η = 10⁻⁵. Die Anfangsabweichungen gegenüber dem Nennstart seien

    δuᵢ = δw = δsⱼ = σ ε
    δrᵢ = δy = −σ ε
    δw′ = σ η,   δy′ = δc = −σ η.

Alle anderen Abweichungen sind null. Bei β = 100 hat S das Vorzeichen +1, bei β = 50 hat S das Vorzeichen −1. Beide mechanischen Vergleichsgruppen tragen jeweils das entgegengesetzte Vorzeichen. Sie sind untereinander lokal identisch. Wegen der Symmetrie bleibt d exakt null, sodass ihr Ausgang durch die Gleichung bei z = 0,50 berechnet werden darf.

Diese Vorzeichen legt die Gegenprüfung für zwei zulässige Fehlerrealisierungen fest. Der Mechanismus verwendet für beide Versuche dieselbe Nennpräparation und dieselben Parameter. Die geforderte Robustheit für unabhängige Fehler müsste auch diese zwei Realisierungen einschliessen. Die Aussage betrifft keine Wiederholung mit zwangsweise identischen Störungen.

## Zeuge für die fehlende Trennung an Y

Die Integration ab den tatsächlichen Anfangslagen ergibt folgende Einschliessungen der Differenzen in Millionsteln.

| β | D_W | D_Y |
|---|---:|---:|
| 50 | [−1,568219147 / −1,568219145] | [3,316326373 / 3,316326387] |
| 100 | [−2,710197038 / −2,710197037] | [3,522105623 / 3,522105639] |

Bei beiden Vorgaben ist **3,420000000 Millionstel** eine zulässige Y-Anzeige. Bezeichne die dafür jeweils erforderliche Korrektur mit e. Ihr Betrag liegt unter 0,104 Millionsteln.

* Im Hauptversuch genügen die entgegengesetzten Anzeigefehler e/2 und −e/2. Alle weiteren Fehler der Auslese können null sein.
* Beim direkten Differenzsensor wähle den zulässigen Rechenfehler +0,01 Millionstel für β = 50 und −0,01 Millionstel für β = 100. Der jeweils verbleibende Sensorfehler liegt im Betrag unter 0,1 Millionsteln. Beide Startspeicher können fehlerfrei sein. Äquivalent kann bei exakter Rechnung ein einzelner Startspeicher mit passendem Vorzeichen denselben Beitrag liefern.

Damit kann ein einzelner Leser der gemessenen Y-Differenz unter den angesetzten Fehlern die beiden positiven Vorgaben nicht sicher auseinanderhalten, selbst bei bekannter Abgriffzeit. Ihr gemeinsames positives Vorzeichen bleibt korrekt. Die W-Werte sind hier getrennt. Der Befund schliesst weder zusätzliche Messgrössen noch andere Fehlerklassen aus und betrifft nicht die binäre Unterscheidung der freien Eingaben.
