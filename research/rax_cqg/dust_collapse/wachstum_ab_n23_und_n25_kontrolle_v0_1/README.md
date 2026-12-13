# CST-DUST · Wachstum ab N23 und Kontrolle an N25

Kann ein sechselementiges Anfangsideal die spätere Staubordnung N23, N25 oder N26 auswählen? Die drei frühen Codes 1, 2 und 0 sind an den Stellplätzen lesbar. Ab demselben N23-Stamm geben die untersuchten klassischen Wachstumsregeln von Rideout und Sorkin jedem der drei Endtypen für alle Codes dasselbe Gewicht. Die aus N26 vorab abgeleitete N25-Vorhersage stimmt in allen 190 strikten Relationen mit dem Archiv überein. N25 war aus früheren Projektarbeiten bekannt.

| Endtyp hinter dem Frühideal | Absolute Wahrscheinlichkeit im Referenzversuch |
| --- | --- |
| N23 | 1/4 |
| N25 | 1/33 554 432 |
| N26 | 1/1 099 511 627 776 |

Für diese Zahlen gilt transitive Perkolation mit p = 1/2. Das Beobachtungsende wird vorab gleichwahrscheinlich nach null, einer, zwei oder drei Geburten gewählt. Die übrigen Endtypen zählen zur Restwahrscheinlichkeit. Bei gleich wahrscheinlichem Beobachtungsende nach zwei und drei Geburten und positivem Gewicht von N25 liegt das Verhältnis N26/N25 für die gesamte geprüfte Kopplungsfamilie strikt unter 14/103 385. Diese Schranke lässt sich beliebig gut annähern. Eine separate Geburt mit genau zwei kettenförmig verbundenen Vorfahren im Frühideal unterscheidet die Codes im Verhältnis 1 : 2 : 3.

**P3 steht auf HOLD.** Acht Pilotradien und 60 P3-Prüfpunkte stehen auf `NOT_RUN`.

[Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/wachstum_ab_n23_und_n25_kontrolle_v0_1/CST_DUST_Wachstum_ab_N23_und_N25_Kontrolle.html) · [Offline-Prüfpaket](../packages/CST_DUST_Wachstum_ab_N23_und_N25_Kontrolle_Pruefpaket.zip) · [Vorstudie zu Anfangscode und Fortsetzung](../anfangscode_und_spaetere_staubordnung_v0_1/)

## Reproduktion

Im entpackten ZIP oder in diesem Verzeichnis mit Python ab 3.10 ausführen. Die Standardbibliothek genügt.

```sh
python3 -B pruefen.py
python3 -B verhaeltnis.py
```

[Prüfplan](Pruefplan.txt) · [Festgelegte Vorhersage](Vorhersage.json) · [Wachstumsregister](Pruefregister.json) · [Quotientenregister](Quotientenregister.json) · [Eingabedaten](daten/)
