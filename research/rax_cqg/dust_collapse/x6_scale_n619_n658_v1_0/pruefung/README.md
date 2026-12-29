# Reproduktion N619–N658

Im entpackten Ordner X6_SCALE_N619_N658 mit Python 3.12 und Standardbibliothek ausführen. Die Rechnung braucht weder Netz noch Zufallszahlen.

    python3 -IBS verify.py

Erwartet sind vier PASS und eine Schlusszeile mit 704, 81, 117 und P3 HOLD. Der Prüfer kontrolliert Dateien, SHA-256 und Abschnittsfolge und berechnet die vier JSON-Protokolle neu. Er führt auch die numerische Gegenprobe aus. Die analytischen Beweise in [Herleitung.md](Herleitung.md) sind getrennt zu prüfen. [Grundlage und Reichweite](Pruefplan.md) · [Entscheidung](Entscheidung.md).

* info.py vergleicht den Entscheider mit sechs Zählern und berechnet trennende Wortlängen. Bit 0 bezeichnet den ersten Zweig einer Seite.
* ordnung.py zählt Zwischenorte für alle direkten Elternwahlen. changes enthält die geänderten alten Reaktionen. Ortsindizes beginnen bei null.
* dynamik.py dokumentiert die drei Belegungen, Ruheversätze, Energie und Fehlansteuerung. Die Dezimalwerte sind Anzeigen. Zum Einstellen gelten die Formeln.
* spur.py prüft den vollständigen Leser. census enthält k, j, sechs Belegungen, a, b, c und Ausschlussgrund. examples enthält die vier Teilversuche mit und ohne Zeitverschiebung. past nennt Index, strikte Vergangenheit, Zeit und Gewicht der für Z sichtbaren Orte. history zeigt die Reaktionen der X vor Z. changes vergleicht vor und nach Anschluss von Z. final enthält X und Z. Der Wert d ist hier D aus N650.
* kontrolle.py ist die numerische Gegenrechnung mit gerundeten Werten aus N614. Die eigene Suche läuft über h von 0 bis 6 in Tausendsteln und verfeinert Vorzeichenwechsel. Die Zulässigkeit folgt separat aus der Intervallrechnung.
* kern.py mit historischem Kopf und gegenprobe.json stammen bytegleich aus N618. Die Datei gegenprobe.json dient der Herkunftskontrolle. Der Kern rundet Intervallgrenzen nach aussen auf einem Raster von 10⁻⁵². Enthaltene Nullen allein beweisen keine Existenz.

Die Codebeiträge unterliegen Apache-2.0. Siehe LICENSE und NOTICE sowie die Lizenzabgrenzung im Repository.
