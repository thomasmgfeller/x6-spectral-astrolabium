# N915 · Sechs einzelne Messkörper im selben Versuch

[Beschluss N913](N913.md) · [Federkontakte N914](ausloesung.py) · [Rechnung](messung.py) · [Ergebnis](messung.json)

**Bedingt bestätigt ist die mechanische Geschwindigkeitsübernahme. Die direkte Impulsauslese mit der bisherigen absoluten Toleranz scheitert. Das vollständige Gerät bleibt offen.**

## Versuchsaufbau

Wir übernehmen die Parameter von N905 ohne Nachjustierung. An W, Y und L erhalten der Signalarm und der Plusarm je einen freien Körper mit Trägheit m = 10⁻¹⁰. Alle sechs starten unabhängig in Lage 0 ± 10⁻⁶ und mit Geschwindigkeit 0 ± 10⁻⁵. Die Kontakte schalten jeweils beim zugehörigen Auslöseereignis ein und wirken einmal über die vorgegebene Dauer τ = 10⁻⁹. Der Messzeitpunkt ist das Ende des Pulses. Jede Kontaktwärme startet in [0 bis 10⁻⁶].

    p′ = F − γ(p−v)       m v′ = γ(p−v)       Q′ = γ(p−v)²      γ = 3

Hier ist p die Geschwindigkeit des Empfängers mit Einheitsträgheit, v diejenige des Messkörpers und F die übrige Kraft unter der tatsächlichen Bewegung. Ausserhalb des Pulses ist γ = 0. Der Kontakt tauscht Impuls zwischen den Körpern aus und führt die verlorene mechanische Energie genau Q zu. Die idealen Schalter haben keine zusätzlichen Impulse. Im Modell beeinflusst die Anfangslage die rein viskose Kontaktkraft nicht. Die Übernahme auf die Messkörper, die Bewegung der beiden Rotoren unter den Zusatzlasten der Federfolger und die rückwirkende Vergleichsmitte laufen im selben Versuch.

## Einhüllung und Auslösezeit

Solange |p| < 4 gilt, ist |v| < 4. Das folgt durch exponentielle Mittelung von Anfangswert und bisheriger Empfängergeschwindigkeit. Daher bleibt die Kontaktkraft unter 24 und die Ortsänderung samt Startfehler unter 0,041. Die obere Grenze 24/m für die Messkörperbeschleunigung ist sehr gross. Ihre technische Realisierbarkeit wird nicht vorausgesetzt.

Die [Integralrechnung](Integral.md) erhält für jeden der sechs Empfänger in jedem Schritt die additive Impulshülle ±24τ. Sie gilt auch für jeden Teil des Schritts. Die Hülle für die Winkelgeschwindigkeit jedes Signalrotors erhält ausserdem ein Intervall vom negativen maximalen Federmoment mal Schrittweite bis null. Die Momentgrenzen sind 2·10⁻⁵ und 10⁻⁵. Die Störhüllen zählen in der strikten ersten Austrittsprüfung, in beiden Koeffizienten der linearen Bernstein-Hülle und am Schrittende. Indirekte Beiträge gehen dadurch im selben Schritt in alle Kräfte ein. Die Rechnung lässt in jedem Schritt einen erneuten Impuls bis zur vollen Schranke zu, obwohl jeder Kontakt nur einmal wirkt. Diese Überdeckung dient ausschliesslich der Abschätzung. Für jeden erweiterten Kasten wird |p| < 4 geprüft. Das schliesst den ersten Austritt aus.

Bei beiden Rotoren bleibt 9,94 < Ω < 10,001. Für den Federfolger mit Übersetzung a = 0,05 und Einheitsträgheit ist |ψ| ≤ 10⁻⁶ + H·10⁻⁵ + H²·10⁻⁶/2 unter der angenommenen Beschleunigungsgrenze 10⁻⁶. Die Rechnung begrenzt das einzelne Federmoment damit auf unter 2,502·10⁻⁶. Multipliziert mit a liegt es strikt unter der angenommenen Beschleunigungsgrenze. Vier Folger am ersten und zwei am zweiten Rotor erfüllen somit die veranschlagten Momentgrenzen. Diese gemeinsame Abschätzung schliesst sich durch Stetigkeit ab dem unbelasteten Anfang.

Die relative Phase steigt strikt. Anfangs- und Markentoleranz, die freie Folgerbewegung, der Schaltweg 10⁻⁷ ± 5·10⁻⁸ sowie ein unabhängiger Nachlauf bis 5·10⁻⁸ ergeben einschliesslich τ Endzeiten im Intervall [0,00749 bis 0,00755]. Die gemeinsame Startphase des jeweiligen Signalrotors und τ fallen im Zeitunterschied beider Abgriffe heraus. Der Versatz bleibt unter 2,724·10⁻⁷. Die Rechnung prüft die gesamte Hülle, einschliesslich beliebiger Überlappung der sechs Pulse.

## Anzeige und Fehlerbudget

Mit r = p−v und λ = γ(1+1/m) gilt im Kontakt r′ = F−λr. Für die übrige Kraft bestätigt die Rechnung |F| < 566. Am Pulsende folgt

    |r| ≤ (4+10⁻⁵) exp(−λτ) + 566/λ < 1,887·10⁻⁸.

Die Summe der positiven Exponentialreihe bis Grad 50 ist eine rationale Untergrenze für exp(λτ). Im Differenzvergleich zählen beide Übernahmefehler. Zum Zeitfehler aus der übrigen Beschleunigung kommt höchstens 24·3·10⁻⁷ für den Kontakt des Plusarms. Einschliesslich beider Übernahmefehler beträgt dieser Zusatz weniger als 7,238·10⁻⁶. Alle bisherigen Ablese-, Speicher-, Rechen- und Schwellenfehler bleiben erhalten. Die folgenden Grenzen setzen voraus, dass v anschliessend mit Fehler höchstens 10⁻⁵ je Körper ohne weitere Last verfügbar ist.

| Ort | Kleinste gesicherte Reserve | Abstand +100 zu +50 bei gleicher Signalzeit mindestens |
|---|---:|---:|
| W | 0,000095341 | 0,002705949 |
| Y | 0,000879263 | 0,006246907 |
| L | 0,006135558 | 0,008561029 |

Die Prüfung umfasst die 232 Nein und 64 Ja sowie die vorgeschriebenen Bahnen einschliesslich der Nullfehlerbox. Die [Spaltenrechnung](Spalten.md) wird mit den neuen Hüllen für die 16 Häufigkeitslisten wiederholt. Einschliesslich eines pauschalen Zuschlags 24 bleibt die Last unter 22 349. Die Rotor-, Wärme- und Z-Grenzen bleiben bis H = 0,010 erhalten.

Aus der Integration von r r′ ergibt sich pro Kontakt

    ΔQ ≤ (γ/λ) ((4+10⁻⁵)²/2 + 8·566·τ).

Die sechs Kontakte geben zusammen weniger als 4,801·10⁻⁹ Einheiten Wärme ab. Die kinetische Energie der sechs Messkörper bleibt zusammen unter 4,8·10⁻⁹. Diese Grenzen betreffen allein die sechs Messkörper und ihre Kontakte.

## Weshalb die physische Anzeige offen bleibt

Bei direkter Impulsablesung ist |mv| < 4·10⁻¹⁰. Ein zulässiger absoluter Fehler von höchstens 10⁻⁵ darf an jedem Körper genau −mv betragen. Alle sechs Anzeigen können damit gleichzeitig null sein, auch bei Ja und Nein. Eine nachträgliche Division durch m erhält diese Kollision. Für die oben vorausgesetzte Geschwindigkeitsauflösung entspräche das Fehlerbudget je Körper höchstens 10⁻¹⁵ in Impulseinheiten.

Der Nachweis umfasst weder die Erzeugung dieses Auflösungsvermögens noch die physische Übertragung vom Federweg zum Schalter, dessen Energiebedarf, die Pulslängensteuerung, eine weitere Ausleselast oder die Rückstellung. Die Integrationszeit ist eine Modellvorgabe. Es wurde ein gemeinsamer Versuch mit sechs Einmalkontakten untersucht. Eine wiederholte Messung nach früherer Auskopplung und eine autonome Wiederverwendung der Messkörper sind damit nicht belegt.
