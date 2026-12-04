# CST-DUST · Anfangscode und spätere Staubordnung

Welchen Zusammenhang hat der früh lesbare Modulo-3-Code mit der Fortsetzung als N23, N25 oder N26? Die Studie kombiniert drei sechselementige Anfangsideale mit jeder der drei archivierten Staubordnungen. Alle 18 Stellplätze können den Code lesen. Die vierdimensionale Intervallwirkung zerfällt auf diesen neun Fällen in getrennte Beiträge von Anfang und Fortsetzung.

| Annahme im stationären Skalarfeldtest | Ergebnis bei beiden Empfängeranschlüssen |
| --- | --- |
| Anfangsideal und Fortsetzung bekannt | 63 von 63 Einzeltests erreichen den Randwert 1 |
| Derselbe Code muss alle drei möglichen Fortsetzungen steuern | 0 von 21 gemeinsamen Tests erfolgreich, selbst mit 18 informierten Orten |
| Eine von sechs bijektiven Zuordnungen ist extern festgelegt | Mindestens 10 von 18 informierte Orte, sowohl bei anpassbarer Quelle und Haltekraft als auch bei ausschliesslich anpassbarer Quelle. In beiden Fällen genügen dieselben 33 Zehnergruppen. |

Die Mindestzahl gilt für eine gemeinsame Gruppe über alle sieben getesteten Parameterwerte. Die übrigen acht Orte dürfen codeunabhängige Befehle ausführen. Unter der zusätzlichen Auswahlregel der kleinsten erwarteten Wirkung bei unabhängiger Ausdünnung erreicht N25 bei keiner gemeinsamen Beibehaltungswahrscheinlichkeit zwischen null (exklusiv) und eins das Minimum.

**P3 steht auf HOLD.** Acht Pilotradien und 60 Prüfpunkte stehen auf `NOT_RUN`.

[Prüfbericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/anfangscode_und_spaetere_staubordnung_v0_1/CST_DUST_Anfangscode_und_spaetere_Staubordnung.html) · [Offline-Prüfpaket](../packages/CST_DUST_Anfangscode_und_spaetere_Staubordnung_Pruefpaket.zip) · [Vorstudie zur Anfangsvalenz](../modulo_3_anfangsvalenz_v0_1/)

## Reproduktion

Im entpackten Paket oder in diesem Verzeichnis mit Python 3.12, SymPy 1.14 und mpmath 1.3 ausführen.

```sh
python3 -B ankopplung_pruefen.py
python3 -B zusatzpruefung.py
python3 -B skalenvergleich.py
```

[Hauptregister](Pruefregister.json.gz) · [Zuordnungen und Erwartungspolynome](Ergaenzungsregister.json.gz) · [Exakte Skalenübergänge](Skalenregister.json)
