# X6 · Radbilanz und Zeigergrenze

**18. Dezember 2026 · CST-DUST · interne Modellstudie · P3 offen**

In 39 von 39 getesteten Präparationen bleibt die einmal an 9 geeichte Modelluhr mit K = 1/128 und η = 1/32768 über alle Ablesungen von 10 bis X₁₈ innerhalb von ±2 %. Das Ziel X₁₄ war vor der neuen Reihe festgelegt. Die Fortsetzung über X₁₇ hinaus ist explorativ. In 38 Fällen würde der Abgriff an X₁₉ die Zeiger umkehren. Die Ausnahme 116_17/4 sperrt an X₂₀. Für 1/65536 ergibt sich dieselbe Sperrfolge.

## Lesen und prüfen

Der interaktive Bericht X6_Radbilanz.html funktioniert ohne Netzwerk. Nachweis.md enthält die mathematische Begründung. Zur vollständigen Reproduktion das ZIP entpacken und im Ordner X6_Radbilanz mit CPython 3.12 und Standardbibliothek aufrufen.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py
~~~

Der erste Befehl prüft Umfang und SHA-256 der Dateien sowie die Herkunft der Vorstudie. Der zweite rechnet zusätzlich alle neuen Reihen, Gegenproben und den HTML-Bericht nach. Die Zahl der Prozesse lässt sich mit --jobs 1 bis --jobs 8 wählen. Voreinstellung ist 4. Für die isolierte Ablesung wird ein beschreibbares temporäres Verzeichnis benötigt. Der Schalter --generate einzelner Programme dient nur der Erstellung von Referenzdaten und wird von verify.py nie verwendet.

## Aufbau und Datenformate

- Plan.json hält die Hauptprüfung fest. Fortsetzung.json beschreibt die späteren Versuche bis zur mechanischen Sperre und zum Zeitpunkt des Eingriffs. Zusatz.json und Anker.json benennen nachträglich ausgewählte Herleitungen. Die gleichnamigen Prüfsummen fixieren den Wortlaut lokal. Sie sind keine externen Zeitstempel.
- reihen.py berechnet für das gleiche Eingangsfeld vier Gerätekonfigurationen. Die Ergebnisse in daten/Reihen.json sind nach Präparation und Nenner der Radkopplung geordnet. Die Reihe beginnt bei 9. Anzeige und Fest geben die Fehler bei der zugehörigen Eichung und bei übernommenem Referenzgang an. Direkt verwendet die interne mechanische Dauer. Positiv bezeichnet die hinreichende Garantie aus den Radwerten des einzelnen Fensters. Bei negativem Ergebnis sind die Zeitwerte als Diagnose zu lesen. Die Werte in Altarchiv prüfen die gespeicherten Folgen von #563.
- daten/Signale.json enthält die Nulllastfolgen ab 8, die Ablesungen ab 9 und die erst danach benutzten Ziele ab 10. lesung.py verarbeitet die quantisierten Signale. Eine Kennung prüft die Verkettung, ohne dem Leser Feldwerte zu liefern. Die beiden Winkelpaare teilen die Mechanik.
- anschluss.py ergänzt in daten/Anschluss.json die Reihen mit den Nennern 32768 und 65536 um die erlaubten Kontakte nach X₁₇. Zur Reproduktion werden die betreffenden Listen an die vorigen Listen angehängt. Versuch und Davor dokumentieren die Differenzgeschwindigkeiten beim untersagten Abgriff. Zeiger enthält die zuvor gebildete Warnschranke. Wechsel enthält bei den beiden betroffenen Fällen die Ergebnisse aller 15 Wechselzeitpunkte. Material enthält die bedingten unteren C-Grenzen bei 1/131072 und H ≤ 500.
- zeuge.py prüft mit rationalen Zahlen die lokale Gegenfamilie in daten/Lokale_Grenze.json. Sie gilt nur für die gelockerte Radbilanz. anker.py benutzt zusätzlich die Radimpulse von 9, die freie Kontaktstruktur und konstantes H. In daten/Anker.json stehen die Schranken über alle Lasten und mit Endung _0 die Werte der einzelnen Nulllastanzeige. kontrolle.py wiederholt die Lesung ohne Modellquellen und überprüft die Eingangsannahmen.
- bilanz.py fasst in daten/Bilanz.json die Ergebnismengen zusammen. Die Zählung der vier Geräteeinstellungen ist getrennt. Zeit_allein und Fest_allein enthalten keine Forderung an das Vorzeichen der lokalen C-Schranke. Staende verlangt die lokale Garantie. Der zusätzliche Anker für 1/131072 wird separat nachgewiesen. bericht.py erzeugt aus Vorlage.html, Nachweis.md und den Tabellen die eigenständige Ansicht.
- Die Kennungen mit senkrechten Strichen geben κ, H/κ und U₇ an. Die Werte 100 und 112 gehören zu W = 2046, 98 und 114 zu W = 2051. Ein Unterstrich trennt κ und H/κ bei W = 2050 und U₇ = −1/32. P, Z, W2047, W2049, N25 und N26 entsprechen der Definition in #563.
- In Reihen, Signale und Anschluss sind Intervallpaare sowie Cmin und Breite in Altarchiv in Einheiten von 10⁻²⁴ gespeichert. Der relative Fehler als Bruch wird für Prozent mit 100 multipliziert. Gemessene ganze Zahlen und Zielzeiten haben die Einheit 10⁻¹¹. In Anker im Datenordner und bei Hmax und Cmin_Anker in Bilanz ist die Skala 10⁻⁷², die anderen physikalischen Schranken in Bilanz verwenden 10⁻²⁴. Die lokale Gegenprobe nutzt rationale Zeichenketten und Ticks. Anzahlen, Nenner, Namen und Indizes sind unskaliert.

## Herkunft und Umfang

Basis ist [#563](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/563) auf [main, af4e2da](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/af4e2dad0d3bebdffe8ccd3c8d7fd10031475d73). SHA-256 des ursprünglichen ZIP ist a484c4a28e1f1b8e296a85b603e6acd10e85fe23ebdde5054129aa966aebd5a3. Der Ordner basis enthält einen unveränderten Auszug von 102 Dateien einschliesslich des ursprünglichen Verzeichnisses SHA256SUMS. Die dort verzeichneten historischen, hier nicht benötigten Dateien bleiben im Originalarchiv. Nur das oberste SHA256SUMS bezeichnet den vollständigen Umfang dieses neuen Pakets. Alle zur aktuellen Rechnung benötigten Quellen, Messwerte und Vergleiche sind offline enthalten. Es erfolgt keine Vollreplikation sämtlicher historischen Studien.

Die Studie verwendet synthetische Modellwerte. Neue Inhalte unter Apache-2.0. Siehe LICENSE und NOTICE.
