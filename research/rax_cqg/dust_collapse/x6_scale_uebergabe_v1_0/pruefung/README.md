# X6-SCALE · Durchgehender Schutz an Adresse 18

19. Dezember 2026 · Fassung 1.0 · Interne Modellprüfung · P3 HOLD

## Welche Frage beantwortet das Paket?

Die offene Frage aus [#585](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/585) betrifft einen unbekannten Störzeitpunkt während des Halts und der laufenden Übergabe. Der Anschluss x darf kurz ausweichen. Der Kern und die früheren Feldgleichungen müssen immer auf der vorgesehenen Bahn bleiben.

* Variante A schützt die ganze Zeit von 1 bis 3 einschliesslich beider Grenzen gegen eine Störfolge mit absolutem Impulsbudget höchstens 1/2. Nach dem letzten zulässigen Zeitpunkt folgt eine ungestörte Umschaltung bis 4.
* Variante B lässt einen einzelnen unbekannten idealen Impuls im selben Fenster selbst eine Umschaltung auslösen. Für kleine Impulse kann das sehr lange dauern. Der Schieber läuft danach weiter.
* Die Rückkehr an einem bis zuletzt störbaren festen Termin ist bei regulärer, wirksamer Adresse und den Voraussetzungen in Abschnitt 02 unmöglich.

Die Rechnung führt eine zusätzliche Uhr, eine unbelastete Reserve und eine zweite Kopie ein. B benötigt ausserdem einen Schieber. Das Profil der zweiten Geburt wurde geändert. Gegenüber dem Vorgänger bleiben die Kontaktzeiten und die Endwerte erhalten. Das Verfahren zeigt einen Existenzfall in einer erweiterten Mechanik. Die Rückstellung und eine dauerhafte Folge geschützter Übergaben bleiben offen.

## Lesen

X6_SCALE_Uebergabe.html enthält einen Offline-Vergleich mit Reglern für Trefferzeit und Impuls. JavaScript und MathML ermöglichen die interaktive Darstellung. Die Anzeige rundet die mechanischen Zeiteinheiten. X6_SCALE_Uebergabe.pdf ist die zwölfseitige Lesefassung. Forschungsbericht.md und Forschungsbericht.tex enthalten die Herleitungen im Quelltext.

## Offline nachrechnen

Das Archiv entpacken. Im Ordner X6_SCALE_Uebergabe mit Python 3.12 und der Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der Lauf vergleicht SHA-256, prüft das Vorarchiv und startet dessen eigenen Standardlauf in einem temporären Ordner. Anschliessend berechnet er die vier neuen Dateien in daten/ byteweise neu. Die reine Berechnung benötigt weder Internet noch weitere Pakete. Die Dateiintegrität kann zusätzlich mit `sha256sum -c SHA256SUMS` geprüft werden. Mit `python3 -IBS verify.py --kurz` entfällt die Neuberechnung der Vorarbeiten. Keine Optimierung über -O verwenden. Der Verifikator benötigt aktivierte Assertions.

| Datei | Prüfumfang |
| --- | --- |
| profil.py | Vergleich der Profilgleichungen an 57 verschiedenen rationalen Stellen einschliesslich der Übergänge, 171 Transformationstests |
| mechanik.py | Rekonstruktion in äusseren Koordinaten, Ableitung mit Hyperdualzahlen, 510 zusätzliche Variationszeilen an 60 Zuständen, 68 Impulsbilanzen und zwei Negativkontrollen |
| rechnung.py | Rationale Energiereserven, Empfindlichkeiten des Vorgängers, Störbeispiele und Wartezeiten |
| daten/Grenzen.json | Schranken der Konstruktion und Grössen des Versuchs |
| daten/Schaltzeiten.json | 15 rationale Einschliessungen der Umschaltdauer von B mit Breite 10⁻¹⁰ |
| daten/Kontrollen.json | Vergleich mit #585 und Gegenproben |
| daten/Variation.json | Umfang der zusätzlichen Variationsprüfung |

Die Rechnung in mechanik.py wertet die Zusatzterme in x, b₁, b₂ und den übrigen unabhängigen Variablen aus. Die Tests umfassen 34 ungestörte und 26 gezielt gewählte lokale Differenzialzustände. Sie prüfen die Schalterreaktion und die Kopplung der zweiten Auslesung auch abseits der ersten Sollbewegung. Die 68 Sprünge vergleichen den vollständigen Impulswechsel des geprüften mechanischen Blocks mit einem Stoss ausschliesslich an x. Ein Versuch ohne den Impuls des zweiten Zeigers und ein Versuch ohne äussere Kraft müssen scheitern.

Die Intervalle für die Umschaltdauer werden mittels ganzzahliger Quadratwurzeleinschliessung und der Reihe für 2 atanh(√2−1) mit Restglied berechnet. Die Grafik arbeitet mit gerundeter Gleitkommaarithmetik. Die analytischen Beweise für alle zugelassenen Zeitpunkte stehen im Forschungsbericht. Die neuen Proben sind keine zusätzliche Aufzählung der 832 Kombinationen aus der Vorarbeit.

## Vorarbeit und Grenzen

[X6-SCALE Störung an Speicheradresse 18, Merge e42d64c](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/e42d64c3b114c37da2432e846bdca20443fda7f2/research/rax_cqg/dust_collapse/x6_scale_stoerung18_v1_0)

Das Archiv X6_SCALE_Stoerung18_Pruefpaket.zip ist unverändert enthalten. Seine SHA-256-Prüfsumme lautet

```
f9523e545f6af6ad33866048957ce9e7baad9cf8ebc4f4136b2c3debf0e699db
```

Die Datei Register.md liegt im darin eingebetteten Archiv zu #582. Die dortigen Grundannahmen zur mechanischen Zeit, lokalen Auslesung und Wahl der Lasten bleiben bestehen. Die Prüfungen sind intern. Externe Replikation und vollständige Lean-Prüfung stehen aus. Die optionalen Zusatztests älterer Archive gehören nicht zum Python-Standardlauf.

Die Ergänzungen stehen unter Apache-2.0. Siehe LICENSE und NOTICE sowie die Hinweise in den eingebetteten Archiven.
