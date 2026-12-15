# X6 · Dynamischer Rand

X6_Randdynamik.html ist der eigenständige Bericht mit einem interaktiven Test für den zulässigen Bereich der Steller. Nachweis.md ist die Textfassung. Das Randgesetz ist eine konditionale Modellhypothese. Drei Randdaten werden je Ordnung kalibriert. Die Resultate betreffen die beiden markierten endlichen Kausalmengen aus [#535](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/535).

## Reproduktion

Im entpackten Ordner X6_Randdynamik mit Python 3.12 oder 3.13 und der Standardbibliothek starten. Ohne Python-Optimierung arbeiten. Die numerische Prüfung läuft offline.

~~~sh
python3 -I -B -S verify.py --data-only
~~~

Für Lean 4.24.0 und Mathlib in einer neuen Umgebung mit Elan und Git die Abhängigkeiten einrichten. Der erste Abruf benötigt Internet.

~~~sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
~~~

Mit lean im PATH und Mathlib im LEAN_PATH kann lake env entfallen. So wurde der Referenzlauf ausgeführt. Die lokale Mathlib-Kopie stammt aus dem Quellarchiv des Commits f897ebcf72cd16f89ab4577d0c826cd14afaafc7 und enthält keine Git-Metadaten. Der Prüfer kontrolliert Lean-Version, Lean-Commit und Mathlib-Abhängigkeitsmanifest, bei einem Git-Checkout zusätzlich den Mathlib-Commit. Bei knappem Arbeitsspeicher --jobs 1 wählen. Das Prüfprogramm übersetzt die Lean-Dateien in einem leeren Verzeichnis, behandelt Warnungen als Fehler und erlaubt nur propext, Classical.choice und Quot.sound. Der normale Lauf prüft die neuen Daten und die aktuelle Formalisierung. --full wiederholt zusätzlich die numerischen Prüfungen der archivierten Vorgänger.

## Dateien

- start.py prüft die Eingabekette. SHA-256 von X6_Randmessung_Pruefpaket.zip ist 19cfeb78fddf510cf9360e78a47b1743f03460cd1124ecd4d9eaa7a4a7094af6.
- randfeld.py definiert die neue Wirkung und beide Gleichungssysteme. studie.py führt die Versuche aus. intervall.py prüft den stetigen Transfer, messung.py die Rückwärtsauslese.
- Zustaende.json enthält pro Ordnung neun Einträge. calibration bestimmt die Präparation für κ = 128. fixed verwendet gerundete feste Daten. zero und swap sind Gegenproben. k64 kalibriert bei halbierter Steifigkeit neu. Die vier Ziffernschlüssel geben W an. accepted umfasst auch die Prüfung der Stellergrenze.
- state führt zuerst N Zeiten, dann N Gewichte, dann q₈, q₉, q₁₀, q_T. prep enthält a, b, c. coords ist die Reihenfolge der Gleichungszeilen und der direkten Unbekannten, ab null gezählt. Bei der inversen Lösung werden die Spalten 15, 22 und 20 durch a, b und c ersetzt. Die Spalte 17 ist die Gegenvariation der Uhren 17 und 20.
- Befund.json dokumentiert zusätzlich zur Hauptlösung die Kräfte, die Intervallauslese bei gestörten Uhrdaten und die Transfergrenzen. main.boundary führt J₈, J₉, J₁₀, J_T, A₈, A₉, A₁₀. main.before und main.after betreffen die Anfangsreaktionen derselben neuen Lösung vor und nach Addition des Randterms. initial_reference gibt die archivierten Anfangsreaktionen zum Vergleich an.
- kernel.py schreibt die expliziten ganzzahligen Ausdrücke der beiden Hauptzeugen für X6Dynamik/Zertifikat.lean. verify.py erzeugt die Quelle erneut und verlangt exakte Übereinstimmung. Die anderen sieben Module enthalten die analytischen Beweise. X6Rand/Variation.lean stammt aus dem Eingabearchiv. Audit.lean und Axiome.txt kontrollieren die verwendeten Axiome. Prueflauf.txt enthält die Ausgabe des vollständigen Referenzlaufs. SHA256SUMS erfasst alle Nutzdateien ausser sich selbst.

Lizenz und Übernahmen sind in LICENSE und NOTICE ausgewiesen.
