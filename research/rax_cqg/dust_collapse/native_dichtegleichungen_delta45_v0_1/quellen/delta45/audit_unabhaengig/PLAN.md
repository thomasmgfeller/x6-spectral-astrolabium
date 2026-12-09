# Unabhängiger Gegenrechnungsplan: δ45

Dieser Plan bindet eine intern getrennte Implementierung der vorgegebenen
stationären Restidentität. Vor der Freigabe des gemeinsamen Codesiegels
werden keine wissenschaftlichen Polynome konstruiert und keine neuen
Intervallwerte berechnet. Quellenlesen und Schemaanalyse sind getrennte
Vorbereitungsschritte.

## Feste Daten und Darstellung

Es gelten unverändert alle sieben SHA-256-Pins des ursprünglichen
Anschlussvertrags und das vollständige `SHA256SUMS`-Manifest der Faktorzeugen.
Die aktive Variablenliste ist die lexikographisch sortierte volle Zuordnung
`active_variable_to_source_slot` (46 bzw. 48 Variablen). Jeder Monomdatensatz
enthält den vollständigen Exponentenvektor und einen gekürzten rationalen
Koeffizienten als Zeichenkette. Monome werden aufsteigend nach dem
Exponentenvektor gespeichert. Alle Nullpolynome werden als leere Liste
gespeichert.

Gelesen werden genau die Zeilen `flow_y4` und `flow_y5` aus dem ursprünglichen
G-Register: N25 mit Indizes 12/13, danach N26 mit Indizes 13/14. Beide
unabhängigen Labelfelder und die Matrixdimension werden geprüft.

## Symbolische Gegenkonstruktion

Der Prüfer verwendet ausschliesslich Python-Standardbibliotheken und
`fractions.Fraction`. Er importiert keinen Hauptcode und keinen historischen
Rechenkern. S und H entstehen durch sparsame Polynomaddition. Die eindeutige
monische Division von H durch y4−y5 wird durch eine eigene sparse
Langdivision ausgeführt: Ein Monom mit maximalem y4-Grad wird entfernt,
sein Quotientmonom gespeichert und sein y5-Restbeitrag hinzugefügt.
Es entstehen weder rationale Funktionen noch variable Nenner.

Alle Koeffizientenzellen werden für sechs Gleichheiten geprüft und gespeichert:

1. S = F4 + F5.
2. H = F4 − F5.
3. F4 = (S + H)/2.
4. F5 = (S − H)/2.
5. H = A·(y4−y5) + R.
6. R = H|y4=y5.

Die Freiheit des Rests von y4 und die Freiheit aller Polynome von pbar werden
ebenfalls geprüft. Alle F4/F5/S/H/A/R-Terme und alle Langdivisionsschritte
werden gespeichert. Es werden keine anderen Gleichungen, Minoren oder
Variableneliminationen untersucht.

Nach jedem Monombeitrag wird die Zahl der Einträge jedes explizit erzeugten
Ergebnis-Dictionarys vor und nach Nullbereinigung beobachtet. Das Budget
beträgt 200000 Monome pro Dictionary. Pro Ordnung gilt eine harte
240-Sekunden-Uhr über `setitimer` sowie eine zusätzliche Zeitprüfung bei
jedem Beobachtungspunkt. Dies behauptet keinen allocatorweiten
Speicherhöchstwert.

## Intervallgegenrechnung

Erst nach separater Versiegelung beider Symbolregister wird die zweite Phase
freigegeben. Sie liest nur das eigene Symbolregister und führt keine neue
symbolische Konstruktion aus. Die ursprünglichen 32 Fälle werden in der
festen Folge N25/N26, heavy/light, m=20,…,27 bearbeitet, jeweils A vor R.
Auch ein Nullpolynom erzeugt genau einen vorgesehenen [0,0]-Datensatz.

Jeder vollständige `final_state` wird mit der historischen
kanonischen JSON-Hashkonvention gebunden. Sämtliche Koordinatenintervalle,
aktive Slotzuordnungen, gehaltene Daten und vier Nullgewichte werden geprüft.
Die Bewertung erfolgt als expandierte Monomsumme mit rationalen
Intervallpotenzen, Variablenprodukten in der festen Namensfolge und
aufsteigender Monomsumme. Gerade Potenzen nullhaltiger Intervalle erhalten
die Untergrenze null.

Gespeichert werden für jedes Monom alle Quell- und Potenzintervalle,
Produktzustände, Summenzustände und das Endintervall. Insgesamt sind exakt
64 Polynomintervallbewertungen vorgesehen. Keine gesonderte S/H/δ45-/
Zeugenbewertung, keine Kontraktion, keine Teilbox und keine neue Wurzel ist
vorgesehen.

## Aufruf und Replays

```bash
python -B audit_unabhaengig/unabhaengig_pruefen.py symbolic --output audit_unabhaengig/Symbolregister.json
python -B audit_unabhaengig/unabhaengig_pruefen.py intervals --output audit_unabhaengig/Intervallregister.json
```

Erstläufe verweigern bestehende Ausgabedateien. Der unabhängige Aufruf prüft
vor jeder Phase das gemeinsame `Planversiegelung.json` durch einen eigenen
SHA-256-Leser, ohne einen Hauptcodeimport. Vor der Intervallphase prüft er
zusätzlich `Symbolversiegelung.json`. Beide Siegel binden über
`files: {relativer_Pfad: sha256}` die vorhandenen Eingabedateien.
`--check` berechnet dieselbe vorgeschriebene Phase und vergleicht die
kanonischen Ergebnisbytes mit dem versiegelten Register, ohne in das Paket
zu schreiben. Tatsächliche Laufzeiten und Prozessausgaben werden ausserhalb
dieser deterministischen Register als beobachtete Ausführungsbelege erhalten.

Die unabhängigen Resultate werden vor dem Vergleich mit der Hauptrechnung
separat versiegelt. Diese Trennung ist eine interne Gegenimplementation und
behauptet keine externe Replikation oder formale Beweisassistenz.
