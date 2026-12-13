# Staubladung und Gravitationsmasse am selben Zustand

Auf einer zurückgehaltenen Einstein-Staub-Historie mit 32 Materialschalen ergibt die geeichte Staubladung eine Masse von 0,67408 bis 0,67786. Zwei frei fallende Aussensonden liefern die unabhängige geometrische Referenz von 0,67286 bis 0,67909 in denselben Modelleinheiten. Das vollständige Verhältnis liegt auf beiden Auflösungen im vorab festgelegten ±2-%-Band. Die Herleitung des Massenkanals aus der nativen CST-Wirkung bleibt offen. P3 bleibt auf HOLD.

[Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_gemeinsame_massenhistorie_v0_1/CST_DUST_P3_Gemeinsame_Massenhistorie.html) · [Vollständigen Testzustand ansehen](CST_DUST_P3_Transfer_32_Historie.json) · [Reproduktionspaket herunterladen](CST_DUST_P3_Gemeinsame_Massenhistorie_Reproduktion.zip) · [SHA-256-Prüfsummen](SHA256SUMS)

## Offline nachrechnen

Das Paket enthält sechs Zustände, die lokale Vorabfestlegung, das Eichsiegel, die Rohdaten beider Kanäle und eine getrennte Gegenrechnung. Nach dem Entpacken im Ordner `P3_Gemeinsame_Historie` ausführen.

```sh
python3 -B verify.py
```

Die einzelne JSON-Datei entspricht bytegenau dem Eintrag `historien/Transfer_32.json` im ZIP. Darin sind 405 Ereignisse und 536 gerichtete Kanten gespeichert. [Vorangegangene N25-Massenprüfung](../n25_n26_weltlinien_und_referenzuhren_v0_1/README.md)
