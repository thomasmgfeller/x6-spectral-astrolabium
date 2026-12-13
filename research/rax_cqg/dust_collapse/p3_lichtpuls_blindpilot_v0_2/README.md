# P3 v0.2 · Verblindete Massenrekonstruktion aus einem Lichtpuls

Im klassischen LTB-Modell erfüllten alle 32 frischen Transferprofile das vorab festgelegte ±2-%-Band. Der Pulsleser erhielt pro Profil nur einen Empfangstakt bei einer Taktweite von 1/32768. Die grösste relative Massenabweichung betrug 0,853 %. Die getrennten Eich- und Vakuumkontrollen bestanden. Für eine native CST-Freigabe muss die diskrete Dynamik das Empfangsereignis selbst erzeugen. P3 bleibt auf HOLD.

- [Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_lichtpuls_blindpilot_v0_2/CST_DUST_P3_v02_Blindpilot.html)
- [Messprotokoll mit den Einzelwerten (JSON)](CST_DUST_P3_v02_Blindpilot_Messprotokoll.json)
- [Reproduktionspaket herunterladen (ZIP)](CST_DUST_P3_v02_Blindpilot_Reproduktion.zip)
- [SHA-256-Prüfsummen der drei Dateien](SHA256SUMS)

## Offline reproduzieren

Das Paket entpacken und unter Linux mit Python ab 3.10, einem C-Compiler mit Linux-Headern und seccomp-Unterstützung im entpackten Verzeichnis ausführen.

```sh
python3 -B verify.py
```

Der Lauf wiederholt die geöffnete Originalziehung. Er prüft die festgeschriebenen Prognosen und die Gegenkontrollen auf beiden Materialauflösungen. Die Staubladung Q war für den Pulsleser gesperrt. [Lichtpulsversuch v0.1](../p3_lichtpulsversuch_v0_1/README.md) · [Gemeinsame Referenzhistorie](../p3_gemeinsame_massenhistorie_v0_1/README.md)
