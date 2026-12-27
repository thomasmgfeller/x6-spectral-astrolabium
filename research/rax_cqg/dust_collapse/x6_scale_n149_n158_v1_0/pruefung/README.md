# N149–N158 nachrechnen

Das Verzeichnis enthält die lokale [Festlegung](Plan.md), den [Entscheid](Entscheidung.md), fünf Rechenwege und das [Protokoll der Vorserie](Vorserie.txt). Stand vom 27. Dezember 2026. CPython 3.12.16, nur Standardbibliothek, keine Zufallszahlen, kein Netz, keine externen Messdaten. Im entpackten Verzeichnis ausführen.

    python3 -IBS verify.py

Der Prüfer validiert die Dateiliste, die SHA-256-Digests und die fünf neu erzeugten Ausgaben gegen die jeweiligen Lauf.txt. Er vergleicht separat die Trägheiten, Determinanten, Spurwerte und ausgewählte Reaktionen. Die vier ersten Rechnungen lassen sich einzeln über python3 -IBS test.py im jeweiligen Unterverzeichnis ausführen, ebenso die zusätzliche Zählkontrolle. Ein PASS bestätigt Reproduktion und ausgewiesene Übereinstimmungen, auch bei negativen Ergebnissen.

- [Variation](variation/Herleitung.md) baut die kausalen Intervalle auf und differenziert die Wirkung.
- [Auswahl](auswahl/Herleitung.md) bestimmt alle Tabellen bei gleichen alten Lasten und prüft die Vierpunktantwort.
- [Wachstum](wachstum/Herleitung.md) prüft zwei bedingte Regeln und externe Volumengegenbeispiele.
- [Kontrolle](kontrolle/Herleitung.md) ermittelt die Matrizen aus exakten Funktionswerten.
- [Zusätzliche Zählkontrolle](profil/Herleitung.md) untersucht die Vollständigkeit der drei Lösungen.

Die alte Veröffentlichung ist über die in Vorserie.txt notierten Prüflisten identifizierbar, ihre Wiederholung erfolgt separat. In jedem der beiden verlinkten Verzeichnisse die SHA256SUMS kontrollieren, dann im [Hauptpaket](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bb5460c56a5fa06be19aa905b6afe6467b36ed93/research/rax_cqg/dust_collapse/x6_scale_n139_n148_v1_0) python3 -IBS pruefung/verify.py und im [Nachtrag](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/bb5460c56a5fa06be19aa905b6afe6467b36ed93/research/rax_cqg/dust_collapse/x6_scale_n148_nachtrag_v1_0) python3 -IBS verify.py aufrufen.

Das ZIP kann aus dem Elternverzeichnis mit python3 -IBS X6_SCALE_N149_N158/pack.py bytegleich neu erzeugt werden. Im Repository heisst der Unterordner pruefung.
