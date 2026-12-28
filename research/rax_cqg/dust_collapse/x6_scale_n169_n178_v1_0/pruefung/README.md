# N169–N178 nachrechnen

Im entpackten Ordner X6_SCALE_N169_N178 oder in diesem Verzeichnis mit CPython 3.12 die folgende Zeile ausführen. Nur Standardbibliothek, keine Netzaufrufe oder Zufallszahlen.

    python3 -IBS verify.py

Der Prüfer kontrolliert die Dateiliste und SHA-256, führt fünf Teilprogramme aus, vergleicht die Ausgaben mit Lauf.txt und verbindet die Resultate paarweise. PASS bestätigt auch die Reproduktion eines Ausschlusses. Jeder Unterordner enthält test.py, Herleitung.md und Lauf.txt. Die [Entscheidung](Entscheidung.md) enthält alle Verweise und Grenzen. [Plan](Plan.md) beschreibt die Anpassungen.

[Vorserie.txt](Vorserie.txt) dokumentiert die separate Prüfung am Basisstand aus dem Plan. Im Verzeichnis x6_scale_n159_n168_v1_0 zuerst sha256sum -c SHA256SUMS und dann python3 -IBS pruefung/verify.py ausführen. Die letzte Zeile ist die Prüfsumme des Modellvertrags ab Repository-Wurzel. Beide Referenzen liegen ausserhalb des ZIP.

Für einen bytegleichen Neubau in einem frischen Elternverzeichnis python3 -IBS X6_SCALE_N169_N178/pack.py ausführen. Bericht und interaktive Anzeige sind separate Dateien.
