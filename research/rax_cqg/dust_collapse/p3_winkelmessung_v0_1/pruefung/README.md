# X6 · Synchrone Winkelmessung mit mechanischer Rückwirkung

**17. Dezember 2026 · CST-DUST · Anschluss an [#558](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/558) · P3 offen**

Im erweiterten Modell laufen die Drehwinkel erstmals ohne Rückstellung von der Beladung an 8 bis zum Abschluss von 10 mit. Die mechanischen Zeiger speichern ihre Anzeigen als Impulse. Die Messung kostet Energie und verändert die künftige Bewegung. Zwei Rotorpaare und das Vorratsrad ergeben auf jedem geprüften Abschnitt miteinander vereinbare Dauern. Ein fester Umrechnungsfaktor zwischen mechanischer und X6-Zeit scheitert im untersuchten Programm.

**Festlegung.** Ein Ereignis endet nach einer vollen Umdrehung des relativen Antriebswinkels. Der Kontakt beginnt am Anfang der Umdrehung. Diese Festlegung ergänzt die X6-Dynamik. Alle Eingänge, Ablesungen und Ergebnisse sind Modelldaten. Die Untersuchung schreibt dem Archiv aus #558 keine nachträglich gemessenen Winkel zu.

| Ergebnis | Befund |
|---|---|
| 56 kontinuierliche Lastbereiche | Die aus 8 → 9 vorhergesagte Zeitdifferenz 9 → 10 ist um 10,74 bis 50,26 % zu gross. |
| 504 erste und 1 512 zweite Rasterfenster | Drei übereinstimmende mechanische Anzeigen innerhalb ihrer Fehlergrenzen. |
| Messimpuls am Abschluss 9 ignoriert | Paar B unterschätzt die zweite Dauer um 6,43 bis 9,86 %. |
| Reine Eingangsregel, alle acht Präparationen | Mit denselben Zeigern bleibt der Fehler auch bei beliebiger Verteilung des freien Winkels innerhalb einer Umdrehung über 10,42 %, sofern das Verschieben keine weitere Arbeit kostet. |

Die Deutung der Feldzeit als Staubeigenzeit und die gemeinsame unabhängige Auswertung von Masse, Eigenzeit und Arealradius bleiben offen. Die früheren Freigaben für Schaltperioden bei X sind weiterhin bedingt.

## Reproduktion

Paket vollständig entpacken. Im Ordner X6_Winkelmessung mit CPython 3.12 und der Standardbibliothek ausführen.

    python3 -I -B -S verify.py --with-base --jobs 4

Ohne --with-base werden die neue Studie und die Prüfsummen der Vorstudie kontrolliert. Mit --with-base laufen zusätzlich alle Rechnungen aus #558 bis #549. --hash-only prüft die äussere Dateiliste. Protokolle ausserhalb des entpackten Ordners ablegen. Das Programm vergleicht die neuen Daten byteweise mit dem Paket.

## Frühe Prognose und nachfolgende Kontrolle getrennt auslesen

    python3 -I -B -S ablesung.py < daten/ErsteAblesung.json
    python3 -I -B -S ablesung.py < daten/Beispiel.json

Beide Aufrufe gehören zur Präparation N26 mit Einstellung 2042, fester Quelle und externen Lasten null. Der erste benötigt nur die Abschlüsse 8 und 9. Der zweite übernimmt denselben frühen Gang und prüft ihn an 10. Das angegebene Intervall einer mechanischen Dauer oder eines Ganges hat zwei ganzzahlige Grenzen in Einheiten von 10⁻²⁴. Die drei Kanäle sind in der Reihenfolge A, B und Vorratsrad angeordnet.

Die Eingabe ist eine Liste aufeinanderfolgender Abschlüsse. Feld ist der X6-Zeitwert. Winkel enthält die beiden Zeigerimpulse J, Tempo die zwei Geschwindigkeitszeiger an 8 und Rad die je sieben Antriebszeiger an 9 und 10. Alle vier Messfelder verwenden ganze Schritte zu 10⁻¹¹. Siegel bezeichnet den erweiterten Zustand samt Präfix. Vorher verbindet die Datensätze. Der Leser prüft die Verkettung und das Format. Die Siegel selbst werden bei der vollständigen Reproduktion aus den Zuständen neu erzeugt. Es sind keine digitalen Unterschriften.

## Inhalt

| Datei | Zweck |
|---|---|
| Nachweis.md | Dynamik, Messprotokoll, Bilanz, Beweise, Geltungsbereich |
| Plan.json, Versuchsvorgabe.sha256 | Lokal festgelegtes Programm nach Kenntnis der unbelasteten Vorrechnung, ohne externes Zeitsiegel |
| kern.py, grenzen.py | Kausaler mechanischer Schritt und Intervallrechnung über die Lastbereiche |
| ablesung.py | Rekonstruktion aus Zeigerimpulsen und Vergleich mit der Feldzeit |
| raster.py, probe.py | Präfixprüfung und getrennte numerische Integration |
| daten/Bereiche.json | 56 kontinuierliche Lastbereiche, mit und ohne Rückwirkung |
| daten/Messungen.jsonl | Alle 2 184 Messpakete. Eine Zeile pro unterschiedlichem Präfix. |
| daten/Nullfolgen.json | Alle 56 Präparationen und Regeln bei Lasten null, mit Winkeln, Energien und Lesergebnissen |
| daten/Vergleich.json | Fehlergrenzen und Anzahl der Vergleiche |
| daten/ErsteAblesung.json, daten/Beispiel.json, daten/Ableseergebnis.json | Direkt nutzbare Eingaben und vollständiges Beispielergebnis |
| vorstudie/ | Alle 466 Dateien aus #558 unverändert |
| Prueflauf.txt, SHA256SUMS | Nachrechnung und Prüfsummen |

Zum Nachvollziehen eines Rasterwegs die drei Zeilen mit gleicher Reihe und wachsendem Lastpräfix aus Messungen.jsonl als JSON-Liste an den Leser übergeben. Die Zeichen −, 0 und + stehen für die Lasten −10⁻⁶, 0 und +10⁻⁶. In den Dateien wird das gewöhnliche Minuszeichen verwendet.

In den Zustandsdaten bedeuten S die Dauer eines vollen Umlaufs, Y die zwei relativen Winkel und O die jeweiligen relativen Geschwindigkeiten nach der Ablesung. V ist der Vorrat, E die Arbeitsbank, C die kumulierte Federwärme, D die zusätzliche Messwärme, M die gespeicherte Zeigerenergie und W die Differenz des Vorrats zum Lauf ohne Messung. Vfrei beschreibt die sieben Werte des unbelasteten Vorrats. Radlast gibt die Abweichung unmittelbar nach jedem Abgriff vor den Winkelablesungen an. Das Feld C in den Ergebnisdateien ist von der maximalen Federenergie eines einzelnen Kontakts in der Herleitung zu unterscheiden.
