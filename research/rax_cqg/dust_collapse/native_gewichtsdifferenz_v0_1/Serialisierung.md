# Verbindliche Serialisierung und Vergleich — Gewichtsdifferenz v0.1

Vor jeder neuen wissenschaftlichen Konstruktion festgelegt. Datum 10. Dezember 2026, Europe/Zurich.

## Quellen und Reihenfolge

Vollständiges Vorgängerpaket unter quellen/c_rang; Originalvertrag dort Anschlussvertrag.md. N25 vor N26. Die 46/48 alphabetisch sortierten Originalvariablen aus dem unveränderten Eingabenregister bleiben erhalten. Fälle: N25/N26, darin heavy/light, darin m20 bis m27.

## Symbolregister

Implementierungsspezifische Metadaten stehen ausserhalb von families. Gemeinsame Wurzelfelder: execution_status, plan_sha256, families, failures, symbolic_constructions, monitors. Bei PASS genau zwei families und keine failures; bei Fehlern beide Familien dennoch je einmal versucht. Monomzähler in monitors werden getrennt dokumentiert, nicht als identische Rechenwege vorausgesetzt.

Jede Familie enthält exakt N, variable_order, row_indices, row_labels, polynomials, identities, fixed_comparisons. polynomials enthält F4,F5,H,T,delta_w,B,E,K. K ist unverändert übernommen. Ein Polynom ist die Liste seiner Nichtnullterme in streng aufsteigender lexikographischer vollständiger Exponentenfolge. Jeder Term hat coefficient als kanonischen Fraction-String und exponents als vollständige nichtnegative Integerliste. Das Nullpolynom ist [].

identities enthält H_equals_F4_minus_F5, T_equals_phi_H, T_equals_B_delta_w_plus_E, E_equals_weight_substitution, T_y4_free, B_y4_free, E_y4_free, E_w4_free, K_sources_equal, source_pbar_free. Diese werden aus tatsächlich ausgeführten exakten Operationen ermittelt. fixed_comparisons enthält genau B_equals_K und B_equals_negative_K. Diese zwei Wahrheitswerte dürfen falsch sein, ohne dass die Konstruktion fehlschlägt.

Die ganzen families-Payloads werden einschliesslich aller Koeffizienten und Labels verglichen. Keine Auswahl erfolgreicher Teilmengen. Beide vollständigen Erstregister sind zuvor getrennt versiegelt.

## Intervallregister

Gemeinsame Metadaten: execution_status, plan_sha256, symbol_seal_sha256, case_order, cases, polynomial_interval_evaluations=64, term_interval_evaluations, new_boxes=0, new_roots=0, new_witnesses=0. Implementierungsspezifische schema/implementation_sha256 bleiben ausserhalb der verglichenen cases.

Jeder case enthält N, source_final_state_sha256, variable_intervals_sha256, variable_order, polynomials. Letzteres enthält genau B und E. Jeder dieser Records enthält interval und term_records. Eine rationale Einschliessung ist [untere_Grenze, obere_Grenze] als kanonische Fraction-Strings.

Jeder Termrecord enthält coefficient, exponents, power_steps, sum_before, term_interval, sum_after. Jeder Potenzschritt enthält variable, exponent, source_interval, power_interval, product_before, product_after. Potenzen werden in Originalvariablenfolge verarbeitet; Exponent null wird ausgelassen. Die erste Produktgrenze ist [coefficient,coefficient]. Summen beginnen bei [0,0]. Ein Nullpolynom wird genau einmal als interval=[0,0] und term_records=[] bewertet.

Der Vergleich prüft die gesamten cases und alle Metadatenbindungen, nicht nur Endintervalle. Jede Potenzschrittquelle wird zusätzlich an das Originalintervall gebunden. Ein leerer E-Record wird mitgezählt. Keine neue Bewertung anderer Polynome.

## JSON und Hashes

Dateien: JSON UTF-8, ensure_ascii=False, sort_keys=True, indent=2, abschliessender Zeilenumbruch. Objekt-Hashes der Originalzustände verwenden JSON sort_keys=True, ensure_ascii=False, separators=(',',':') ohne abschliessenden Zeilenumbruch. Datei-Hashes sind SHA-256 der tatsächlichen Bytes. Erstdateien und Siegel werden exklusiv erstellt. Replays vergleichen erwartete Bytes lesend.

## Aussagegrenzen

Die unveränderten stationären Existenz-, M-Regularitäts- und Uhrgleichheitszertifikate werden nur für dieselben Originalzustandshashes verwendet. Alle C-Ränge bleiben unverändert OPEN; dieser Vertrag enthält keinen C-Ranglauf. P3 HOLD, acht Pilotradien und 60 Checkpoints NOT_RUN. Zeitstempel/Siegel sind interne Ablaufbelege, keine externe Präregistrierung.
