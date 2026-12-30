# N900 und N902 · Die Zeugen von N893 unter der Impulsregel

[Prüfplan](Pruefplan.md) · [Nachrechnung](zeuge.py) · [Intervalle](zeuge.json) · [Vorwissen aus N892 und N893](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/dc34f617db8a864d9abd87ef29c45b16b04c6611/research/rax_cqg/dust_collapse/x6_scale_n889_n898_v1_0/pruefung)

## Vorwissen und Wiederholung

Die folgenden Startfehler, Zeiten und Kollisionen der **Uhränderungen** stammen aus dem Vorgänger. Dort waren die letzten vier Zeilen explorativ. Für die neue Prüfung stehen sie vor der Auswertung fest. Alle Zeiten sind 0,005 ausser der ausdrücklich bezeichneten 0,010. In beiden mechanischen Vergleichsgruppen gelten jeweils identische lokale Starts bei d = d′ = 0. Durch Spiegelung und Eindeutigkeit bleibt die Mitte in diesen konkreten Versuchen in Ruhe. Daher genügt für den Plusarm die Bewegung bei konstantem Eingang. Bei unabhängigen Fehlern im allgemeinen Test entfällt diese Vereinfachung.

Die Störung A hat (w′, c) = (η, −η), B hat zusätzlich y′ = −η und C zusätzlich zu B die Lagefehler (u, w, s, r, y) = (ε, ε, ε, −ε, −ε). Es gelten η = 10⁻⁵ und ε = 10⁻⁶. Minus kehrt alle angegebenen Abweichungen um. 0 bezeichnet den Nennstart. Alle freien Ja-Versuche hier haben genau einen gemeinsamen Elternort.

## Neu berechnete rohe Impulsanzeigen

Einschlüsse in **Millionsteln** nach unabhängigen Mess-, Zwischenablage- und Rechenfehlern sowie möglichem Zeitversatz. Die angegebenen Präparationen sind jeweils fest. Jedes Paar bezeichnet Signalarm und beide Vergleichsgruppen. Für die Darstellung wurde nach aussen auf ganze Millionstel erweitert.

| Versuch | Präparation | W | Y |
|---|---|---:|---:|
| Null, idealer Start | 0 / 0 | [−21, 21] | [−28, 28] |
| Null, N885 einseitig | A / 0 | [−11, 31] | [−188, −133] |
| Null, Gleichtakt | A / A | [−21, 21] | [−28, 28] |
| Null bei 0,010 | −A / A | [−47, −5] | [635, 690] |
| Ja | 0 / 0 | [−1051, −1009] | [2030, 2085] |
| Ja, verlorener Uhrzuwachs | B / −B | [−1031, −988] | [1689, 1745] |
| β = +100 | C / −C | [−2267, −2224] | [4114, 4169] |
| β = +50 | −C / C | [−1200, −1158] | [2670, 2725] |

Die Rechnung benutzt den Taylorrechner aus [motor.py](motor.py) erneut. Das ist eine gezielte Reproduktion mit dem Hauptverfahren. Die Intervalle in der Datei stehen jeweils in der Reihenfolge W, Y. `clock` dient nur dem historischen Vergleich. `impulse` verwendet direkt die Geschwindigkeiten ohne Startabzug. `reading` erweitert um 2η + 3·10⁻⁸ + 3·10⁻⁷ mal die Betragsobergrenze der jeweiligen Vergleichsbeschleunigung einschliesslich Wandler über die gesamte Bewegung. Der Test quadriert die positiven Grenzen des Prüfplans rational. Alle acht Zeugen halten nach zusätzlicher Schwellenunsicherheit von ±0,5 % mehr als 10⁻⁶ Abstand von der jeweils ungünstigsten Grenze.

## Reichweite

* Beim idealen Start und beim Gleichtakt verschwindet der synchrone mechanische Nullwert exakt durch Eindeutigkeit. Die alten Anzeigefehler ±10⁻⁷ mit entgegengesetzten Startspeicherfehlern ∓10⁻⁸ erlaubten bereits +0,22 Millionstel bei neutraler Mechanik. Der neue Leser benutzt keinen Startspeicher. Beim einseitigen A-Fehler liegt die alte Y-Uhrdifferenz weiterhin unter −0,399 Millionsteln. Die neue Impulsdifferenz ist physisch ungleich null und bleibt zuverlässig **innerhalb** der Neutralzone.
* Der alte Y-Uhrwert im Ja-Versuch liegt zwischen null und dem Nullversuch bei 0,010. Durch stetiges Skalieren der dortigen Störungen von null bis zum Rand folgt erneut die frühere Kollision ohne Zeitangabe. Die beiden Impulsintervalle an den geprüften Endpunkten sind getrennt. Für die ganze Familie braucht es zusätzlich den Fehlerquader des Haupttests.
* Unter B / −B ist die Summe der beiden entgegengesetzt gerichteten Uhrdifferenzen negativ. Der rohe Impulsbetrag wächst hier, sogar nach Messfehlern. Der **normierte** Betrag sinkt dagegen. Schon 201² · max|Y|² · g_W² < 199² · min|W|² · g_Y² für die neuen Anzeigen sichert dies auch bei ±0,5 % Unsicherheit. Richtige Lesbarkeit garantiert folglich keinen normierten Zuwachs.
* Für +50 und +100 genügt beim alten Y-Wert je eine Korrektur unter 0,11 Millionsteln zur gemeinsamen Anzeige 3,42 Millionstel. Die neuen rohen Impulsanzeigen dieser beiden Zeugen sind an beiden Orten getrennt. Die dreistufige Entscheidung liefert für beide dieselbe Richtung. Die Prüfung dieser zwei festen Präparationen allein belegt keine allgemeine Amplitudenauflösung.
