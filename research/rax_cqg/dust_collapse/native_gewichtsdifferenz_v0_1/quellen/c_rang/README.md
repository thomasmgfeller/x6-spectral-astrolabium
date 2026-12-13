# CST-DUST: Vollständiger C-Rang unter y4 = y5

**Wissenschaftlicher Status: PASS.**

Der Rang der durch y4 = y5 eingeschränkten vollständigen C-Matrix über dem rationalen Funktionenkörper beträgt für N25 6 und für N26 6. Die festen Zeugen zertifizieren den exakten stationären Rang in 0 der 32 unveränderten Archivfälle; in 32 Fällen bleibt der exakte Rang offen.

## Zeitliche Einordnung

Dieser Bericht wird nach der wissenschaftlichen Rechnung und vor den zwei abschliessenden lesenden Wiederholungen des finalen Pakets erzeugt. Er behauptet deren Durchführung nicht. Die späteren tatsächlichen Ausführungen des Originals und einer frischen Extraktion des endgültigen ZIP werden im separaten äusseren Liefernachweis dokumentiert. Der Bericht bleibt danach bytegleich. Die neue Studie ist zu diesem Berichtszeitpunkt noch nicht auf GitHub publiziert.

## Gegenstand und vollständiger Oberrang

Gegenstand sind sämtliche ursprünglichen Zellen von C = ∂G/∂q: N25 mit 32 × 6 und N26 mit 34 × 6 Einträgen, zusammen 396 Zellen. Die sechs festen Spalten sind q = (w7, w8, w9, w10, tau, W). Zuerst wurde das originale C übernommen; erst danach wurde der bereits bewiesene Polynomhomomorphismus y4 ↦ y5 angewendet. Es wurde kein reduziertes Gleichungssystem neu differenziert. Die vollen Variablenfolgen mit 46 beziehungsweise 48 Namen bleiben erhalten.

Die feste fraktionsfreie Elimination behandelt alle sechs Spalten in Originalfolge und verwendet jeweils die kleinste aktuelle Zeilenposition mit nichtnull Polynom. Jede formale Division wird durch einen Nullrest und die exakte Identität d·Q = U belegt. Der geforderte Nachweis umfasst alle verbleibenden Zeilen und alle sechs Spalten des abschliessenden Nullblocks. Bei vollständig bestätigtem Zertifikat erhalten diese Zeilenoperationen im Funktionenkörper den Rang. Daher verschwinden alle Minoren oberhalb des festgestellten Rangs als Polynome identisch. Die obere Rangschranke gilt an jedem reellen Punkt der eingeschränkten Matrix, auch wenn ein formaler Eliminationspivot dort null ist. Es wird kein inverser Pivot an einem Archivpunkt ausgewertet.

| Ordnung | Alter freier generischer Rang | Eingeschränkter generischer Rang | Globaler Oberrang | Zellen im vollen Nullblock | Zeugenmonome |
| --- | --- | --- | --- | --- | --- |
| N25 | 6 | 6 | 6 | 156 | 48 |
| N26 | 6 | 6 | 6 | 168 | 48 |

## Vorab festgelegte Zeugen

Genau ein Minor je Ordnung wird durch die ausgewählten Originalzeilen in Auswahlfolge und die ursprünglichen Pivotspalten festgelegt. Hauptrechnung und Gegenrechnung expandieren denselben Minor mit Leibniz- beziehungsweise Laplace-Expansion. Der Zeuge wird vor jeder Intervallbewertung gebunden. Ein nullfreies Zeugenintervall auf der unveränderten Originalbox liefert die passende untere Schranke. Ein nullhaltiges Intervall belässt den exakten stationären Rang bei OPEN. Bei Rang null gilt der leere Minor definitionsgemäss als 1.

Die Indizes I und J sind nullbasiert; I bleibt in Auswahlfolge.

| Ordnung | I: Originalzeilen | J: Originalspalten | Zeilenlabels | Spaltenlabels |
| --- | --- | --- | --- | --- |
| N25 | [14, 15, 16, 18, 12, 17] | [0, 1, 2, 3, 4, 5] | flow_y6, flow_y11, flow_y12, flow_y14, flow_y4, flow_y13 | w7, w8, w9, w10, tau, W |
| N26 | [15, 16, 17, 19, 13, 18] | [0, 1, 2, 3, 4, 5] | flow_y6, flow_y11, flow_y12, flow_y14, flow_y4, flow_y13 | w7, w8, w9, w10, tau, W |

## Alle 32 stationären Archivfälle

Die vollständigen exakten rationalen Zeugenintervalle stehen im Integrationsregister und im aufklappbaren HTML-Bericht. Die folgende Tabelle übernimmt ausschliesslich die bereits geprüften Schlussfelder.

| Fall | Oberrang | Exakter C-Rang | D_q u unter M-Regularität | Fester Zeuge | Status |
| --- | --- | --- | --- | --- | --- |
| N25_heavy_20 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_heavy_21 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_heavy_22 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_heavy_23 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_heavy_24 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_heavy_25 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_heavy_26 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_heavy_27 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_light_20 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_light_21 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_light_22 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_light_23 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_light_24 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_light_25 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_light_26 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N25_light_27 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_heavy_20 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_heavy_21 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_heavy_22 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_heavy_23 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_heavy_24 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_heavy_25 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_heavy_26 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_heavy_27 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_light_20 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_light_21 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_light_22 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_light_23 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_light_24 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_light_25 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_light_26 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |
| N26_light_27 | 6 | OPEN | OPEN | nullhaltig | UPPER_BOUND_ONLY_EXACT_RANK_OPEN |

## Umfang des exakten Abgleichs

| Prüfgegenstand | Anzahl |
| --- | --- |
| Verglichene ursprüngliche C-Zellen | 396 |
| Verglichene eingeschränkte C-Zellen | 396 |
| Vollständig verglichene Eliminationsidentitäten | 920 |
| Koeffizientenzellen der gespeicherten Polynome | 27635 |
| Feste Zeugenintervallbewertungen je Implementierung | 32 |
| Verglichene Termdatensätze | 1536 |
| Verglichene Potenzschritte | 9216 |
| Verglichene Intervallfeld-Vorkommen | 32288 |
| Verglichene Endpunkt-Vorkommen | 64576 |
| Symbolische Abweichungen | 0 |
| Intervall-/Integrationsabweichungen | 0 |
| Übernommene Quelldateien einschliesslich Ausführungsbelegen | 428 |

## Ressourcen und tatsächliche erste Ausführungen

Ressourcenwerte stammen aus den jeweiligen Implementierungsregistern. Die Sekundenwerte sind extern beobachtete Laufzeiten der sechs ersten Prozesse; sie sind keine Schätzungen und keine Laufzeiten der späteren Finalreplays.

| Implementierung | Ordnung | Maximale Monome | Monomlimit | Sekundenlimit je Familie | Wächterbeobachtungen |
| --- | --- | --- | --- | --- | --- |
| Hauptrechnung | N25 | 1389 | 200000 | 240 | 257819 |
| Hauptrechnung | N26 | 1389 | 200000 | 240 | 247609 |
| Unabhängige Rechnung | N25 | 1389 | 200000 | 240 | 236558 |
| Unabhängige Rechnung | N26 | 1389 | 200000 | 240 | 226734 |

| Tatsächlich beobachteter Prozess | Status | Sekunden | Exitcode |
| --- | --- | --- | --- |
| Hauptrechnung: Symbolik | PASS | 1.858169 | 0 |
| Unabhängige Symbolik | PASS | 2.052302 | 0 |
| Vollständiger Symbolvergleich | PASS | 0.892272 | 0 |
| Hauptrechnung: feste Zeugenintervalle | PASS | 0.744326 | 0 |
| Unabhängige feste Zeugenintervalle | PASS | 0.706912 | 0 |
| Vollvergleich und Schlussregeln | PASS | 0.641121 | 0 |

## Grenzen und unveränderte physikalische Gates

- Der alte feste 6×6-Minor ist auf den betrachteten stationären Lösungsmengen null. Das allein beweist keinen Gesamtrangabfall; der neue Oberrangnachweis benötigt die vollständige Matrix.
- Die geerbte Gleichheit y4 = y5 ist keine Behauptung w4 = w5. Gewichtsgleichheit wird weder vorausgesetzt noch geprüft.
- Die 32 stationären Aussagen beziehen sich auf dieselben archivierten Zustands- und Boxhashes. Neue Wurzeln, neue Parameter, Boxkontraktionen, Teilboxen und zusätzliche Zeugen sind nicht Bestandteil dieses Auftrags.
- Rang(D_q u) = Rang(C) gilt hier unter der getrennt geerbten M-Regularität und stationären Existenz. Diese Voraussetzung wird an dieselben historischen Zustände gebunden und nicht durch den Ranglauf neu bewiesen.
- Ein Matrixrang oder eine daraus folgende mathematische Kerndimension ist keine Zählung physikalischer oder eichreduzierter Freiheitsgrade.
- Interne Zeitstempel und SHA-256-Siegel sind keine externe Präregistrierung. Zwei interne exakte Implementierungen sind keine externe Replikation und kein formal verifizierter Beweisassistent.
- Das Limit von 200000 Monomen gilt je explizitem Polynom-Dictionary nach jedem Beitrag. Es ist keine globale Grenze für den Speicherverbrauch des gesamten Prozesses.

P3 bleibt HOLD. Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED; eine gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED.

## Quellenbindung und Siegel

Die Quelle ist die veröffentlichte Dichtestudie aus [PR #472](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/472) mit Commit `93806d1969d8bcfeff94dd0a6914e65a9011805e`.

| Bindung | SHA-256 |
| --- | --- |
| Planversiegelung.json | 35ff8ee9f933f590a5fea149afbfd5c84655e0728d1f2f26d39ccaaea24b2643 |
| Symbol_Erstversiegelung.json | 8914519bfcd966d05ac21b07f1605b5b6dbe3088b613e8ea8232d64b31ca61c3 |
| Symbolversiegelung.json | 9935d852d3499642e254227010b80181c890ad992a9f043d78e9218b41efd88c |
| Intervall_Erstversiegelung.json | 114d3f58218510145c361ce8b1192bdc32d9d3d5e67d109353acdfa7b627271a |
| Übernommenes Dichtepaket: SHA256SUMS | 7f931db32234c549dff7b817d67dc620721e6719e839747b04d62998e456e1a3 |
| Geltender Anschlussvertrag | 3b8ce518a3d0f78b3ec4d8544afbef62e14ffbf11eee77e77d0dd21d21c8a98c |
| Tatsächlicher Ausführungsnachweis der Vorstudie | 164c20bfafab0b049743da00e8d42e8a356649be8afcf4a179e9289a63cf54fb |

## Dateien und Fortsetzung

- [HTML-Bericht](CST_DUST_Vollstaendiger_C_Rang.html)
- [Wissenschaftliche Validierung](Wissenschaftliche_Validierung.json)
- [Vollständiger Symbolvergleich](Symbolvergleich.json)
- [Stationäre Schlussregeln und 32 Fälle](Integrationsregister.json)
- [Haupt-Symbolregister](Symbolregister.json)
- [Unabhängiges Symbolregister](audit_unabhaengig/Symbolregister.json)
- [Haupt-Intervallregister](Intervallregister.json)
- [Unabhängiges Intervallregister](audit_unabhaengig/Intervallregister.json)
- [Quellenaudit](audit_quellen/Quellenaudit.json)
- [Feste Serialisierung](Serialisierung.md)
- [Nächster Anschlussvertrag — NOT_RUN](Anschlussvertrag.md)

Der nächste Anschlussvertrag ist gesondert in Anschlussvertrag.md dokumentiert. Sein Status ist NEXT_CONTRACT_NOT_RUN. Dieser Bericht führt keinen weiteren Versuch aus.
