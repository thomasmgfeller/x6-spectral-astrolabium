# N149–N158 · Kann der Rand die Fortsetzung bestimmen?

**Entscheid vom 27. Dezember 2026.** Im untersuchten Gabelmodell identifizieren kontrollierte Randänderungen eine bereits gewählte Erweiterung. Die Wirkung allein wählt sie nicht aus. Die neue dritte Lösung, die vollständige Zählung, die Rekonstruktion und der Test an den achten Uhren sind explorativ. Die zusätzliche Zählkontrolle und die Kontrollprobe an A₈/B₈ kannten die Fragestellung und die drei Kandidaten. Keine externe Replikation.

| Schritt | Ergebnis |
|---|---|
| [N149](variation/Herleitung.md) | Die zweite Variation wurde für alle 82 Koordinaten, 78 Koordinaten ohne Stammgewichte und 40 freie Variablen aufgebaut. Auf dem freien Raum sind I und II nach Zuordnung der Spitzen sogar als Polynome identisch. |
| N150 | Einschliesslich des Randes trennen die Trägheit und das dritte Spurmoment die Ordnungen. Im freien Raum stimmen alle Eigenwerte überein. |
| N151 | Bei Rangsumme 14 ändert die Nachführung der Gewichte die Antwort 2 zu 74/45 bei I. Bei II bleibt sie null. 25 statische Kreuzableitungen an alten Uhren genügen zur Rekonstruktion der Elternmatrix in dieser Klasse. Dynamische Gewichtsnachführung NOT_RUN. |
| N152 | Beide stationären Punkte sind Sättel mit 37 positiven und drei negativen Richtungen. Nach Eliminieren der Gewichte sind sie lokale Zeitmaxima. Ein zeitlicher Stabilitätsentscheid bleibt mangels Bewegungsgesetz offen. |
| N153 | Freie Determinanten gleich und ungleich null. Gemeinsame Zeitverschiebung bei offenem Rand und andere Nullmoden im eingefrorenen Test gesondert erfasst. |
| [N154](auswahl/Herleitung.md) | Gleiche lokale stationäre Phase bei gleichem Mass. Alternative Zählmasse ändern die relativen Faktoren. Keine abgeleitete physikalische Quantengewichtung. Bei gleichen alten Lasten bleiben genau drei Matrizen, mit gleicher Gewichtsliste zwei. |
| [N155](wachstum/Herleitung.md) | Zwei bedingte, umbenennungskovariante Regeln für eine gemeinsame Schicht. Beide erfordern zusätzliche Eingaben. Deterministische symmetrieerhaltende Einzelwahl scheitert in der geprüften Klasse. |
| N156 | Eine externe Dichtevorgabe kann die Skala bestimmen. Aus der Gabel ergibt sich kein solches Gesetz. Autonome Dichteberechnung NOT_RUN. |
| N157 | Selbst eine identische erste Hälfte und gleiche Gesamteigenzeit erlauben bei freier Dichte drei Endvolumina. Externe Kontrollen, keine dynamische X6-Geometrie. Autonome Expansion NOT_RUN. |
| [N158](kontrolle/Herleitung.md) | Getrennte Feldproben für I und II bestätigen die vereinbarten gemeinsamen Grössen. Der Zusatztest trennt I, II, III mit 0, −8, −4. [Zählkontrolle](profil/Herleitung.md). |

## Verhältnis zur Vorserie

[Nachtrag #652](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bb5460c56a5fa06be19aa905b6afe6467b36ed93/research/rax_cqg/dust_collapse/x6_scale_n148_nachtrag_v1_0) mit Vierzeilenbeweis, bedingtem Grenztest für Λ und isolierter Simulation des Markenflusses über 1 000 Schritte wurde erneut geprüft. Die 0,02863415626 E₀ sind die über 32 Kontakte summierte Arbeit am Massenpaarstrom bei +1/16384. Keine Vakuumübertragung. Spätestens ab Ende Takt 20 sind die vier Zähler in Ruhe. Diese Beobachtung gilt für den endlichen Einzelimpuls. Die Marken erzeugen keine der hier untersuchten Kausalordnungen.

## Geltung und nächste Prüfung

N146-Gabel, feste Randpräparation, 18 unvergleichbare neue Spitzen bei Uhr 13, Elternränge 5 bis 9, gleiche Vergangenheiten zugelassen. Die Zählung setzt die Zahl 18 erst als Resultat fest. Die kontrollierten Änderungen an alten Uhren sind eine Familie stationärer Vergleiche. Ein nächster Test müsste mit vorab festgelegter lokaler Anregung, endlicher Signallaufzeit und expliziter Rückwirkung dieselben Schlussdaten ohne Zugriff auf zukünftige Spitzen gewinnen. Dafür liegen weder Dynamik noch Messergebnisse vor.

[Modellvertrag CST-DUST-MC-001 v0.1.0](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/bb5460c56a5fa06be19aa905b6afe6467b36ed93/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md), SHA-256 99893d19f0b8851cdef01456550d1a690f293509fd362fcec9fbf636718f5e34, unverändert. Endlicher Staubball mit Λ = 0. Sämtliche Vertragssperren bleiben bestehen. Pilotradien 0/8 und P3 0/60 NOT_RUN. P3 HOLD.
