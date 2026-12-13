# Unabhängiger Nachaudit der gespeicherten δ45-Ergebnisse

**Ausführungsprüfung: PASS. Wissenschaftlicher Schluss: 32 × UNDECIDED,
Rangstatus 32 × OPEN.**

Dieser Audit wurde nach den wissenschaftlichen Erstläufen vorgenommen. Er
liest ausschliesslich die vorhandenen, versiegelten Symbol- und
Intervallregister, Vergleichsregister, Siegel und tatsächlichen Prozessbelege.
Es wurde kein Polynom neu konstruiert und keine Zustandsbox neu bewertet.
Insbesondere wurden weder ein Quotientenintervall noch eine neue
Kontraktion, Substitution, Faktorisierung oder Minorenwahl ausgeführt.

Der maschinenlesbare vollständige Nachweis einschliesslich aller 32 Fälle
und der Hashes seiner 16 gelesenen Eingabedateien steht in
[NACHAUDIT.json](NACHAUDIT.json).

## 1. Was die vorhandenen Ergebnisse tatsächlich zeigen

In beiden Ordnungen sind die vollständigen gespeicherten Termlisten der
Haupt- und Gegenrechnung identisch. Die Termzahlen lauten:

| Ordnung | F4 | F5 | S | H | A | R |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| N25 | 16 | 16 | 26 | 20 | 6 | 8 |
| N26 | 18 | 18 | 29 | 22 | 7 | 8 |

Alle sechs Identitätsprüfungen der Gegenrechnung melden vollständige
Koeffizientenübereinstimmung. Die gespeicherten Restpolynome sind jeweils
unabhängig von y4 und besitzen acht nichtverschwindende Koeffizienten.
**R ist in beiden Ordnungen kein Nullpolynom.** Dies ist eine Aussage über
das formale Polynom; sie entscheidet nicht, welchen Wert R an einer
stationären Lösung annimmt.

Für sämtliche 32 gespeicherten Fälle gilt bei exaktem rationalem Vergleich
der bereits berechneten Endpunkte:

- Die untere Grenze von A ist strikt positiv. Die vorhandene Einschliessung
  beweist daher A > 0 auf der jeweiligen vollständigen Archivbox.
- Die untere Grenze des R-Intervalls ist strikt negativ und die obere
  Grenze strikt positiv.
- Kein R-Intervall ist [0,0]; keines ist nullfrei.

Die Aussagen beziehen sich auf die gespeicherten, gültigen
Intervall-Einschliessungen. Für diese expandierten A/R-Auswertungen wird
kein exaktes Bild der vollständigen Box behauptet.

## 2. Warum die registrierten Schlussregeln offenbleiben

Die versiegelte Identität lautet H = A·(y4−y5) + R. Auf der übernommenen
stationären Lösungsmenge gilt H = 0.

Die erste Schlussregel verlangt ein nullfreies A-Intervall **und** das
Restintervall [0,0]. Nur die erste Bedingung ist erfüllt. Die zweite
Schlussregel verlangt ein nullfreies Restintervall; diese Bedingung ist
ebenfalls in keinem Fall erfüllt.

Damit greift keine der beiden vorab vorgesehenen Entscheidungsregeln:
Weder δ45 = 0 noch δ45 ≠ 0 ist durch diesen Test bewiesen. Die bestehenden
32 Einträge `UNDECIDED`, jeweils mit Rangstatus `OPEN` und ohne zertifizierten
exakten Rang, entsprechen exakt den vereinbarten Schlussregeln.

Aus R ≢ 0 als Polynom folgt insbesondere nicht R ≠ 0 auf der stationären
Lösungsmenge. Aus einem nullhaltigen R-Intervall folgt auch nicht, dass R
an einer stationären Lösung null wird. Diese beiden möglichen
Fehlschlüsse werden ausdrücklich ausgeschlossen.

## 3. Nachgezählte Vergleichsumfänge

Die Fallfolge ist unverändert N25, N26; jeweils heavy, light;
jeweils m = 20,…,27. Die vollständigen gemeinsamen Case-Payloads von Haupt-
und Gegenrechnung stimmen überein, einschliesslich Zustands-Hashes,
Variablenfolge und aller Monom-, Produkt- und Summenspuren.

| Geprüfte gespeicherte Grösse | Anzahl |
| --- | ---: |
| Nichtverschwindende Koeffizientenzellen der sechs Polynome, beide Ordnungen | 194 |
| A/R-Polynomintervallbewertungen pro Implementierung | 64 |
| Monomdatensätze pro Implementierung | 464 |
| Gespeicherte Variablenpotenzschritte pro Implementierung | 720 |
| Vergleichene Intervallfeld-Vorkommen | 4336 |
| Entsprechende Endpunktvorkommen | 8672 |
| Fälle mit strikt positivem A-Intervall | 32 |
| Fälle mit R-Intervall strikt beidseits von null | 32 |
| Fälle mit R-Intervall [0,0] | 0 |
| Abweichungen zwischen den gespeicherten Haupt-/Gegendaten | 0 |

Die Feld- und Endpunktzähler enthalten wiederholte Werte in den
Rechenspuren. Sie sind keine zusätzlichen wissenschaftlichen Fälle.

## 4. Siegel und tatsächliche Erstlaufbelege

Alle Dateihashes in Planversiegelung, gemeinsamer Erstsymbolversiegelung,
Symbolversiegelung vor der Intervallphase und Erstintervallversiegelung
stimmen mit den vorhandenen Dateien überein.

Die sechs tatsächlichen Prozessbelege für Hauptsymbolik,
unabhängige Symbolik, Symbolvergleich, Hauptintervalle,
unabhängige Intervalle und Intervallvergleich haben Exitcode 0, keinen
Timeout und leere Fehlerausgabe. Die gespeicherten stdout-/stderr-Hashes
stimmen. Die protokollierte Zeitfolge bestätigt:

1. Plansiegel vor beiden symbolischen Erstläufen.
2. Erstsymbolversiegelung nach beiden Ergebnissen und vor ihrem Vergleich.
3. Symbolversiegelung nach dem Symbolvergleich und vor beiden neuen
   Intervallläufen.
4. Erstintervallversiegelung nach beiden Intervallergebnissen und vor
   deren Vergleich.

Die unabhängigen Erstläufe verwenden ausschliesslich den freigegebenen
Defaultpfad für das Symbolregister. Es gibt keinen
`--symbol-register`-Override. Interne Zeitstempel belegen die dokumentierte
Ausführungsfolge; sie sind keine externe Präregistrierung.

Alle 16 gelesenen Eingabedateien waren nach dem Nachaudit byteidentisch.
Der Nachaudit verändert keine bereits versiegelte Datei. Die späteren
lesenden Gesamtreplays sind ein gesonderter Ausführungsnachweis und werden
hier nicht vorweggenommen.

## 5. Reichweite

Dieser Nachaudit bestätigt eine korrekt ausgeführte, intern unabhängig
gegengeprüfte Untersuchung mit offenem wissenschaftlichem δ45-Ergebnis.
Er behauptet weder einen Gesamtrangabfall noch einen neuen Rangsechsbeweis,
keine physikalische Austausch-Symmetrie und keine zusätzlichen
Freiheitsgrade.

**P3 HOLD; acht Pilotradien und 60 Prüfpunkte NOT_RUN.** Physikalischer
Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED.
Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame
N25-/N26-Bildüberlappung bleiben NOT_PROVED.
