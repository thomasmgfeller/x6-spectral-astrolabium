# P3 · Die Trägeruhr bei den Ereignissen 2 und 4 auf N25

Zwei simulierte Lichtempfänger rekonstruieren auf der früheren N25-Karte 246 Takte bei Ereignis 2 und 515 Takte bei Ereignis 4. Daraus folgt für eine gleichförmige Sonde, die ihre Messung spätestens zur Trägerzeit von Ereignis 10 beendet, ein Eigenzeitanteil von mehr als 34,4473 % bis zum mittleren Kontakt. Alle 16 nativen N25-Vorhersagen liegen unter dieser Grenze.

- [Interaktiven Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_traegeruhr_2_und_4_v0_1/CST_DUST_P3_Traegeruhr_2_und_4.html)
- [Reproduktionspaket mit Originalquellen und Ergebnissen](CST_DUST_P3_Traegeruhr_2_und_4_Pruefpaket.zip)
- [SHA-256-Prüfsummen](SHA256SUMS)

## Aussagekraft und Grenzen

Die Auswertung der Empfangstakte kennt die nativen Vorhersagen nicht. Die simulierten Signale beruhen auf der früheren Modellgeometrie. Der ursprüngliche Uhrenlauf enthält nur die drei Anzeigen bei 0, 12 und 10. Für 2 und 4 fehlen unabhängige physikalische Aufzeichnungen.

Die archivierten Lichtsignale für Ereignis 28 bestätigen das Zeitfenster auf der Hauptkarte. Eine neue Gegenprobe erhält alle Trägerzeiten und die Kausalordnung, verschiebt zwei andere alte Ereignisse und lässt einen späteren Endkontakt zu. Dann sind alle 16 Vorhersagen mit gleichförmiger Bewegung vereinbar.

**P3 bleibt auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

## Offline nachrechnen

Das ZIP entpacken und im Verzeichnis `P3_Traegeruhr_2_und_4` mit Python ab 3.10 ausführen.

```sh
python3 -B verify.py
```

Der Prüfer verwendet die Python-Standardbibliothek. Er berechnet die Ablesungen, den Vergleich und die Validierung neu und vergleicht die Ergebnisse bytegenau. Die Gegenrechnung umfasst 210 Empfangszellen, 256 Vergleiche an den Rundungsgrenzen und 6 496 Paarprüfungen für die lange Bahn.

## Vorarbeiten

[Sondenbeschleunigung und Trägeruhr](../p3_sondenbeschleunigung_v0_1/README.md) · [Zeitstandard und geometrische Länge](../p3_zeitstandard_und_laenge_v0_1/README.md) · [Ungleiche Takte](../p3_ungleiche_takte_v0_1/README.md) · [Staubkollaps-Übersicht](../README.md)
