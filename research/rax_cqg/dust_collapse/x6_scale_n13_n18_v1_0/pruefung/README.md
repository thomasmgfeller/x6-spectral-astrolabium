# X6-SCALE N13–N18 · Reproduktion

Stand 25. Dezember 2026, Python 3.12.16, Standardbibliothek, kein Netzwerk. Im vollständig entpackten Ordner starten.

    python3 -IBS verify.py

Erwartet wird zuletzt PASS N13–N18, P3 HOLD. Alle Dateien werden vor der Rechnung anhand von SHA256SUMS geprüft. Der Prüfer führt die frühere Kette unter ref einschliesslich der stationären Referenz und der N22-Gegenproben aus. Danach vergleicht er alle neuen und wiederholten Laufprotokolle zeilenweise. Eine bestätigte Widerlegung ist ein erfolgreicher Test. Die Protokolle sind keine externen Replikationen.

Im öffentlichen Quellbaum liegt unter pruefung nur der neue Anteil. Für die vollständige Reproduktion das ZIP verwenden. Dessen Ordner ref ist der unveränderte Inhalt des [Pakets N7–N12](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/X6_SCALE_N7_N12_Pruefpaket.zip) ohne äusseren Ordner, SHA-256 des alten ZIP 9722a6fb22a1b2547a92041ff0ec8d6a7522358c38b9c20d6bce20048c6edb8e.

Die frühere Ordnungsprobe liegt separat unter vorarbeit. Jeder Schritt enthält Plan.md, Herleitung.md, test.py und Lauf.txt. Die Pläne wurden vor den jeweiligen neuen Messungen festgelegt. Die N18-Kontrolle durfte parallel zur Randprüfung laufen. Nur bei fehlender nativer Eichung dient sie als Ersatzversuch. Die Prognosen wurden vor Erzeugung der Ziele im [ersten Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/18cc0cef5340eeb757cd3f87e8a931b4897b42c4) hinterlegt. Die Öffnung enthält Startwert und Ziele. Keine externe Verblindung. Aufruf einzelner Module im betreffenden Verzeichnis mit python3 -IBS test.py. Bei N18 werden die Daten von Unterprozessen erneut erzeugt und bytegenau verglichen. Keine Zieldaten werden zur Anpassung verwendet.

Die Gegenrechnungen prüfen insbesondere die Vielfachheiten mit zwei Idealrekursionen, die Randvariation durch exakte Differenzen, den Graphen durch Mengenoperationen und Umbenennung, die Schnitte über Gradsummen und gekürzte Geschichten sowie sämtliche N18-Rundungen mit rationalen Intervallen. Alle alten Freigabekriterien bleiben bestehen.
