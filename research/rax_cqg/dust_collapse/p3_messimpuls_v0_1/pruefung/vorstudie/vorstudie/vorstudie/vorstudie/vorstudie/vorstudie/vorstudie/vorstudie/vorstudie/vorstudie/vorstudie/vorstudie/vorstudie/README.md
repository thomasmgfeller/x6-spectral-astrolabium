# X6 · Vorwärtsmarke an Ereignis 16

**17. Dezember 2026 · CST-DUST · Anschluss an [#549](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/549) · P3 HOLD**

## Ergebnis

An Ereignis 2 wird eine Materialmenge von 1/16 markiert. Die Marke läuft über 15 nach 16. Dort werden zwei Anteile dauerhaft reserviert. Der einzelne Empfänger kann erst beim Eintreffen feststellen, welcher Anteil ihm zusteht. Der erste vollständige gemeinsame Empfang erfolgt bei 7. Über 8 und 9 erreicht die volle Marke den Ort 10, sofern keine Abzweigung eingestellt wurde. Eine spätere Leserwahl lässt die frühe Aufteilung exakt gleich. Die Nummern sind Ereignisnamen, ihre numerische Reihenfolge ist keine Zeitordnung.

Diese Konstruktion hat drei getrennte Prüfungen.

1. **Passive Markierung.** Auf allen vier vorbereiteten Stromlösungen ohne Leser aus #549 reicht die Kapazität beider Wege sogar für eine einseitige Markierung aus. Die neue Farbe wird separat geführt. Das ursprüngliche Feld, der ganze Strom und die ursprüngliche Mischvariable bleiben erhalten.
2. **Transportversuch.** Ein eigens präparierter Träger von 3/4 durchläuft die Gabel. Seine Bilanz und die der Marke stimmen auf jedem kausal möglichen Zwischenstand von N25 und N26. Diese Zusatzpräparation ermöglicht auch einen Seitenversuch bei 21. Die unveränderte Lösung aus #549 führt dorthin keinen Strom.
3. **Aktiver Leser.** Ab dem festgehaltenen Zustand bei 7 lässt sich eine gerichtete Antwort für 8, 9 und 10 konstruieren. Im Leitfall ist die Zeitdifferenz an 8 zwischen den beiden Lesern rund 7,14 · 10⁻⁹. Schon ohne Leser ändert die neue Dynamik die Zeit bei 10 um rund −0,0764 gegenüber #549. Die vollständige stationäre Wirkung von #549 wird damit verlassen.

Die frühere Feldpräparation ist vorgegeben. Offen bleiben die Erzeugung von Träger, Markierung und gerichteter Feldantwort aus einer gemeinsamen X6-Dynamik sowie die unabhängige Auswertung von Masse, Eigenzeit und Arealradius auf einem Zustand.

## Nachrechnen

Paket entpacken. Im Ordner X6_Vorwaertsmarke mit CPython 3.12 und Standardbibliothek ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Der Aufruf prüft die Dateien, wiederholt die Fachprüfung von #549 und rechnet die neuen Ergebnisse nach. Ohne `--with-base` wird für #549 nur die Integrität des Pakets geprüft. Die vier Ausgangslösungen ohne Leser werden in beiden Varianten erneut zertifiziert. Mit `--hash-only` entfällt die Rechnung. Die Programme benötigen ein beschreibbares temporäres Verzeichnis und keinen Netzzugang. Prüfen im unveränderten Paket, keine eigenen Dateien darin ablegen.

## Leseschlüssel

- X6_Vorwaertsmarke.html enthält die interaktive Auswertung. Nachweis.md erläutert die Beweise und die Grenzen. Prueflauf.txt dokumentiert eine getrennte Nachrechnung.
- strom.py implementiert die örtliche Regel und den Leser. vorlauf.py kennt nur Eingaben bis 16. kausal.py untersucht alle erreichbaren Zwischenstände, die Umnummerierungen und die geänderten Ordnungen.
- schritt.py löst die Gleichungen für eine einzelne neue Zelle. nachlauf.py erhält jeweils nur eine Zelle. feld.py bereitet die Ausgangsintervalle auf. ruecktest.py prüft die alte stationäre Lösung, die passive Kapazität und den getrennten Neustart. lauf.py führt die Prüfungen zusammen.
- daten/Frueh.json enthält die Ein- und Ausgaben bis 16. daten/Transport.json beschreibt beide Ordnungen, die Programme und Ausfälle. daten/Leser.json enthält 120 Fälle mit den Änderungen von Zeit, Gewicht und Randvariable gegenüber „Aus“ bei gleicher Präparation.
- Die vier Dateien daten/Feld_*.json enthalten Startwerte, passive Kapazitäten, Lastversuche, Gegenrechnungen und alle verschiedenen Zelllösungen. laeufe ist nach Trägermenge und den Antrieben bei 8, 9, 10 geordnet. Gleiche Eingaben werden einmal gelöst. zeiten sind drei Intervalle für den **Zeitschritt**. werte enthält die absolute Zeit, das Gewicht und die Randvariable. residual bezieht sich auf die drei neuen lokalen Gleichungen.
- Alle Grössen sind dimensionslos. Brüche stehen als Zeichenketten. Ganzzahlige Intervallgrenzen in Feldlösungen, Änderungen, Startwerten und stationären Ableitungen haben Einheit 10⁻⁶⁸. Die passiven Kapazitätsgrenzen sind direkt als Brüche angegeben. SHA-256 für einen Datensatz wird über die Funktion raw in kausal.py vor der Umwandlung numerischer Ereignisschlüssel in JSON-Text berechnet.
- vorstudie enthält das unveränderte Prüfverzeichnis von [#549](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/07915878d4cfb1f938b7cd98e32975c8036832da). SHA-256 des ursprünglichen Archivs X6_Materialmarke_Pruefpaket.zip ist `4155adbcdbd2e7166cbbbd808ab5121158f46997b554f1db66bad371b0d44621`.
