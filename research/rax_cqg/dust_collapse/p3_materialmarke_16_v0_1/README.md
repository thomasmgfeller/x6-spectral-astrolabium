# CST-DUST · Materialmarke an Ereignis 16 unter stationärer Rückwirkung

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_materialmarke_16_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_materialmarke_16_v0_1/pruefung/X6_Materialmarke.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_materialmarke_16_v0_1/X6_Materialmarke_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#548](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/548)**

Die markierte Menge bleibt im erweiterten Modell auf allen 396 Schnitten je Ordnung zwischen Quelle und Senke erhalten. Ihre Verteilung an 16 hängt von der Einstellung des späteren Lesers bei 7 ab. Die Rechnung beschreibt stationäre Randwertprobleme. Sie weist keine Informationsübertragung in die Vergangenheit nach.

## Voraussetzungen und Beobachtung

Die lineare Weltlinienwirkung bevorzugt auf N25 und N26 zwei Wege mit je elf Links. Beide umgehen 16. Die beiden Wege durch 16 haben neun Links. Bei einer Abweichung jeder Linkdauer um weniger als 20 % von eins kann der Durchgang durch 16 unter dieser Regel nicht optimal werden.

In der Erweiterung verteuert ein quadratischer Stromterm die Konzentration des Transports auf wenige Wege. Der Zulauf der teilbaren Marke über 15 ist vorgegeben. Ihre Menge beträgt 1/16. Die Mischregel und die Kopplung an den Leser sind zusätzliche Annahmen. Die Gleichungen umfassen alle freien Feld- und Randvariablen, die Wegmengen, die Aufteilung an 16 und den Zeiger.

| Leser bei 7 | Anteil der Marke über 18 bei V25− und W = 2042 | Änderung von w₁₆ gegenüber der Federreferenz |
|---|---:|---:|
| Aus | 50,000000 % | +1,52328164 · 10⁻⁸ |
| Auf 18 eingestellt | 50,520613 % | +1,52330863 · 10⁻⁸ |
| Auf 19 eingestellt | 49,479387 % | +1,52324401 · 10⁻⁸ |

Der Wechsel der Auslese verschiebt den Anteil um rund 1,04123 Prozentpunkte. Die Prüfung umfasst V25− und V26− bei W = 2042 und W = 2054. Vier lineare Gegenproben und 36 gekoppelte Fälle wurden eingeschlossen. Vier der 36 überschreiten bei verdoppelter Kopplung die Stellergrenze. Sie sind als Überlastkontrollen ausgewiesen. Für jede Präparation ist ein durchgehender Lösungszweig über den geprüften Bereich der Lesereinstellungen nachgewiesen.

**P3 bleibt auf HOLD.** Die autonome Weitergabe aus früheren Daten und die Identifikation der markierten Menge mit der äusseren Schale sind offen. Die gemeinsame physikalische Auswertung von Gravitationsmasse, Staubeigenzeit und Arealradius steht aus.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder nach dem Entpacken im Ordner X6_Materialmarke mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --jobs 4 --with-base
~~~

Die Option <code>--with-base</code> schliesst die Nachrechnung von #548 ein. Im Studienordner prüft <code>sha256sum -c SHA256SUMS</code> die äussere Liste.

- [Herleitung](pruefung/Nachweis.md) · [Strom und Wegnetz](pruefung/netz.py) · [Kopplung](pruefung/kopplung.py) · [Einschluss](pruefung/raum.py) · [Lastprobe](pruefung/lasttest/Gegenversuch.md)
- [Versuchsplan](pruefung/daten/Versuchsplan.json) · [V25− bei 2042](pruefung/daten/V25-_2042.json) · [V25− bei 2054](pruefung/daten/V25-_2054.json) · [V26− bei 2042](pruefung/daten/V26-_2042.json) · [V26− bei 2054](pruefung/daten/V26-_2054.json)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunftshinweise](pruefung/NOTICE)

SHA-256 des unveränderten Archivs <code>4155adbcdbd2e7166cbbbd808ab5121158f46997b554f1db66bad371b0d44621</code>
