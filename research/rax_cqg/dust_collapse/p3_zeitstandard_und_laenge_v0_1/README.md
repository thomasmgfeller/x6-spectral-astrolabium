# P3 · Zeitstandard und geometrische Länge auf N25 und N26

Auf der früheren N25-Modellgeometrie kann eine gleichförmig bewegte Sonde ab Ereignis 22 den mittleren Kontakt erst nach mehr als 70 % ihrer Gesamteigenzeit erreichen. Die native Rohuhr setzt ihn in den 16 N25-Zustandsboxen spätestens bei 33,14 % an. Der Bericht leitet die Schranke aus den Kausalbeziehungen und drei früheren Modellpunkten her.

- [Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_zeitstandard_und_laenge_v0_1/CST_DUST_P3_Zeitstandard_und_Laenge.html)
- [Reproduktionspaket mit Originalquellen, Programmen und Ergebnissen](CST_DUST_P3_Zeitstandard_und_Laenge_Pruefpaket.zip)
- [SHA-256-Prüfsummen](SHA256SUMS)

## Reichweite der Ergebnisse

Der Vergleich ergänzt die 25 vorhandenen Ereignisse um vier Kontakte. Auf derselben erweiterten Karte ergeben die simulierten Empfangszeiten für den raumartigen Abstand der beiden mittleren Kontakte 1,34858 bis 1,35123 L. Eine zweite Anordnung erhält alle 406 Paarrelationen und liefert ein davon getrenntes Längenintervall.

N26 dient als separate Modellkontrolle mit 435 geprüften Paaren. Dort hängt der Ausschluss für die Reihe ab 22 vom gewählten Beobachtungsfenster ab. Die 32 Zustandsboxen teilen sich zwei Hauptgeometrien.

**Unabhängig aufgezeichnete Kontaktzeiten und eine physikalische Längeneichung auf den ursprünglichen CST-Historien fehlen. P3 bleibt auf HOLD. Die acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

## Offline nachrechnen

Das ZIP entpacken und im Verzeichnis `P3_Zeitstandard_und_Laenge` mit Python ab 3.10 ausführen.

```sh
python3 -B verify.py
```

Der Prüfer kontrolliert die Prüfsummen vor und nach der Rechnung und vergleicht das neu berechnete Messprotokoll und die Validierung bytegenau mit den gespeicherten Ergebnissen. Er verwendet die Python-Standardbibliothek und arbeitet offline. Das enthaltene Originalarchiv der Vorstudie bleibt gepackt.

## Vorgängerstudien

[Ungleiche Takte auf N25 und N26](../p3_ungleiche_takte_v0_1/README.md) · [Weltlinien und Referenzuhren](../n25_n26_weltlinien_und_referenzuhren_v0_1/README.md) · [Staubkollaps-Übersicht](../README.md)
