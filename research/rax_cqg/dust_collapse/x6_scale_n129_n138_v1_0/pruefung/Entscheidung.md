# N129–N138 · Reicht die Energie rechtzeitig?

27. Dezember 2026 · [Ausgangspunkt #649](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/649) · [Plan](Plan.md) · [Prüfung](README.md)

**Entscheid.** Wir verwerfen die geprüfte Kombination als allgemeinen autonomen Antrieb. Ein beschränktes Gerät kann einzelne kleine Impulse im Zusatzmodell finanzieren. Schon die Zeit und der Ort der verfügbaren Energie schliessen andere Fälle aus. Die stationäre X6-Wirkung bleibt ein Randproblem. Die freie Fortschreibung und die neue Kopplung sind eigene Modellannahmen.

| Schritt | Befund |
|---|---|
| [N129](energie/Herleitung.md) | Die Arbeit zweier gegenläufiger Massen beträgt E₀u² unter der angegebenen Präparation. Die mechanische Kopplung an die ursprüngliche Zeitgleichung fehlt. |
| N130 | Entnahme verändert zunächst den lokalen Speicher bei 7 und den Eingang der Gegenseite bei 11. Der Entnahmeschalter ist unstetig. |
| N131 | Gleichsinnig scheitert 1/4096 bei j=9 mit insgesamt 1/2 Vorrat. Auch beliebige rein gleichsinnige Befehle dieser Versorgung können im unendlichen linearen Innern keine beschränkte Antwort darauf erzeugen. |
| [N132](stabil/Herleitung.md) | Beide notwendigen Lastgrenzen bestätigt. Bei idealer Versorgung und exakter Messung kann selbst eine gekappte Antwort zur Ruhe kommen. |
| N133 | Raster 2⁻²⁰, Kraftgrenze 1, idealer Vorrat. Bei allen vier positiven gleichsinnigen Testamplituden ist eine beschränkte Fortsetzung nach einem endlichen Präfix ausgeschlossen. |
| [N134](bilanz/Herleitung.md) | Ein Messkanal je Richtung, Laufzeit drei, bei 20 Nachkommabits 18 Bits pro Nachricht im gewählten Bereich. Zusätzliche Versorgung nötig. |
| N135 | Restenergie, Transport, Abgabe und Rückstellung getrennt. Fernstopp, Rückführung, ursprüngliche Stützen und Schalter offen. |
| N136 | Kein regulärer symplektischer Schritt auf dem gesamten idealen Register. Die Aussage ist auf die angegebene Darstellung und die beschriebenen Erweiterungen begrenzt. |
| N137 | Zwei zusätzliche Schwellen liefern bei gleicher Bewegung sechs oder zwei Marken. Eine physikalische Geburtsregel fehlt. Autonomer Wachstumstest NOT_RUN. |
| [N138](kontrolle/Herleitung.md) | Getrennte interne Rechnung mit ganzzahliger Speichermatrix bestätigt die lokalen Grenzen und zehn Entscheidungen. Auch eine ideale Zusatzleitung mit Laufzeit drei hilft nur in einem Sektor. |

**Reichweite.** Interne Untersuchung im gleichförmigen linearen Innern. Der lokale Plan wurde nach Kenntnis der Vorserie festgelegt. Nachträglich ergänzt wurden der Ausschluss bei reiner Gleichbewegung, die kombinierten Rastertests, die zwei Zeugen und die Zusatzleitung. Die interne Kontrolle kannte Aufgabenstellung und Vorserie. Es gibt keine externe Replikation, Messung oder astronomische Vorhersage. Der früheste Ausfall ist ein Abbruchkriterium. Spätere Sollwerte kennzeichnen einen Vergleichspfad.

**Nächster Test.** Eine stetige lokale Entnahme mit messbarem Lastweg, beiden Reaktionskräften und einem auslaufenden Informationsträger modellieren. Die unabhängige Stoppentscheidung jedes Arms und die Wiederpräparation aus dem tatsächlichen Restzustand mitprüfen. Ein kleinerer Stellaufwand allein genügt nicht.

[Vertrag CST-DUST-MC-001](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c562fb9a81a1c1a1270d6000584d4e75caf6feef/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) unverändert. SHA-256 99893d19f0b8851cdef01456550d1a690f293509fd362fcec9fbf636718f5e34. Endlicher Staubball, Λ=0. MODEL, CURRENT, CORRESPONDENCE, BOUNCE, REGULARITY, BOUNDARY, TRAPPING und EXTENSION bleiben HOLD. Pilotradien 0/8 und P3 0/60 NOT_RUN, P3 HOLD.
