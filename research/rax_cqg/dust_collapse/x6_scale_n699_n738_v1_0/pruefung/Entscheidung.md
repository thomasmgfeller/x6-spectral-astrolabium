# N738 · Was hat die Untersuchung entschieden?

29. Dezember 2026 · Modellrechnung · Variante II mit vorgegebenem Λ = 0 · **P3 HOLD**

| Abschnitt | Durchgeführt | Grenze |
|---|---|---|
| N699–N708 | Einmaliger Rückweg nach geleisteter Rampenarbeit, zwei endliche Stösse, 16 Nachrichtenfälle, 704 Profile | Nur vorbereiteter gemeinsamer Ausfall oder Erfolg. Einzeldefekt, physische Quittung und Rückstellung offen. |
| N709–N718 | Exakte stochastische Fortsetzung für gelingende Runden, unabhängige Zählungen, zwei überprüfte Isometrien | Gemeinsames Los oder kohärente Kantenphase vorgegeben. Keine autonome physikalische Realisierung. |
| N719–N728 | 36 Ordnungen mit je 201 Orten, Intervallprüfung, 1 296 Umbenennungsvergleiche | Stationärer Sattel bei gehaltenen Eltern. Eindeutige Extremwerte unter Störungen hängen von der Randbedingung ab. Keine dynamische Auswahl abgeleitet. |
| N729–N738 | Ideales Protokoll für 111 Annahmen und getrennte Gegenproben zu Quantenmessung, Speicher und Wirkungsphasen | Physikalischer Lauf vor Ausführung abgebrochen, NOT_RUN. Das Gerät kann die angenommene Quittung für die Wiederholung noch nicht liefern. |

## Wiederholen sich die Fragen?

Teilweise. [N51–N55](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/640) untersuchte bereits die Last früherer Uhren. Die Symmetriefrage kehrte von [N299–N338](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/664) bis [N698](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/676) in konkreteren Modellen zurück. Eine neue Grössenskala allein liefert dafür keine unabhängige Bestätigung. Die [ältere Rechnung auf zwei festen Ordnungen mit elf Ereignissen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/62caf7e677c0c6de0625d9dd94f18875406a1429/research/rax_cqg/dust_collapse/relational_transport_n11_v0_2/README.md) enthielt bereits komplexe Amplituden und einen Test mit einer ungelesenen Wegmarkierung. Die Herkunft einer kohärenten Dynamik über verschiedene Fortsetzungen blieb offen.

Hier trennen drei neue Gegenproben die Aufgaben. Die stochastische Wahl gelingt schon mit klassischer Koordination. Die Störung der Uhrzeiten kann die bevorzugte Paarung je nach Randbedingung umkehren. Im Interferenzquadrat liefern reine Wirkungsdifferenzen das falsche Vorzeichen. Die Wege können zudem dieselbe unmarkierte Ordnung darstellen. Ein Entscheidungsgewinn setzt physisch verschiedene Alternativen, eine hergeleitete Kopplung und eine rechtzeitig zugängliche, vorab festgelegte Auslese voraus.

## Abgrenzung und Prüfung

Die mechanische Prüfung wurde auf einen gemeinsamen Bausteinausfall eingeschränkt. Der ideale Verlauf mit Quittung ist ein separates Teilmodell. Der Interferenzvergleich ergänzt die stochastische und die mechanische Untersuchung. Die unabhängige Zählung prüft jede Schicht ohne Umbenennungsklassen. Sie ist eine zweite interne Implementierung, keine externe Replikation.

[Modellvertrag CST-DUST-MC-001 v0.1.0](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/62caf7e677c0c6de0625d9dd94f18875406a1429/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) · [Prüfplan](Pruefplan.md) · [Herleitung](Herleitung.md) · [Lauf](lauf.json)

SHA-256 des Laufmanifests `c35b9415a6ef4cc10d3f1e8af5943085d79dac9f907e9740c2c5502300c5e088`

Kein physikalisch kalibriertes Raumgebiet, Zeitfenster oder Verfeinerungslauf. MODEL (D1–D7), CURRENT, CORRESPONDENCE, BOUNCE, REGULARITY, BOUNDARY, TRAPPING und EXTENSION bleiben HOLD. Pilotradien 0/8 und Kontrollpunkte 0/60, jeweils NOT_RUN. Es gibt keine Messung an Photonik-Hardware.
