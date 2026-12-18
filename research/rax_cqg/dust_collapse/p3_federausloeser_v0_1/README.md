# CST-DUST · Lokaler Ereignisabschluss am ersten Nulldurchgang

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_federausloeser_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_federausloeser_v0_1/X6_Federausloeser.html) · [Prüfarchiv](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_federausloeser_v0_1/X6_Federausloeser_Pruefpaket.zip) · [Offline nachrechnen](pruefung/README.md)

**18. Dezember 2026 · Anschluss an [#559](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/559) · P3 offen**

## Fragestellung

In der [Winkelmessung](../p3_winkelmessung_v0_1/README.md) setzte ein voller Radumlauf das Ende eines Ereignisses fest. Hier gibt der erste absteigende Nulldurchgang der verbleibenden Federbewegung den Abschluss frei. Auf dem Trägerweg 7 bis 10 bestimmt Paar A den Uhrengang bis Ereignis 9. Mit der Dauer von Paar B folgt die bedingte Prognose für den nächsten X6-Feldabstand. Der Leser erhält die Feldanzeige von 10 erst zum Vergleich.

## Befund

Beide zuerst gewählten Geräte verfehlen den exakten Gleichgang. Mit der nachträglich gewählten gemeinsamen Trägheit I = 1,45 · 10⁻⁶ bleibt der relative Fehler in allen 56 ursprünglichen Lastbereichen unter 1,940 %. Für jede gemeinsame Trägheit im untersuchten Modell liegt der Fehler in mindestens einem Fall über 1,704 %. Die 2 % dienen der numerischen Einordnung.

| Prüfung mit festgehaltener Anpassung | Eckfälle im Band | Eckfälle ausserhalb |
| --- | ---: | ---: |
| Faktor 2, 4, 8 und 16 zusammen | 1 792 | 0 |
| Faktor 32 | 400 | 48 |
| Nachträgliche Zwischenstufe 17 | 448 | 0 |
| Nachträgliche Zwischenstufe 18 | 436 | 12 |
| Nachträgliche Zwischenstufe 19 | 424 | 24 |

Bei Faktor 18 bringt eine weitere nachträgliche Einstellung alle Eckfälle ins Band. Bei Faktor 19 schliessen zwei Verläufe jede gemeinsame Trägheit für alle sieben Regeln und acht Präparationen aus. Bei Faktor 20 reicht ein gezielter Vergleich von Eingangsregel und Bilanzregel mit derselben Präparation N26/2042 und gleichen Lasten. Das Ergebnis schliesst eine getrennte Einstellung pro Feldregel nicht aus. Die Eingangsregel allein bleibt bei allen fünf vorab gewählten Stufen mit der ersten Anpassung im Band.

Die lokale Mechanik ist ein Modellzusatz. Die aktuelle Feldlösung beeinflusst die Kontaktkräfte und damit die Federenergie. Aus dem Versuch folgt keine Identifikation der physikalischen Staubeigenzeit. P3 bleibt offen.

## Nachrechnung

Im Ordner [pruefung](pruefung/) oder im entpackten Archiv mit CPython 3.12 und der Standardbibliothek ausführen. Die 525 Dateien enthalten die 487 unveränderten Dateien aus #559.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
python3 -I -B -S auslesen.py < daten/Eichung.json
python3 -I -B -S auslesen.py < daten/Prognose.json
python3 -I -B -S auslesen.py < daten/Aufloesung.json
~~~

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Anpassung](pruefung/Zusatz.json) · [Transferplan](pruefung/Transferplan.json) · [Prüflauf](pruefung/Prueflauf.txt)
- [Mechanik](pruefung/feder.py) · [Messauswertung](pruefung/auslesen.py) · [Numerische Kontrolle](pruefung/quadratur.py) · [Prüfprogramm](pruefung/verify.py)
- [Lastbereiche](pruefung/daten/Bereiche.json) · [Gegenproben](pruefung/daten/Zeugen.json) · [Anpassung über 224 Teilbereiche](pruefung/daten/Anpassung.json) · [Transfer](pruefung/daten/Transfer.json) · [Zwischenstufen](pruefung/daten/Verfeinerung.json)
- [Messungen](pruefung/daten/Messungen.jsonl) · [Transfermessungen](pruefung/daten/Transfermessungen.jsonl) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

GitHub Pages setzt das Archiv aus drei Teilen zusammen. Zur Kontrolle im Studienordner ausführen.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Federausloeser_Pruefpaket.zip.00[123] > X6_Federausloeser_Pruefpaket.zip
echo '54afdf0e1b8215b9111bcd9f5295f1c88655a072de009bf07bf51106dfefd825  X6_Federausloeser_Pruefpaket.zip' | sha256sum -c -
~~~
