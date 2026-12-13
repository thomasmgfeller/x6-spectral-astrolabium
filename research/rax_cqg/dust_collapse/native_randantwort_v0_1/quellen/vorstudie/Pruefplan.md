# Prüfplan: frühe mathematische Randkovektoren

Stand: 8. Dezember 2026, Europe/Zurich. Dieser interne Plan setzt den bereits veröffentlichten Anschlussvertrag aus PR #464 unverändert um. Er wird nach dem Lesen des Vertrags und der Quellen, vor der neuen numerischen Ergebnisauswertung festgehalten. Das ist keine blinde oder externe Präregistrierung.

## Quelle und Frage

Ausgangspunkt ist Commit `ca2fb584f8d97ff360415f757d4aae9c004339b1` im Repository `thomasmgfeller/x6-spectral-astrolabium`. Das unveränderte 69-Dateien-Paket der reduzierten nativen Verklebung liegt unter `quellen/vorstudie/`; sein Original-ZIP besitzt SHA-256 `3f929faf15ebae201b9cf9b259a29e9077b00225cc68d79b0415a11676805dc1`. Der ausführliche veröffentlichte Vertrag liegt zusätzlich unter `quellen/Anschlussvertrag_vorher.md`.

Geprüft wird, ob N25 und N26 bei identischem gehaltenem alten Randkragen, identischer heavy-/light-Familie, identischem Terminalgewicht W=2^(-m) und gemeinsamer positiver Skala dieselben frühen mathematischen Randkovektoren besitzen. Der Kandidat bleibt ausdrücklich `archived_pairs`; die 32 ausgeschlossenen `pure_BD`-Boxen werden nicht durch diese Zertifikate ersetzt.

## Unveränderlicher endlicher Umfang

- Genau die 32 ursprünglichen Fälle N25/N26 × heavy/light × m=20,...,27. Keine neue Nullstellensuche, keine zusätzlichen Werte oder Zwischenwerte.
- Unveränderte archivierte Zentren, rationale Vorkonditionierer, ursprüngliche Vollboxen und vollständige gehaltene Parameterintervalle.
- Genau fünf historische sichere Bildschnitt-Schritte je Fall: 115 erstmals ausgeführte Schritte der 23 bisher nicht enger exportierten Fälle und 45 reproduzierte Schritte der neun bereits verengten Fälle. Keine sechste Iteration. Nach außen runden auf dem festgelegten Gitter 10^(-28); unveränderte Radien beibehalten; leere Schnitte sind Prüffehler.
- 18 Randkomponenten je Fall: y0,...,y3; w0,...,w3; y7,...,y10; w7,...,w10; τ; W. Die vier Nullgewichte w15,w17,w20,w22 bleiben feste Stratumdaten. τ und y7 bleiben getrennte Argumentplätze.
- Exakte rationale Einschließungen aller 576 Komponenten. Keine Mittelpunktpräparation.
- Genau 16 Paare und 64 frühe Uhrdifferenzen. Orientierung: **Δp = p(N26) − p(N25)**. Gemeinsame rein gehaltene Terme werden vor der Einschließung exakt gekürzt; der Rest wird konservativ über X25×X26×P eingeschlossen.
- Status je Uhrkomponente: `UNIFORMLY_SEPARATED` nur bei streng nullfreiem Intervall; `EXACT_EQUAL` nur mit algebraischem Identitätsbeweis; sonst `OPEN`. Ein nullhaltiges Intervall beweist weder Gleichheit noch einen gemeinsamen Gleichheitspunkt.

## Mathematische Prüfungen

Die Theorieprüfung differenziert die vollständigen ursprünglichen Wirkungen unabhängig vom numerischen Prüfer. Sie weist p_b=-d_b S_on mit Q=-38 S(s y,w), p_y=Q_y/38, p_T=p_y/s und p_w=Q_w/38 aus. Eine numerische Skalenwahl ist ausgeschlossen. Die freien Innenableitungen verschwinden durch Stationarität und den Hüllensatz, nicht durch Weglassen.

Die vier frühen Gewichtsidentitäten werden symbolisch für beide Ordnungen bewiesen. Die vollständige Uhrverschiebungsidentität wird vor Stationarität mit sämtlichen freien Uhrgradienten und danach als Summe der neun gehaltenen Uhrreaktionen geprüft. Eine unabhängige dritte Implementierung kontrolliert Intervallarithmetik, Wurzelerhaltung, Parameteridentität, historische Boxen und sämtliche neuen Komponenten/Differenzen. Implementierungsunabhängigkeit ist keine externe Replikation durch unabhängige Forschungspersonen.

## Integration und Auslieferung

Der Hauptlauf vergleicht Register, Quellen und Fallinventare, stellt die begrenzten Ergebnisse in einem eigenständigen HTML-Bericht und einer README dar und erstellt ein offline reproduzierbares ZIP. Das endgültige ZIP wird frisch entpackt und mit dem gewöhnlichen lesenden Prüfer reproduziert; Dateiinhalte und vollständige Mitgliedschaft werden vor und nach dem Lauf geprüft. Ein neuer begrenzter Anschlussvertrag wird als `NEXT_CONTRACT_NOT_RUN` gekennzeichnet.

## Physikalische Grenzen

Unterschiede dieser mathematischen Randdaten beweisen keine physikalische Akausalität und keine vollständige physikalische Anfangspräparation. Der modifizierte Kern, die Randgeräte, eine Materialquelle, physikalische Anfangsimpulse, das physikalische Skalarprodukt und der operative P3-Vertrag bedürfen gesonderter Herleitung. Die bewiesene Familie ist stationär und enthält frühe und späte Randdaten.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN. Physikalischer Randimpuls und Materietransfer NOT_DERIVED.**
