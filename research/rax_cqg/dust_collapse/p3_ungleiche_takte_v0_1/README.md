# P3 · Ungleiche Takte auf N25 und N26

Auf N25 und N26 lassen sich in jeder der 32 archivierten Zustandsboxen zwei getrennte Messreihen mit ungleichen Schritten der Rohuhr konstruieren. Die relativen Zwischenzeiten trennen die archivierten leichten und schweren Zweige. Die Auswahl der Anschlüsse erfolgte nach Einsicht in die Daten.

- [Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_ungleiche_takte_v0_1/CST_DUST_P3_Ungleiche_Takte.html)
- [Reproduktionspaket mit Originalquellen, Programmen und Ergebnissen](CST_DUST_P3_Ungleiche_Takte_Pruefpaket.zip)
- [SHA-256-Prüfsummen](SHA256SUMS)

## Reichweite der Ergebnisse

Für 3 614 496 Kombinationen aus Zustandsbox, Startstelle und Anbindung schliessen zwei getrennte Rechnungen gleiche Rohuhrschritte aus. Dieser Ausschluss setzt die zusätzliche freie Dichtegleichung an beiden neuen Ereignissen voraus. Bei festem Nullgewicht allein bleiben die neuen Uhren frei.

Im klassischen LTB-Referenzmodell trennt eine dritte Radiusmessung den Transfer von einer gleichförmigen Bewegung mit identischen Endanzeigen. Für das untersuchte Fallpaar und die gewählte Eingrenzung der Oberfläche ist der Transferradius zur Modellzeit 1 L ab 34 Schalen sicher kleiner als der Eichradius.

**Die unabhängige physikalische Eichung der nativen Uhren, Massen und Flächen bleibt offen. P3 bleibt auf HOLD. Die acht Pilotradien und 60 Prüfpunkte stehen auf NOT_RUN.**

## Offline nachrechnen

Das ZIP entpacken und im Verzeichnis `P3_Ungleiche_Takte` mit Python ab 3.10 ausführen.

```sh
python3 -B verify.py
```

Der Prüfer kontrolliert die Prüfsummen vor und nach der Rechnung und vergleicht sechs neu berechnete JSON-Dateien bytegenau mit den gespeicherten Ergebnissen. Er verwendet die Python-Standardbibliothek und arbeitet offline. Beide eingebetteten Originalarchive bleiben gepackt.

## Vorgängerstudien

[Zweipunktauslese am Fallpaar](../p3_fallpaar_zweipunktauslese_v0_1/README.md) · [Native Massenreferenz](../p3_native_massenreferenz_v0_1/README.md) · [Gemeinsame Referenzhistorie](../p3_gemeinsame_massenhistorie_v0_1/README.md) · [Staubkollaps-Übersicht](../README.md)
