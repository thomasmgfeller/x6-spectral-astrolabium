# X6-SCALE S1 · Die Wirkung des diskreten Staubmodells

Stand 18. Dezember 2026. Die vollständige stationäre Wirkung bezieht sich auf die markierte Variante A mit extern vorgegebenen Daten. P3 bleibt auf HOLD.

## Offline prüfen

Das Archiv vollständig entpacken. Im darin enthaltenen Verzeichnis X6_SCALE_S1 genügt Python 3.12 mit Standardbibliothek. Getestet mit Python 3.12.16. Der erste Befehl prüft S1. Der zweite wiederholt S1 und zusätzlich die Originalprüfung von Autonomie 7.

    python3 -IBS verify.py
    python3 -IBS verify.py --mit-a7

Prüfungen ohne Optimierung ausführen. Das Programm vergleicht die Dateien mit SHA256SUMS, prüft das Originalarchiv und arbeitet in einem temporären Verzeichnis. Protokolle und neu gesetzte Dokumente bitte ausserhalb des Prüfverzeichnisses speichern. Die Kontrolle vergleicht auch die Liste der sichtbaren Dateien. Es erfolgen keine Netzaufrufe.

## Bestand und Herkunft

- X6_SCALE_S1_Wirkung.html und X6_SCALE_S1_Wirkung.pdf sind die Lesefassungen. Die HTML-Datei enthält die Formeln als MathML. X6_SCALE_S1_Wirkung.md und X6_SCALE_S1_Wirkung.tex enthalten die Text- und Satzquellen. Für den PDF-Satz wurde XeLaTeX mit Latin Modern Roman, Latin Modern Math und Lato verwendet. Für Lesezeichen die kopierte Satzquelle zweimal setzen.
- Quellen.json enthält die Pfade und Prüfsummen der bei der Erstellung verwendeten Projektquellen zum Commit 3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728 aus dem GitHub-Beitrag #571. Für die Offlineprüfung liegt X6_Autonomie_7_Pruefpaket.zip unverändert bei. Die früheren Daten werden erneut ausgewertet. Es liegt keine externe Replikation vor.
- Einheiten.md, Kontrollweg.md und Randvariation.md erläutern die ergänzenden Rechnungen. Die Notation der gemeinsamen Fassung steht im Bericht.
- LICENSE und NOTICE dokumentieren die Lizenz und Herkunft des Projektmaterials.

## Was kontrolliert wird

- einheiten.py prüft die Umrechnung, die Kettennormierung und die Koeffizienten.
- struktur.py prüft beide Ordnungen, den Tausch der Ereignisse 17 und 20, den Markenterm, Schnitte und die skalare Probe. Die dafür verwendeten synthetischen Feldwerte testen Identitäten. Sie sind keine weiteren Lösungen.
- wirkung.py wertet das Funktional über Paarsummen aus. kontrollweg.py konstruiert das Polynom im Feldsektor, differenziert es und schliesst 22 Lösungen lokal ein. Die geometrische Konstante wird für den Feldvergleich weggelassen.
- vergleich.py vergleicht die Wirkungswerte und alle 1'210 Ableitungskomponenten an den rationalen Mittelpunkten, prüft die Gegenprobe und reproduziert Randdaten.csv bytegenau.

## Tabelle lesen

Randdaten.csv enthält elf Zeilen je Ordnung. N ist die Ereigniszahl. Für d ist die Spalte d_in_Millionsteln mit 10⁻⁶ zu multiplizieren. Je zwei Spalten geben nach aussen gerundete Unter- und Obergrenzen in Einheiten von 10⁻¹² an. J0, J1 und J2 sind die Anfangsreaktionen. J8, J9, J10 und J_end sowie minusF8_halb, minusF9_halb und minusF10_halb bilden den siebenkomponentigen Ausgang. minusF_end_halb ist zusätzlich dokumentiert. Das Endgewicht bleibt fest.
