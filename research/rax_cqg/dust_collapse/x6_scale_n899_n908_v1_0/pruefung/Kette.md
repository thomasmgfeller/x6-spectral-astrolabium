# N906 · Dritter Empfänger unter Rückwirkung

## Festlegung am 30. Dezember 2026 nach [N903](N903.md), vor der Rechnung

Prüfhypothese ist die Gültigkeit der [Impulsregel](Algebra.md) auf der mechanischen Erweiterung aus N886. Alle drei Gruppen S, + und − erhalten dieselbe zusätzliche Stufe Y → L mit Rückwirkung. Z bleibt für die Nullprüfung konstant. Die Vergleichsgruppen starten untereinander gleich, d = d′ = 0. Die Symmetrie lässt d dann identisch null. Für den vorab gewählten Test am rechten Fensterrand 0,010 hat nur die erste Wandlerstufe den schon aus N893 bekannten Startfehler w′ = η, c = −η im Signalarm und die umgekehrten Vorzeichen in beiden Vergleichsgruppen. Alle übrigen Grössen starten nominell. Zunächst idealer synchroner Abgriff. Ein sicherer Fehlentscheid widerlegt robuste Neutralität. Die Schwelle bleibt 14η mal die lokale kinetische Norm. W bleibt unverändert, Y erhält auch den eigenen Dämpfungsbeitrag des zweiten Wandlers, L die bisherige Empfängernorm von Y.

Gesondert werden die nominalen freien Profile C0, C1 und C2 gegen die intern erzeugte Nennnull im ganzen Fenster geprüft. Erwartete Polarität für Ja an W, Y, L ist −, +, −. Die Lesefehler aus dem Prüfplan werden zusätzlich eingeschlossen. Die Prüffrage für diese Kontrolle betrifft die nominale Mechanik. Kein Variantenvergleich, keine Anpassung nach Sichtung der Daten.

## Erweiterung der Mechanik

[Rechnung](kette.py) · [Ergebnisse](kette.json) · [Übernommene Stufengleichungen](dritte.py)

Die drei Gruppen werden baugleich verlängert. Der Signalgraph hat damit 220 Orte. Für die dritte Stufe gibt es drei freie Schieber g der Masse 1000, drei freie Ausgänge f und einen Empfänger L mit Einheitsträgheit. Sie starten bei 0,63 / 0,63 / 0,65 relativ zu T. Die drei Mitglieder jeder Gruppe starten in den geprüften Versuchen untereinander gleich. Diese Gleichheit bleibt durch Symmetrie erhalten. Für die Zusatzspalten gelten dann

    m_G = 68,5 + (g−y)² − 27(g−r)²
    m_L = 68,5 + 3(l−f)² − 8(l−y)²
    V_neu = (3m_G² + m_L²)/4.

Dabei steht r für einen der drei bisherigen Ausgänge vor Y. Die zusätzlichen Kräfte auf jeden r und auf Y sind −27m_G(g−r) bzw. 3m_G(g−y) − 8m_L(l−y). Die Reaktionen auf Schieber, Ausgänge und L folgen aus demselben Potential. Ein zweiter Wandler erhält einen eigenen freien Gegenkörper, Rotor und Wärmespeicher mit den früheren Trägheiten und Nennstarts. Für a₂ = y′−c₂ und b₂ = l′−c₂ gelten

    F_Y,neu = −a₂            F_L = −160 a₂ Ω₂
    1000 c₂′ = a₂ − F_L     Ω₂′ = 160 a₂ b₂     Q₂′ = a₂².

Y trägt beide Wandlerkräfte gleichzeitig. Mit B = 1,001 H²/3 folgt aus der ursprünglichen Zeilennorm

    g_W² = 1−H+B       g_Y² = 1−H+(1+1600²)B       g_L² = 1+1600² B.

Am mittleren Empfänger kommt die Ableitung von −a₂ nach y′ und c₂ hinzu. Beide Gegenkörper zählen getrennt. L hat dieselbe lokale Rolle wie zuvor Y. Die Orientierung wechselt bei jeder Übertragung.

## Ergebnis der Nullprüfung

**N906 ist für diese Wiederholung widerlegt.** Bei konstantem Z wird das erlaubte Fehlersignal weitergegeben, obwohl die idealen Leser bei W und Y neutral melden. Der neue Wandler reagiert unmittelbar auf die Bewegung und empfängt keine dreistufige Entscheidung. Die Vergleichsarme starten gleich und üben identische entgegengesetzte Eingangskräfte aus. Daher bleibt der freie Mittelkörper hier durch Eindeutigkeit in Ruhe. Dieses spezielle Anfangsdatum gehört zur erlaubten Fehlerbox.

| Ort | Synchroner Impulsunterschied bei 0,010 | Anzeige einschliesslich Lesefehlern | Entscheidung |
|---|---:|---:|---|
| W | [0,0000261983161 / 0,0000261983180] | [0,0000055531381 / 0,0000468434961] | neutral |
| Y | [−0,0006868245433 / −0,0006868241832] | [−0,0007156517052 / −0,0006579970213] | neutral |
| L | [0,0052301421744 / 0,0052301700409] | [0,0051363832256 / 0,0053239289897] | positiv, falsch |

Die obere tolerierte Grenze an L ist 0,0013079702866. Schon der ideale Abgriff überschreitet sie. Allein dieser zulässige Versuch genügt für die Widerlegung.

Die Differenz von w′−c zwischen S und + ist anfangs 4η. Daraus folgen Δy″(0) = −1600 · 4η = −0,064 und Δl‴(0) = 102,4. Die neuen Gegenkörper beginnen mit gleicher Beschleunigung und die neuen Potentialkräfte mit gleichen Zeitableitungen. Somit ist Dₚ,L(t) = 51,2 t² + O(t³). Diese Entwicklung erklärt die Richtung. Für den Nachweis bei 0,010 zählen die vollen Bewegungsgleichungen.

## Freie Nennprüfung und Reichweite

Bei nominellen Starts und voller Rückwirkung bestehen die 232 Nein und 48 + 16 Ja über das ganze Fenster. Mit allen Lesefehlern sind die Beträge mindestens 0,0010097064 an W, 0,0020285852 an Y und 0,0031943557 an L. Bei Ja lauten die Vorzeichen −, +, − und bei Nein entsprechend umgekehrt. Der Eingang der freien Signalgruppe bewegt sich. Die mechanischen Vergleichsgruppen haben beide denselben nominalen Start und die gleiche Verlängerung.

`python -IBS kette.py` nutzt aus der unveränderten N886-Datei die Bewegung, den Differenzvergleich der eingeschlossenen Taylorpolynome sowie die Graphprüfung. Die damalige Funktion für eine gespeicherte zeitabhängige Referenz wird nicht aufgerufen. Bei vorgegebenem Z hängen die Bewegungsgleichungen hinter dem Eingang weder von X noch von den ersten Eingangsschiebern ab. So lässt sich die Vergleichsbewegung mit dem gleichen Rechenkern bei konstantem Eingang bestimmen. Die entgegengesetzten Kräfte auf d bleiben einzeln unter der Lastgrenze. Die vorgeschriebene Eingangsbewegung des Signalgraphen im Nullversuch erfordert wie bisher die Z-Steuerung.

Je Bahn werden 16 ganze Schritte mit streng einschliessenden Ableitungshüllen und einem Taylorrest achter Ordnung gerechnet. Die nominalen Differenzen umfassen alle letzten acht Schrittintervalle. Der Nullzeuge benutzt den eingeschlossenen Endpunkt. Der Lesefehler enthält je Impulsdifferenz 2η + 3·10⁻⁸ und 3·10⁻⁷ mal die jeweilige absolute Beschleunigungsgrenze des Plusarms. Am rechten Rand schliesst dieser zweiseitige Zuschlag auch alle zulässigen einseitigen Versätze ein. Die Schwellen tragen zusätzlich ±0,5 % Unsicherheit.

Der Graphlauf umfasst alle 55 Matrizen mit den 296 anwendbaren Tripeln. Die Nullhüllen sind zusätzlich beim Profil mit Häufigkeiten (1,1,2,2,0,0) enthalten. Ordnung, Schutz, innere Gewichte, Lastgrenze 25 000 und Speichergrenzen werden auf den berechneten Hüllen geprüft. Die Gewichte liegen innerhalb [0,0080428132175 / 0,3800109843634]. Dies ist ein Taylorverfahren mit nach aussen gerundeten Intervallen. Für N906 wurde keine zweite unabhängige Vollrechnung der dritten Stufe durchgeführt. Der positive Nennbefund gilt ohne allgemeine Präparationsfehler. Die stärkere Aussage über alle zulässigen Starts scheitert am Nullzeugen. Die Widerlegung betrifft diese Verkettung mit der identischen lokalen Vorschrift.
