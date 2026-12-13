# Die 58 offenen N28-Ketten und ihre gemeinsamen Uhrbilanzen

CST-DUST · 2. Dezember 2026. Alle 58 gemischten Ketten aus dem offenen Register von PR #439 sind ausgeschlossen. Damit tragen bei den archivierten Randintervallen und ±1/1024 zusätzlichem Spielraum der alten inneren Uhren alle 1 200 geprüften N28-Anbindungen der vier schweren N25-Ausgangsfälle einen Ausschluss. In dieser Klasse ist keine stationäre Fortsetzung möglich. Die Kette folgt vollständig auf den Empfänger b. Ihr erster neuer Ort e trägt Gewicht null, die beiden folgenden Orte c und d tragen positives Gewicht, und d ist terminal.

| Alte Zukunft des Seitenorts | N28 zuvor offen | Neu ausgeschlossen | Jetzt offen |
|---|---:|---:|---:|
| 9, 10 | 15 | 15 | 0 |
| 8, 9, 10 | 21 | 21 | 0 |
| 7, 8, 9, 10 | 22 | 22 | 0 |
| 7, 8, 9, 10, 18 | 0 | 0 | 0 |
| **Gesamt** | **58** | **58** | **0** |

Jede freie Uhr verlangt eine verschwindende Strombilanz Gᵢ. Neun ganzzahlige Kombinationen dieser Bilanzen decken alle 58 Fälle ab. Für jeden Fall ist der Beitrag der archivierten Randgewichte strikt positiv. Die freien positiven Gewichte und die zulässigen zusätzlichen Uhrabstände können ihn nur erhöhen oder gleich lassen. Im jeweiligen geprüften Bereich ist deshalb mindestens ein Betrag |Gᵢ| grösser als 0,00024 in den rohen Modelleinheiten. Die Abschätzung benutzt dieselben Gewichts- und Uhrnormierungen wie PR #439.

Eine zweite Prüfung eliminiert die unbekannten Gewichte an den positiven Endorten der Kette und verbindet ihre Dichte- und Uhrgleichungen. Sie liefert für drei der 58 Fälle einen zusätzlichen Ausschluss. Die beiden Darstellungen des Hauptnachweises und die zweite Prüfung verwenden dieselben archivierten Eingaben. Es handelt sich um eine interne Reproduktion.

**P3 steht auf HOLD.** Die acht physischen Pilotradien und die 60 P3-Prüfpunkte stehen auf `NOT_RUN`. Die 1 200 Anbindungen gehören zu dieser endlichen Modellfamilie. Für andere N25-Ursprünge, seitlich eingefügte Ereignisse, längere gemischte Netze oder andere Randpräparationen ist der Nachweis jeweils neu zu führen.

## Reproduzieren

Python ab Version 3.10 mit Standardbibliothek. Im entpackten Verzeichnis ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py --mit-vorlauf
```

Der lange Lauf wiederholt auch PR #439 und dessen Vorgänger. Der neue Prüfer baut die Relationen und Schichtkoeffizienten auf, berechnet die Uhrenintervalle und die Projektionen der drei Zeitabstände neu, überprüft alle Zeugen und vergleicht das Ergebnisregister byteweise. Das kurze Kommando ohne `--mit-vorlauf` verwendet die enthaltenen Archivregister und führt alle neuen Prüfungen aus.

[Herleitung](Herleitung.md) · [Ganzzahlige Multiplikatoren und Zuordnung](Uhrzeugen.json) · [Fallregister mit rationalen Untergrenzen](Ergebnisse.json) · [Ausgangsstand auf GitHub](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/439)
