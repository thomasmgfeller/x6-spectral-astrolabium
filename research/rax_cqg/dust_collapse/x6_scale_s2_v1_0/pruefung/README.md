# X6-SCALE S2 · Markierungen und Kopplungen

18. Dezember 2026 · Variante A · Stand 1.0 · P3 HOLD

## Lesen

[X6_SCALE_S2_Kopplungen.html](X6_SCALE_S2_Kopplungen.html) enthält einen lokal ausführbaren Vergleich der beiden Geräte. Die Formeln verwenden MathML. Ohne JavaScript bleibt das Beispiel mit der halben Differenz sichtbar. Die [Druckfassung](X6_SCALE_S2_Kopplungen.pdf) enthält die Herleitung und den Nachweis für das ganze Intervall. [Markdown](X6_SCALE_S2_Kopplungen.md) und [LaTeX](X6_SCALE_S2_Kopplungen.tex) sind die Text- und Satzquellen. Die LaTeX-Datei lässt sich zweimal mit XeLaTeX und den Schriften Lato und Latin Modern setzen. Bitte die erzeugten Dateien in ein separates Verzeichnis schreiben.

## Rechnen

Das Archiv entpacken, in den Ordner X6_SCALE_S2 wechseln und mit Python 3.12 und der Standardbibliothek prüfen. Es werden keine Netzdienste benötigt.

~~~sh
python3 -IBS verify.py
~~~

Der vollständige Lauf kontrolliert SHA-256 und die unveränderte S1-Datei, startet die Prüfungen von S1 und Autonomie 7 und berechnet alle S2-Zahlen neu. Die Kurzprüfung wiederholt die S2-Zertifikate mit den bereits angegebenen S1-Boxen und kontrolliert die beiden verwendeten A7-Streifen. Sie überspringt die vollständigen Vorgängerläufe.

~~~sh
python3 -IBS verify.py --kurz
~~~

Die Prüfer erzeugen nur temporäre Arbeitsdateien. Die Ausgabe muss in beiden Modi mit dem archivierten Ergebnis übereinstimmen. Ohne -O und -OO starten. Unterordner aus den früheren Archiven müssen nicht von Hand entpackt werden.

## Nachweise und Grenzen

- [Inverse.md](Inverse.md) und [inverse.py](inverse.py) dokumentieren den Rang der direkten Linkkorrekturen sowie Fehlerverstärkung und Nullraum. Die sechs Kandidaten werden erst nach ihrer Rekonstruktion mit der Sollmatrix verglichen. Die aus dem Archiv bekannten Feldwerte sind keine unabhängigen Daten.
- [lokal.py](lokal.py) propagiert die Gerätezuordnung aus drei Anfangs- und zwei Stellermarken. Es zählt alle abgeschlossenen Vergangenheiten und prüft beide Orientierungen. Der Test erlaubt am Empfänger das direkte Ablesen der zwei Vorgängeruhren mit beliebiger Genauigkeit.
- [versuch.py](versuch.py) prüft die Geometrie auch mit einer getrennten globalen Regel, die Gerätevariation und beide Modelle an den alten Feldzentren. Die vier Ableitungen nach den Hilfsimpulsen bleiben algebraisch unverändert. Die freie Variation der Felder fand vor Einsetzen der Zeitvorgaben statt.
- [fortsetzung.py](fortsetzung.py) löst das vollständige reduzierte System in einer Box um die beiden ursprünglichen Mittelpunkte zur kleinsten Differenz. Der Beweis verwendet die Affinität in z², die im Bericht auf Seite 10 algebraisch begründet ist. Die Zusatzprobe bei z = 1/2 dient der Fehlererkennung. Das Intervall folgt aus der Kontraktion, nicht aus Interpolation der Lösungen.
- [verify.py](verify.py) prüft für den scharfen Fall die Multiplikatoren aus Streifen.json mit grenzen.py im Originalarchiv. Für d < 0 gilt der Nachweis nach Tausch der beiden Quellen, da die Sollzeiten gleich sind. Im scharfen Fall ist die Wahl bei d = 0 nicht differenzierbar.
- [Ergebnisse.json](Ergebnisse.json) enthält die beiden Inversionen, die Nullrichtungen, die Intervallparameter und den genauen Wert der Prüfpräparation. Zahlen in Bruchform und nach aussen gerundete Schranken sind als Zeichenketten gespeichert.
- [Quellen.json](Quellen.json) enthält die Prüfsummen der Quellen. Das [Originalarchiv S1](X6_SCALE_S1_Pruefpaket.zip) umfasst seinerseits Autonomie 7 und die Anfangsreaktionen.

## Physikalische Annahmen zum Messgerät

Die drei Anfangsorte und zwei Steller sind lokale Eingaben. Das Gerät nimmt Verschiebungen ohne terminale Zusatzlast auf. Das Gesetz für die Aufteilung am Leser und die Ansprechbreite sind Hypothesen. Die Breite wird einmalig auf die kleinste positive S1-Differenz gesetzt. Für die neuen Impulse bleibt diese Wahl fest. Die beiden Ordnungen verwenden wie im S1-Beispiel verschiedene Ausgangszeiten t9. An den neuen Zuständen lässt sich die ungeteilte Differenzgleichung bei z = 0 identisch erfüllen. Die zusätzliche Fortsetzungsbedingung fixiert dort nur einen Vertreter.

Das Ergebnis betrifft die stationäre Variante A in zwei endlichen Ordnungen. Es liefert keine externe Kalibrierung, keine autonome Zeitentwicklung und keinen Kontinuumsnachweis. P3 bleibt auf HOLD.
