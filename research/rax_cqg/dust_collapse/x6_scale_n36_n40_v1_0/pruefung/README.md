# X6-SCALE N36–N40 · Offline nachrechnen

Im entpackten Verzeichnis X6_SCALE_N36_N40 mit Python 3.12 und Standardbibliothek ausführen.

    python3 -IBS verify.py

Die Hauptliste umfasst alle Paketdateien ausser sich selbst. Der Prüfer kontrolliert die Dateimenge, SHA-256 und die vollständigen Textausgaben. In n36 bis n40 sowie gegenprobe stehen jeweils Plan.md, Herleitung.md, test.py und Lauf.txt. Endliche Eingaben, einschliesslich Anfangsdaten und Gitter, sind in den Programmen enthalten. N38 verwendet N36 und N37, N40 den N37-Übergang. N39 startet die unveränderte N26-Kontrolle aus N34 in einem Unterprozess. Die Gegenprobe zu N36 zählt die Vorgänger unabhängig. Die Prüfungen laufen ohne Netz und ohne Optimierung. PASS betrifft die Nachrechnung, auch wenn der untersuchte Ansatz scheitert. Historische Pakete und die vollständige S1-Referenz sind separat.

Ausgangspunkt ist [PR 636](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/636), Stand 7d7162ba1703cca75a7f0f165e94bb000b6cc7a4. Die Zahlen N36 bis N40 sind Studiennummern. N25 und N26 in der archivierten Kontrollausgabe benennen dagegen die Ereigniszahl. Die internen Prüfpläne entstanden vor den jeweiligen Rechnungen, keine externe Präregistrierung. Die Beispiele mit verteilten Zeiten sind konstruktive Suchen. Der Budgetnachtrag zu N40 ist als solcher ausgewiesen. Kein verdeckter Prognosetest.
