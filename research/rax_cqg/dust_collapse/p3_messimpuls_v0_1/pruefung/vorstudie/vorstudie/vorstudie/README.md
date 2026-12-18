# X6 · Ein lokaler Federauslöser für den Ereignisabschluss

**18. Dezember 2026 · CST-DUST / Staubball · Modellstudie · P3 offen**

Anschluss an [#559](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/559) auf [main, 2720323](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/272032390591061564666550cd1193c0c6a30e13). Die 487 Dateien des Archivs aus #559 liegen unverändert in vorstudie. Dessen ursprüngliches ZIP hat SHA-256 24ec325957a8552a8f85aaf08b47979f52e9b671df6e2aa9e3a60bfde69d8c47.

Der erste absteigende Nulldurchgang einer Restfeder beendet das Ereignis ohne die Vorgabe eines vollen Umlaufs. Der Gang wird an 9 geeicht und an 10 geprüft. Beide vorab gewählten Geräte scheitern am exakten Gleichgang. Nachträglich ergibt I = 1,45 · 10⁻⁶ über alle 56 ursprünglichen Lastbereiche einen Fehler unter 1,940 %. Für jede gemeinsame Trägheit ist der grösste absolute Fehler höher als 1,704 %. Das 2-%-Band lässt sich bei Faktor 19 über alle Verfahren und Präparationen nicht mehr gemeinsam halten. Für Faktor 20 genügen zwei Verfahren auf N26/2042. Diese Aussage ist an den gewählten mechanischen Zusatz, Einheitsmassen und positive Uhrbewegungen gebunden.

## Nachrechnung

CPython 3.12 und Standardbibliothek genügen. Keine Netzverbindung, Installation oder externe Rechenleistung erforderlich. Im entpackten Verzeichnis ausführen.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py --jobs 4
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die zweite Zeile rechnet die aktuelle Studie nach und prüft das Vorgängerarchiv auf Integrität. Die dritte bezieht zusätzlich die frühere Rechenkette ein. Beide Aufrufe sind lesend. Standardausgaben und Hashsummen sind keine externe Replikation. Die Optionen --generate der Einzelprogramme sind für die Erstellung der Referenzdateien vorgesehen und werden von verify.py nicht verwendet.

## Den Zielwert getrennt auswerten

~~~sh
python3 -I -B -S auslesen.py < daten/Eichung.json
python3 -I -B -S auslesen.py < daten/Prognose.json
python3 -I -B -S auslesen.py < daten/Aufloesung.json
~~~

Das Beispiel nimmt N26/2042, Eingang, drei Nulllasten und die vorab gewählte gemeinsame Trägheit 1/8192. Das zweite Paket trägt keine Feldzeit von 10. Im dritten Paket steht diese erst als getrenntes letztes Element. Der Leser prüft die Verkettung der Kennungen. Die vollständige Integrität wird über die Neuberechnung und SHA256SUMS kontrolliert.

## Inhalt und Grenzen

- Nachweis.md enthält die Herleitung, Voraussetzungen und Beweise. Plan.json beschreibt die beiden festen Varianten, Zusatz.json die nachträgliche Anpassung und Transferplan.json die danach festgelegten fünf Belastungsstufen. Die SHA-256-Dateien sichern interne Stände ohne externen Zeitstempel. Die zusätzliche Verfeinerung bei 17 bis 20 wurde nach Auswertung der fünf Stufen gewählt.
- feder.py rechnet die Mechanik. auslesen.py und messung.py trennen Messimpulse, Prognose und Ziel. grenzen.py behandelt die 56 ursprünglichen Lastwürfel und monotone Wegauslöser. teilung.py und anpassung.py behandeln die 224 Teilbereiche. zeugen.py prüft die stärkeren Gegenbeispiele. versuch.py rekonstruiert die Präfixe. quadratur.py enthält die separate numerische Kontrolle.
- transfer.py prüft 2 240 neue Eckfälle. grenztest.py untersucht die Zwischenstufen und die Schranken bei beliebiger gemeinsamer Trägheit. aussagen.py prüft die Aussagen zu den Intervallen und den Überschreitungen. Prueflauf.txt enthält die lokalen Ausgaben. Lizenz und Herkunft stehen in LICENSE und NOTICE.
- Unter daten sind Bereiche.json, Anpassung.json, Zeugen.json, Transfer.json und Verfeinerung.json die Ergebnisintervalle. Jedes Zahlenpaar ist in 10⁻²⁴ angegeben. Die Bezeichner 1 und 2 an einer Feldregel stehen für lineare und quadratische Näherungen. Ein Minus, null oder Plus steht im Kernraster für die Last in 10⁻⁶. Im Stresstest wird diese Einheit mit dem Faktor multipliziert.
- Messungen.jsonl und Transfermessungen.jsonl enthalten die einzelnen Präfixe. Anzeige enthält die mechanischen Messungen und bis 9 die Feldanzeige. Ziel erscheint separat. Skalierung der Messzahlen 10⁻¹¹. Raster.json liefert gerundete Mittelpunkte für die Anzeige im Bericht in der Reihenfolge d₉, d₁₀, S₉ von A, S₁₀ von B, R₉, R₁₀, Winkelweg 9, Winkelweg 10, relativer Fehler. Alle neun Werte haben den Faktor 10⁻¹¹. Intervallgrenzen sind für die Beweise massgeblich.
- Die interaktive HTML-Datei im Paket kann offline geöffnet werden. Die Aussagen gelten für das Modell, die angegebenen Parameter und Eingabemengen. Die 2 % sind eine diagnostische Grenze dieses Versuchs. Sie sind keine neue Freigabe für P3.
