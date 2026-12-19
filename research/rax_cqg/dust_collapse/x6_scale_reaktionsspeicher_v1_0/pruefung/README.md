# X6-SCALE · Ein Speicher für zwei Geburten

Interne Modellprüfung vom 19. Dezember 2026. Das neue Gerät ist eine entworfene Ergänzung zur Variante A. Die früheren Uhren, Gewichte und Quellenimpulse bleiben auf der konstruierten Bahn unverändert. Der vorab gleiche Zustand reicht für zwei nacheinander gewählte Einträge. Die zulässigen Lastwerte und die Anschlussgeometrie sind Eingaben. Das Gerät benötigt einen vorbereiteten Vorrat und eine neue Kopplung. Der Störtest zeigt eine Grenze des exakten Ausgleichs. P3 bleibt auf HOLD.

## Lesen

- X6_SCALE_Reaktionsspeicher.html enthält den Kurzbericht und sieben ausklappbare Beweisanhänge. Die Formeln benötigen MathML im Browser. Das Dokument funktioniert ohne externe Skripte.
- X6_SCALE_Reaktionsspeicher.pdf enthält den neunseitigen Forschungsbericht. Forschungsbericht.md und Forschungsbericht.tex sind die zugehörigen Textquellen.
- Register.md enthält das vollständige Modell einschliesslich der Energie des Schalters, Rücklesen und Störtest. Der Beweis setzt die Ergebnisse aus Kette.md und Lastvektor.md voraus.
- Ausschluss.md grenzt die Klasse der Geräte ohne zusätzlichen aktuellen Eingang ein.
- Rampe.md analysiert die einzelne Aufschaltung in eigener Normierung. Speicher.md beschreibt einen anderen, dissipativen Versuch bei vorgeschriebenem Gewicht. Quellen.md legt die früheren Modellannahmen und Vorzeichen offen.

## Reproduzieren

Das Paket vollständig entpacken. Im entpackten Ordner X6_SCALE_Reaktionsspeicher mit Python 3.12 ausführen. Alle Daten und Abhängigkeiten für den Prüflauf sind enthalten. Der Lauf verwendet lokale CPU, temporäre Verzeichnisse und die Python-Standardbibliothek. Er benötigt weder Netz noch Bezahlzugänge. Keine Python-Optimierung verwenden.

~~~sh
python3 -IBS verify.py
~~~

Der Hauptlauf prüft SHA256SUMS und die Vorgängerarchive, startet die Kernprüfungen des unveränderten Pakets #581 mit seinen Vorläufen und berechnet alle sieben neuen Ergebnisdateien erneut. Er verlangt für jede Datei Bytegleichheit. Die Kurzform mit zusätzlicher Option --kurz lässt die früheren Kernläufe aus und setzt deren zertifizierte Ausgangsboxen voraus. Sie prüft weiterhin die Archivprüfsummen und alle neuen Ergebnisse. Die Berichte und die analytischen Beweise werden auf Integrität geprüft. Der Lauf setzt sie weder neu noch formalisiert er sie.

| Verfahren | Ausgabe unter daten | Inhalt |
|:--|:--|:--|
| lasten.py | Lastvektor.json | Alle 52 Zeitboxen, Rang, Schnitte und fester Ausgleich |
| kette.py | Kette.json | Erste Geburt und elf mögliche Anschlüsse der zweiten |
| arbeit.py | Kinetik.json | Gemeinsame quadratische Energie und Fehler getrennter Abrechnung |
| register.py | Register.json | Vier erfolgreiche Geometrien, Endenergien, 87 Schaltzustände und Rücklesen |
| variation.py | Variation.json | Erste Ableitungen in lokalen Koordinaten und Querstörungen |
| rampe.py | Rampe.json | Polynomidentitäten und Randbedingungen der ersten Aufschaltung |
| speicherprofile.py | Vorgegebene_Profile.json | Separate passive Vergleichsrechnung |

pruefungen.py verknüpft die Verfahren. Die 832 Kombinationen werden durch gemeinsame Intervallschranken abgedeckt. Es handelt sich um 52 Zustandsboxen mal vier vorgegebene Anschlüsse mal vier Lastpaare. Die drei kurzen Anschlüsse sind getrennte markierte Varianten und keine drei unabhängigen Entdeckungen. Die Beweisrechnung läuft über die ganzen Intervalle. Die zusätzlichen Stichproben der Ableitungen und des Rücklesens sind ergänzende Tests.

## Herkunft und Grenzen

Die Vorarbeit [Kompensation bei einer neuen Geburt, #581](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/581) ist unter dem Merge-Commit 869354dc5f705b0bcf721b20ca9aed1b6508d35c dokumentiert. Das unveränderte X6_SCALE_Kompensation_Pruefpaket.zip hat SHA-256 476afd754ff5a7ad4fb3fed8475eecaafb2a280960bdd35409539046da9b10c3. Es enthält die Schnittstellenprüfung #580 und darüber die A7-Zweigwahl #579 mit den Ausgangsdaten.

Die sieben Ergebnisdateien verwenden auswärts gerundete Dezimalgrenzen oder rationale Zahlen. Die positiven Fälle setzen die alten Einschliessungen voraus. Der frühere Fall mit negativem Gewicht an 6 ist ausdrücklich ausgeschlossen und dokumentiert. Weder eine autonome Wahl der Eingänge noch die Robustheit beliebiger Speicherzustände, eine physikalische Energieskala oder die Energie zur Erzeugung einer Raumzeit sind nachgewiesen.

Die neue Arbeit ist eine interne Prüfung ohne externe Replikation. Lizenz und Herkunft der Bestandteile sind in LICENSE, NOTICE und den beigefügten Vorgängerarchiven verzeichnet.
