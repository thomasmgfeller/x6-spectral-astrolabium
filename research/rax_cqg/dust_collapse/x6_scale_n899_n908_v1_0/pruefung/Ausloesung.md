# N904 · Lokale Auslösung durch den Rotor des Signalarms

## Festlegung am 30. Dezember 2026 nach [N903](N903.md), vor der Auswertung

Zusätzliche Modellhypothese für diesen Versuch ist ein idealer, kraftfreier Phasenabgriff am bestehenden Rotor des Signalarms. Für jeden der beiden Empfänger W und Y lösen zwei lokale Marken desselben Rotors die Impulsmessungen an S und + getrennt aus. Die Rotorphase startet bei 0 mit Fehler bis 10⁻⁶ rad. Jede Marke liegt bei 0,075 rad mit unabhängigem Gesamtfehler bis 10⁻⁶ rad einschliesslich Einstellung und Erkennung. Jede Auslösung darf unabhängig um 0 bis 5·10⁻⁸ Hilfszeiteinheiten nachlaufen. Alle mechanischen Fehler und Impulslesefehler aus N903 bleiben bestehen. Der Versatz von 3·10⁻⁷ ist die Obergrenze für die resultierende Zeitdifferenz beider Abgriffe.

Zu zeigen sind eindeutige erste Überquerung, beide Messzeiten strikt im Fenster und Versatz unter der Grenze für jede Paarung und jede zulässige Bewegung. Die Regel benutzt keine laufende externe Zeitangabe. Ein realer Schaltmechanismus mit endlicher Rückwirkung und die Erzeugung dieser zusätzlichen Präzision bleiben gesonderte Fragen.

## N904 · Bedingt nachgewiesen für die ideale Auslösung

[Rechnung](start.py) · [Rationale Ergebnisse](start.json) · [Mechanik und Messregel](Algebra.md)

Der Winkel φ ist die im Wandler bisher zyklische Rotorkoordinate mit φ′ = Ω. Die Messmarken wirken als Ereignisse beim ersten positiven Durchgang. Für jede Marke gilt ein fester unbekannter Versatz im angegebenen Bereich. Beide Impulsabgriffe eines Orts sehen denselben Rotor des Signalarms. Insbesondere wird für den Vergleichsarm keine Synchronität zweier unabhängiger Rotoren angenommen. Die Winkelmarke bezieht sich auf die intern präparierte Orientierung des Wandlers. Das ist eine zusätzliche lokale geometrische Referenz. Die absolute Phase kann für beide Messungen gemeinsam fehlerhaft starten.

Die gesamte Bewegung des Rotors einschliesslich des Nutzsignals und der Wandlerlast ist durch N902 eingeschlossen. Aus Ω′ = 160(w′−c)(y′−c), |c| ≤ 0,003, |w′| ≤ η + 29t und |y′| ≤ η + 340t folgt für A = 0,003 + η und H = 0,010

    |Ω−10| ≤ η + 160H [A² + A(29+340)H/2 + 29·340 H²/3] < 1.

Die [Integralrechnung](Integral.md) liefert die Voraussetzungen auf der gestörten Box. Die [Taylorrechnung](Einschluss.md) wurde zusätzlich für das Rotorintervall in allen 16 ganzen Schritten, drei Profilen und fünf Betriebsfällen wiederholt. Dabei gilt ebenfalls 9 < Ω < 11. Die fünf Fälle umfassen die vier Vorgaben und die freie Bewegung. Die Zuordnung der 296 freien Eingaben zu den drei Profilen bleibt unverändert.

Wegen Ω > 9 steigt φ streng. Alle Marken liegen anfangs voraus und sind vor dem Ende sicher überquert. Bei dieser Drehung unter 0,11 rad ist auch ein zweiter Durchgang um eine volle Umdrehung ausgeschlossen. Mit ε = 10⁻⁶ und λ = 5·10⁻⁸ gelten für jeden Messzeitpunkt und jedes Paar

    (0,075 − 2ε)/11 ≤ t_M ≤ (0,075 + 2ε)/9 + λ
    |t_S − t_+| ≤ 2ε/9 + λ = 49/180000000.

Die zweite Schranke folgt durch Integration der positiven Drehgeschwindigkeit zwischen den beiden Marken desselben Rotors. Die mögliche Differenz der beiden Nachlaufzeiten ist höchstens λ. Damit liegt jede Messung in [0,006818 / 0,008334] und der Paarversatz unter 2,723·10⁻⁷. Die Zeitauswahl darf vom Signal abhängen, da N903 sämtliche Zeitpaare innerhalb der Vorgaben einschliesst.

Es gibt keine zeitgesteuerte Nachregelung und keine zweite Energiequelle. Die angenommenen passiven Marken üben im Modell kein Drehmoment aus und die Ereignisse ändern den mechanischen Zustand nicht. Dadurch bleiben die Lasten, Rückwirkungen und die Hilfsenergiebilanz bis zur idealen Ablesung unverändert. Die gemeinsame Startpräparation bleibt erforderlich. Die physische Realisierung des Abgriffs, ein Antrieb für das Schalten, der Transport zu den Lesern innerhalb der Nachlaufgrenze und die Reaktion auf den Rotor sind damit offen. Bei zusätzlicher Messlast sind die Voraussetzungen erneut zu prüfen.
