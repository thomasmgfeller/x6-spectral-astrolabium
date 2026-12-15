# X6 · Kausale Auslese der Randreaktion

**X6_Randmessung.html** ist der eigenständige Prüfbericht mit Rechner für 88 Zeitvergleiche. Der Rechner verwendet JavaScript mit BigInt. Nachweis.md ist die Textfassung. Die Studie baut auf dem unveränderten Paket aus [#534](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/534) auf. Sie verwendet keine externen Messdaten.

## Reproduktion

Im entpackten Ordner X6_Randmessung mit Python 3.12 oder 3.13 und der Standardbibliothek starten. Keine Python-Optimierung verwenden. Die numerische Prüfung arbeitet offline.

```sh
python3 -I -B -S verify.py --data-only
```

Für die vollständige Prüfung mit Lean 4.24.0 und Mathlib in einer neuen Umgebung mit Elan und Git die Abhängigkeiten einrichten. Der erste Abruf benötigt Internet.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

Bei eingerichtetem lean im PATH und Mathlib im LEAN_PATH kann lake env entfallen. So wurde der Referenzlauf ausgeführt. Die lokale Mathlib-Kopie stammt aus dem Quellarchiv des Commits f897ebcf72cd16f89ab4577d0c826cd14afaafc7 und enthält keine Git-Metadaten. Der Prüfer kontrolliert Lean-Version, Lean-Commit und Mathlib-Abhängigkeitsmanifest, bei einem Git-Checkout zusätzlich den Mathlib-Commit. Bei knappem Arbeitsspeicher --jobs 1 wählen. Die Lean-Prüfung startet in einem leeren Verzeichnis. Der Axiomenvergleich erlaubt nur propext, Classical.choice und Quot.sound.

Ohne --full werden die neuen Rechnungen und die neue Formalisierung geprüft. --full ergänzt die numerischen Prüfungen der archivierten Vorstudien. Die 55 neuen Sätze setzen X6Rand/Variation.lean aus der Vorgängerstudie ein. Die übrigen früheren Lean-Module liegen in den eingebetteten Archiven. Für das aktuelle Modul sind sie nicht erforderlich.

## Dateien

- basis.py prüft die Eingabekette. SHA-256 von X6_Uhrenkontrast_Pruefpaket.zip ist 0a3aa87ecf495b7c0e850a639821ffe31db8459a36a8512d129836ec72c0521c.
- leser.py berechnet die Vorhersagen. versuch.py trennt Eingabepakete und Kontrollwerte, ermittelt die Hasse-Wege, prüft Stabilität und Gegenmodelle. box.py rechnet mit abgeschlossenen rationalen Intervallen.
- daten.py und Raster.json erzeugen Neu.json. wechsel.py und Transfer.json erzeugen Transferdaten.json. Bei Serie C entsprechen die Fallnummern 7–9 und 22–24 den sechs identischen Kontrollen. Die zugrunde liegenden Dateien zählen ab null, die Kennungen in der Auswertung ab eins.
- Messpakete.json enthält Uhren bis 7 mit sechs Gewichten und die separat abgelegte Uhr bei 8. Die Routinen bei 7 erhalten die Uhr bei 8 nicht. Ergebnis.json enthält Zuordnung, Intervallschranken und Einzelvergleiche. R7 und R8 sind Vorhersagen aus den Mittelpunkten. R ist die direkte Kontrollrechnung. Jmin verwendet die beispielhafte Tauschbreite 0,0004. root_bound enthält die Genauigkeit beider Lösungen. fixed_beta_error verwendet den N25-Referenzwert, omit_beta_error setzt den Beitrag auf null.
- zertifikat.py erzeugt X6Kausal/Zertifikat.lean aus den Ergebnissen. X6Kausal.lean importiert alle sieben Module. Audit.lean, Axiome.txt und Prueflauf.txt dokumentieren die formale Kontrolle. SHA256SUMS erfasst die Nutzdateien ausser sich selbst.

Lizenz und Übernahmen sind in LICENSE und NOTICE ausgewiesen.
