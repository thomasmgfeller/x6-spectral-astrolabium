# X6 · Acht frühe Gewichte aus Zeitmessungen

CST-DUST · 17. Dezember 2026 · Interne Modellstudie im Anschluss an [#545](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/545) · P3 HOLD

X6_Fruehe_Gewichte.html enthält den Bericht mit einstellbarer Messauflösung und allen 63 Fällen. Nachweis.md erklärt die Gleichungen und die Reichweite des Ergebnisses. Die Gewichte w₄, w₁₁, w₁₂, w₁₃, w₁₄, w₁₆, w₁₈ und w₁₉ sind hier Ausgaben. Es gibt keine Eingabe eines gemessenen Gewichts oder eines Werts von κ.

## Drei Versuche und eine Kontrolle

| Kürzel | Frühe Eingaben | Grösste Breite eines Gewichtsintervalls | κ nach Übergabe an #545, grösste Breite |
|---|---|---:|---:|
| A47 | 16 Zeitwerte mit 47 Nachkommastellen | ≤ 1,099 · 10⁻²⁶ | ≤ 1,474 · 10⁻¹⁶ |
| D34 | 16 Zeitwerte mit 34 Stellen und Δ mit 48 Stellen | ≤ 5,220 · 10⁻²⁶ | ≤ 6,980 · 10⁻¹⁶ |
| F46 | 18 Zeitwerte mit 46 Stellen bei zwei bekannten Federn | ≤ 1,299 · 10⁻²⁶ | ≤ 1,922 · 10⁻¹⁶ |
| R47 | wie A47, aber bei W = 2054 | ≤ 1,099 · 10⁻²⁶ | ≤ 1,474 · 10⁻¹⁶ |

Bei jeder dieser vier Einstellungen umfassen die Ergebnisse alle 504 jeweiligen Referenzgewichte. 63 von 63 κ-Intervallen erreichen die Zielbreite 10⁻¹⁵. Die spätere Gewichtsfolge wird mit 14 zusätzlichen Zielzeiten in 63 von 63 Fällen korrekt gelesen.

A, D und F verwenden W = 2042. A und D benötigen die Gleichheit der Materialsteifigkeit an 8, 9 und 10. D hat einen eigenen Zeitkanal Δ = t₁₇−t₂₀. F benötigt für die erste Stufe keine der drei Materialgleichungen, verändert aber die Randbedingungen an 1 und 2. Alle Versuche beruhen auf stationärer Rückwirkung. Die Messgenauigkeit ist theoretisch, und die Modellkräfte und Gewichte sind synthetisch. Eine physikalische Messung oder eine frühe Vorhersage der späteren Gewichtsfolge steht aus.

## Reproduktion

Das Archiv vollständig entpacken und die Befehle im Ordner X6_Fruehe_Gewichte ausführen. Verwendet wurden Linux und CPython 3.12.16 mit der Standardbibliothek. Alle Rechnungen laufen lokal, ohne Downloads. Die Zahl der Prozesse kann zwischen 1 und 8 liegen.

    python3 -I -B -S verify.py --jobs 4
    python3 -I -B -S verify.py --with-base --jobs 4
    python3 -I -B -S verify.py --hash-only

Der Standardlauf verifiziert die Prüfsummen und wiederholt alle neuen Berechnungen. Die zweite Variante rechnet zusätzlich #545 neu. Die darin enthaltenen älteren Vorarbeiten sind über die Prüfsummen abgedeckt. Die dritte Variante prüft nur die Integrität. Ausgaben ausserhalb des Paketordners speichern. Die Datei SHA256SUMS erfasst alle Paketdateien ausser sich selbst.

Für eine Einzelabfrage ohne Referenzen genügt der Ordner leser mit einem Eingabepaket, etwa für V25− in der Federprobe.

    python3 -I -B -S leser/zeiten.py < beispiele/F46.json

Die drei Eingaben und erwarteten Antworten stehen in beispiele. In den Antworten bedeutet die Skala 10⁻⁴⁸, dass beide ganzzahligen Grenzen mit dieser Zahl multipliziert werden. In der Federprobe ist das Feld kappa leer. Die optionale Nachrechnung mit #545 erfolgt separat. Der Name des Wurzelzweigs enthält die Ordnung und die beiden Wurzelzeichen für 21 und 23. Der ganzzahlige Defekt ist in Einheiten von 10⁻⁷² gespeichert. Die Bezeichnung offen bedeutet, dass die Rechenvoraussetzungen keine gesicherte Ausgabe erlauben.

## Daten und Prüfung

- vorstudie enthält die 153 unveränderten Dateien des [Prüfarchivs von #545](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1202542a25838e55b72854cadad7493bf115ab94/research/rax_cqg/dust_collapse/p3_kappa_vor_ereignis_8_v0_1/X6_Kappa_Pruefpaket.zip). SHA-256 des Quellarchivs ist 64e9b5465b786fb7ee913d2ec99dded903e35640f9224a427da341b2297180fa.
- fein.py zertifiziert engere Fehlergrenzen für 20 der unveränderten Referenzfälle. federn.py erzeugt die 63 zusätzlichen Gleichgewichte in Federn.json.
- messung.py erzeugt 1 323 Eingaben aus 21 Einstellungen und 63 Materialien bzw. Präparationen. Die 1 311 verschiedenen Meldungen werden in Hash-Reihenfolge von einem separaten Python-Prozess verarbeitet. Nur leser/zeiten.py, intervall.py, stapel.py und struktur.json liegen in seinem Arbeitsordner. Elf negative Eingabetests prüfen verbotene Datenfelder. Die Methodenentwicklung und die Wahl der Auflösungen erfolgten an bekannten Modellfällen. Dies ist keine externe Verblindung.
- Ergebnisse.json enthält die Statistiken, Fehlergründe und zwei Paare mit identischen A17-Eingaben. Steht ok auf null, sind die unbenutzten Maximalwerte Platzhalter. Die Schlüssel gemeinsam betreffen die interne Bestimmung im ursprünglichen Modell. Die Schlüssel kappa betreffen die separate Weitergabe an #545. Einzelfaelle.json gibt alle vier Haupt- und Kontrollauswertungen je Fall an.
- kontrolle.py prüft im reduzierten System die Zeugenpaare in Freiheit.json. Dort stehen w10 in Einheiten von 10⁻⁷ und die Differenzintervalle in 10⁻⁴⁸. Ausserdem wird die Federprobe bei gesperrter Auswertung des Materialgesetzes wiederholt.
- Prueflauf.txt hält die interne Neuberechnung aus einem frisch entpackten Archiv fest. Die Prüfungen sichern die reproduzierte Rechnung innerhalb der beschriebenen Annahmen ab.
