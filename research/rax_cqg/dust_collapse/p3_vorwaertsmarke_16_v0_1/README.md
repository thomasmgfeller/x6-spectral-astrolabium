# CST-DUST · Vorwärtsmarke an Ereignis 16 mit festgehaltener Vergangenheit

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_vorwaertsmarke_16_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_vorwaertsmarke_16_v0_1/pruefung/X6_Vorwaertsmarke.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_vorwaertsmarke_16_v0_1/X6_Vorwaertsmarke_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#549](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/549) · P3 HOLD**

Die spätere Wahl des Lesers an 7 lässt die Aufteilung an 16 exakt gleich. Die Regel reserviert an 16 zwei Ansprüche für eine teilbare Marke von 1/16, die an 2 präpariert wurde. Ein nicht abgeholter Anteil bleibt bilanziert. Die spätere Zuordnung stützt sich auf die direkten Vorgänger am Empfangsort. Die Ereignisnummern bezeichnen Orte in der Kausalordnung.

## Befund und Grenzen

- **Passive Markierung.** Jede der vier Stromlösungen ohne Leser aus #549 kann auf beiden Wegen über 16 die gesamte Marke tragen. Die zusätzliche Farbe lässt den alten Strom, die alte Mischvariable und das alte Feld unverändert.
- **Transportversuch.** Bei separat vorbereitetem Träger von 3/4 stimmen die Bilanzen auf allen 470 Zwischenständen von N25 und 506 von N26 für je zehn Einstellungen. Bei gleicher Teilung und hälftiger Abzweigung von 19 nach 21 bleiben 3/64 auf dem Hauptweg und 1/64 am Seitenort. Im Ausgangsstrom aus #549 ist der Seitenweg unbesetzt.
- **Ausfälle.** 80 Einzelausfälle bleiben bilanziert. Bei zehn kombinierten Ausfällen verhindert die lokale Regel eine doppelte Inanspruchnahme nicht. Die nachgelagerte Kontrolle erkennt und verwirft diese Fälle.
- **Aktiver Leser.** In 120 Leserfällen und 24 Lasttests bleibt die vorgegebene Vergangenheit fest. Jede der 264 einzeln nachgerechneten Zellen in 88 verschiedenen Feldläufen besitzt genau eine zulässige Lösung. Zeit, Gewicht und Randvariable werden schrittweise berechnet.

Im Leitfall N25 mit W = 2042 und gleicher Teilung ohne Seitenabfluss beträgt die Zeitdifferenz an 8 zwischen den beiden Leserstellungen rund 7,14 · 10⁻⁹. Der Wechsel der Dynamik verschiebt bereits ohne Leser die Zeiten an 8 und 10 um rund −0,01489 und −0,07640. Die Werte sind dimensionslos. Sie liefern keine Messgenauigkeit.

**P3 bleibt auf HOLD.** Die Feldentwicklung ab 7 verwendet eine zusätzliche gerichtete Regel und einen vorbereiteten früheren Zustand. Die vollständigen stationären Gleichungen aus #549 werden dabei verlassen. Die gemeinsame Herleitung von Materialmarkierung und Feldantwort sowie die unabhängige Messung von Masse, Eigenzeit und Arealradius auf einem Zustand stehen aus.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder nach dem Entpacken im Ordner X6_Vorwaertsmarke mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Der Lauf wiederholt auch die Fachprüfung der Vorstudie #549. Im Studienordner prüft <code>sha256sum -c SHA256SUMS</code> die äussere Liste.

- [Herleitung](pruefung/Nachweis.md) · [Lokale Regel](pruefung/strom.py) · [Zwischenstände](pruefung/kausal.py) · [Zellgleichungen](pruefung/schritt.py) · [Gegenproben](pruefung/ruecktest.py)
- [Frühe Einträge](pruefung/daten/Frueh.json) · [Transport](pruefung/daten/Transport.json) · [Leserfälle](pruefung/daten/Leser.json) · [Leitfall](pruefung/daten/Feld_25_2042.json)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

**Korrektur zum eingebetteten Prüfprotokoll.** Die Vorprüfung zählte 286 Einträge. Bis zur Endfassung kamen zwei Einträge hinzu. Die Angabe „drei“ im Begleittext ist ein Zählfehler. Die vollständige Nachrechnung des entpackten Archivs bestätigte alle 288 internen Prüfsummen. Bericht und ZIP bleiben bytegleich mit der geprüften Fassung.

SHA-256 des Archivs <code>e5cce395f70ed70c34c598b9a1938a1eee3a925c62ebef33290f48bfe6c61a4a</code>
