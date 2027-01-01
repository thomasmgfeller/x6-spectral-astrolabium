# X6-QED · SW121–SW130 · Beobachtbarkeit der ersten Bitübernahme

1. Januar 2027 · [Studie DE / EN](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/x6_qed/sw121_sw130_v1_0/index.html#de) · [PDF](X6_QED_SW121_SW130.pdf) · [Offline-Prüfpaket](X6_QED_SW121_SW130_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS) · [Status](status.json)

**SW125 PASS für Satz T. SW130 HOLD für die experimentelle Vorbereitung.** Bei unveränderter Messung nach SW111 gibt es keinen rein nachgelagerten Leser, der jede erforderliche intakte Serie nutzbar hält und zugleich jedes falsch gespeicherte Eingangsbit sicher erkennt. Zusätzliche Auswertung, Speicher und Quittungen auf dieser Seite der Schnittstelle können die fehlende Information nicht erzeugen.

## SW130 · Bilanz

An START 26 kann D zur Anforderung null sein, während die Zelle nach sauberem Reset die Eins setzt. Eine echte Quittung bestätigt die Eins. Der unabhängige J-Pegelpfad tastet 16 ps später ab, die Flankenstufe erfordert 40 ps. Bei 20 ps Einbruch liegen alle zugänglichen Ausgangsereignisse in beiden Fällen gleich. Die umgekehrte Richtung gelingt an START 23. Die elektrische Belegung am Anschluss und die Wertung bleiben korrekt. Betroffen ist die Erhaltung des tatsächlichen Eingangsbits. Auf sechs gestörten Varianten der Pflichtkontrolle stimmen alle 36 000 Ergebnisse und die komplette SW16-Auswertung mit der intakten Serie überein.

Der entscheidende Schritt gegenüber [#712](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/712) ist der Wechsel vom Ergebnis eines konkreten Lesers zu einer Aussage über alle Leser mit den festgelegten Zugängen. Die Konstruktion funktioniert vor der Wahl der Auswertungsregel und erzwingt gleiche Beobachtungen auch bei adaptiven Abfragen und privaten Zufallsquellen. Das folgt aus den Modellannahmen über den beliebig fehlerhaften C-Zweig, die Wirkungslosigkeit zu kurzer Eingangswechsel auf J und den fehlenden Rückgriff auf interne Signale. Eine neue Messstelle oder physische Rückwirkung verlangt eine neue Prüfung.

| Schritt | Ergebnis und Nachweis |
|---|---|
| [SW121](Pruefplan.md) | [Vorabplan veröffentlicht](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/49d810bde297b528b798709799900a30c4ff0ae4) |
| [SW122](SW122.md) | Getrennte Kriterien für Freigabe und Rekonstruktion |
| [SW123](SW123.md) | Beweis für alle Leser der definierten Klasse |
| [SW124](SW124.md) | [Nachweise vor Entscheid](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/48a8ba915ea0188bc5148876b8df3339f3821af9), [unabhängiger Beweis](SW124_Beweis.md), [Zeitkritik](SW124_Kritik.md) |
| [SW125](SW125.md) | [PASS für den Unmöglichkeitssatz](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/8e70074d3e4c271a6d9a6c98e267276e078a12fc) |
| [SW126](SW126.md) | Zusatzinformation muss Pflichtkontrollen und verbotene Freigaben rechtzeitig trennen |
| [SW127](SW127.md) | Scharfe abstrakte Grenze für vollständige Wörter, [unabhängig geprüft](SW127_Pruefung.md) |
| [SW128](SW128.md) | Messstellen, Last und Auflösung geprüft, physische Lösung offen |
| [SW129](SW129.md) | Gegenbeispiele für versetzte Pegelprobe, trägen Melder und Rekonstruktion aus Ereigniszahlen |
| SW130 | Bilanz abgeschlossen, experimentelle Vorbereitung HOLD |

Bei unveränderten Beobachtungen sind im Modell gelieferter D-Intervalle alle 2^14 400 300 Eingangswörter möglich. Die vollständige Rekonstruktion **auch auf gestörten und gesperrten Serien** erfordert im schlimmsten Fall 14 400 300 Bit zusätzliche Information. Für ein reines Bitveto reichen abstrakt zwei Zustände, falls die zuverlässige und fristgerechte Gleichheitsprüfung bereits erfolgt ist. Weder ein einzelner Sensor noch eine bestimmte Datenrate folgt daraus. Der Zusatzabgriff mit 4 ps Versatz und der 3-ps-Melder verfehlen einen 0,5-ps-Puls. Der idealisierte Zähler mit Zeitmarken scheitert in der untersuchten Teilfamilie an der vollständigen Rekonstruktion.

Alle zehn Schritte wurden bearbeitet. SW85, SW95, SW105 und SW115 bleiben STOP. SW86–89, SW96–99, SW106–109 und SW116–119 bleiben einzeln NOT_RUN. Keine Bauteilbeschaffung, keine FPGA-Synthese oder Labormessung in diesem Block. Die Zeitgrenze von 49,75 ps bleibt an das bisherige Modell gebunden. Kein Nachweis für Hardware, Photonen oder QKD.

**Nächste Forschungsfrage.** Welche vor der Auswahl entstehende physikalische Grösse kann einen Eingangswechsel an die tatsächliche P-Anforderung binden, ohne selbst dieselbe Fehlerursache zu teilen? Gesucht ist eine rechtzeitige Trennung auch unter Last, Versatz, endlicher Auflösung und Einzelausfall des neuen Melders. Ob eine solche Messung unter dem unveränderten Fehlervertrag existiert, ist offen.

## Wiederholen

Im Checkout oder nach Entpacken unter X6_QED_SW121_SW130 in research/x6_qed/sw121_sw130_v1_0 wechseln. Python 3.12.16, nur Standardbibliothek. Die äussere Prüfliste umfasst die ZIP-Datei, die innere die darin enthaltene Studie.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

[verify.py](verify.py) prüft die Studieninhalte und [200 Referenzdateien](reference.json). Es berechnet [Regression](regression124.py), [Zeitkritik](kritik124.py), [Vollserien](paare124.py), [Masken](maske127.py) und [Zusatzkanäle](gegenprobe129.py) erneut und vergleicht die JSON-Dateien byteweise. Nur beim CI-Kurzlauf mit `--quick` wird die Vollserienausgabe aus dem Archiv gelesen. Die Skripte prüfen die Konstruktionen. Die allgemeinen Beweisschritte sind in den verlinkten Texten nachzuvollziehen.
