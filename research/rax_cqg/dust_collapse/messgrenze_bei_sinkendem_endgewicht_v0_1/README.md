# CST-DUST · Messgrenze bei sinkendem Endgewicht

Wie genau müssen die 18 Stellplätze den frühen Staubstrom und die übrigen normierten Grössen messen, um den skalaren Randwert 1 an beiden Empfängeranschlüssen zu garantieren? Zwei zusätzliche Serien mit je vier stationären Präparationen prüfen den bereits festgelegten Richtungsleser. Das Endgewicht beträgt in Serie *p* jeweils 2<sup>−p</sup>.

| Katalog bis Serie | Präparationen | Garantiert bei absolutem Fehler bis | Gemeinsame Garantie unmöglich ab |
| --- | ---: | ---: | ---: |
| 25 | 26 | 0,000493233071958 | 0,000493233077236 |
| 26 | 30 | 0,000246625510970 | 0,000246625516247 |
| 27 | 34 | 0,000123314997767 | 0,000123315003045 |

Alle Angaben gelten für sieben Modellparameter, zwei Empfängeranschlüsse und einen unabhängigen Fehler je normierter Meldung. Die rechte Schranke ist nach oben gerundet. Zwischen den Schranken liegt jeweils ein Intervall von weniger als 5,28 · 10<sup>−12</sup>.

Auf dem stationären Zweig N26-heavy nähern sich alle lokalen Messwerte denen von N23-heavy, wenn das positive Endgewicht gegen null geht. Ein rationales Kontraktionszertifikat verbindet die separat geprüfte Serie 27 mit diesem Grenzpunkt. Für jede feste positive Fehlertoleranz gibt es daher zwei zulässige Präparationen, die denselben Messvektor liefern können und unvereinbare Stellbefehle benötigen.

**P3 steht auf HOLD.** Die intrinsische Fläche derselben mitbewegten Stauboberfläche ist weiterhin offen. Die acht Pilotradien und 60 P3-Prüfpunkte stehen auf `NOT_RUN`.

[Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/messgrenze_bei_sinkendem_endgewicht_v0_1/CST_DUST_Messgrenze_bei_sinkendem_Endgewicht.html) · [Grenzregister](Grenzregister.json.gz) · [Offline-Prüfpaket](../packages/CST_DUST_Messgrenze_bei_sinkendem_Endgewicht_Pruefpaket.zip) · [Ausgangsstudie](../transfer_und_messaufloesung_v0_1/)

## Reproduktion

Im entpackten Prüfpaket oder in diesem Verzeichnis ausführen. Geprüft mit Python 3.12, SymPy 1.14 und mpmath 1.3.

```sh
python3 -B pruefen_grenze.py
```

Der Lauf prüft die SHA-256-Summen, berechnet die stationären Präparationen, Schranken und Gleichungszeugnisse neu und vergleicht das vollständige Register mit der archivierten Fassung. [Prüfplan für die neuen Serien](Pruefplan.json) · [Anschliessender Prüfplan für den Grenzfall](Nullgrenzplan.json)
