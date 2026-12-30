# N905 · Impulsübernahme durch freie Messkörper

## Festlegung nach N903 vom 30. Dezember 2026 vor der Rechnung

Ein Kandidat als Zusatzannahme. Jeder der beiden Orte W und Y erhält pro gelesenem Arm S und + einen eigenen freien Messkörper mit Trägheit m = 10⁻¹⁰, Nennlage und Nenngeschwindigkeit null, Anfangsfehler 10⁻⁶ und 10⁻⁵ unabhängig. Insgesamt vier Messkörper. Ein ideal schaltbarer viskoser Kontakt der Stärke γ = 3 zwischen Empfänger mit Geschwindigkeit p und Messkörper mit Geschwindigkeit v wirkt einmal über τ = 10⁻⁹. Die Endzeit t im unveränderten Fenster ist der Vergleichszeitpunkt. W und Y werden je Arm gemeinsam erfasst. Die Arme dürfen wie bei N903 bis 3·10⁻⁷ versetzt sein. Der Kontakt beginnt bei t−τ, also frühestens 0,005−τ. Alle anderen Kräfte laufen weiter.

    p′ = F − γ(p−v)       m v′ = γ(p−v)       Q′_Kontakt = γ(p−v)²

F ist die volle bisherige Beschleunigung. Nach dem Puls läuft der Messkörper frei. Die Anzeige ist seine Geschwindigkeit, äquivalent seinem Impuls geteilt durch m. Geprüft werden die Rückwirkung über den ganzen Kontakt, die fortgesetzte mechanische Sicherheit bis 0,010 und die N903-Regel auf die übernommenen Werte samt bisherigen unabhängigen Fehlern und Reserve. Keine Abstimmung der Parameter im Nachhinein. Zu untersuchen ist die physische Übertragung auf getrennte Körper. Das Schalten nach vorgegebener Zeit, die Geometrie eines nur geschwindigkeitsabhängigen Kontakts, das ideale Ablesen der Messkörper und der Umgang mit Wärme sind offene Geräteannahmen.

## Ausgeführte Prüfung

[Rechnung](messung.py) · [Einschlüsse](messung.json) · [Ausgangsnachweis](N903.md)

**Die Geschwindigkeitsübernahme gelingt im Kontaktmodell. Das vollständige Gerät bleibt OFFEN.** Bei unverändertem absoluten Impulsfehler am leichten Messkörper scheitert die direkte Auslese sogar nachweislich.

### Sicherheit einschliesslich der Rückwirkung

In den jeweiligen Kontaktintervallen ergänzen sich die beiden Kräfte zu null. Die Änderung der kinetischen Energien von Empfänger und Messkörper durch den Kontakt ist −γ(p−v)² pro Zeiteinheit. Gerade dieser Betrag gelangt in einen eigenen Wärmespeicher. Bei offenem Kontakt entfallen beide Kräfte und dieser Wärmestrom. Die Schalter werden als ideal ohne zusätzliche Schaltimpulse angenommen. Das stückweise glatte Feld mit vorgegebenen Schaltpunkten hat eindeutige stetig anschliessende Lösungen, solange die folgenden Hüllen gelten.

Für |p| < 4 bleibt |v| < 4, denn v ist ein exponentiell gewichtetes Mittel aus Anfangswert und bisherigen p. Die Kontaktkraft hat daher Betrag unter 24. Für jeden Zeitpunkt s seit Präparation, auch nach dem Puls, liegen der direkte Geschwindigkeitsbeitrag unter 24τ und der direkte Lagebeitrag unter 24τs. Die indirekten Beiträge über alle anderen Kräfte müssen gesondert eingeschlossen werden.

Dazu wiederholt [messung.py](messung.py) die gekoppelten Sicherheitsabschätzungen proof_box und classes aus [probe.py](probe.py) in einem getrennten Modul mit η* = η + 24τ anstelle der anfänglichen Geschwindigkeitsgrenze in den Integralschranken. Die vergrösserten Konstanten E, a₀, a und b gehen in die Lagen, Wandlerkräfte, Gegenkörper, Rotoren und Wärme ein. Diese Ersetzung ist eine obere Schranke für jeden Teilpuls, keine Gleichsetzung der wirklichen Bewegung mit einer anderen Präparation. In den Beschleunigungen wirken währenddessen alle bisherigen Kräfte auf die gestörten Zustände. Die neuen Empfängergrenzen η* + 29s und η* + 340s sind bis H beide kleiner als 4. Dies schliesst den ersten Austritt aus.

Damit sind für alle 55 Matrizen und 296 Fälle über die 16 Signaturen Ordnung, Gewichte, Schutz 118/36/2, Z-Trennung und Lasten auch nach Auskopplung bis H gesichert. Die Graphkräfte vor Wandler und Kontakt bleiben unter 22 325. Die Steuerung bei vorgeschriebenem Z benötigt höchstens 200 zusätzlich. Die bisherigen Gesamtkräfte an W und Y liegen betragsmässig unter F₀ = 566, einschliesslich Wandler. Selbst mit Kontakt bleiben sie unter 590. Die Messkörper sind neue mechanische Freiheitsgrade ausserhalb des Graphen. Ihre Lagefehler beeinflussen den angenommenen viskosen Kontakt nicht. Die hohe mögliche Beschleunigung von bis zu 24/m ist eine Grenze dieses Entwurfs.

### Übertragungsfehler ohne Vernachlässigung der Empfängerbewegung

Innerhalb jedes Pulses gilt für r = p−v und λ = γ(1+1/m)

    r′ = F − λr
    |r(t)| ≤ (4+η) exp(−λτ) + F₀/λ < 2·10⁻⁸.

Am Pulsbeginn ist der Messkörper noch frei. Für die Exponentialschranke genügt die Summe der positiven Exponentialreihe für λτ bis Grad 50 als rationale Untergrenze des Nenners. Für die Wärme eines Kontakts folgt durch Multiplikation mit r und Integration

    Q_Kontakt ≤ γ/λ [(4+η)²/2 + 8 F₀ τ] < 8,01·10⁻¹⁰.

Je Messkörper bleiben die kinetische Energie unter 8·10⁻¹⁰ und der übertragene Impulsbetrag unter 4,00001·10⁻¹⁰. Die vier Wärmeeinträge und Körper sind einzeln zu bilanzieren.

W und Y desselben Arms beginnen ihren Kontakt gleichzeitig. Vorher stimmt die Bewegung dieses Arms exakt mit der N903-Lösung überein, da die beiden gelesenen Arme mechanisch getrennt sind und die Minusgruppe nur an der Vergleichseinheit hängt. Während des Pulses begrenzt die Summe beider Absolutgrenzen auch die Änderung der übrigen Beschleunigungen gegenüber der ungemessenen Bahn p₀. Insbesondere

    |p(t)−p₀(t)| ≤ (2 F₀ + 24) τ = 1,156·10⁻⁶.

So wird auch die gekoppelte Rückwirkung des anderen Kontakts im selben Arm erfasst. Die Zusatzunsicherheit beider übernommenen Geschwindigkeiten zusammen liegt unter 2,35·10⁻⁶. Beide tatsächlichen Pulsenden liegen im ursprünglichen Fenster. Den möglichen Versatz zwischen ihnen enthalten die N903-Schranken bereits. Jeder zulässige Endzeitpunkt gehört zu einem eigenen Einmalversuch. Eine Folge wiederholter Messungen an bereits beeinflussten Empfängern ist nicht untersucht.

### Die Einheit des Messfehlers entscheidet

Bei ideal verfügbarer **Geschwindigkeit** v jedes Messkörpers mit Fehler η in ursprünglichen Empfängereinheiten bleiben nach Abzug des neuen Zusatzfehlers von den kleineren Reserven der beiden N903-Rechnungen über 20,66 Millionstel an W und 21,50 Millionstel an Y. Die gerichteten Abstände +100 zu +50 bei gleicher Signalzeit bleiben nach doppeltem Abzug über 935 bzw. 1026 Millionstel. Dies ist eine bedingte Aussage zur mechanischen Übernahme und anschliessenden idealen Geschwindigkeitsauslese.

Dagegen ist der **Impuls** des Messkörpers betragsmässig kleiner als 4·10⁻¹⁰. Bei einem absoluten Impulsmessfehler bis 10⁻⁵ direkt an diesem Körper ist in jedem Versuch der Fehler −mv zulässig. Alle vier Anzeigen können zugleich null sein, auch bei Ja und Nein. Die Division durch m kann diese Kollision nicht beseitigen. Eine Auflösung von η in der übertragenen Geschwindigkeit entspräche einem absoluten Impulsfehler von höchstens mη = 10⁻¹⁵. Eine solche Auflösung ist hier nicht belegt.

Der letzte Befund beschränkt die direkte Ablesung der gewählten leichten Messkörper. Weder die mechanische Realisierung dieser Genauigkeit noch Schaltmechanismus, Ausleselast und Rückstellung sind durch die Kontaktrechnung geschlossen. Die idealen Grenzen aus N903 bleiben davon getrennt.
