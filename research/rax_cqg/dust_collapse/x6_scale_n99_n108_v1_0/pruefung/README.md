# N99–N108 nachrechnen

Im entpackten Verzeichnis X6_SCALE_N99_N108 mit Python 3.12 ohne Zusatzpakete folgendes Kommando ausführen.

    python3 -IBS verify.py

Der Prüfer vergleicht das Dateiinventar, die inneren SHA-256-Prüfsummen und die vollständigen Programmausgaben. Alle Eingaben sind im Quelltext oder in den N108-Tabellen enthalten. Die Zielrechnung wird in probe/test.py nochmals separat gestartet. Ziele.txt enthält Laufnummer, Grad, sechs normierte Erwartungswerte und q. Lauf.txt enthält Laufnummer, Grad und die drei Modellwerte. Die nachträgliche Diagnose läuft separat.

[Entscheid und Verweise](Entscheidung.md) · [Dichte](dichte/Herleitung.md) · [Uhr](uhr/Herleitung.md) · [Gegenrechnung](kontrolle/Herleitung.md) · [Gerätebilanz](bilanz/Herleitung.md) · [Prognosetest](probe/Herleitung.md)

PASS bezeichnet die interne Reproduktion einschliesslich der Gegenbeispiele. Das separate Archiv der Vorserie ist über den Ausgangsstand verlinkt. Zum identischen Nachbau des ZIP im übergeordneten Ordner python3 X6_SCALE_N99_N108/pack.py ausführen. Die Dateien werden nach relativem Pfad sortiert und ohne Kompression verpackt.
