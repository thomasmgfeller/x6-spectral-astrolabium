# P3-Zweipunktauslese am Fallpaar aus Eichung und Transfer

Auf der veröffentlichten marginal gebundenen LTB-Referenzhistorie trennen zwei Umfangsradiusanzeigen einer Aussenstation die beiden Massen. Die Eichung stammt allein aus dem 16-Schalen-Eichfall. Beim 32-Schalen-Transfer liegt das gesamte Verhältnisintervall zur räumlich getrennten Referenzstation bei [0,98861; 1,01154] und damit im ±2-%-Band.

Bei gleichförmiger Bewegung in flacher Raumzeit liefert der Zweipunktleser eine scheinbare Masse von rund 0,496 L. Die Übertragung setzt die im Referenzmodell vorgegebene Stationsbahn voraus. Die native CST-Masseneichung bleibt offen. P3 bleibt auf HOLD.

- [Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_fallpaar_zweipunktauslese_v0_1/CST_DUST_P3_Fallpaar_Zweipunktauslese.html)
- [Reproduktionspaket mit Rohdaten, Leser und Messprotokoll](CST_DUST_P3_Fallpaar_Zweipunktauslese_Pruefpaket.zip)
- [SHA-256-Prüfsummen](SHA256SUMS)
- [Veröffentlichte Referenzhistorie](../p3_gemeinsame_massenhistorie_v0_1/README.md)

## Offline nachrechnen

Das ZIP entpacken und im entpackten Verzeichnis mit Python 3.10 oder neuer ausführen. Die Nachrechnung benötigt nur die Standardbibliothek. Das Originalarchiv bleibt als ZIP neben dem Leser liegen.

```sh
python3 -B pruefen.py > Nachrechnung.json
cmp Nachrechnung.json Messprotokoll.json
```

Der Vergleich bestätigt die bytegenaue Reproduktion des gespeicherten Messprotokolls.
