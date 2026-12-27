# Nachrechnung N139–N148

Entpacke das ZIP und führe im Ordner X6_SCALE_N139_N148 folgenden Befehl aus.

    python3 -IBS verify.py

Referenzumgebung CPython 3.12.16, nur Standardbibliothek, kein Netz und kein Zufall. Eingaben sind rationale Konstanten in den vier Programmen. Die SHA-256-Liste umfasst alle Dateien ausser sich selbst. Das Prüfprogramm vergleicht Inventar, Prüfsummen und neu erzeugte Ausgaben mit den vier Lauf.txt. Danach gleicht es zwölf gemeinsame Fälle einschliesslich Ruhe, den kleinen Wirkungszuwachs und die Marken aus N137 ab. Ein PASS bestätigt auch die Reproduktion von Ausfällen. Der [Referenzlauf](Referenzlauf.txt) dokumentiert die separat durchgeführte Wiederholung der Vorserie. Das Paket enthält deren benötigte Gleichungen, keine externen Messdaten.

Mit python3 -IBS X6_SCALE_N139_N148/pack.py im darüberliegenden Verzeichnis wird das Archiv neu geschrieben. Der Verzeichnisname im Repository ist pruefung. Dort genügt python3 -IBS pruefung/pack.py.

[Plan](Plan.md) · [Entscheid](Entscheidung.md) · [Antrieb](antrieb/Herleitung.md) · [Ereignisse](geburt/Herleitung.md) · [Randreaktionen](rand/Herleitung.md) · [Interne Kontrolle](kontrolle/Herleitung.md)
