# X6-SCALE N7–N12 · Interne Modellprüfungen

Im vollständig entpackten Paket mit Python 3.12 ohne Zusatzbibliotheken ausführen.

    python3 -IBS verify.py

Die Ausgabe endet bei erfolgreicher Nachrechnung mit PASS N7–N12. Der Prüfer vergleicht die SHA-256-Liste, wiederholt N1–N6 einschliesslich der mitgelieferten Vorarbeiten, erzeugt die N12-Referenzwerte erneut und prüft die Protokolle von N7–N12. Ein Erfolg bestätigt auch die Reproduktion der Gegenbeispiele. P3 bleibt auf HOLD.

Der Unterordner ref ist im ZIP enthalten. Im Quellbaum entspricht er dem entpackten Inhalt des [Pakets N1–N6](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/53257a35b9b6ba513d42927aa0ac84d5cb7a4395/research/rax_cqg/dust_collapse/x6_scale_n1_n6_v1_0/X6_SCALE_N1_N6_Pruefpaket.zip) ohne dessen äusseren Ordner. Für einen direkten Lauf im Quellbaum ref und die drei Dateien LICENSE, LICENSE_SCOPE.md und NOTICE aus der Projektwurzel ergänzen und die SHA256SUMS des entpackten Pakets verwenden. Die Liste im Quellbaum deckt nur die dort abgelegten Dateien ab.

Pro Schritt stehen Plan.md, Herleitung.md, test.py und Lauf.txt bereit. N10 enthält zusätzlich die nach Öffnung geplante optische Fehlerrechnung. N12 trennt den Referenzgenerator, die Eingaben, die versiegelte Prognose, den Auswerter und eine nachträgliche Lagrange-Kontrolle. Der Zahlenwert jedes Radius ist dort in Einheiten von 10⁻⁹ angegeben. Die Reihenfolge der drei Schätzungen in forecast.json ist Halt, Gerade, Parabel. Die zweite Spalte ist der Zeitzähler in Achteln. Der Seed ist nach der Öffnung öffentlich. Das Paket wiederholt den Lauf ohne neue Ziehung.

Die klassische Referenz und die früheren Gegenbeispiele stammen aus dem Stand 53257a35b9b6ba513d42927aa0ac84d5cb7a4395. Die Schichtkoeffizienten in N11 entsprechen der Konvention von [Benincasa und Dowker, Gl. 2–3](https://arxiv.org/pdf/1001.2725). Die diskrete Kopplung, die Ordnungswahl und die Messvorschriften sind projektspezifisch. Die klassische Bewegung ist in N12 belegt. Alle Ergebnisse sind interne Prüfungen und keine experimentellen Messungen.
