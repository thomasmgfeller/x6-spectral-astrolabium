# X6-SCALE · Schalterrückstellung bei ungenauer Reserveachse

**21. Dezember 2026 · Version 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/) · [Interaktiver Versuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_reserveachse_v1_0/X6_SCALE_Reserveachse.html#versuch) · [PDF, 15 Seiten](X6_SCALE_Reserveachse.pdf) · [Prüfpaket](X6_SCALE_Reserveachse_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

**Wie lange bleibt die Übergabe vollständig freigegeben, wenn jeder Träger mit einer ungenau vorbereiteten Reserveachse eintrifft?** Mit je höchstens 1/16’384 Fehler in Lage und Tempo sichert der zyklische Tausch aus der [Vorstudie #593](../x6_scale_schalterrueckstellung_v1_0/) zwei Einsätze. Eine zusätzliche impulsabhängige Kopplung im Auslauf sichert im erweiterten Hamilton-Modell mindestens 512 Einsätze.

## Bisherige Kopplung mit anfangs genauer Archivuhr

| Fehlergrenze je Reservewert | Vollständig freigegebene Einsätze für alle zulässigen Folgen | Erste mögliche Verfehlung |
|:--|--:|--:|
| 1/16’384 | 2 | 3 |
| 1/32’768 | 3 | 4 |
| 1/65’536 | 6 | 7 |
| 1/131’072 | 14 | 15 |
| 1/262’144 | 28 | 29 |

Die beiden Reservefehler dürfen bei jedem Träger unabhängig wechseln. Für jede Zeile gibt es ein Gegenbeispiel beim unmittelbar folgenden Einsatz. Bei der ersten Fehlergrenze genügt ein Vorzeichenwechsel zwischen den ersten beiden Trägern. Nach einer verfehlten Freigabe bleibt der weitere Bewegungsverlauf offen.

## Was die Erweiterung leistet

Die zusätzliche Kopplung verschiebt die Uhrstände abhängig von ihren Impulsen. Im Bereich der 512 garantierten Übergaben bleibt der Standfehler beim nächsten Anlauf unter 0,01021 und der Gangfehler des Schalters unter 0,002263. Die bisherige Kraftgrenze von 42’523 normierten Einheiten je Komponente genügt weiterhin. Die Scherung erfordert eine allgemeinere Hamilton-Kopplung mit stellenweise singulärer Impulshesse. Eine technische Umsetzung ist offen.

Exakte wiederholte Rückstellung beider Schalterwerte ist bei unabhängigen Reservefehlern und der bisherigen Belegung der Ausgänge ausgeschlossen. Für einen konstanten positiven Tempofehler von 1/16’384 liegt die erste verfehlte Freigabe im angegebenen Beispiel nachweislich zwischen Einsatz 1’392 und 1’932. Zwei numerische Auflösungen ergeben Einsatz 1’625.

Die Bilanz bis zum freien Auslauf umfasst vorbereitete Energie, die Bewegung der Reserve, alle gekoppelten Achsen und die äussere Arbeit. Sieben Folgen mit 53 abgeschlossenen Einsätzen und 184 Lastpulsen wurden geprüft. Die Rückrechnung verwendet die Ausgänge, den letzten Gerätezustand, die Flugtypen, geeichte Zeitstempel und einen bekannten Lastverlauf. Wiederaufbereitung, reale Messrückwirkung und unabhängige Replikation stehen aus. **P3 bleibt auf HOLD.**

## Offline nachrechnen

Alle 25 [entpackten Dateien](pruefung/) stimmen byteweise mit dem ZIP-Inhalt überein. Im Verzeichnis `pruefung/` oder nach dem Entpacken im Ordner `X6_SCALE_Reserveachse/` mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der [Standardlauf](pruefung/README.md) prüft die Vorarbeiten einschliesslich #593 und vergleicht acht neu berechnete Belegdateien byteweise.

- [Fünf scharfe Grenzen](pruefung/daten/Garantie.json) · [Systematische Fehler](pruefung/daten/Drift.json)
- [512 Übergaben und spätes Gegenbeispiel](pruefung/daten/Ausgleich.json) · [Hamilton-Gleichungen und Kräfte](pruefung/daten/Scherung.json)
- [53 Einsätze unter Last](pruefung/daten/Lastfolge.csv) · [Energie und Rücklesen](pruefung/daten/Lastfolge.json)
- [4’247 Einträge](pruefung/daten/Zeitreihe.csv) · [Auswertung](pruefung/daten/Zeitreihe.json)

**SHA-256 des Reproduktionspakets**

~~~
a77cfcbf80cefb684321106fdccb6e82f96830a102fa7113f8273614b241308e
~~~

[Beweise](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
