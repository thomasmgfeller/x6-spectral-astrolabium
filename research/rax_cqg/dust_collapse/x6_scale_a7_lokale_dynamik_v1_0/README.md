# X6-SCALE · Lokale Entstehung der A7-Asymmetrie

**19. Dezember 2026 · Version 1.0 · CST-DUST · Stationäre Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/) · [Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html) · [PDF, 9 Seiten](X6_SCALE_A7_Lokale_Dynamik.pdf) · [Reproduktionspaket](X6_SCALE_A7_Lokale_Dynamik_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Bedingter Existenznachweis

Die Quellen 17 und 20 speisen den gemeinsamen Leser 18. Im ursprünglichen A7-Versuch legt die Präparation die Impulsdifferenz fest. In dieser Untersuchung ist sie eine Unbekannte. Wir behalten die Messstärke ε = 10⁻¹¹ und die Vergleichsregel aus [S2](../x6_scale_s2_v1_0/) bei.

Für jede von zehn untersuchten Randaufgaben in N25 und N26 sind mindestens drei beschriftete stationäre Lösungen nachgewiesen. Ein Zustand hat gleiche Paarzeiten. In den beiden anderen Zuständen ist jeweils der frühere Eingang am Leser 18 um ε abgeschwächt. Das Vertauschen der beiden Quellen führt den einen äusseren Zweig in den anderen über. Ohne gesonderte Referenz sind diese Zweige isomorph.

* Bei fünf Aufgaben sind vier Ausgangszeiten fest. Die Impulsdifferenz ist frei, drei Bedingungen an die Impulse bleiben erhalten.
* In fünf Folgeaufgaben sind alle sieben Ausgangsdaten innerhalb der jeweiligen Aufgabe identisch. Die drei zusätzlichen Gewichte stammen gerundet aus dem positiven Zweig der ersten Rechnung. Alle vier Hilfsimpulse sind frei.
* Bei N26 und einer Endzeit von 8,45 haben wir einen zusätzlichen Lösungsversuch wegen eines negativen Gewichts an Ereignis 6 verworfen. Die globale Lösbarkeit dieses Falls bleibt offen.

[Beweis für das Quellenpaar](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html#satz) · [Vollständige Rechnungen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html#rand) · [Einschlussbeweis](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html#kontrolle) · [Ergebnistabelle](pruefung/Tabelle.csv)

## Wie sich Uhr und Impuls unterscheiden lassen

In 22 neuen Präparationen kehren wir die Reihenfolge der Quelluhren bei festgehaltenen Impulsen um. Eine Regel, die den kleineren extern übermittelten Impuls auswählt, lässt in allen 22 Fällen stationäre Lösungen zu. Die Wahl der früheren Uhr scheitert in diesen Fällen an der Quellbilanz. Die geänderten Sollzeiten liegen ausserhalb der ursprünglichen S1-Tabelle.

[Trennversuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html#trennung) · [Übertragung der Gerätestärke](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html#transfer) · [Beweisgrenzen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_a7_lokale_dynamik_v1_0/X6_SCALE_A7_Lokale_Dynamik.html#referenz)

## Wissenschaftlicher Stand

Der [Ausschlusssatz aus der Axiomenprüfung](../x6_scale_axiomenpruefung_v1_0/) gilt weiter für die dort geprüfte Tanh-Regel. S2 vergleicht die beiden Uhren gemeinsam. Aus den neuen Lösungen folgt weder eine eindeutige kausale Erzeugung noch eine dynamische Auswahl des Zweigs. Im freien Variationsraum sind die nachgewiesenen Zustände Sattelpunkte. Die Studie ist eine interne Modellprüfung. P3 bleibt auf HOLD.

## Offline nachrechnen

Das ZIP vollständig entpacken und in den Ordner `X6_SCALE_A7_Lokale_Dynamik` wechseln. Alternativ direkt im [Prüfverzeichnis](pruefung/) starten. Python 3.12 mit der Standardbibliothek genügt.

~~~sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
~~~

Der Prüfer berechnet alle acht Ergebnisdateien im Speicher neu und vergleicht sie bytegenau mit den hinterlegten Daten. Das Verzeichnis enthält die 30 Dateien aus dem Archiv unverändert.

[Anleitung](pruefung/README.md) · [Prüfprogramm](pruefung/verify.py) · [Quellen](pruefung/Quellen.json) · [Bericht als Markdown](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Vorgängerstudie S4](../x6_scale_s4_v1_0/)

## SHA-256 der Forschungsdateien

~~~text
a6eb58ca5798baa328b40119dc934543bb22ba68b4fb69f5ee1641cd8f6d8102  X6_SCALE_A7_Lokale_Dynamik.html
c7a99b9112de844fc0c78f197983db14d1f41fd12a34d584eb028dbef0400809  X6_SCALE_A7_Lokale_Dynamik.pdf
b05719b7914dbad65a6b1bec9bcb6715c5f1286b7641bd424e7e3bcdafaeb2ad  X6_SCALE_A7_Lokale_Dynamik_Pruefpaket.zip
~~~
