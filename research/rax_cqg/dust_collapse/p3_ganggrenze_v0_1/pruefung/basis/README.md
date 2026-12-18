# X6 · Winkelregel und Radwechsel

**18. Dezember 2026 · CST-DUST · Modellstudie · P3 offen**

Mit geregelter Winkelkopplung und η = 1/32768 erreicht das Gerät in allen 51 Modellfällen X₂₁ innerhalb von ±2 %. Das Hauptziel X₂₄ wird verfehlt. Bei η = 1/65536 erreichen sowohl die geregelte als auch die konstant auf K = 1/512 gesetzte Variante X₃₀. Bei einem einzigen Wechsel der Radkopplung nach der Eichung des geregelten Geräts ist der späteste durchgehend bestätigte Start für X₂₄ der Kontakt X₁₈, für X₃₀ ist es X₇.

## Reproduktion

X6_Winkelregel.html lässt sich ohne Netz auf einem Tablet öffnen. Nachweis.md enthält die Herleitung. Für die Nachrechnung das Archiv entpacken und im Verzeichnis X6_Winkelregel mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -B verify.py --hash-only
python3 -B verify.py --jobs 4
~~~

Der erste Befehl prüft Vollständigkeit, SHA-256 und Herkunft. Der zweite reproduziert auch die Rechnungen, die getrennte Ablesung und den HTML-Bericht. Er braucht ein beschreibbares temporäres Verzeichnis. Ein bis acht Prozesse sind möglich. Der Prüfer ruft keinen Erzeugungsmodus auf. Der Schalter --generate einzelner Programme ist ausschliesslich zur Erstellung der archivierten Ergebnisse vorgesehen.

## Inhalt

- Plan.json beschreibt den Hauptversuch. Zusatz.json beschreibt die spätere Untersuchung zum Zeitpunkt des Radwechsels. Die Prüfsummen halten den Wortlaut fest. Sie sind keine externen Zeitstempel.
- winkeltest.py rechnet 51 Präparationen in vier Varianten nach. daten/Vergleich.json umfasst die Kontakte 8, 9, 10, X1 bis X30. N ist der Nenner der Winkelkopplung. Die Kennungen mit senkrechten Strichen geben κ, H/κ und U₇ an. Die zwölf neuen Fälle beginnen mit 102 oder 110. Die übrigen 39 werden in vorstudie/README.md beschrieben.
- Die Impulse, die spätere Auswertung und die Ziele bei Nulllast liegen in getrennten Feldern in daten/Signale.json. ablesen.py erhält nur Messung und Gerätekonfiguration. zweitweg.py berechnet die Nulllastmechanik über Simpson und Runge-Kutta. Die ganzzahlige Gegenprobe der Schaltfolge liest die bisher gemessenen Impulse.
- wechsel.py prüft 30 Startpunkte je Präparation. daten/Eingriffe.json enthält N ab 8 und die Fehlerreihe ab 10. daten/Zeitpunkt.json wertet für jedes Ziel alle wirksamen Startpunkte aus. Ab bezeichnet den ersten Kontakt mit kleinerer Radkopplung. Maximum ist das Intervall mit der grössten Obergrenze.
- pruefung.py prüft vier Grenzfälle bei Nulllast in daten/Grenzfaelle.json. Es wiederholt die Ablesung in einem eigenen Prozess und prüft die bedingten Grenzen bei festgehaltener Winkelkopplung in daten/Schranken.json. bericht.py erstellt den Bericht und daten/Bilanz.json aus den gespeicherten Ergebnissen.
- Intervallpaare in den neuen Daten verwenden 10⁻²⁴ als Einheit, intern gilt 10⁻⁷². Das Feld Anzeige bezeichnet den relativen Fehler als Bruch. Direkt verwendet die mechanische Dauer, Nulllast den quantisierten Einzelverlauf. Gemessene ganze Impuls- und Feldwerte haben die Einheit 10⁻¹¹. Quotient_1e6 steht für eine nach oben auf Millionstel gerundete Schranke. Zähler, Indizes, Nenner und Anzahlen sind unskaliert.

## Herkunft

Die 134 Dateien in vorstudie stammen unverändert aus dem [Prüfpaket von #564](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/4276bc8e8d26151f9eb15c9d17d8c9e06cb74b37/research/rax_cqg/dust_collapse/p3_radbilanz_v0_1). Das dortige ZIP hat SHA-256 823d3f83b722d9efb7d2e5d85b28fd7a6b0daaaefad3e6210835e1f8601ea3e8. Das äussere SHA256SUMS erfasst den gesamten Inhalt dieses neuen Pakets ausser sich selbst. Vorstudien können eigene Verzeichnisse für historische Teilmengen enthalten.

Es handelt sich um synthetische Messungen. Die Steuerung setzt eine veränderliche Kopplung voraus. Deren Schaltaufwand wird nicht modelliert. Neue Inhalte unter Apache-2.0, siehe LICENSE und NOTICE.
