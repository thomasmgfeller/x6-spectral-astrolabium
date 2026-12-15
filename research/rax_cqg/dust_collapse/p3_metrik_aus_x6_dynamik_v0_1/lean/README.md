# X6 · Formale Prüfung der Metrik aus der Dynamik

Stand 15. Dezember 2026. Die HTML-Datei enthält die Lesefassung mit den wichtigsten Satzformulierungen und dem Axiomenprotokoll. Das unveränderte innere Archiv enthält die mathematische Herleitung und die ursprüngliche Rechnung. Der dortige Vermerk zum damals offenen Lean-Nachweis ist historisch. Die Reichweite des neuen Nachweises ist unten angegeben.

## Den Hauptsatz lesen

1. `X6/Variation.lean` definiert F und G auf Differenzen und leitet die gemischte Variation her. G steht für Γ. Aus F = 0 folgt G(d,d) = −1 und umgekehrt.
2. `X6/Basis.lean` enthält die zwei strikten Ordnungen als Vorgängermasken sowie die Zeitintervalle. `X6/Ordnung.lean` berechnet Schichten, kopplungsabhängige Korrekturen und die 22 + 3 Fälle. Die Korrekturen sind in Einheiten von 10⁻¹¹ notiert.
3. `X6/Ansatz.lean` verknüpft die Form G mit den konkreten Ordnungen. Die lokale Box umfasst das Ziel und seine strikte Vergangenheit. `X6/Schluss.lean` enthält die Definitionen OnShell, Increasing, Axis und Frame sowie die Hauptsätze no_two und no_three. Die drei räumlichen Differenzfelder in Frame sind am Ziel null und haben mit der Uhr die Gram-Matrix diag(−1,1,1,1), wobei die Uhrnorm aus OnShell stammt. Ein und dieselbe Form wird für sämtliche endlichen Differenzen im jeweiligen Bereich verwendet.
4. `X6/Anfang.lean` zerlegt die volle Summe nach Vorzeichen und überträgt die Schranke aus Frueh und FruehDaten. `X6/Spaet.lean` führt die neun benötigten Vergleiche und die Form in Traegheit auf die Masken zurück. Aus der Widersprüchlichkeit zweier normierter Richtungen folgt der Ausschluss dreier Richtungen durch Projektion.
5. `X6/Kontrolle.lean` führt an jeder späten Stelle eine lokale Lösung und den Ausschluss am selben Zustand zusammen. Beispiel beweist die Existenz über den Zwischenwertsatz, Positiv konstruiert die Achse, Treue prüft die umgekehrte Kausalimplikation bei zusätzlich erfüllten Gleichungen an 4, 5 und 6. Die lokale Konstruktion setzt diese weiteren Gleichungen nicht voraus.
6. Felder prüft die vier Feldkandidaten auf Differenzintervallen. Schicht und Minoren beweisen den Ausschluss gemeinsamer Schichtgewichte für den relevanten Zweig. Mittel behandelt die Binomialregel. Abgleich überträgt die Basisgrenzen auf die beiden Schichttests.

## Reproduktion

Benötigt werden CPython 3.12 oder 3.13 mit Standardbibliothek und für die formale Prüfung Lean 4.24.0 mit Mathlib v4.24.0. Das Archiv enthält Quellen und Daten. Die externen Compiler- und Mathlib-Binärdateien sind nicht enthalten. Die folgende Standard-Einrichtung mit Elan, Lake und Git benötigt beim ersten Abruf Netzwerkzugriff. Vom entpackten Paketverzeichnis aus ausführen.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full
```

Bei bereits eingerichtetem Lean und LEAN_PATH mit den Mathlib-Bibliotheken und deren Abhängigkeiten genügt direkt der folgende Befehl. Diese Variante wurde für den protokollierten Lauf verwendet.

```sh
python3 -I -B -S verify.py --full --jobs 3
```

Der Prüfer erstellt ein leeres temporäres Verzeichnis, kopiert nur Lean-Quellen des Projekts hinein und setzt neu erzeugte Module an den Anfang des Suchpfads. Er ruft für jedes Modul `lean -DwarningAsError=true -o ...` auf und prüft anschliessend alle 223 Ausgaben von `#print axioms` gegen Axiome.txt. Standardmässig laufen maximal zwei Lean-Prozesse parallel. Auf kleinen Geräten kann `--jobs 1` gewählt werden. Für die Vorstudien gelten deren eigene Parallelisierungseinstellungen.

Ohne `--full` bleiben die SHA-256-Prüfung, die Datenvergleiche und die komplette Lean-Prüfung aktiv. Für eine reine Datenprüfung ohne Lean kann schon vor der Einrichtung lokal gerechnet werden.

```sh
python3 -I -B -S verify.py --data-only --full
```

Im Volltest führt der Prüfer auch die Programme des eingebetteten, über einen festen SHA-256-Wert identifizierten Vorpakets aus. basis.py rekonstruiert Basis.lean. generate_fields.py vergleicht die 100 Datensätze von Felder.lean mit der Vorstudie. zuordnung.py prüft unabhängig die Zuordnung und rationalen Schranken an den ersten elf Positionen beider Ordnungen. Die Python-Prüfungen sind von den Lean-Beweisen getrennt.

## Prüfumgebung und Vertrauen

- Lean 4.24.0, Linux x86-64, Commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`.
- Mathlib v4.24.0, Commit `f897ebcf72cd16f89ab4577d0c826cd14afaafc7`. Der protokollierte Lauf verwendet das Quellarchiv dieses Commits und die zugehörigen vorkompilierten Mathlib-Module. Git-Archivkennung und Cache-Kennung wurden vorab abgeglichen. Die SHA-256-Summe des Mathlib-Quellarchivs lautet `d8e03495284658eae5e112396e5a9c449f6a06d980e9da3ebaae092837d91690`. Der Prüfer vergleicht das Abhängigkeitsmanifest und bei einem Git-Checkout zusätzlich den Commit.
- Die zulässigen Axiome sind propext, Classical.choice und Quot.sound. Keine zusätzlichen X6-Axiome. Die Prüfung setzt den Lean-Kernel und die importierten Bibliotheken voraus. Sie ersetzt keine unabhängige Replikation.
- Prueflauf.txt dokumentiert den sauberen Lauf auf den 31 Prüfdateien. Erst danach kamen Bericht, diese Anleitung und das Laufprotokoll hinzu. SHA256SUMS deckt alle 34 Materialien ab und schliesst sich selbst aus.
- Die Ableitung der Zeitintervalle aus den Modellvorgaben, die Auswahl des frühen Zweigs bei 18 sowie die gemeinsame Existenz der stationären Lösungen der gesamten F- und J-Gleichungen beruhen auf den mitgelieferten Vorstudien. Der separate Python-Schichttest umfasst beide Wurzeln bei 18. Lean beweist für den zugelassenen Zweig die nötigen Vorzeichen mit einem eigenen algebraischen Zertifikat.
- Der positive Test an 23 beziehungsweise 24 ist ein lokaler Existenzsatz. Die Aussage über den dreidimensionalen Raumanteil betrifft genau den normierten Ansatz in Frame. Die Interpretation der Form als physikalische Metrik und das Verhalten im Kontinuum bleiben offen. P3 bleibt auf HOLD.
