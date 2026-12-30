# Kritische Prüfung vor N903 · 30. Dezember 2026

**Empfehlung PASS im festgelegten Modell des idealen lokalen Abgriffs an W und Y.** Der gesonderte Beschluss steht der Versuchsleitung zu. Massgebend ist die vorab in der [Festlegung](Pruefplan.md) verlangte Dreiwegentscheidung. Die [alten Zeugen](Zeuge.md) bestätigen weiterhin N893 STOP für die Uhränderung.

## Unabhängigkeit und Reichweite der Rechnungen

Ich habe [paar.py](paar.py), [probe.py](probe.py), [impuls.py](impuls.py), [integral.py](integral.py) und [zeuge.py](zeuge.py) unter Python mit -IBS ausgeführt und die jeweiligen JSON-Ausgaben bytegleich reproduziert. Das Nachlaufen dieser Programme ist keine dritte unabhängige Simulation. Die beiden Nachweise teilen Modell und Prüfplan. Der erste verwendet Faltungen von Taylorreihen, der zweite integrierte Betrags- und Differenzschranken mit rationalen Intervallen.

Im alten probe.py enthält die Schleife der Signale die freien Klassen und drei von null verschiedene Vorgaben. Der Zeuge bei konstantem Eingang ist dort eine **einzelne** Störung am linken Fensterrand. Der Fehlerverlauf des Vergleichsarms ist eine Zutat zur allgemeinen Nullschranke. Die fertige Schranke für zwei unabhängig gestörte Nullarme fehlt dort. In integral.py wird die Bewegung relativ zur gleichen nominellen Nullbahn je einmal mit festem Z und mit eingeschlossener beweglicher Mitte begrenzt. Die Addition der Betragsgrenzen gilt für beliebige Fehlerkorrelation. Die engeren Geschwindigkeitsgrenzen in refine folgen aus den nominellen Grenzen von local und den gröberen Einschlüssen von deviations. Der Gegenkörper bleibt zusätzlich mit seiner eigenen Geschwindigkeitsgrenze berücksichtigt.

In paar.py beginnen die Kräfte hinter 28 Zustandsvariablen. Die nullbasierten Indizes 32 und 35 liefern die gesamten W- und Y-Beschleunigungen des Plusarms mitsamt den Wandlerbeiträgen. Der Zeitfehler verlangt genau diese Grössen. Die Differenzbeschleunigung allein wäre ungenügend. Die Intervallsubtraktion zweier Kopien derselben Vergleichshülle im Amplitudentest enthält unabhängige Realisierungen. Die Intervalle kürzen sich dabei nicht weg. Bei festem Signalzeitpunkt bleiben die beiden positiven Vorgaben nach beiden Rechnungen in den Rohwerten geordnet. Sie liefern denselben Richtungscode.

## Kontrolle der Entscheidung

Für alle drei Profile und jede Nichtnullvorgabe einschliesslich der freien Bewegung habe ich die rohen Impulsintervalle beider Rechnungen auf nichtleeren Schnitt und richtige strikte Orientierung geprüft. Die Taylorintervalle der Nullversuche enthalten null. Die folgende Tabelle nennt äussere Grenzen nach allen additiven Fehlern und Zeitversatz in Millionsteln. N ist die Obergrenze für Null, S die Betragsuntergrenze für jeden richtig orientierten Nichtnullwert.

| Rechnung | N an W | S an W | N an Y | S an Y |
|---|---:|---:|---:|---:|
| Taylor | 115,588 | 950,783 | 1235,319 | 1546,303 |
| Integral | 113,756 | 901,817 | 1271,104 | 1391,217 |

Auch die gemeinsame ungünstigste Kombination beider Tabellenzeilen erfüllt bei g² aus der [Herleitung](Algebra.md) die exakten rationalen Vergleiche in denselben Einheiten

    (N + 1)² < (140 · 0,995)² g²
    S > 1 und (S − 1)² > (140 · 1,005)² g².

Damit sind sowohl die geforderte Reserve als auch die Unsicherheit der realisierten Schwelle enthalten. Die strengere Y-Untergrenze von rund 1403 aus der Vorüberlegung wird vom Integralnachweis allein nicht erreicht. Für den Beschluss genügt die oben geprüfte Grenze. Intervallenden sind keine beobachteten Extremwerte.

## Mechanische Begründung und Grenzen

Die beiden lokalen Geschwindigkeitsableitungen sind am Start (−1, 0, 1, 0) und (−1600, 0, 1600, 0). Das inverse Trägheitsmass gewichtet die Reaktion des Gegenkörpers mit 1/1000. Aus demselben quadratischen Zeitmittel der linearisierten Impulszeile folgen 29701001/30000000 und 32407/375. Die Orientierung folgt aus zwei negativen Kopplungen in Folge. Die Skala lässt sich damit allein aus den lokalen mechanischen Daten, dem gewählten festen Horizont und der gemeinsamen Konstruktionsvorschrift herstellen. Die Empfindlichkeit ist eine begründete Normierung. Das wirkliche Fehlermodell wird separat über die volle Bewegung geprüft. Faktor 14, Mittelung und Zeitgrad sind Entwurfsentscheidungen in Kenntnis der früheren Ergebnisse.

Der Abgriff selbst trägt definitionsgemäss keine Last. Der unveränderte Graph und die Vergleichsmechanik behalten daher die geprüften Halter-, Schieber-, Wandler- und Mittelkräfte. Die Lastgrenze gilt je Kraft. Die 198 gehaltenen Orte bleiben äussere Reaktionspartner. Die Übertragbarkeit betrifft die einheitliche lokale Vorschrift an den zwei Anschlüssen des vorhandenen Wandlers. Der Zeuge mit verlorenem Uhrzuwachs zeigt sogar eine Abnahme des normierten Impulsbetrags trotz korrekter Entscheidung. Aus dem Befund folgt weder mechanische Regeneration noch eine Freigabe zur Rekursion.
