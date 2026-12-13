# P3 · Staubtransport und Trägerzeit auf N25

Kann die Sonde den optimalen Staubstrom tragen? Im flachen N25-Modell dauert der Weg über die Ereignisse 22, 27 und 28 bis zum Empfangspunkt R höchstens 925,624 Takte. Auf der Trägerbahn vergehen schon bis Ereignis 10 mindestens 1 023 Takte. In allen 16 untersuchten Fällen scheidet der Sondenweg deshalb als optimaler Transportweg aus, sofern die Wirkung dieselben Eigenzeiten bewertet wie die geeichte Trägeruhr.

- [Interaktiven Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_transport_und_traegerzeit_v0_1/CST_DUST_P3_Transport_und_Traegerzeit.html)
- [Reproduktionspaket mit Originalquellen und Ergebnissen](CST_DUST_P3_Transport_und_Traegerzeit_Pruefpaket.zip)
- [SHA-256-Prüfsummen](SHA256SUMS)

## Aussagekraft und Grenzen

Die Rechnung verwendet simulierte Lichtsignale. Sie setzt keine Obergrenze für die Sondenbeschleunigung voraus. Die Sonde kann als passive Uhr alle 16 nativen Vorhersagen erfüllen. Ob der physikalische Staubstrom der geprüften Wirkung folgt und wie die Uhr an ihn gekoppelt ist, bleibt offen.

Eine unabhängige Anzeige bei Ereignis 7 könnte die Zeitzuordnung prüfen. Bei höchstens einem Takt Fehler je Differenz würde ein Wert bis einschliesslich 883 Takte seit dem Start alle 16 untersuchten affinen Rohuhrmodelle für den Abschnitt von 7 bis R ausschliessen. Diese Ablesung steht noch aus.

**P3 bleibt auf HOLD. Acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

## Offline nachrechnen

Das ZIP entpacken und im Verzeichnis `P3_Transport_und_Traegerzeit` mit Python ab 3.10 ausführen.

```sh
python3 -B verify.py
```

Der Prüfer verwendet die Python-Standardbibliothek. Er berechnet fünf JSON-Dateien neu und vergleicht sie bytegenau. Er prüft 53 Wege auf 55 Links, 128 Eckfälle der Linkdauern, 256 Kombinationen der Rundungsgrenzen und 24 Kombinationen aus Zusatzstation und Auflösung.

Der Aufruf `python3 -B empfang.py < Beispiel.json` wiederholt den Lichttest mit den archivierten Anzeigen der Stationen O und +x.

## Vorarbeiten

[Drei Lichtsignale und die Fortsetzung der Trägeruhr](../p3_empfang_und_traegerfortsetzung_v0_1/README.md) · [Trägeruhr bei 2 und 4](../p3_traegeruhr_2_und_4_v0_1/README.md) · [Sondenbeschleunigung und Trägeruhr](../p3_sondenbeschleunigung_v0_1/README.md) · [Zeitstandard und geometrische Länge](../p3_zeitstandard_und_laenge_v0_1/README.md) · [Ungleiche Takte](../p3_ungleiche_takte_v0_1/README.md) · [Staubkollaps-Übersicht](../README.md)
