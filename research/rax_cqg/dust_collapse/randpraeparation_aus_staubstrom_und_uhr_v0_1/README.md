# CST-DUST · Randpräparation aus Staubstrom und Uhr

Auf sechs endlichen Staubballordnungen wurde geprüft, ob ein vorab festgelegter Skalarfeldwert bei beiden späteren Empfängeranschlüssen erreichbar ist. Die untersuchte Steuerung verwendet einen idealen Umsetzer vom frühen Staubstrom in ein Skalarfeldsignal. Für jede der drei früheren Ordnungen genügen Stellkräfte an 18 staubbesetzten Ereignissen bei allen sieben getesteten Massenparametern. Ihre physikalische Erzeugung bleibt offen.

Im rückblickenden Übertragungstest wurden die Stellbefehle aus lokalen Uhr-, Gewichts- und Stromwerten gewählt. Die Angaben gelten jeweils für alle sieben Parameter.

| Eichserie → zurückgehaltene Serie | Erfolgreich am Nennwert | Garantiert bei Fehler bis 1/1024 je normiertem Messwert |
| --- | --- | --- |
| 21 → 20 | 4 von 4 Präparationen | 4 von 4 |
| 20 → 21 | 1 von 4 Präparationen | 0 von 4 |

P3 bleibt auf **HOLD**. Die acht Pilotradien und die 60 Prüfpunkte stehen auf **NOT_RUN**.

[Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/randpraeparation_aus_staubstrom_und_uhr_v0_1/CST_DUST_Randpraeparation_aus_Staubstrom_und_Uhr.html) · [Exaktes Randregister](Randregister.json) · [Offline-Prüfpaket](../packages/CST_DUST_Randpraeparation_aus_Staubstrom_und_Uhr_Pruefpaket.zip) · [Vorausgehende Verklebungsprüfung](../staubball_empfang_und_haltekraefte_v0_1/05_verklebung/)

## Reproduzieren

Im entpackten Paket oder in diesem Verzeichnis mit Python 3.12 und SymPy 1.14 ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py
```

Das Programm berechnet das Randregister erneut und vergleicht es bytegenau mit der archivierten Fassung. Die Quellen, Prüfpläne und rationalen Lösungs- und Widerspruchszeugnisse sind enthalten.
