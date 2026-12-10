# Feste Serialisierung und Ausführungsfolge

Diese Spezifikation wird vor der ersten neuen symbolischen Einschränkung mitversiegelt.

## Kodierung

JSON-Dateien: UTF-8, `ensure_ascii=False`, `sort_keys=True`, `indent=2`, genau ein abschliessender Zeilenumbruch. Rationale Zahlen: `str(Fraction(...))`, ganze Zahlen ohne `/1`. Aktive Variablen: volle alphabetisch sortierte Originalfolge mit 46/48 Namen. Ein Polynom ist eine aufsteigend nach vollständigem Exponentenvektor sortierte Liste von Objekten `{"coefficient":"...","exponents":[...]}`. Null ist `[]`.

Wiederholte Polynome werden verlustfrei in `polynomial_table` gespeichert. Ihr Schlüssel ist SHA-256 von `json.dumps(terms,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()`, ohne Zeilenumbruch. Jeder verwendete Schlüssel muss auf die volle kanonische Termliste verweisen; alle Tabelleneinträge werden nachgerechnet und zwischen Implementierungen verglichen. Es werden ausschliesslich Polynome registriert, die von den nachfolgenden Feldern referenziert werden. Diese Kodierung verändert keine Operation und keine Pivotwahl.

## Gemeinsame symbolische Familien-Payload

`families.N25` und `families.N26` enthalten genau:

- `N`, `variable_order`, `shape`, `row_labels`, `column_labels`.
- `original_C_refs`, `restricted_C_refs`: vollständige rechteckige Arrays der Polynomschlüssel.
- `elimination`: Objekt mit `stages`, `rank`, `pivot_original_rows`, `pivot_columns`, `final_row_order`, `final_matrix_refs`, `trailing_block_refs`, `trailing_block_is_zero`.
- `witness`: Objekt mit `row_indices`, `column_indices`, `row_labels`, `column_labels`, `matrix_refs`, `polynomial_ref`, `nonzero`.
- `polynomial_table`: alle referenzierten Polynomtermfolgen, nach Schlüssel sortiert.

Eine Stufe existiert für jede Originalspalte 0 bis 5, auch für übersprungene Spalten. Gemeinsame Stufenfelder:

`column`, `rank_before`, `row_order_before`, `previous_divisor_ref`, `candidate_refs` (in Reihenfolge der aktuellen Zeilen r bis m-1), `action`, `selected_position`, `selected_original_row`, `row_order_after`, `pivot_ref`, `updates`, `matrix_after_refs`.

Bei Überspringen: `action="SKIP_ZERO_COLUMN"`, beide selected-Felder und `pivot_ref` sind null, `updates=[]`, Zeilenfolge/Matrix und bisheriger Divisor bleiben unverändert. Bei Pivot: `action="PIVOT"`, kleinste nichtnull Kandidatenposition, ausgewählte Originalzeile, Zeilentausch wie im Vertrag. `selected_position` ist die absolute aktuelle Matrixzeilenposition i, kein Index innerhalb der verkürzten Kandidatenliste. `updates` wird zeilenweise i=r+1,...,m-1 und darin spaltenweise k=j+1,...,5 gefüllt. Jedes Update enthält genau `row_position`, `column`, `source_ik_ref`, `source_ij_ref`, `source_rk_ref`, `numerator_ref`, `quotient_ref`, `divisor_times_quotient_ref`, `remainder_ref`. Quellenwerte stammen vom unveränderten Stufenstand nach dem Zeilentausch. `divisor_times_quotient_ref` muss gleich `numerator_ref`, `remainder_ref` muss das Nullpolynom sein. Frühere Pivotspalten werden nie neu bewertet. `trailing_block_refs` umfasst alle sechs Spalten sämtlicher abschliessender Zeilen r bis m-1.

Der feste Zeuge verwendet genau die ausgewählten Originalzeilen in Auswahlfolge und Pivotspalten in Originalfolge. Hauptrechnung: Leibniz-Expansion aller Permutationen in lexikographischer Folge. Gegenrechnung: eigene Laplace-Expansion nach erster Zeile, Spalten aufsteigend. Arithmetik- und Zeitmonitorwerte gehören ausserhalb der vergleichbaren Familien-Payload in `monitors.N25/N26`; sie dürfen sich bei beiden Implementierungen unterscheiden. Familien werden vollständig, einschliesslich aller Polynomtabellen und aller Nullzellen, verglichen.

## Gemeinsame Intervall-Payload

`case_order` ist N25/N26, darin heavy/light, darin 20 bis 27. `cases.<name>` enthält:

- `N`, `source_final_state_sha256`, `variable_intervals_sha256`, `rank_upper`, `witness_ref`, `witness_interval`, `zero_free`, `terms`.
- Ein Term enthält `exponents`, `coefficient`, `coefficient_interval`, `steps`, `term_interval`, `running_sum`.
- Ein Schritt je positiver Exponent in fester Namensfolge enthält `variable`, `exponent`, `input_interval`, `power_interval`, `product_interval`.

Alle Intervalle sind `["rational_lower","rational_upper"]`. Termprodukt startet beim Koeffizienten-Singleton, laufende Summe bei `["0","0"]`. Potenzen werden als exakte Intervallhülle der ganzzahligen Potenz berechnet (bei geradem Exponenten und enthaltenem Nullpunkt ist die untere Grenze null), Produkte durch Minimum/Maximum der vier Endpunktprodukte. Keine Bewertung anderer Polynome. Nullpolynom hat `terms=[]` und Nullintervall; leerer 0x0-Minor ist der konstante Zeuge 1.

## Phasen, Aufruf und Abbruch

Hauptprogramm `hauptrechnung.py` und unabhängiges Programm `audit_unabhaengig/unabhaengig_pruefen.py`: Modi `controls`, `symbolic`, `intervals`, jeweils `--output PATH` und optional `--check`. `--check` schreibt nichts und vergleicht alle deterministischen Felder mit dem gespeicherten Register; reine Laufzeitwerte werden ausserhalb der Register im beobachteten Prozessbeleg aufgezeichnet.

Vor beiden symbolischen Prozessen wird `Planversiegelung.json` überprüft, einschliesslich aller 428 übernommenen Quellen und der kompletten neuen Rechencodes. Jede Implementierung versucht N25, dann N26, genau einmal, mit je eigenem 240-s-/200000-Monom-Budget. Ein fehlgeschlagener Familienlauf wird mit Ursache und bereits vollständig aufgebauten Teilnachweisen erhalten; die andere bereits festgelegte Familie wird trotzdem einmal ausgeführt. Kein Ersatzalgorithmus, kein zweiter Erstlauf. Wenn irgendeine Familie scheitert oder beide Implementierungen abweichen, wird die Intervallphase insgesamt nicht begonnen und das Paket als NOT_CERTIFIED abgeschlossen. Ein Programmfehler nach Beginn der ersten wissenschaftlichen Rechnung wird nicht durch stilles Überschreiben der Erstbelege repariert.

Getrennte symbolische Erstbelege werden vor dem Vergleich unter `Symbol_Erstversiegelung.json` gebunden; vollständige Familienpayloads werden dann verglichen und mit `Symbolversiegelung.json` vor allen Intervallen versiegelt. Intervall-Erstregister und Prozessbelege werden vor dem Vergleich in `Intervall_Erstversiegelung.json` gebunden. Die genaue vollständige Endfassung wird anschliessend zweimal tatsächlich lesend wiederholt, einmal als Original, einmal aus dem endgültigen ZIP. Sämtliche Vorher-/Nachher-Mitglieder, Bytes, mtime und Modi werden erfasst.

Interne Versiegelungszeiten sind keine externe Präregistrierung. Ressourcenmonitore begrenzen explizite Polynom-Dictionaries nach jedem Monombeitrag, nicht den Gesamtspeicher des Prozesses.
