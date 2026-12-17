# CST-DUST · Synchrone Winkelmessung mit mechanischer Rückwirkung

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_winkelmessung_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_winkelmessung_v0_1/X6_Winkelmessung.html) · [Vollständiges Prüfarchiv](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_winkelmessung_v0_1/X6_Winkelmessung_Pruefpaket.zip) · [Nachrechnung](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#558](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/558) · P3 offen**

## Befund

Im erweiterten Modell werden die relativen Drehwinkel bei 8, 9 und 10 zusammen mit der X6-Feldzeit aufgezeichnet. Jeder Abschluss folgt auf eine Umdrehung des Antriebs. Das ist eine neue Taktvorgabe. Die [Vorstudie](../p3_zeiteichung_v0_1/README.md) enthielt keine solchen simultanen Messungen.

Paar A misst die mechanische Dauer von 8 bis 9. Der Quotient aus Feldabstand und mechanischer Dauer wird an 9 festgehalten. Paar B misst anschliessend die zweite Dauer. Beide Paare und der getrennte Leser am Vorratsrad liefern in allen 2 016 geprüften Zeitfenstern miteinander vereinbare Dauern.

| Feldregel | Lastbereiche | Überschätzung des X6-Abstands von 9 bis 10 durch den ersten Gang |
|---|---:|---:|
| Quelle mit Näherungen | 24 | 11,42–11,48 % |
| Bilanz mit Näherungen | 24 | 10,74–12,19 % |
| Nur Eingang | 8 | 49,80–50,26 % |

Die Messung verändert die Bewegung. Bei der Auswertung ohne Korrektur des Messimpulses an 9 erscheint die zweite Dauer im Raster um 6,43 bis 9,86 % zu kurz. Die tatsächliche Verlängerung durch die Messgeräte bleibt in diesem Abschnitt unter 0,385 %. Die Bilanz umfasst Arbeitsbank, Antrieb, Zeiger, Federn und Wärme.

Für die reine Eingangsregel bleibt die Überschätzung bei beliebiger Verteilung des freien Winkels innerhalb einer Umdrehung über 10,42 %, sofern die aktiven Wege und Messkontakte gleich bleiben und die Verschiebung keine zusätzliche Arbeit kostet. Die Beschränkung gilt für diesen Modellaufbau. Die Identifikation der Feldzeit mit der Staubeigenzeit bleibt offen.

## Nachrechnung

Im Ordner [pruefung](pruefung/) oder im entpackten Ordner X6_Winkelmessung mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
python3 -I -B -S ablesung.py < daten/ErsteAblesung.json
python3 -I -B -S ablesung.py < daten/Beispiel.json
~~~

Alle 487 entpackten Dateien stimmen mit dem Originalarchiv überein. Darunter sind 466 unveränderte Dateien aus #558. Das Raster umfasst 2 184 unterschiedliche Präfixe. Eine separate Integration kontrolliert 168 Umlaufenden bei externen Lasten null.

- [Nachweis](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Prüfprotokoll](pruefung/Prueflauf.txt)
- [Lastbereiche](pruefung/daten/Bereiche.json) · [Messdaten](pruefung/daten/Messungen.jsonl) · [Vergleich](pruefung/daten/Vergleich.json) · [Verläufe bei Lasten null](pruefung/daten/Nullfolgen.json)
- [Mechanik](pruefung/kern.py) · [Leser](pruefung/ablesung.py) · [Intervallgrenzen](pruefung/grenzen.py) · [Raster](pruefung/raster.py) · [Gegenrechnung](pruefung/probe.py)
- [Prüfprogramm](pruefung/verify.py) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

GitHub Pages setzt die beiden Archivteile zum Original zusammen und prüft SHA-256. Dieselbe Prüfung ist im Studienordner lokal möglich.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Winkelmessung_Pruefpaket.zip.001 X6_Winkelmessung_Pruefpaket.zip.002 > X6_Winkelmessung_Pruefpaket.zip
echo "24ec325957a8552a8f85aaf08b47979f52e9b671df6e2aa9e3a60bfde69d8c47  X6_Winkelmessung_Pruefpaket.zip" | sha256sum -c -
~~~
