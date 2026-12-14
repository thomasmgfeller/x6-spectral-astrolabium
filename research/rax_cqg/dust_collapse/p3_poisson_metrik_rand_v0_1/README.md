# X6 · Vom Poisson-Prozess zur Metrik am Staubrand

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_poisson_metrik_rand_v0_1/) · [Kurzbericht als PDF](X6_Poisson_Kurzbericht.pdf) · [Vollständige Herleitung](Herleitung.md) · [159 Lean-Sätze](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_poisson_metrik_rand_v0_1/X6_Poisson.html#lean) · [Prüfarchiv](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_poisson_metrik_rand_v0_1/X6_Poisson_Pruefpaket.zip) · [Staubkollaps](../README.md)

**Hauptergebnis.** Im radialen Oppenheimer–Snyder-Referenzmodell geht die mittlere Masse bei vollständiger Zählung gegen M, bei getrennter Zählung gegen r/4 + 3M/2. Die fehlenden Zwischenereignisse auf der jeweils anderen Seite verändern die Schichtgewichte. Die Aufteilung nach Quellen allein ändert das Ergebnis bei erhaltenen Schichtzahlen auf keiner einzelnen Streuung. Der dynamische Kollaps aus X6 bleibt offen. **P3 bleibt auf HOLD.**

Die [Vorstudie](../p3_metrik_rand_lean4_v0_1/README.md) prüfte die reduzierten Integrale. Hier werden der [Poisson-Prozess](PPP/Process.lean), die [Schichtmittel](PPP/Operator.lean), das [flache Nullquadrat](PPP/Mass.lean), der [vierdimensionale Kegel](PPP/Cone.lean) und die [Grenzintegrale des radialen Modells](PPP/Wedge.lean) verbunden. [Prüflauf](Prueflauf.txt) und [Axiomenabfrage](Axiome.txt) dokumentieren den formalen Umfang.

## Dateien und Prüfsummen

Das unveränderte Archiv enthält 46 Dateien mit eigener Prüfliste. SHA-256 des Archivs ist `7958a1b357e2a7cda9454a17e7cf83dea393ad701a73b8855b0d5f80c0d7b1b5`. Die [Prüfliste dieser Veröffentlichung](SHA256SUMS) erfasst zusätzlich die Einstiegsseite und das Archiv. Die README ist hier um die Publikationsangaben ergänzt. In Herleitung.md sind abschliessende Leerzeichen und eine Leerzeile entfernt. Die 24 Fachmodule, die beiden Wurzelmodule, das Audit, die Berichte, die Daten und die Prüfprogramme stimmen bytegenau mit dem Archiv überein.

Stand 14. Dezember 2026. Das Paket ist eine neue interne Herleitung zur Metrikprüfung. Der kurze Überblick steht in X6_Poisson_Kurzbericht.pdf, die vollständige Rechnung in Herleitung.md und offline in X6_Poisson.html. Der HTML-Bericht enthält zusätzlich die Suchfunktion, eine interaktive Auswahl der Referenzmasse und alle 159 geprüften Sätze. Für die Formeln benötigt der Browser MathML-Unterstützung. Die mathematischen Texte sind ohne JavaScript lesbar.

## Wichtigste Beweisgrenze

Die volle Kette vom endlichen Poisson-Mass über den Schichtleser bis zum Massengrenzwert ist im flachen Nullquadrat formalisiert. Für die vierdimensionale Referenz beschreibt PPP.Cone.Data zwei explizite Voraussetzungen über das Bild des Volumenmasses. Für die gekrümmte radiale Referenz enthält PPP.Wedge.os_mass die Voraussetzung, dass die Abweichung vom Tangentialmodell verschwindet. Abschnitte 5 und 8 des Berichts begründen diese Schritte analytisch. Auch die Varianzrechnung ist ein analytischer Beweis. Weder der radiale Quotient noch der flache Kegel modellieren eine aus X6 entstandene vierdimensionale Kollapsdynamik.

## Integrität und Neuaufbau

Im entpackten Verzeichnis mit lakefile.toml arbeiten. Die Prüfung der Dateihashes benötigt keine externen Daten.

```sh
sha256sum -c SHA256SUMS
```

Für die formale Prüfung werden Lean und Lake 4.24.0, Git und Python 3.10 oder neuer benötigt. Bei der ersten Einrichtung bezieht Lake Mathlib und die zugehörigen Abhängigkeiten. Diese werden separat installiert.

```sh
lake update
lake exe cache get
lake env python3 -B verify.py
```

Im dokumentierten Lauf waren Lean und Mathlib bereits lokal eingerichtet. Dafür genügt mit passendem PATH und LEAN_PATH der direkte Aufruf.

```sh
python3 -B verify.py
```

Das Programm prüft die Dateihashes bei vorliegendem Manifest, kopiert die Lean-Quellen in ein frisches temporäres Verzeichnis, baut die 24 Fachmodule und zwei Wurzelmodule neu und vergleicht den Audit mit Axiome.txt. Der aufgezeichnete Prüflauf in Prueflauf.txt stammt vom Erstaufbau vor Erstellung des Manifests. Nur die drei üblichen Grundaxiome propext, Classical.choice und Quot.sound sind zugelassen. Es gibt keine projektspezifischen Axiome oder ausgelassenen Beweise. Keine kompilierten Projektdateien werden ausgeliefert.

Lean ist auf 4.24.0 festgelegt, Commit 797c613eb9b6d4ec95db23e3e00af9ac6657f24b. Mathlib ist auf Commit f897ebcf72cd16f89ab4577d0c826cd14afaafc7 festgelegt. Die Prüfung kontrolliert die Versionsangabe und den Mathlib-Eintrag. Die Integrität einer externen Installation wird vorausgesetzt.

## Formale Module

| Ort | Gegenstand |
|---|---|
| PPP/Weights, Draws, Source, Mecke | Schichtwahrscheinlichkeiten, bedingte Produktmasse, Entfernung der Quelle und Summenumordnung |
| PPP/Process, Functional, Readout | Mass auf endlichen Konfigurationen, erzeugendes Funktional, Integrabilität und Schichtmittel |
| PPP/Operator, Glue | BD-Mittel, Quellenteilung und Rekonstruktion |
| PPP/Cone | Bedingter Übergang vom 4D-Prozess zu den vollen und getrennten Grenzwerten |
| PPP/Square, Reduction, Mass | Offenes Nullquadrat, Intervallflächen, Variablenwechsel und mittlere Masse |
| PPP/Wedge | Integralgrenzen des Tangentialmodells, Felder, bedingte Übertragung auf den Staubrand |
| X6 | Zehn unveränderte Module der formalen Vorstudie, 79 Sätze |
| Audit.lean | Axiomenabfrage für alle 159 Sätze, davon 80 neue in PPP |

## Physikalische Kontrollen

Getestet mit Python 3.12.16 und NumPy 2.3.5. Die beiden Standardaufrufe berechnen erneut und vergleichen mit den abgelegten CSV-Dateien. Sie benötigen keine externe Rechenleistung. Die optionale Entwicklungsflagge --record überschreibt jeweils die Referenztabelle und wird bei der Prüfung weggelassen.

```sh
python3 -B streuung.py
python3 -B grenztest.py
```

Streuung.csv enthält 24 Messreihen aus vier Serien zu je 20 000 Poisson-Wolken. scale bezeichnet L in zwei bzw. Lambda in vier Dimensionen. full und split beziehen sich je Serie auf dieselben Wolken. split-full verwendet die gepaarten Differenzen. Die Spalte se ist der geschätzte Standardfehler des Mittelwerts. Die Spalte standardized ist die Differenz von Stichprobenmittel und Integral, dividiert durch se. Die Startzahl für NumPy PCG64 ist 27182818. Für identische Zufallsfolgen dieselbe NumPy-Version verwenden.

Grenztest.csv enthält 64 berechnete Erwartungsintegrale. cut = 0 steht für voll, 1 für getrennt, 2 für innen und 3 für den Puffer. lim bezeichnet die analytischen Grenzwerte. max_order_change ist die grösste absolute Änderung unter TT, TR, RR und Masse bei Erhöhung der Quadraturordnung. Sie ist eine numerische Diagnose. Die Vergleiche in den Prüfskripten kontrollieren die Reproduzierbarkeit der Zahlen. Den Beweis liefern die mathematischen Herleitungen.

Mit Pandoc 3.1.11.1 und Python lässt sich der HTML-Bericht in einer Arbeitskopie neu erzeugen.

```sh
python3 -B render.py
```

## Herkunft

Die zehn unveränderten Lean-Module stammen aus X6_Lean4_Rand_Pruefpaket.zip mit SHA-256 78eb65acfeae4083f046110d4e02c3fe8c98fdf699744193c6147cc4a3c27d2e. Die numerische Referenz radial.py stammt aus X6_Metrik_Rand_1_Pruefpaket.zip mit SHA-256 682b9d8911f023abb44cbaa0badf32771335b9d6e8cfcc2a178357cd0250b33c. Der neue Grenztest ändert bei seiner Ausführung die Knotenverteilung und die Skalen. Der Quelltext der Referenz bleibt unverändert. Die alten Archive werden nicht für den Neuaufbau benötigt. Die Veröffentlichung der Vorstudie sowie die wissenschaftlichen Quellen sind in Abschnitt 11 des Berichts verlinkt. Lizenz und Urheberschaft stehen in LICENSE und NOTICE.
