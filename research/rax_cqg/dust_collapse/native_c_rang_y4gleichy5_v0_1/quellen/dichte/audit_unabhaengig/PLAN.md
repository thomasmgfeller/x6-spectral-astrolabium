# Unabhängige Gegenrechnung: ursprüngliche Dichtegleichungen und δ45

Dieser Plan setzt ausschliesslich den vollständig gelesenen Vertrag
`quellen/delta45/Anschlussvertrag.md` um. Vor dem gemeinsamen Codesiegel
und einer ausdrücklichen Freigabe des Root-Agenten werden keine
wissenschaftlichen Polynome konstruiert und keine Originalboxen bewertet.
Vorbereitung umfasst nur statische Quell- und Schemaanalyse sowie
synthetische Kontrollen ohne Laden der Forschungsquellen.

## 1. Herkunft der Implementierung und feste Quellen

Der eigene unabhängige Fraction-Kern der Vorstudie wird adaptiert aus
`quellen/delta45/audit_unabhaengig/unabhaengig_pruefen.py`.
Sein Quellhash ist
`a454a2609a47e6aaf1018a8c2afe4bf98e4ac445a640a9089c32ad6014c8144c`.
Die neue Implementierung importiert weder diesen historischen Rechenkern
noch irgendeinen Hauptcode. Die unabhängige monische Langdivision,
rationale Intervallarithmetik und vollständige Rechenspuren werden als
eigener Standardbibliothekscode übernommen. Änderungen betreffen die
gebundenen Quellen, die festen Zeilen, Eingabegates und Ergebnisnamen.

Der Quellwurzelpfad lautet `quellen/delta45/`. Die zehn SHA-256-Pins des
Vertrags werden geprüft; zusätzlich sind der Vertrag selbst und das
endgültige Manifest der Vorstudie gebunden. Alle 369 Quelldateien müssen
zur festgelegten Mitgliedschaft gehören und ihren Manifesthash erfüllen.
Keine Quelle wird durch spätere Publikationsmetadaten ersetzt.

Die ursprüngliche gemischte Karte wird gelesen aus
`quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/quellen/vorstudie/Gemischte_Karte_Register.json`.
Die Originalboxen und Slotabbildungen kommen aus
`quellen/delta45/quellen/faktorzeugen/quellen/vorstudie/Eingabenregister.json`.
Die volle aktive Variablenliste bleibt lexikographisch sortiert mit 46
beziehungsweise 48 Namen. Alle Monome enthalten vollständige
Exponentenvektoren; rationale Koeffizienten sind gekürzte Zeichenketten.
Monome werden aufsteigend nach ihrem vollständigen Exponentenvektor
gespeichert. Ein Nullpolynom wird als leere Liste dargestellt.

## 2. Genau zwei symbolische Konstruktionen

Die Reihenfolge ist N25, danach N26. Aus G werden in beiden Ordnungen
genau die Zeilen 0 und 1 gelesen, bezeichnet mit `density_w4` und
`density_w5`. Beide gespeicherten Labelregister, die Matrixdimension und
genau neun Quellterme pro Zeile werden geprüft. Ein abweichender Befund
beendet den Auftrag als NOT_CERTIFIED; keine Ersatzzeile wird gewählt.

Es entstehen ausschliesslich Sρ = D4 + D5 und Hρ = D4 − D5.
Die unabhängige sparse Langdivision behandelt Hρ als Polynom in y4 über
dem Koeffizientenring aller übrigen aktiven Variablen. In jedem Schritt
wird ein Monom mit maximalem y4-Grad entfernt, das Quotientmonom für K
gespeichert und sein y5-Restbeitrag hinzugefügt. Es entstehen keine
rationalen Funktionen oder variablen Nenner. Ergebnis ist genau

```
Hrho = K * (y4-y5) + E,
E unabhängig von y4,
E = Hrho|y4=y5.
```

Alle Koeffizientenzellen werden für sechs Gleichheiten geprüft und
gespeichert:

1. Sρ = D4 + D5.
2. Hρ = D4 − D5.
3. D4 = (Sρ + Hρ)/2.
4. D5 = (Sρ − Hρ)/2.
5. Hρ = K·(y4−y5) + E.
6. E = Hρ|y4=y5.

Zusätzlich werden die y4-Freiheit von E und die pbar-Freiheit aller
Polynome geprüft. Die vollständigen D4/D5/Sρ/Hρ/K/E-Termlisten,
Langdivisionsschritte und Identitätszellen werden gespeichert. Weder
E≡0 noch Nullfreiheit von K werden vorausgesetzt. K/E ersetzen keine
früheren A/R- oder Matrixnamen.

Nach jedem Monombeitrag wird die Grösse jedes explizit erzeugten
Ergebnis-Dictionarys vor und nach Nullbereinigung beobachtet. Die Grenze
beträgt 200000 Monome pro Dictionary. Pro Ordnung gelten eine harte
240-Sekunden-Uhr über `setitimer` und zusätzliche monotone Zeitprüfungen
bei den Beobachtungspunkten. Ein Abbruch erzeugt NOT_CERTIFIED, ohne
Ersatzalgorithmus. Dieser Monitor behauptet keinen allocatorweiten
Speicherhöchstwert.

## 3. Genau 64 K/E-Bewertungen

Die Intervallphase beginnt erst nach separater Erstversiegelung und
Gegenprüfung beider vollständiger Symbolregister. Sie liest ausschliesslich
das eigene versiegelte Symbolregister und konstruiert kein Polynom neu.
Die festen Fälle lauten N25/N26, jeweils heavy/light, jeweils m=20,…,27.
Je Fall wird K und danach E genau einmal bewertet. Ein Nullpolynom liefert
[0,0] mit leerer Rechenspur und zählt als einer der 64 Datensätze.

Jeder vollständige `final_state` wird nach der historischen kanonischen
JSON-Hashkonvention geprüft. Sämtliche Zustandsintervalle, ursprünglichen
Slotabbildungen, gehaltenen Intervalle und die vier Nullgewichte
w15,w17,w20,w22 bleiben unverändert. Alle Variablenintervalle werden aus
den ursprünglichen Slots gelesen und gegen das Eingabenregister verglichen.

Die Bewertung erfolgt als expandierte Monomsumme in der festen Folge:
rationale Potenzen, Variablenprodukte nach Namensfolge, Monomsummen nach
aufsteigendem vollständigem Exponentenvektor. Eine gerade Potenz eines
nullhaltigen Intervalls hat Untergrenze null. Gespeichert werden sämtliche
Quell- und Potenzintervalle, Produktzustände, Monomintervalle,
Summenzustände und Endintervalle mit exakten rationalen Endpunkten.

Sρ, Hρ, δ45, A, R und der alte Minor werden nicht zusätzlich bewertet.
Es erfolgen keine neue Wurzel, kein Mittelpunkt, Parameterpunkt,
Intervallschnitt, Quotientenintervall, Teilbox, Kontraktion oder
Einsetzung y4=y5 in eine Zustandsbox. K/E-Intervalle sind allgemeine
Einschliessungen; ihre exakten Bildmengen werden nicht untersucht.

## 4. Gemeinsames Datenformat und Aufruf

Das Symbolregister verwendet je Familie:

```
{N, variable_order, row_indices:[0,1],
 row_labels:["density_w4","density_w5"],
 polynomials:{D4,D5,Srho,Hrho,K,E}, identities, monitor}
```

Die sechs Identitätsobjekte heissen `Srho_equals_D4_plus_D5`,
`Hrho_equals_D4_minus_D5`, `D4_recovered`, `D5_recovered`,
`Hrho_equals_K_delta_plus_E`, `E_equals_substitution` und enthalten
`all_equal`, vollständige `coefficient_cells` und deren Anzahl.
`E_y4_free` und `source_pbar_free` sind zusätzlich geprüfte boolesche
Identitätsfelder.

Ein Intervallfall speichert N, `source_final_state_sha256`,
`variable_order` sowie `polynomials:{K:{interval,term_records},E:{...}}`.
Jeder Term enthält `coefficient`, `exponents`, `power_steps`,
`sum_before`, `term_interval`, `sum_after`. Jeder Potenzschritt enthält
`variable`, `exponent`, `source_interval`, `power_interval`,
`product_before`, `product_after`.

```bash
python -B audit_unabhaengig/unabhaengig_pruefen.py symbolic --output audit_unabhaengig/Symbolregister.json
python -B audit_unabhaengig/unabhaengig_pruefen.py intervals --output audit_unabhaengig/Intervallregister.json
```

Die CLI prüft vor jeder Phase selbständig `Planversiegelung.json`;
vor der Intervallphase prüft sie zusätzlich `Symbolversiegelung.json`.
Die Siegel binden Dateihashes über `files:{relativer_Pfad:sha256}`.
Es gibt keinen Symbolregister-Pfad-Override: Eingabe ist ausschliesslich
`audit_unabhaengig/Symbolregister.json`. Erstläufe verweigern bestehende
Ausgabedateien. `--check` wiederholt dieselbe Phase und vergleicht die
deterministischen Ergebnisbytes, ohne Dateien zu schreiben. Beobachtete
Laufzeiten werden ausserhalb der deterministischen Register protokolliert.

## 5. Synthetische Kontrollen und Reichweite

Die eigene Datei `kontrollen.py` lädt keine Originalquelle. Sie prüft
bekannte monische Divisionen mit und ohne Rest, Nullpolynome,
Koeffizientenidentitäten, rationale Serialisierung, gerade und ungerade
Potenzen einschliesslich nullhaltiger Intervalle, negative Koeffizienten,
vollständige Summenspuren sowie Ablehnungsfälle und Ressourcenlimits.
Die Kontrollen dürfen vor dem wissenschaftlichen Plansiegel laufen;
sie ersetzen keine der beiden vorgeschriebenen Konstruktionen.

Die wissenschaftliche Klassifikation erfolgt nach dem gemeinsamen
Intervallvergleich durch die registrierten Schlussregeln und einen
gesonderten Theorieaudit. Insbesondere bedeutet ein eventueller
stationärer Delta-Nullschluss keinen Gesamtrangabfall und keine
Gleichheit w4=w5. Ein aus alter und neuer Identität folgender stationärer
Restnullschluss wäre weder eine neue R-Bewertung noch ein Beweis R≡0.

P3 bleibt HOLD; acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN.
Eine externe Replikation oder formale Beweisassistenz wird nicht behauptet.
