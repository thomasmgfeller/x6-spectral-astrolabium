# CST-DUST · Mechanische Laufzeit und X6-Feldzeit auf demselben Materialweg

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeiteichung_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeiteichung_v0_1/X6_Zeiteichung.html) · [Vollständiges Prüfarchiv](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeiteichung_v0_1/X6_Zeiteichung_Pruefpaket.zip) · [Nachrechnung](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#557](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/557) · P3 HOLD**

## Ergebnis

Der archivierte Zustand bestimmt den Gang ρ der X6-Feldzeit gegenüber der mechanischen Zeit nicht eindeutig. Auf dem Weg 7 → 8 → 9 → 10 überschätzt ein allein aus der aktiven Dauer von Kontakt 8 ermittelter Gang beide späteren Feldabstände. Eine konstante Zusatzdauer widerspricht ebenfalls allen 56 kontinuierlichen Lastbereichen.

Mit variablen Pausen sind ρ = 0,05 und ρ = 0,10 mit denselben gespeicherten Daten und Zeitfreigaben vereinbar. Die ungemessenen Winkel unterscheiden sich. Die Tabelle prüft die Folgen verschiedener Annahmen für zwei vollständige Schaltperioden aus der [Vorstudie](../p3_impulsuebergabe_v0_1/README.md).

| Angenommener Gang ρ | Zeit reicht bei H | Zeit reicht bei 4H |
|---|---:|---:|
| 0,05 | 276 / 276 | 276 / 276 |
| 0,10 | 276 / 276 | 276 / 276 |
| 1,00 | 252 / 276 | 224 / 276 |
| 1,50 | 0 / 276 | 0 / 276 |

Vier weitere Bereiche scheitern an der Zeitordnung. Die Freigaben dienen nur zur Folgenabschätzung.

## Messverfahren und Grenze

Die Paare 16 und 17 sowie 11 und 20 laufen nach Kontakt 8 frei. Bei bekannter mechanischer Skala lässt sich eine vollständige relative Winkeländerung von 8 bis 9 zur Eichung und eine getrennte Ablesung von 9 bis 10 zur Kontrolle verwenden. Die Ablesungen fehlen. Der Leser erkennt alle 4 536 simulierten Gangänderungen um ein Prozent. Ein gemeinsamer Impulsfehler beider Paare kann verborgen bleiben. Die ergänzende Kontrolle am Vorratsrad erkennt den eingebauten Fehler in 15 120 simulierten Vergleichen bei korrekt normierter Radskala.

Die unabhängige Identifikation der X6-Feldzeit mit der Eigenzeit des Staubs und die gemeinsame Auswertung von Masse, Eigenzeit und Arealradius bleiben offen.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Zeiteichung mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die 466 entpackten Dateien stimmen mit dem Archiv überein, einschliesslich der 439 unveränderten Dateien aus #557. Die Nachrechnung umfasst 2 184 Präfixe und 1 512 vollständige Lastfolgen.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Zusatzversuch](pruefung/Zusatz.json)
- [Kontakte](pruefung/daten/Kontakte.json) · [Zeitfenster](pruefung/daten/Fenster.json) · [Phasenvergleich](pruefung/daten/Sensortest.json) · [Radvergleich](pruefung/daten/Radtest.json)
- [Phasenleser](pruefung/leser.py) · [Radleser](pruefung/rad.py) · [Prüfprogramm](pruefung/verify.py) · [Prüfprotokoll](pruefung/Prueflauf.txt)
- [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

GitHub Pages setzt die beiden Archivteile zum Original zusammen und prüft SHA-256. Dieselbe Prüfung ist im Studienordner lokal möglich.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Zeiteichung_Pruefpaket.zip.001 X6_Zeiteichung_Pruefpaket.zip.002 > X6_Zeiteichung_Pruefpaket.zip
echo "aaf989791ad731483ecb04a9f80510e3df45d537d03c735ccaa543a35a43d2b3  X6_Zeiteichung_Pruefpaket.zip" | sha256sum -c -
~~~
