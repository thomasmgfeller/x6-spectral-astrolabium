# NS9 · Wie zuverlässig meldet das Signalmodul Auffälligkeiten?

**Bei zeitlich korreliertem Rauschen scheitert die Kontrolle auf Fehlalarme.** Alle 144 synthetischen Reihen ohne eingesetzte Anomalie lösen dort einen Alarm aus. Bei weissem Rauschen sind es 16 von 144. Die Meldungen eignen sich als Hinweise für eine Nachprüfung. Für automatische Entscheidungen, Aussagen über Ursachen oder eine Freigabe des Laborbetriebs reicht diese Evidenz nicht.

## Prüfung mit festgelegtem Plan

Ein eigener Prüfagent legte Generator, Vergleiche und Auswertung vor Einsicht in den Detektor und dessen Entwicklertests fest. Vorab war nur die Schnittstelle einschliesslich der Bedeutung des Alarmbeginns geklärt. Der erste Lauf mit `--plan` lud keinen Detektor. Die Prüfsummen des Plans und des generierten Datenstroms wurden intern vor der ersten Auswertung gemeldet. Der Entwicklungsagent meldete seine eingefrorene Implementierung separat. Die Auswertung verwendet diese Fassung ohne Nachkalibrierung. Das ist eine interne Rollenaufteilung. Es fehlen eine externe Vorregistrierung, unabhängige Messdaten und ein externer Blindtest.

Die Bezeichnung X6 in der Tabelle meint ausschliesslich das [Signalmodul](signal.js). Die Messung prüft weder die Sprachübersetzung noch einen Zusatznutzen des physikalischen X6-Kerns. Die [Methode](SIGNAL.md) und die [vollständigen aggregierten Ergebnisse](results.json) gehören zur Auswertung.

### Die 1 152 Reihen

- Jede Reihe enthält 1 024 gleichmässige Abtastwerte. Die ersten 128 Werte sind frei von eingesetzten Anomalien. Jedes Verfahren erhält dieselbe Reihe und dieselbe Länge der Referenz.
- Zwei getrennte Gruppen mit je 576 Reihen verwenden weisses Gaussrauschen oder einen stationär gestarteten AR(1)-Prozess mit ρ = 0,7. Die marginale Rauschvarianz vor der Skalierung beträgt jeweils eins. Der zweite Prozess bildet einen Stresstest mit längeren zufälligen Auslenkungen.
- Pro Gruppe gibt es je 144 Reihen ohne Einsatz, nur mit einem Impuls, nur mit einem Mittelwertversatz und mit beiden Ereignissen. Die beiden Ereignisse liegen gegebenenfalls zeitlich getrennt. Startpunkte und Vorzeichen variieren pseudozufällig. Die Startbereiche liegen bei den nullbasierten Indizes 160–330 und 570–780. Die Zuordnung der Bereiche wird zufällig vertauscht.
- Die Impulse sind 1 oder 3 Werte lang und 6,5 oder 10 Rauschstandardabweichungen (σ) hoch. Die schwachen Mittelwertänderungen betragen 0,5, 1 oder 1,5 σ über 96 oder 192 Werte. Nach Addition eines Grundpegels von 2 wird die gesamte Reihe mit 0,0001, 1 oder 10 000 multipliziert. Pro Kombination des Versuchsplans gibt es zwei Durchläufe. Die Reihen verwenden verschiedene Abschnitte desselben Zufallsstroms.
- Der feste Startwert lautet 852589241. Der Generator verwendet Xorshift32, Box-Muller und eine Rundung auf neun Nachkommastellen vor der Skalierung. Die vollständige Reihenfolge ist in [benchmark.js](benchmark.js) festgelegt.

### Verfahren und Zählregel

Der Vergleich **Punkt** löst bei einem absoluten Abstand von mindestens fünf robusten Skalen vom Referenzmedian aus. Die Skala ist das 1,4826-Fache der medianen absoluten Abweichung vom Median. **Punkt + 64** ergänzt dieselbe Prüfung um den Betrag der Summe der letzten 64 standardisierten Messwerte mit Schwelle 40. Pro Kanal wird nur der Beginn einer zusammenhängenden Überschreitung gezählt. Ein Punktalarm gehört zum lauten Kanal, ein Fensteralarm zum leisen. Damit ist die reine Punktregel nur eine Referenz für Impulse. Der aussagekräftigere Vergleich für beide Aufgaben ist Punkt + 64.

Der Detektor X6 verwendet seine eigenen festen Schwellen und seine eigene Gruppierung. Die Verfahren sind **nicht auf die gleiche Fehlalarmrate abgestimmt**. Die Ergebnisse vergleichen drei konkrete Einstellungen. Die Messung enthält keinen allgemeinen Überlegenheitsnachweis.

Ein eingesetztes Ereignis zählt höchstens einmal. Ein Treffer verlangt einen **neuen Alarm im passenden Kanal während des eingesetzten Intervalls** einschliesslich beider Grenzen. Eine bereits aktive Meldung und ein verspäteter Alarm zählen nicht als Treffer. Für X6 umfasst der leise Kanal Meldungen zu Mittelwert oder Streuung. Die vorab definierte Regel verlangt weder das richtige Vorzeichen noch den exakten Untertyp. Zufällige Überlappungen sind insbesondere bei vielen Fehlalarmen möglich.

## Ergebnisse

| Rauschen | Verfahren | Impuls von 288 | Leise von 288 | Nullreihen mit Alarm von 144 | Alarmstarts ausserhalb der Ereignisse je 1 000 Hintergrundwerte | Verzögerung leise, Median / 90. Perzentil |
|---|---|---:|---:|---:|---:|---:|
| Weiss | Punkt | 284 | — | 1 | 0,008 | — |
| Weiss | Punkt + 64 | 284 | 239 | 7 | 0,401 | 34 / 63 |
| Weiss | X6 | 260 | 268 | 16 | 0,209 | 19 / 63 |
| AR(1) | Punkt | 275 | — | 3 | 0,034 | — |
| AR(1) | Punkt + 64 | 275 | 247 | 123 | 4,554 | 34 / 66 |
| AR(1) | X6 | 233 | 254 | **144** | **10,029** | 18 / 57 |

Die Verzögerung misst die Zahl der Abtastschritte vom tatsächlichen Beginn bis zum ersten passenden Alarm und berücksichtigt nur Treffer. Für Impulse sind Median und 90. Perzentil bei allen Verfahren jeweils null. Ein Strich markiert einen fehlenden Kanal oder eine nicht definierte Latenz.

Die Nullreihenspalte zählt Reihen mit mindestens einer Meldung. Die Rate je 1 000 Hintergrundwerte zählt jeden Alarmbeginn ausserhalb der eingesetzten Intervalle, auch in Reihen mit eingesetzten Ereignissen und direkt nach deren Ende. Der Nenner beträgt pro Rauschgruppe 474 048 Werte ausserhalb der Intervalle und der Referenz. Die unterschiedliche Gruppierung der Verfahren beeinflusst diese Rate. Sie ist von der Wahrscheinlichkeit einer Meldung pro Nullreihe zu unterscheiden.

### Was die Ergebnisse tragen

Bei weissem Rauschen erkennt X6 gegenüber Punkt + 64 insgesamt 29 zusätzliche schwache Verschiebungen. Der gesamte Unterschied entfällt auf 0,5 σ mit 76 gegenüber 47 Treffern von 96. Bei 1 und 1,5 σ erzielen beide Verfahren je 96 von 96. Zugleich verfehlt X6 24 zusätzliche Impulse bei 6,5 σ. Bei 10 σ finden beide alle 144 Impulse. In neun zusätzlichen Nullreihen meldet X6 mindestens einen Alarm.

Unter AR(1) alarmiert X6 bereits in allen unveränderten Reihen. Die hohe Zahl zeitlich passender leiser Meldungen lässt sich hier nicht verlässlich den eingesetzten Veränderungen zuordnen. Vor einer praktischen Nutzung sind längere störungsfreie Referenzen aus der jeweiligen Messkette und eine eigene Validierung an bisher unbenutzten Daten nötig. Eine unbekannte Rauschstruktur bleibt ein Unsicherheitsgrund.

Es wurden keine Audioaufnahmen, Photonikmessungen oder realen Anlagen geprüft. Das Experiment deckt weder eine Störung während der Referenz noch unregelmässige Abtastung, überlagerte Ereignisse oder eine isolierte Änderung der Streuung als Ziel ab. Für neue Schwellen und Vorverarbeitung braucht es eine neue Prüfserie.

## Reproduktion

Aus diesem Verzeichnis mit Node.js, im Erstlauf Version 24.24.0. Keine externen Pakete. Der erste Aufruf erzeugt nur den Plan und den Fingerabdruck der Reihen. Der zweite führt die Messung erneut durch und vergleicht sie mit dem archivierten Ergebnis. Die zusätzliche Option `--write` dient ausschliesslich zum bewussten Neuschreiben der Ergebnisdatei.

```sh
node benchmark.js --plan
node benchmark.js
```

| Gegenstand | SHA-256 |
|---|---|
| Prüfprogramm | `239a801b2a2a697f715570c3f29ba407652e9b5f0d53144cdbb7628809a7b561` |
| JSON-Datenstrom mit einem Datensatz je Zeile | `986f9e4f5ad0921bf847d826c68b17e5f3ceafbc2b70511e45971cdb0d673e2c` |
| Signalmodul | `6e9f959750e8d33ecbf5c9b9a876ab9c57c74bb1fdc9d913cd6e8727b4bccd9c` |

Die Arrays in `byStrength`, `byGroup` und `byScale` enthalten jeweils Trefferzahl und Zielzahl. `duplicates` zählt zusätzliche Meldungen innerhalb einer Einsetzung über die erste Meldung hinaus. `wrongOnly` zählt eingesetzte Ereignisse mit Alarmen ausschliesslich im falschen Kanal. `nullAlerts` summiert alle Alarmstarts in Nullreihen. In der reinen Punktregel steht die Null im Feld für leise Treffer für den fehlenden zweiten Kanal.

## Ergänzende Kontrolle nach der ersten Auswertung

Nach Öffnung der Ergebnisse wurde die Auswertung für X6 zusätzlich verschärft. Hier zählen nur ein passender Untertyp (Impuls oder Mittelwertversatz) **und** das richtige Vorzeichen. Bei weissem Rauschen bleiben 260 Impulstreffer und 267 Treffer für Mittelwertversatz, bei AR(1) 233 und 240 von jeweils 288. Die 1 367 Meldungen in den korrelierten Nullreihen verteilen sich auf 1 070 Mittelwert- und 297 Streuungsalarme. In den weissen Nullreihen waren es 9 und 11. Beide Gruppen verzeichneten in ihren Nullreihen keine Impulsalarme.

Die folgende zusätzliche Nachrechnung verwendet nur den Definitionsteil des unveränderten Prüfprogramms. Sie war nicht Teil der ursprünglichen Trefferregel.

```sh
(
  sed '/^const mode = /,$d' benchmark.js
  cat <<'JS'
const detect = require('./signal.js').detect;
for (const rho of design.rho) {
  const nulls = {impulse:0, level:0, spread:0};
  let impulse = 0, level = 0;
  for (const row of cases()) {
    if (row.rho !== rho) continue;
    const alerts = detect(row.values, base).events;
    if (!row.gold.length) for (const a of alerts) nulls[a.kind]++;
    for (const t of row.gold) {
      const kind = t.type === 'loud' ? 'impulse' : 'level';
      if (alerts.some(a => a.kind === kind && a.direction === t.direction &&
          a.start >= t.start && a.start <= t.end)) {
        if (kind === 'impulse') impulse++;
        else level++;
      }
    }
  }
  console.log(rho, {impulse, level, nulls});
}
JS
) | node -
```
