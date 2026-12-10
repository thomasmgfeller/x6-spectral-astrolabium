# P3-Lichtpulsversuch auf derselben Historie wie die Staubladung

Bei Emission zur Bordzeit 1/4 erreicht der Impuls in keiner der sechs untersuchten Referenzhistorien die Empfängerlinie bis zur Bordzeit 1. Ein früher Kontrollpuls bei Bordzeit 0 wird in allen sechs Historien bei 7/8 registriert. Die Staubladungen von Eichung und Transfer sind unterscheidbar. Für einen Vergleich der nativen Ankunftszeiten fehlen in beiden Präparationen die Empfangsereignisse. P3 bleibt auf HOLD.

- [Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_lichtpulsversuch_v0_1/CST_DUST_P3_Lichtpulsversuch.html)
- [Messprotokoll mit allen Impulsantworten (JSON)](CST_DUST_P3_Lichtpulsversuch_Messprotokoll.json)
- [Offline-Reproduktionspaket (ZIP)](CST_DUST_P3_Lichtpulsversuch_Reproduktion.zip)
- [SHA-256-Prüfsummen der drei Dateien](SHA256SUMS)

## Reproduktion

Das ZIP entpacken und im entpackten Verzeichnis mit Python ab 3.10 ausführen.

```sh
python3 -B verify.py
```

Der Prüfer vergleicht die archivierten Prüfsummen und berechnet das vollständige Messprotokoll neu. Die klassischen Prognosen 3081 und 3087 dienen als Vergleichswerte. [Gemeinsame Referenzhistorie](../p3_gemeinsame_massenhistorie_v0_1/README.md) · [Vorarbeit zur nativen Massenreferenz](../p3_native_massenreferenz_v0_1/README.md)
