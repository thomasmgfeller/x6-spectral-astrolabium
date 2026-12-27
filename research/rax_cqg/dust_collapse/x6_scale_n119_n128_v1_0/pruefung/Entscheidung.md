# X6-SCALE N119–N128 · Wie lange wirkt ein Impuls nach?

27. Dezember 2026 · [Ausgangspunkt #648](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/648) · [Nachrechnung](README.md) · [Vorserie](Referenzlauf.txt)

**Grundsatzentscheid.** Die stationäre Wirkung bleibt als Randproblem und Referenz erhalten. Ihre freie lineare Fortschreibung im gleichförmigen Innern des Stationspaars mit Querwegen ist instabil. Eine aktive Zusatzregel stabilisiert dort beide Sektoren. Der getrennt betrachtete passive Speicher liefert eine geschlossene Energiebilanz in Modellgrössen. Wir haben kein gemeinsames physikalisches Modell, das beides leistet. Die aktive Regel wird deshalb als Vergleich für künftige Entwürfe dokumentiert. Das offene Ende aus N110 bleibt ein eigenes Problem.

| Schritt | Befund und Entscheidung |
|---|---|
| [N119](speicher/Herleitung.md) | Pro Arm eine feste orthogonale Mischung mit den Koeffizienten 3/5 und 4/5. Zwei leere Speicher. Neue Dynamik auf vorgegebenen Schichten. |
| N120 | Exakte Schranken für beliebige beschränkte Folgen und 9 840 geprüfte Präfixe. Bei gleicher Vorgeschichte bleibt der Mindestfehler 737953/4096 in H/(zk) für das alte Sofortziel an A₁₄. |
| N121 | Im geschlossenen Achtplatzmodell bleibt die normierte Energie 1/2 einschliesslich Querleitungen erhalten. Die erste Rückkehr an A nach sechs Schritten beträgt 9/25. Stützen, Schalter und Antrieb der ursprünglichen Stationen bleiben offen. |
| [N122](stabil/Herleitung.md) | Gleichsinnig bei sieben Schritten Reaktionsverzug zwingend Σu² > 1 190 198,09 für beschränkte lineare Antwort auf den Einheitsimpuls. |
| N123 | Gegensinnig unter denselben Bedingungen Σu² > 2,69. Die Schranken betreffen die Lastnorm. |
| [N124](robust/Herleitung.md) | Die aktive Regel begrenzt die Antwort in beiden Sektoren unabhängig von der Länge der gleichförmigen Fortsetzung. Zusätzlich gemischte Folgen bis Länge 512 und absichtlicher Registerfehler. Für einen definierten, im Regler fehlenden Zusatzterm ist die gemeinsame Stabilitätsgrenze κ* = 38,312622… . |
| [N125](skala/Herleitung.md) | Exakte Brüche im geschlossenen Speicher kodieren die Schicht. Begrenzte Auflösung kann bereits 19 und 23 verwechseln. Eigenzeit bleibt offen. |
| N126 | Mangels autonomer Geburtsregel testen wir eine zusätzlich gesetzte, vom lokalen Speicher abhängige Intensität. Keine Rückwirkung und kein aus X6 bestimmtes Dichtegesetz. |
| N127 | Trotz dieser Ausleseregel sind in drei externen Beispielen q(0) = +1, 0, −1 bei gleicher Ordnung und Intensität möglich. Eine astronomische Prognose bleibt NOT_RUN. |
| [N128](aktiv/Herleitung.md) | Die [Gegenrechnung](kontrolle/Herleitung.md) bestätigt die freie Instabilität und die Speicherbilanz. Eine unabhängige Matrixkonstruktion für die aktive Regel liefert pro Sektor A¹⁹ ≠ 0, A²⁰ = 0 für den gemeinsamen Registerzustand. |

Alle Resultate sind interne explorative Rechnungen. Die Gegenprüfung kannte die Fragestellung und Referenzwerte. Keine externe Replikation, keine astronomischen Daten. Endliches Leeren gilt für exakte lineare Dynamik mit ungestörter Übertragung und ohne weitere Eingaben. Der Test verändert weder den Start noch das Ende einer vollständigen nichtlinearen Lösung. Die hohe Verstärkung verlangt eine Prüfung von Sättigung und Messfehlern.

**Nächster Entscheid.** Ein dynamisches Stellglied mit explizitem Arbeitsport, endlichem Energievorrat, Lastgrenze und nachgewiesener Übertragungszeit gegen die beiden unteren Schranken testen. Vorab den erlaubten Eingangsbereich, Energieeinheit und Störungsklasse festlegen. Die Kosten der Rücksetzung und die Restenergie am Stopp müssen in die Bilanz. Ohne diese Brücke keine physikalische Freigabe.

[Vertrag CST-DUST-MC-001](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/14990cc30f98a7f21a3797430b3a280a814a8481/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) unverändert, SHA-256 99893d19f0b8851cdef01456550d1a690f293509fd362fcec9fbf636718f5e34. Endlicher Staubball, Λ = 0. MODEL, CURRENT, CORRESPONDENCE, BOUNCE, REGULARITY, BOUNDARY, TRAPPING und EXTENSION bleiben HOLD. Pilotradien 0/8, P3 HOLD, 0/60 NOT_RUN.
