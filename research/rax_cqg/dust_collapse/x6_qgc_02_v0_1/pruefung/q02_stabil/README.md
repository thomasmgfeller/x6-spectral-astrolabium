# X6-QGC-02 · Phasenführung nach FC_A+

**Entwurfsrechnung bei 810 nm.** Hardware NOT_RUN · NOT_READY · CST-DUST P3 HOLD. Alle Zeit-, Leistungs- und Fehlervorgaben sind Rechenbeispiele. Es liegen keine Messwerte zu ihrer Erfüllung vor.

Mit `python3 -IBS phase.py` reproduziert Python 3.12 die Ausgabe [Lauf.txt](Lauf.txt). Ein zusätzliches Argument mit dem Pfad zu `Stellungen.csv` prüft IDs, Sollphasen und Eingangsprofile gegen X6-QGC-01. Die 1 500 Blöcke bilden ein deterministisches Prüfraster für 15 Stellungen. Der Test verwendet weder Gerätebefehle noch Bestätigungsdaten.

## Welches Signal die Regelung tatsächlich sieht

H wird im ersten Strahlversetzer seitlich versetzt, V läuft geradeaus. Die Platten in Ausbreitungsrichtung Q(45°), W(θ), Q(−45°) wirken bei idealen Achsen als −exp(−2iθ) X D(4θ−π). X tauscht H und V. Der zweite Strahlversetzer führt die Wege wieder zusammen. Mit konstanter Restphase χ gilt φ = 4θ−π+χ, jeweils modulo 2π. Das Beispiel setzt voraus, dass beide Teilstrahlen dieselben Plattenachsen und phasenreinen Übertragungen sehen. Streuung in weitere räumliche Moden und spektrale Kopplung erfordern eine eigene Charakterisierung.

Der 810-nm-Pilot durchläuft denselben Eingang und dieselbe Präparation wie das Signal. Ein fester, schwacher Abgriff nach dem zweiten Versetzer vor der Hadamard-Platte speist zwei simultane Analysen mit insgesamt vier **linearen Pilotempfängern**. Das sind zusätzliche Kanäle ausserhalb der vier Zeitmarkenkanäle. Ein Zweig misst die Intensitätsdifferenz für ±45°, der andere für (H ± iV)/√2, je normiert auf die Summe. Die Instrumentenmatrix einschliesslich Abgriff, Polarisationsabhängigkeit, Dunkelstrom, Verstärkung und Linearität separat bestimmen. Leistung und Übertragung des durchgehenden Signals mit und ohne Abgriff vergleichen.

Für den normierten Zweig s = ±1 von W(±22,5°) ergibt sich vor der Hadamard-Platte der Vektor (s exp(iφ), 1)/√2. Damit gelten

- x = 2 Re(H⁎ V) = s cos φ und y = 2 Im(H⁎ V) = −s sin φ,
- φ̂ = atan2(−s y, s x). Bei endlichem Kontrast verkleinert sich idealerweise nur der Radius.

Das Vorzeichen folgt aus der **vertauschten** Reihenfolge. Ein einzelner Kosinus verwechselt ±φ. Ein gemittelter Mischzustand und ein einzeln geöffneter Weg liefern keinen steuerbaren Phasenzeiger. Einwegdiagnosen mit Wegsperren getrennt protokollieren und die Regelung dabei deaktivieren.

## Ablauf und Abbruch

1. **Vorregistrierung und unabhängige Referenz.** Vor dem Lauf H/V und beide Wege einzeln zuordnen. Die Nullphase mit einem kalibrierten Referenzzustand gleicher komplexer Amplituden am definierten Bezugspunkt festlegen. Die externe Referenz muss zusätzlich den vollständigen Weg und den Durchlass zum Analysator abdecken. Den positiven Phasensinn durch separat rückgeführte Verzögerung im V-Weg vor dem Tausch und unabhängige Polarisationsanalyse bei 0, +π/2, π, −π/2 prüfen. Die Konvention ist D(t) = diag(1, exp(it)). Reale Messachsen, Portbelegung, Frequenz, Wellenplattenfehler und konstante χ qualifizieren. Eine gemeinsam konjugierte Ansteuerung und Pilotmessung täuscht die interne Prüfung. Vier Kontrollpunkte allein belegen keine absolute Genauigkeit. Kalibrierung, Sicherheitszustand, Schwellen, Zufallsplan und Abbruchregel vorab fixieren.
2. **Einstellen.** Nur bei gesperrtem Signal und optisch abgeschirmten Quantendetektoren mit dem Plus-Pilot regeln. Nach jeder Bewegung und jeder Umschaltung die nachgewiesene Einschwingzeit abwarten. Mit dem kürzesten Winkelfehler e = wrap(φ̂−φ_soll) die Platte um −e/4 korrigieren. Beispielraster 0,01° mechanisch, maximal 0,3491 mrad reine Phasenrundung. Die tatsächliche Rückkehrgenauigkeit einschliesslich Spiel muss nachgewiesen werden. Bei einer Abweichung über 0,20 rad oder fehlender Konvergenz auf 1,5 mrad in vier Pilotmessungen stoppen. θ danach unverändert lassen.
3. **Eingang wählen.** Erst jetzt den vorab festgelegten Zweig einstellen und vollständig einschwingen lassen. Die beiden Pilotprüfungen verwenden dessen Vorzeichen ausschliesslich zum Veto. Das Mischbit bleibt vom Stellgesetz und der Bestätigungsauswertung getrennt. Beide Zweige einzeln auf Durchsatz, räumliche Deckung, Drift und bedingte Präparation prüfen. Gleich viele Blöcke garantieren keine gleiche Mischung nach Selektion.
4. **Einen Block einschliessen.** Das Beispiel beginnt mit 1 ms Vorpilot. Es folgen 4,5 ms Dunkelzeit, 90 ms Signal, weitere 4,5 ms Dunkelzeit und 1 ms Nachpilot. Im Signalintervall Pilotquelle optisch sperren und ihren Aus-Zustand unabhängig überwachen. Bei Pilotlicht Signalzufuhr sowie alle gefährdeten Detektoreingänge physisch sperren. Elektronisches Ausblenden von Klicks genügt nicht. Streulicht, Rückreflexe, thermische Nachwirkung, Totzeit und Nachpulse mit separaten Dunkel- und Schaltkontrollen begrenzen. Schalt-, Erholungs- und Einschwingzeiten können länger sein. Dann Zeitplan und Driftbudget vorab neu berechnen. Keine Umschaltung an den Phasenplatten zwischen den Randmessungen.
5. **Entscheiden.** Vorpilot ausserhalb der Grenze verhindert die Signalaufnahme. Nachpilot dient ausschliesslich der Prüfung. Fehlender Nachweis vorab bedeutet NOT_READY. Bei Ausfall, Sättigung, schlechter Trennung, Zeitfehler oder Grenzverletzung die vorregistrierte Serie stoppen und alle Daten einschliesslich ungültiger Blöcke behalten. Keine stille Wiederholung, Auswahl oder Phasenkorrektur. Pilotdaten, Stellprotokoll und versiegelte Zeitmarken getrennt archivieren. Erst nach dem Verriegeln der Qualitätsentscheidung die Bestätigungsdaten öffnen. Fehlende Driftabsicherung macht die Phasenaussage unentscheidbar.

## Beispielbudget für den Phasenanteil

| Beitrag | obere Grenze in mrad |
|---|---:|
| Gemessene Restabweichung beider Randpiloten, einschliesslich Stellfehler | 4,000 |
| Zählstatistik im Idealmodell | 0,927 |
| Kalibrierte Restfehler der Quadraturmessung | 1,500 |
| Unabhängiger Phasennullpunkt | 2,000 |
| Übertrag Pilot zu Signal, inklusive spektraler, räumlicher und schaltbedingter Phasenfehler | 3,000 |
| Unbeobachtete Bewegung bei höchstens 0,1 rad/s für 50,6 ms | 5,060 |
| Summe ohne angenommene Unabhängigkeit der Systematiken | **16,487** |

Im idealen Zählmodell seien je Quadratur mindestens n = 10⁸ unabhängige ±1-Beiträge vorhanden, bedingt auf die Gesamtzahl und den bisherigen Regelverlauf. Für höchstens M = 1 500 × 6 Pilotfenster und α = 0,001 begrenzt Hoeffding mit Vereinigungsabschätzung die Abweichung beider Koordinaten simultan durch ε = √(2 ln(4M/α)/n). Die Fehlerscheibe vom Radius √2 ε um einen gemessenen Zeiger mit Radius ≥ 0,90 ergibt den Tangentenwinkel asin(√2 ε/0,90). Die gemeinsame Fehlerwahrscheinlichkeit bezieht sich nur auf diese Pilotstatistik. Überschreitet die Planung 9 000 Pilotfenster, muss die Schranke vorab neu berechnet werden. Weitere Kalibrier- und Bestätigungstests brauchen eigene vorab festgelegte Unsicherheitsbudgets.

Zwei Quadraturen mit je 10⁸ Primärelektronen in 1 ms entsprechen selbst bei idealer Detektion mindestens 49 nW am gesamten Pilotabgriff. Bei kleiner Auskopplung und Verlusten steigt die nötige Eingangsleistung. Ein analoger Messwert oder ein ADC-Code garantiert diese Statistik nicht. Ausleserauschen, Übersprechen, effektive Verstärkungen, Integrationszeiten und das Rauschen nach Matrixkorrektur müssen separat belegt werden. Die Simulation setzt begrenzte Testfehler ein und misst keine Deckungswahrscheinlichkeit.

Für die Drift zählt die maximale Zeit bis zum näheren Pilotzentrum von 50 ms plus 0,5 ms halbe Integration und 0,1 ms gesamte relative Zeitunsicherheit. Die Argumentation setzt gleichzeitige Quadraturen mit gemeinsamer positiver Gewichtung sowie eine extern belegte Geschwindigkeitsgrenze über alle Schaltzustände voraus. Zwei Randwerte oder ein beobachteter Mittelwert können diese Grenze nicht beweisen. Erforderlich wäre etwa eine unabhängige, ausreichend schnelle Charakterisierung mit Schranke auch für nicht aufgelöste Frequenzen und Übergänge.

Die Summe entspricht bei 810 nm einem äquivalenten optischen Weg von 2,1254 nm. Der maximale Fehler im idealen p₀ beträgt sin(|Δφ|/2) ≤ 0,82434 Prozentpunkte. Andere Fehler wie Kontrastverlust, Polarisationsleckage, falsche Analyseachsen und Detektion kommen hinzu. Ein schmalbandiger Pilot kann den komplexen Überlapp des Signals über sein Spektrum nicht ersetzen. Der Transferterm erfordert eine unabhängige Messung dieses Überlapps unter beiden Betriebsbedingungen.

**Gegenprobe.** Ein zusätzlicher Verlauf 0,10 sin²(πt/90 ms) rad während der 90 ms Signalzeit verschwindet in beiden Piloten. Er erreicht 3,491 rad/s und verschiebt p₀ bei π/2 am Scheitel um 4,99167 Prozentpunkte. Der Prüfer zeigt ausdrücklich, dass ein fälschlich behaupteter Driftbeleg diese Störung durchlassen würde.

## Nachvollziehbare Grundlagen

- [X6-QGC-01 am Stand b30d5e5](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/b30d5e5109c87fe5e23d2bcc7ca832f6fcc5546f/research/rax_cqg/dust_collapse/x6_qgc_01_v0_1/mtp-p0) mit Stellungen.csv, Messplan.json und spektrum.py.
- [Liu et al., 2022](https://cpb.iphy.ac.cn/fileCPB/journal/article/cpb/html/2022/1674-1056/cpb_31_11_110306.shtml) untersuchen ein Paar Strahlversetzer mit Temperaturstabilisierung. [Die Studie zur Austausch-Symmetrie](https://doi.org/10.1038/s41534-018-0087-x) behandelt die mittlere Phasendrift von Strahlversetzern. Ein fremder Mittelwert liefert keine Spitzenwertgarantie.
- [Yu und Umeda, 2008](https://doi.org/10.1143/APEX.1.072502) beschreiben das QHQ-Prinzip. [Negara et al., 2019](https://doi.org/10.1117/12.2532399) behandeln die simultane Polarimetrie. Die konkrete Vorzeichenrechnung und die Grenzen oben gelten für diesen Entwurf.
