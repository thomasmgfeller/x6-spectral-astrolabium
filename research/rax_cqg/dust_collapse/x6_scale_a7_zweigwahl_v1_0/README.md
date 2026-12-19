# X6-SCALE · Kausale Auswahl des A7-Zweigs an Ereignis 18

**19. Dezember 2026 · Version 1.0 · CST-DUST · Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/) · [Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html) · [PDF, 9 Seiten](X6_SCALE_A7_Zweigwahl.pdf) · [Reproduktionspaket](X6_SCALE_A7_Zweigwahl_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Ergebnis

Der [Existenznachweis aus #578](../x6_scale_a7_lokale_dynamik_v1_0/) liess offen, warum die Quellen 17 und 20 unterschiedliche Zeiten an den Leser 18 liefern sollten. In der untersuchten Variante sind drei Fragen zu trennen.

* **Orientierung.** Aus symmetrischen Anfangsdaten bewahrt jede eindeutige, unter Umbenennung kovariante Vorwärtsregel den Gleichstand. Beide Quellen haben dieselben direkten Nachfolger 18 und 22.
* **Spätere Ausgänge.** Bei festgehaltener Vergangenheit von 8 bestimmen sechs innere Gleichungen in jeder zulässigen stationären Fortsetzung die Zeiten und Gewichte an 8, 9 und 10 eindeutig. Die bekannte Fortsetzungsstruktur wird vorausgesetzt. Für N25 und N26 wurden die Zeitabstände auf allen 76 Sollzeilen mit 608 gemeinsamen Intervallrechnungen geprüft.
* **Erweiterter Ausschluss.** Wird allein die spätere Uhr 8 unabhängig eingestellt, kann eine vorab gewählte Impulsdifferenz nicht für jede Einstellung zum asymmetrischen Zweig passen. In fünf Randaufgaben hat jedes geprüfte Umfeld für alle Werte von 8,5499999 bis 8,5500001 genau drei stationäre Lösungen. Auf beiden äusseren Zweigen wächst der erforderliche Betrag streng. Bei unabhängiger Wahl ohne Punktmassen beträgt die Wahrscheinlichkeit eines exakten Treffers für einen vorab erzeugten Betrag null.

[Symmetrie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html#symmetrie) · [Sechs Ausgangsdaten](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html#schnitt) · [Abstandsbeweis](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html#rang) · [Intervalltest](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html#versuch) · [Beweis](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html#beweis) · [Zufallswahl](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_zweigwahl_v1_0/X6_SCALE_A7_Zweigwahl.html#zufall)

## Geltungsbereich

Die Zahl von genau drei Lösungen gilt innerhalb der gemeinsamen Suchbox jeder Familie. Der Eingriff ist eine Zusatzannahme. Ist die spätere Uhr selbst eine Ausgabe der früheren Dynamik, entfällt die Unabhängigkeitsannahme. Die Abhängigkeit im stationären Randproblem beweist keine physikalische Rückwirkung aus der Zukunft. Die autonome Erzeugung des Quellenzustands bleibt offen. P3 bleibt auf HOLD.

## Offline nachrechnen

Das ZIP vollständig entpacken und im Ordner `X6_SCALE_A7_Zweigwahl` starten. Alternativ direkt das [Prüfverzeichnis](pruefung/) verwenden. Die Prüfung läuft mit Python 3.12 und der Standardbibliothek.

~~~sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
~~~

Die 57 Dateien im Prüfverzeichnis entsprechen dem ZIP-Inhalt. Der Prüfer berechnet die acht Ergebnisse der Vorstudie und acht neue Ausgaben neu und vergleicht sie bytegenau. Die interne Modellprüfung umfasst 30 separat eingeschlossene Intervallenden und die Rekonstruktion von 180 Anschlusswerten an den bisherigen Zentren.

[Anleitung](pruefung/README.md) · [Prüfprogramm](pruefung/verify.py) · [Ableitungen](pruefung/Ableitungen.csv) · [Intervallschranken](pruefung/Fortsetzung.json) · [Quellen](pruefung/Quellen.json) · [Markdown](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex)

## SHA-256 der Forschungsdateien

~~~text
94208b8a5d1f31327f070b0c5ce8e938a34ef486d8a4278d7c793f2a296bd627  X6_SCALE_A7_Zweigwahl.html
8e08c73c7e6caca92725704e3b1495094b2d8569300f519d0c9c39834f1f6e2f  X6_SCALE_A7_Zweigwahl.pdf
51767054543bd5c47c59a192f9fd5c93223acf93bba3affb6f019f5cb8834a41  X6_SCALE_A7_Zweigwahl_Pruefpaket.zip
~~~
