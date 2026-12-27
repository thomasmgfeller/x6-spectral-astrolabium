# X6-SCALE N109–N118 · Wann steht die Randlast fest?

27. Dezember 2026 · Interne Prüfung · [Ausgangspunkt #647](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/647) · [Wiederholung](Referenzlauf.txt)

**Der jetzige stationäre Ansatz legt die benötigte Last bei offenem Ende zu spät fest.** Für das unveränderte, schichtweise wachsende Stationspaar reichen drei spätere Schichten mit verlässlichem Endsignal, um die alte Last zu berechnen. Eine dynamische Stütze müsste vorher handeln. Zusätzlich wachsen im Innern auch mit Querwegen lineare Störungen. Die unveränderte Wirkung reicht für den hier geforderten stabilen, autonomen Messbetrieb nicht aus.

## Befund vor der kosmologischen Prüfung

| Schritt | Entscheidung und Reichweite |
|---|---|
| [N109](rand/Herleitung.md) | Vollständiges Inventar für die N103-Konfiguration bei vorgegebenen Zeiten. 28 von 43 Zeitlasten sind ungleich null, hinzu kommen vier Gewichtsreaktionen bei Einbezug der Stammwirkung. [Direkte Gegenrechnung](kontrolle/Herleitung.md) mit beiden Stammkonventionen. |
| [N110](skala/Herleitung.md) | Widerlegt ist eine sofortige, unabänderliche und in allen betrachteten Fortsetzungen exakte Auskunft allein aus dem gemeinsamen Anfang. Ein unbekannter Schalter bei B₃ betrifft A₀, ein unbekannter Stopp betrifft A₁₄. Kein Rückwärtssignal. |
| [N111](rand/Herleitung.md) | 300 geprüfte Schnitte im Zusatzgerät einschliesslich Ein- und Auslauf. Die X6-Ableitungen summieren sich zu null. Die Energien von Stützen und Schalter sowie ihre Rückwirkung sind unbestimmt. Physikalische Gesamtbilanz HOLD. |
| [N112](stabil/Herleitung.md) | Bei freien Einzelimpulsen ist die Vorwärtslösung linear instabil. Für den einfachen Arm sind acht bzw. neun Lastpositionen minimale Spannen für Beschränktheit bzw. Rückkehr bei endlicher rationaler Anregung aus Ruhe. [Zusatzprüfung mit Querwegen](quer/Herleitung.md) zeigt wachsende Moden in beiden Sektoren des gleichförmigen Innern ohne Gerät. |

**Neubewertung der Wirkung.** Die stationäre Rechnung bleibt als Vergleich vollständig vorgegebener Randprobleme sinnvoll. Ihre zweiten Ableitungen verknüpfen frühere und spätere Variablen symmetrisch. Bei freien Anfangsdaten wird dieselbe Gleichung zu einer Rekursion mit anderen Randlasten. Die beiden Versuche sind nicht austauschbar. Ein vorbereiteter kompensierender Antrieb ist möglich, aber bereits ein unkompensierter Restimpuls ist im linearen Test problematisch. Dynamische Stützen, beschränkte Eingangsklassen und veränderte Wirkungen werden durch diese Befunde nicht generell ausgeschlossen.

## Angepasste Fortsetzung

Die fehlende eigenständige Messdynamik verhindert die ursprünglich erhoffte Herleitung. N113–N117 untersuchen stattdessen genau benannte [Zusatzannahmen und Gegenbeispiele](skala/Herleitung.md).

| Schritt | Entscheidung und Reichweite |
|---|---|
| N113 | Die Abtastung eines zusätzlich eingebauten Schwingers kann ganze Umläufe verbergen. Selbständige Eigenzeit offen. |
| N114 | Geprüfte Dichtegesetze mit demselben Anfangswert und derselben ersten Ableitung sind mit derselben Intensität verträglich. Gesetz aus X6 offen. |
| N115 | Das gemeinsame Produkt n a⁴ fixiert in der geprüften Klasse auch bei bekanntem Anfang die Volumenbeschleunigung nicht. |
| N116 | Begrenzte Änderung von f″ liefert eine amplitudenabhängige Breite und eine scharfe Fehlerschranke. Eine universelle Mindestlänge ist nicht hergeleitet. |
| N117 | Dieselbe Intensität erlaubt in externen flachen Einstein-Modellen bei H = 1 sowohl p = 0 als auch p = −2. X6-Druck offen. |
| [N118](probe/Auswertung.md) | Autonome Prognose NOT_RUN. [Vorab festgelegte](probe/Plan.md) bedingte Kontrolle mit konstanter Dichte, externer Eichung und begrenztem Messfehler. 540 Einschlüsse, 278 richtige Entscheidungen, 262 Enthaltungen. Beide Verletzungen der Glattheitsgrenze verfehlen das Ziel. |

N109–N117 sind explorativ. Die getrennte Zielrechnung zu N118 erfolgte intern und unverblindet. Keine externe Replikation, keine astronomischen Daten, kein Schluss auf dunkle Energie. Als nächste prüfbare Frage bietet sich ein dynamischer Speicher an, dessen Kopplung und Ausgangsenergie im Voraus festliegen. Er müsste auf unbekannte Folgeimpulse reagieren und zugleich das Wachstum in beiden Sektoren begrenzen.

Der [Prüfvertrag CST-DUST-MC-001](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) (SHA-256 99893d19f0b8851cdef01456550d1a690f293509fd362fcec9fbf636718f5e34) bleibt unverändert, endlicher Staubball mit Λ = 0. MODEL, CURRENT, CORRESPONDENCE, BOUNCE, REGULARITY, BOUNDARY, TRAPPING und EXTENSION bleiben HOLD. Pilotradien 0/8, P3 0/60 NOT_RUN. Der externe Druckvergleich ändert den Vertrag nicht.
