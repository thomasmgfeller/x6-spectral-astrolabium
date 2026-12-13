# Feste Blocknorm der acht offenen Randantwortfälle

Stand: 9. Dezember 2026, Europe/Zurich. Dieser interne Ausführungsplan
übernimmt den bereits am 8. Dezember veröffentlichten Anschlussvertrag
aus PR #466. Er wird vor der neuen Hauptauswertung gehasht. Die Methodenwahl
ist eine ausdrücklich post hoc begründete Folgestudie; dies ist keine externe
oder blinde Präregistrierung.

## Eingaben und Umfang

Ausgangscommit: `83945d6def56eb76fbf84206d40ecce034017a59`.
Die 136 Dateien von `native_randantwort_v0_1` liegen unverändert unter
`quellen/vorstudie/`. Ihr vollständiges ursprüngliches Manifest bleibt gültig.
Verbindlich ist `quellen/vorstudie/Anschlussvertrag.md`.

Das ursprüngliche `audit_intervalle/Antwortregister.json` hat SHA-256
`ded9abfab3e895056fa1b426dabdad7359c6948d59dd148a50570fc89cbcb0f8`.
Genau die acht dort offenen Fälle N25/N26 × heavy/light × m=20,21 werden
ausgewertet. Zeilen: p_y0,...,p_y3. Spalten: y7,y8,y9,y10. Die ersten vier
Spalten von `response_bounds` werden ohne Änderung übernommen. Hash des
extrahierten Blocks: SHA-256 der UTF-8-JSON-Darstellung seiner ursprünglichen
Endpunktzeichenketten mit `sort_keys=True`, `separators=(',',':')` und
`ensure_ascii=False`, ohne abschliessenden Zeilenumbruch.

## Feste Entscheidung

1. B0 ist der exakte rationale eintragsweise Mittelpunkt von B.
2. Bei det(B0)=0: `OPEN_MIDPOINT_SINGULAR`, keine weitere Hilfsmatrix.
3. Sonst: P4=adj(B0)/det(B0), exakte Cofaktoren; beide Inversenidentitäten.
4. Z=I−P4 B durch vollständige exakte rationale Intervall-Dot-Summen.
5. r4=max_i sum_j max(abs(Z_ij.lower),abs(Z_ij.upper)).
6. Bei r4<1: `UNIFORM_RANK_FOUR_VIA_FIXED_BLOCK_NORM`, mit dem
   Determinantenvorzeichen von B0. Sonst: `OPEN_NORM_BOUND`.

Das wissenschaftliche Budget umfasst genau acht Diagnosefälle, höchstens
acht Mittelpunktinversen und höchstens acht Normtests. Keine weiteren
Minoren, Skalierungen, Hilfsmatrizen, Rundungsgitter, Parameterpunkte,
Nullstellen, Bildschnitte oder Antwortintervalle werden eingeführt.
Es werden keine neuen quantitativen Determinantenschranken behauptet.

## Getrennte interne Kontrolle

Die Hauptrechnung verwendet Fraction-Arithmetik, feste Leibnizsummen für
Hilfsdeterminanten sowie direkte Intervallprodukte. Die unabhängige Rechnung
verwendet einen eigenen Codeweg mit Laplace-Cofaktoren und der Identität
Z=[−abs(P4)D,+abs(P4)D], D=(B.upper−B.lower)/2. Sie liest ausschliesslich
das ursprüngliche gepinnte Register als numerische Eingabe. Erst nach ihrer
Berechnung werden sämtliche exakten Register verglichen.

Gezielte synthetische Fehlerkontrollen betreffen Intervallvorzeichen,
Adjunktenorientierung, singuläre Mittelpunkte und die strikte Grenze r4=1.
Sie sind Implementationskontrollen ohne Änderung wissenschaftlicher Fälle.
Theorie- und Paketaudit erfolgen getrennt. Vollständige rationale Werte
sind Primärdaten. Dezimalintervalle werden ausschliesslich durch exakte
ganzzahlige Abrundung beziehungsweise Aufrundung angezeigt.

## Reproduktion und Grenzen

Ein lesender Gesamtlauf reproduziert die vollständige Vorstudie und die
neue Rechnung. Danach wird ein deterministisches ZIP erstellt und aus
einem frisch entpackten Verzeichnis erneut vollständig geprüft. Dateimenge,
Bytes und Änderungszeiten dürfen sich durch die Prüfläufe nicht ändern.

Die ursprüngliche Bilanz 24 zertifiziert / 8 OPEN bleibt im Archiv erhalten.
Neue Zertifikate werden gesondert addiert. Einpunktige Parameterbereiche
werden nicht verbreitert. Die Antwort gehört zum stationären modifizierten
`archived_pairs`-Modell. Der reine geometrische BD-Kern, andere Ordnungen,
andere Gewichte und Grenzübergänge werden nicht neu beurteilt.

P3 bleibt HOLD. Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben
NOT_DERIVED; gemeinsame vollständige physikalische Anfangspräparation
bleibt NOT_PROVED. Es gibt keine numerische Wahl der nativen Skala.
