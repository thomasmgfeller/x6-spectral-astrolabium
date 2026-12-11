# P3 · Sondenbeschleunigung und Trägeruhr auf N25 und N26

Welche Bewegung der Sonde ab Ereignis 22 ist mit den nativen Uhren vereinbar? Auf der früheren N25-Geometrie kann eine beschleunigte Bahn die Zeitanteile treffen. Die diskreten Gleichungen bestimmen diese Bewegung nicht eindeutig. Zwei weitere flache Geometrien erhalten die Kausalordnung und die drei bisherigen Anzeigen der Trägeruhr. Auf beiden sind gleichförmige Sondenbahnen möglich.

- [Interaktiven Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_sondenbeschleunigung_v0_1/CST_DUST_P3_Sondenbeschleunigung.html)
- [Reproduktionspaket mit Originalquellen und Ergebnissen](CST_DUST_P3_Sondenbeschleunigung_Pruefpaket.zip)
- [SHA-256-Prüfsummen](SHA256SUMS)

## Messvorschlag und Grenzen

Die frühere Karte sagt für die Ereignisse 2, 4 und 10 die Anzeigen 246, 515 und 1024 voraus. Unter diesen Bedingungen muss der erste Eigenzeitanteil einer gleichförmigen Sonde im geprüften Zeitfenster grösser als 34,4473 % sein. Die 16 nativen N25-Fälle erreichen höchstens 33,1343 %. Für die Ereignisse 2 und 4 fehlen unabhängige Messungen.

Die Untersuchung umfasst 32 Zustandsboxen auf N25 und N26. Bei festen Kontaktuhren und den beiden Dichtegleichungen scheitern alle 5 792 geprüften Kettenklassen in der ersten Lücke ab 22. Die Dichtegleichungen sind zusätzliche Annahmen für die Sonden mit festem Nullgewicht.

**P3 bleibt auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

## Offline nachrechnen

Das ZIP entpacken und im Verzeichnis `P3_Sondenbeschleunigung` mit Python ab 3.10 ausführen.

```sh
python3 -B verify.py
```

Der Prüfer verwendet die Python-Standardbibliothek und vergleicht Messprotokoll und Validierung nach der Neuberechnung bytegenau mit den archivierten Ergebnissen. Die getrennte numerische Suche nach den beiden Gegenbeispielen ist optional und im Paket dokumentiert.

## Vorarbeiten

[Zeitstandard und geometrische Länge](../p3_zeitstandard_und_laenge_v0_1/README.md) · [Ungleiche Takte](../p3_ungleiche_takte_v0_1/README.md) · [Staubkollaps-Übersicht](../README.md)
