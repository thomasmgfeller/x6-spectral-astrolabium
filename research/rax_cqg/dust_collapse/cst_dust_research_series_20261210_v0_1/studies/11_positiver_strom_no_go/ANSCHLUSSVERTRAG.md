# Anschlussvertrag v0.3 — eine physikalische positive Staubstromquelle statt Umrouting

**Status NEXT_CONTRACT_NOT_RUN** · 10. Dezember 2026 · CST-DUST N25/N26

## Fixierter Befund

Die alte stationäre Wirkung liefert einen signierten Paarstrom. In 32/32 archivierten Boxen haben die intrinsischen Höhenschnitte 1 und 4 **entgegengesetztes** Flussvorzeichen. Deshalb darf keine Projektstufe behaupten, dieser Strom lasse sich unter Erhaltung aller Schnittladungen zu einem positiven kausal vorwärts gerichteten Materiestrom umverteilen. Ein separat markierter positiver Pfadtransport kann extern vorgegebene Zahlen `M=0,1/4,4` tragen, aber nicht aus der alten Wirkung die P3-Masse ableiten.

## Nächstes minimal ausführbares Gate: Quelle und physikalische Aufladung

1. **SOURCE / Wirkung:** Wähle und versiegle eine konkrete diskrete Staub-Wirkung `S_dust(C,T,ρ,Z,...)` oder eine unabhängige lokale Massenerhaltungsregel. Deklariere dynamische Variablen, zulässigen Dichtesektor `ρ≥0`, Einheiten, kausale Vorzeichen, Abhängigkeit von der Ordnung, korrekte Rand-/Constraint-Terme und gegebene materielle Präparation. Bestehende `minimal_scalar_action_v0_1/action_contract.json` und `material_current_surface_v0_1/README.md` sind vorab gegen zugehörige Einschränkungen zu prüfen. Keine Ergänzung allein mit dem Ziel, Rang sechs zu erhalten.
2. **VARIATION / Kontinuumsziel:** Leite den Strom aus dieser **neuen** Quelle direkt ab, oder dokumentiere eine physikalisch unabhängige Quelle. Trenne den Uhr-Verschiebungsstrom `J` vom Massestrom `j_dust`. Belege explizit `j_dust≥0`, lokale Bilanz, fehlende innere Quellen sowie den Vakuumnullpunkt. Für eine beabsichtigte Brown–Kuchař-/irrotational-dust-Grenze prüfe Normierung und mitbewegten Massentransport, statt sie nur zu postulieren.
3. **CUT / echte materielle Oberfläche:** Definiere eine intrinsische *materielle* Trägermenge/Schnittfamilie auf derselben präparierten Historie. Zeige, dass die Oberfläche nicht nur die Höhenstufe des Posets ist. Die begründete Flächenobservable `A_phys` braucht ein separates Längen-/Flächenverfahren und Kontrollen bei Dichterefinement.
4. **TWO MASS / Kontrollfamilie:** Führe auf **derselben** Auslesevorschrift und mit nachgewiesenen Materiedaten einen Vakuumzweig und zwei positive Massenzweige bei mindestens zwei unterschiedlichen Dichten aus. Halte unabhängige Kalibrierung `M_phys`, Quelltermfehler und Stromsignum vor jedem blinden Test fest; unterbinde die Identifikation `M_phys:=M_marker` per Definition.
5. **OBS / neu gemessene Auslese:** Erst mit echten intrinsischen Stromobservablen `O_1,O_2` die sechs Auslesekanäle, Rang-6-Jacobi-Matrix und Fehlerverstärkung nochmals unabhängig zertifizieren. Gewichtskoordinaten aus dem stationären Modell dürfen nicht per Benennung mit Flussbeobachtungen gleichgesetzt werden.
6. **P3 / Freigabe:** Erst nach G1–G5 PASS die acht Pilotradien bei `T*=5√5/6` und danach die 60 P3-Checkpoints ausführen. Physikalische Anfangsmassen, Oberflächen und Zielradien müssen von demselben Zustand stammen.

## Abbruchkriterien

- Ohne unabhängig erklärte physikalische Quelle: `J_DUST=NOT_DERIVED`.
- Ohne abgeleitete positive Ladung mit eigenem Messstandard: `M_phys=NOT_DERIVED`.
- Ohne intrinsic material surface / Geometrieskala: `A_phys=NOT_DERIVED`.
- Ohne gemeinsame Massensektorpräparation: `TWO_MASS=NOT_RUN`.
- Ohne echte Stromobservablen: `JACOBIAN_PHYSICAL=NOT_RUN`.
- `P3=HOLD` bis alle Gates PASS.

Keine neuen hypothetischen Flussparameter rückwirkend als im Ausgangsmodell vorhandene Daten ausgeben. Die 32 alten Archiveinträge bleiben unverändert und die ursprünglichen Datendateien SHA-256-gepinnt.
