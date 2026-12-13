# CST-DUST · Einbettung und Radius der stationären N23-Sonde

Auf beiden stationären Lösungszweigen aus PR 422 lässt sich die vollständige Ordnung in einer flachen Raumzeit mit drei Raumdimensionen realisieren. In jeder Realisierung kann die Sonde 22 zur eigenen stationären Uhr auf der geraden Bahn von 17 nach 21 liegen. Dasselbe gelingt in einer alternativen Realisierung auf der Bahn von 20 nach 21. Bei unbekanntem Zentrum lassen die geprüften Innen- und Aussensignale in einem konkreten Gegenbeispiel beliebig grosse Kugelradien zu.

## Was die Rechnung entscheidet

| Prüfung | Ergebnis |
|---|---|
| Kausalordnung je Präparation | Alle 253 ungeordneten Paare entschieden. 161 zeitartige Paare haben die richtige Orientierung, 92 sind raumartig. Zehn getrennte Einbettungsprüfungen. |
| Ein gemeinsamer Satz von Ortsabständen | Zwei Dreiecksungleichungen verlangen für den relativen Uhrmassstab gleichzeitig k < 0,944 und k > 0,975. Der Widerspruch gilt für den geprüften Kegelansatz in jeder räumlichen Metrik. |
| Alte Kragenorte je Präparation | Drei alte Randorte zusammen führen bei normierter Einheitsgeschwindigkeit zum Widerspruch. Gibt man nur Randort 10 frei, lassen sich die sieben anderen halten. Innere Ortskoordinaten sind dabei frei. |
| Frühe Abtastung | Die alte Verzögerung 7/1024 liegt vor dem Fenster. Mit 3/32 liegen beide Abtastungen im Fenster und jeweils vor Ereignis 22. Ein gemeinsamer Offset verfehlt mindestens eine der stationären Sondenzeiten um mehr als 0,005786 normierte Zeiteinheiten. |
| Unbekanntes Zentrum | Ein explizites Beispiel je Präparation und Bahnauswahl hält für alle Halbuhr-Radien R ≥ 10 sämtliche 23 Ereignisbits fest. Ab R = 1024 bleiben zusätzlich alle unten bezeichneten Abtastungen gleich. |
| Empfindlichkeit von Ereignis 22 | In einem zweiten Beispiel haben alle 22 alten Ereignisse für R ≥ 5 identische Seiten. Die Sonde liegt bei R = 5 aussen und bei R = 6 innen. |
| Zusätzlich vorgegebenes Zentrum | Bei festgelegten Einbettungskoordinaten und Zentrum (0,0,−10) schliessen zwei alte Marken den Radius in (9,99999; 10,00068) ein. Selbst bei einem euklidischen Zentrumsfehler ≤ 0,45 beträgt die garantierte relative Fehlerschranke für den angegebenen Schätzer weniger als 4,51 %. |

Alle Orts- und Radiuswerte sind Modellgrössen. Die Resultate umfassen die archivierten stationären Uhrenintervalle für das gesamte gemeinsame Koeffizientenrechteck um (100, −89/8) mit Halbbreite 10⁻⁷. Die gemeinsame Basis ist die Ordnung 216141/229383/0/+ erweitert um Ereignis 22. Der vorangehende Test sichert die Existenz der beiden stationären Lösungszweige. Die schwere und die leichte Präparation bezeichnen die Archivfälle. Eine unabhängige positive Masseneichung und ein physisch abgeleiteter Arealradius sind offen. Acht physische Pilotradien und 60 physische P3-Prüfpunkte stehen auf `NOT_RUN`.

## Welche Daten beim Radiusvergleich festliegen

Innerhalb jeder Kugelfamilie bleiben die beschrifteten Orte, stationären Uhren und Gewichte bei Variation von R gleich. Vorausgesetzt sind flache Kegel, geradlinige Abtastpfade und der vorgegebene Radiusverlauf R(t) = R − (t−1/2)/8. Die unbekannte Kugelmitte darf zwischen Radius-Hypothesen wechseln. Das Gegenbeispiel gibt ausdrücklich ein ideales Innen-/Aussenbit am Sondenort mit. Im stationären Modell ist das Sondengewicht null. Eine unabhängige Messvorschrift für dieses Bit fehlt.

Das Prüfregister enthält für beide möglichen Sondenbahnen die vollständigen Bitvektoren auf den fünf Schnitten t = 30/64 bis 34/64 in Schritten von 1/64 sowie im gesamten relativen Abtastband 5/16 ≤ u ≤ 3/8. Es prüft sowohl die 32 direkten Links der alten Ordnung als auch die 35 der erweiterten Ordnung, jeweils nur für den vom Schnitt tatsächlich getroffenen Teil. Hinzu kommen die beiden Startproben, drei über Ereignis 11 verlängerte Bahnen im gesamten frühen Fenster und die Trennung der normierten Radien der 19 positiven Gewichte. Die Bitvektoren dürfen sich zwischen verschiedenen Schnitten, Präparationen und Bahnauswahlen unterscheiden. Bewertet wird, ob sie sich bei einer Änderung des Radius innerhalb derselben Realisierung ändern.

Die Koordinaten wurden numerisch gesucht und auf neun Nachkommastellen festgelegt. Ihre Zertifizierung verwendet exakte rationale Intervallarithmetik. Für die Bahntests wird der Ort von 22 aus seinen beiden Endpunkten und der jeweiligen stationären Uhr berechnet. In der Kontrolle mit sieben festen Randorten wird keine Ausrichtung der Sonde auf eine dieser Bahnen verlangt. Die Zentrumsgenauigkeit 0,45 ist eine gewählte Bedingung des Kalibrierversuchs.

## Reproduktion

Das Archiv entpacken und aus seinem Hauptverzeichnis mit Python ab 3.10 ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py
```

Der Prüfer kontrolliert das archivierte Manifest aus PR 422, rechnet den Vorgänger offline nach und vergleicht das neu berechnete Ergebnisregister byteweise mit `Ergebnisse.json`. `Herleitung.md` enthält die Beweise. `eingaben/Ortszeugen.json` enthält die räumlichen Koordinaten. `Herkunft.json` dokumentiert Referenzstand und Suchmethode. Die vollständige Prüfung benötigt nur die Python-Standardbibliothek.

Referenzstand auf GitHub, [PR 422](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/422) und [eingebundene Fassung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/17becb70814aceb0e130da5c78478de38e49d5a4/research/rax_cqg/dust_collapse/n23_stationaere_sonde_mit_zwei_links_v0_1).
