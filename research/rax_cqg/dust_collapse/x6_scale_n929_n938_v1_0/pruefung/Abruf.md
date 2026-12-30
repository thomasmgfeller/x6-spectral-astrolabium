# N935 · Welche Abrufzeiten lassen sich vorwählen?

[Beschluss N933](N933.md) · [Rechnung](abruf.py) · [Daten](abruf.json)

**Die beiden Abrufmarken dürfen gemeinsam vor dem Start um jeden Winkel Δ zwischen −0,000004788 und +0,000591795 rad verschoben werden.** Die Einschaltmarke ist dann 0,099340 + Δ, die Ausschaltmarke 0,099385 + Δ. Die unabhängigen Fehler beider Marken und alle weiteren Toleranzen bleiben zusätzlich bestehen. Im jeweiligen Versuch ist Δ fest, unabhängig von Profil, Signal und tatsächlicher Ankunftszeit. Der Abruf bleibt lokal. Eine spontane Anforderung, eine bewegliche Nocke im laufenden Versuch oder eine Steuerschaltung für die Wahl von Δ sind damit nicht belegt. Dieser Versuch benutzt die Schaltannahmen aus N933.

## Grenzen aus Speicherzeit und Horizont

Für die Geschwindigkeit **des ersten Rotors** genügen die engeren Grenzen w = 9,998 und W = 10,000011. Jede der drei vollständigen [Taylorhüllen](vorstufe.json) liefert sie in Komponente 23, einschliesslich aller Vorgaben und zugelassenen Zusatzmomente. Der zweite Rotor benötigt diese Verschärfung nicht.

Wie in [Reihe](Reihe.md) seien V und P die Grenzen für Geschwindigkeit und Winkel jedes Folgers, d = ε + P/20 + 5·10⁻⁸ und ℓ = 5·10⁻⁸. Selbst bei der früheren Gegenprobe Δ = −0,000012 bleibt das zusätzliche Einzelmoment unter 6,742·10⁻⁸, denn die Kompression ist höchstens WH + 2ε + P/20 − (0,099340 + Δ). Beide neuen Lasten zusammen mit allen bisherigen unterschreiten 1,125·10⁻⁵. Diese Abschätzung gilt auch für alle späteren Einstellungen bis zur späten Gegenprobe. Sie schliesst einen ersten Austritt aus der zugelassenen Last von 2·10⁻⁵ aus. Die neuen Folger samt Federn speichern zusammen weniger als 1,457·10⁻¹⁰.

Der Speicher muss bis zum ersten Kontakt mit C mindestens S = 0,000132 ab dem tatsächlichen T erreichen. Vom späteren Ende beider B-Pulse bis T zählt ein zusätzlicher Nachlauf. Die letzte C-Übergabe einschliesslich Nachlauf muss bis H abgeschlossen sein. Die hinreichenden Bedingungen sind

    (0,099340 + Δ − 0,098012 − 2d)/W − 2ℓ ≥ S
    (0,099385 + Δ + 10⁻⁷ + ε + d)/w + 2ℓ ≤ H.

Auflösen und Runden der zulässigen Verschiebungen **nach innen** auf 10⁻⁹ rad liefert das genannte geschlossene Intervall. Alle Zeit- und Zustandshüllen werden dagegen nach aussen gerundet. Die Grenzen gelten für das ganze Kontinuum, da beide Zeitgrenzen mit Δ wachsen. Die Tabelle zeigt die Ränder und die vorherige Einstellung in Modellzeit.

| Δ in rad | Speicherzeit mindestens | Speicherzeit höchstens | Übergabe bis spätestens |
|---:|---:|---:|---:|
| −0,000004788 | 0,000132000053 | 0,000132618715 | 0,009940329747 |
| 0 | 0,000132478853 | 0,000133097611 | 0,009940808643 |
| +0,000591795 | 0,000191658288 | 0,000192288949 | 0,009999999981 |

Die Reserve am ersten Rand beträgt nur gut 5,36·10⁻¹¹ zur Mindestspeicherzeit, am letzten Rand gut 1,95·10⁻¹¹ zum Horizont. Das sind mathematische Grenzen bei den festgelegten Fehlern. Zusätzliche technische Reserven sind darin nicht zugesichert.

## Was sich ändert und was gleich bleibt

Im Markenabstand von 45·10⁻⁶ rad hebt sich Δ weg. Die Kontaktdauer liegt zwischen 4,228994·10⁻⁶ und 4,771946·10⁻⁶. Sie bleibt innerhalb des geprüften N933-Bereichs. Die [Matrixrechnung](reihe.py) wird mit dieser Zeitspanne erneut ausgeführt. Über alle 13 320 Kombinationen folgt |q₃| < 2,249·10⁻⁶, neutral |u₃| < 0,000322760 und aktiv gerichtet 0,009523108 bis 0,010122229. Die innere Drift an B bleibt im Betrag unter 4,888·10⁻⁶. Die Zeitgrenzen berücksichtigen die Rückwirkung. Für die Störung des Kontakts genügen die gleiche Energienorm und der gleiche unabhängige Anfangshub wie bei N933.

## Gegenproben

* Bei Δ = −0,000012 rad liegt die Speicherzeit selbst nach oben unter 0,000131898.
* Bei Δ = +0,000620 rad fehlt der Ausschaltmarke selbst bei grösstem Rotorwinkel an H noch ein Winkel von mindestens 2,884995·10⁻⁶ rad bis zum kleinsten Schaltwinkel.
* Wird allein die Einschaltmarke um +0,000050 rad verschoben, liegt die Ausschaltmarke davor. Der umgekehrte Abstand ist selbst nach Abzug von 2d grösser als Wℓ. Auch ein zulässiger Nachlauf rettet die Reihenfolge nicht.

Diese Gegenproben begrenzen die Übertragbarkeit. Sie beweisen keine Maximalität des hinreichenden Intervalls. Der Horizont wird in keiner Rechnung verlängert.
