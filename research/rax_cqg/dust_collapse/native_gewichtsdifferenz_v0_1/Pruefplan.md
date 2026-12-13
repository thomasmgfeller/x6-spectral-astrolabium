# Stationäre Gewichtsdifferenz nach y4=y5 — Prüfplan v0.1

Datum: 10. Dezember 2026, Europe/Zurich. Dieser Plan legt keine wissenschaftlichen Resultate vorweg.

## Geltender Auftrag und Quellen

Der veröffentlichte Anschlussvertrag der vollständigen C-Rangstudie wird unverändert ausgeführt: `quellen/c_rang/Anschlussvertrag.md`, SHA-256 `6dce3b5ad00608d735e934bad04f9936c376be6ae83d83295bd8db600f74ff1e`. Quelle PR #473, Merge-Commit `1e728481b329ae58b5779ddf211e6e86c881d5da`; zusätzlich am aktuellen main `39ed9c195c6b1da8c4eaccdf5665dbd2e46dcd77` gelesen. Das Originalmanifest hat SHA-256 `6161c67e829966b89c3b29713b8d59b642d90b20d70961f77fab0a1ed0aabd0a`.

Alle 493 Quelldateien bleiben unverändert. Fünf zusätzliche Ausführungs-/Publikationsbelege unter `quellen/ausfuehrung/` binden die tatsächlich beobachteten finalen Vorgängerausführungen und die veröffentlichten Git-Blob-Hashes. Insgesamt 498 Quelldateien. Der lesende Quellenaudit kontrolliert sämtliche Manifeste, die zwölf Vertragspins und die 32 identischen Archivzustandshashes mitsamt Existenz, M-Regularität und y4=y5. Die neue Rechnung ersetzt keine dieser Voraussetzungen.

## Feste neue Rechnung

Pro Ordnung N25/N26 genau zwei ursprüngliche G-Zeilen: N25 12/13, N26 13/14, Labels flow_y4/flow_y5. Eintragsspalte null, keine neue Ableitung und keine Normänderung. Die vollständige ursprüngliche 46/48-Variablenfolge bleibt erhalten.

1. H=F4−F5 aus den Originalzeilen.
2. T=H unter dem Exponententransport y4→y5.
3. Monische Division als Polynom in w4 durch δ_w=w4−w5: T=B δ_w+E. Die feste endliche Quotientensumme je ursprünglichem Monom wird verwendet; keine Faktorsuche und keine variable Division.
4. Beide Originalzeilen, H/T/δ_w/B/E und übernommenes K speichern. Alle in `Serialisierung.md` aufgeführten Identitäten koeffizientenweise prüfen. Genau die beiden zusätzlichen symbolischen Vergleiche B=K und B=−K ausführen.
5. Beide vollständigen symbolischen Erstregister getrennt versiegeln, dann ihre vollständigen Familien-Payloads vergleichen, danach gemeinsam versiegeln.
6. Nur nach vollständigem symbolischem PASS beider Implementierungen genau 64 neue B/E-Intervallbewertungen je Implementierung: N25/N26 × heavy/light × m20…27, jeweils B und E. Auch E=[] wird mit [0,0] und leerer Termliste mitgezählt. Vollständig expandierte Monomsumme, Exponentenfolge und Variablenfolge unverändert; alle Potenz-, Produkt-, Term- und Summenintervalle speichern.
7. Beide Intervallerstregister vor ihrem Vollvergleich getrennt versiegeln. Sämtliche gespeicherten Zwischenwerte und Originalboxbindungen vergleichen.

Haupt- und Gegenrechnung besitzen getrennte rationale Polynom- und Intervallarithmetik. Die Hauptarithmetik entwickelt die archivierte sparse Fraction-Implementierung fort. Die Gegenarithmetik verwendet ihre eigene Implementierung und eine nach Intervallvorzeichen zerlegte Produktregel. Es gibt keine gegenseitigen Rechenimporte.

## Vorab feste Regeln

Die Aussagen gelten auf denselben geerbten stationären Lösungen. Quellen-, Siegel-, Identitäts- und Widerspruchsprüfungen gehen vor. Ein Nullpolynom mit widersprechender gespeicherter Einschliessung oder B=[0,0] bei nullfreiem E ist NOT_CERTIFIED. Danach gilt:

- E identisch null oder E=[0,0] und B nullfrei: stationär w4=w5.
- E nullfrei ohne Widerspruch: stationär w4−w5 ungleich null, ohne punktweise Division durch B.
- Sonst UNDECIDED.

Ein nullhaltiges Intervall beweist keine Punktgleichheit. Ein neuer Gewichtsbefund ist kein Gesamtrangnachweis. Alle bisherigen stationären C-Ränge bleiben OPEN; kein C-Ranglauf oder Minor wird ausgeführt. Der vorab lesende Theorieaudit bestätigt aus den gespeicherten Supports: w4 und w5 fehlen in den ursprünglichen C-Zellen. Das ist keine zusätzliche C-Rechnung; eine später festgestellte Gewichtsgleichheit allein würde dieselbe Matrix nicht verändern.

## Grenzen und Ressourcen

Keine neue H/T/δ_w/K/C-/Pivot-/Minor-Intervallbewertung, keine Wurzel, kein Mittelpunktversuch, keine neuen Parameter, Boxkontraktion, Teilbox, Intervallschnitt oder andere Zeugenwahl. Gehaltene Daten und Terminalslots bleiben unverändert.

Pro Implementierung N25 vor N26, jede Familie als Erstlauf genau einmal. Je Familie harte 240 Sekunden und maximal 200000 Monome je explizitem Polynom-Dictionary nach jedem Beitrag. Fehler und Teilbelege bleiben NOT_CERTIFIED; die zweite feste Familie wird auch bei Fehlschlag der ersten einmal versucht. Es wird keine globale Prozessspeichergrenze behauptet. Intervallphasen beginnen nur nach beiderseitigem vollständigem symbolischem PASS.

## Zeitliche Belege und Reproduktion

Vor der ersten neuen Originalpolynomkonstruktion werden alle 498 Quellen, neuen Codes, Plan, Serialisierung, Umgebung und Vorabaudits versiegelt. Reine synthetische Kontrollen dürfen davor laufen. Erstprozesse haben exklusive Start- und Abschlussbelege; keine stillen Wiederholungen. Vier Phasensiegel binden Plan, separate Symbolerstregister, vollständigen Symbolvergleich und separate Intervallerstregister.

Nach dem Ergebnis entstehen deterministischer HTML-Bericht, README, wissenschaftlicher Ergebnisnachweis und der nächste, ausdrücklich nicht ausgeführte Anschlussvertrag. Der Bericht enthält seinen Entstehungsstand vor den späteren finalen Replays. Das Abschlussmanifest und das deterministische ZIP werden anschliessend festgelegt. Zwei tatsächlich beobachtete lesende Replays der endgültigen Paketbytes — Original und frische ZIP-Extraktion — prüfen alle zwölf Stufen einschliesslich der vollständigen Vorgängerkette. Dateimenge, Bytes, mtime und Modi werden vor/nach jedem Lauf verglichen. Die eigentlichen letzten Laufbelege stehen ausserhalb des geprüften Pakets; dadurch entsteht kein selbstbezüglicher Hashzyklus. Diese Belege werden dem Nutzer separat übergeben.

Interne Zeitstempel sind keine externe Präregistrierung, zwei interne Implementierungen keine externe Replikation und kein Beweisassistent. Kostenpflichtige Rechenressourcen werden nicht angefordert.

**P3 HOLD. Acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung NOT_PROVED.**
