# X6-SCALE N56–N60 · Offline-Nachrechnung

Entpacke X6_SCALE_N56_N60_Pruefpaket.zip. Im Verzeichnis X6_SCALE_N56_N60 mit Python 3.12 ohne Zusatzpakete oder Internet ausführen

    python3 -IBS verify.py

Referenzumgebung Linux, Python 3.12.16. Deterministische Eingaben ohne Zufall. Der Prüfer kontrolliert Bestand und SHA-256, startet sieben Programme in getrennten Prozessen und vergleicht alle Protokollzeilen. PASS bestätigt die Reproduktion, auch von Ausschlüssen. Die Eingangsdaten stammen aus N51–55 (Arme.txt, jede Zeile ein Vertreter, jedes Paar ein Kind, Indizes ab 0). Die Störmuster und Modellkonstanten sind in den Plänen und Programmen enthalten. Referenzlauf.txt ist das separat erzeugte Protokoll der Vorserie, keine weitere Ausführung durch den Prüfer.

Lies Entscheidung.md und in jedem Unterordner Plan.md und Herleitung.md. test.py erzeugt Lauf.txt. N60 lädt die Matrixberechnung aus N57. Die erste Kontrolle hat einen eigenen Rechenkern. Die zweite nutzt die Ordnungsfunktion aus N56. Sie prüft den frühen fünften Schritt. Sämtliche Prüfungen sind intern und dimensionslos. P3 HOLD.
