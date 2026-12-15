# X6 · Gewichtskontrast an 8 und 9

X6_Uhrenkontrast.html enthält den vollständigen Bericht und den Offline-Rechner für 49 Fälle. Nachweis.md ist die Textfassung. Die neue Studie baut auf dem unveränderten Archiv X6_Randwirkung_Pruefpaket.zip aus PR 533 auf. Die publizierte SHA-256 lautet 66580e3e1b58779e9e4d05b977f6a39fc2ebbfcb66ba2532fc1e4479e54c04fb.

## Reproduktion

Für die vier Ergebnistabellen und die beiden ganzzahligen Matrixzertifikate genügen Python 3.12 oder 3.13 und die Standardbibliothek. Im entpackten Ordner starten.

```sh
python3 -I -B -S verify.py --data-only
```

Lean 4.24.0 und Mathlib sind für die formale Prüfung erforderlich. Bei einer frischen Einrichtung mit Elan und Git zunächst die Abhängigkeiten laden. Der erste Abruf benötigt Internet. Die Prüfprogramme selbst arbeiten offline.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

Bei eingerichtetem lean im PATH und Mathlib im LEAN_PATH genügt die letzte Zeile ohne lake env. So wurde der Referenzlauf ausgeführt. Das Mathlib-Manifest und der Lean-Commit wurden geprüft. Die lokale Mathlib-Kopie enthielt keine Git-Metadaten. Bei einem Git-Checkout kontrolliert der Prüfer zusätzlich den festgelegten Mathlib-Commit f897ebcf72cd16f89ab4577d0c826cd14afaafc7. Bei knappem Arbeitsspeicher --jobs 1 wählen. Nicht mit Python-Optimierung starten.

--full ergänzt die numerischen Prüfungen der eingebetteten Rand- und Metrikstudien sowie Autonomie 3 bis 5. Die neue Formalisierung und die benötigte ursprüngliche Datei X6Rand/Variation.lean werden frisch in einem temporären Verzeichnis übersetzt. Die gesamten früheren Lean-Studien sind kein Bestandteil der 109 neuen Sätze. --data-only lässt Lean aus.

## Zuordnung der Dateien

- uhren.py enthält die Messfunktionen. Die reine Zeitfunktion verwendet ausschliesslich Zeitliste und Kopplungsmatrix. Die Referenzvariante benötigt zusätzlich das Verhältnis w₇/w_T. Die aktive Funktion erhält acht Wirkungswerte.
- vorstudie.py prüft die Eingabekette, auslese.py berechnet Referenzen.json und die Zeitschranken, tausch.py prüft das Raster. In Stationaer.json stehen alle 54 Lösungswürfel mit nullbasiertem Index case. Die Versuchszahl im Bericht ist case + 1.
- Messdaten.json enthält die nach Inhalt geordneten Uhrlisten und Wirkungsproben der 47 zulässigen Zustände ohne Sollkontraste. Tausch.json verknüpft die Ergebnisse und Eingaben über den Messdatenhash. Rationale Zahlen sind als Bruch oder ganze Zahl gespeichert. Die Tabellen zeigen nach aussen gerundete Grenzen oder eigens bezeichnete Mittelpunktwerte.
- zeugen.py erzeugt die ganzzahligen Daten für X6Mess/Zertifikat.lean. Der Prüfer kontrolliert auch den Abgleich der Ordnungen und der Zeilenlisten. X6Mess.lean importiert die elf neuen Module. Audit.lean fragt alle Sätze einzeln ab.
- Axiome.txt und Prueflauf.txt dokumentieren den Referenzlauf. Der Vergleich erlaubt nur propext, Classical.choice und Quot.sound. SHA256SUMS erfasst alle Nutzdateien ausser sich selbst.
- Die HTML-Datei ist eigenständig. Ein Browser mit JavaScript und BigInt ist nur für den interaktiven Teil erforderlich. Der Rechner verwendet ganzzahlige Determinanten und benötigt keine Netzwerkverbindung. Die statistischen und physikalischen Grenzen der Untersuchung stehen im Bericht.

Lizenz und Herkunft siehe LICENSE und NOTICE.
