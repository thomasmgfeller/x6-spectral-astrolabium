# CST-DUST · Kausale Information für die Randsteuerung

Bei hinreichend kleinem positivem Staub-Endgewicht können die drei Grundordnungen N23, N25 und N26 an allen 18 alten Stellplätzen denselben Messvektor liefern. Ein gemeinsames zusätzliches Bit lässt mindestens zwei Grundordnungen mit unvereinbaren Befehlen zusammenfallen. Die neuen positiven Staubereignisse sind anhand ihrer eigenen Vorgänger erkennbar. Von ihnen führt kein Kausalweg zu den alten Stellplätzen oder zum skalaren Empfänger.

Die positive Kontrolle setzt einen von drei unterscheidbaren Präparationswerten von aussen und überträgt ihn fehlerfrei auf den vorhandenen Kausalwegen. Die folgenden Mindestzahlen gelten für alle sieben geprüften Modellparameter und beide Empfängeranschlüsse.

| Wie der Präparationswert verwendet wird | Mindestzahl informierter alter Stellplätze für N23, N25 und N26 |
| --- | --- |
| Vorbereitungsquelle und spätere Haltekraft dürfen reagieren | 8 von 18 |
| Nur die Vorbereitungsquelle darf reagieren | 9 von 18 |
| Nur die spätere Haltekraft darf reagieren | Kein Erfolg bei einem der 23 geprüften Signalursprünge |

Woher der frühe Wert physikalisch stammen könnte, bleibt offen. **P3 steht auf HOLD**. Die acht Pilotradien und 60 P3-Prüfpunkte stehen auf `NOT_RUN`.

[Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kausale_information_randsteuerung_v0_1/CST_DUST_Kausale_Information_fuer_die_Randsteuerung.html) · [Offline-Prüfpaket](../packages/CST_DUST_Kausale_Information_fuer_die_Randsteuerung_Pruefpaket.zip) · [Vorgängerstudie zur Messgrenze](../messgrenze_bei_sinkendem_endgewicht_v0_1/)

## Reproduktion

Im entpackten ZIP oder in diesem Verzeichnis mit Python 3.12, SymPy 1.14 und mpmath 1.3 ausführen.

```sh
python3 -B wiederholen.py
```

Der Lauf prüft die SHA-256-Summen und berechnet alle drei Register aus den archivierten Eingaben erneut. Das Kanalregister enthält die Gleichungszeugnisse, das Ortsregister die minimalen Adressatenmengen und das Zweigregister die rationalen Intervalle für die vier stationären Lösungszweige.

[Kanalregister](Kanalregister.json.gz) · [Registerorte](Registerorte.json.gz) · [Zweigregister](Zweigregister.json.gz)
