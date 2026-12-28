# Wann sollte die Signalprüfung schweigen?

Die Referenzprüfung ergänzt den [unveränderten Detektor](SIGNAL.md) nach einem Befund aus der ersten Gegenprüfung. Bei stark positiv korreliertem Rauschen gab es sehr viele Meldungen ohne eingespeiste Störung. Die nachfolgende Prüfung verwendet deshalb neue synthetische Reihen. Sie ist eine interne Nachuntersuchung. Ein Blindnachweis für die fertige Kombination steht aus.

**Einsatzgrenze.** Nur für eine explorative Sichtung annähernd unabhängiger Reihen unter stabilen Messbedingungen. Schon bei mässiger positiver Abhängigkeit meldeten 86 von 248 zugelassenen Nullreihen eine Auffälligkeit. Die Vorprüfung kann ungeeignete Referenzen erkennen. Sie kann die Eignung einer Messreihe nicht beweisen.

## Anwendung

```js
const guard = require('./guard.js');
const signal = require('./signal.js');
function inspect(values, baseline = 128) {
  const reference = guard.check(values, baseline);
  if (!reference.ok) return { reference, observation: null };
  return { reference, observation: signal.detect(values, baseline) };
}
```

Im Browser heissen die beiden Objekte `window.X6Guard` und `window.X6Signal`. Bei `ok=false` gilt Enthaltung. Die Liste `reasons` enthält die Gründe. Ungültige Messwerte im späteren Prüfbereich kann erst der Aufruf von `detect` erkennen. Ein Fehler bei diesem Aufruf unterbindet das Urteil ebenfalls.

## Regel 1.0.0

Mindestens 128 gültige, gleichmässig abgetastete Referenzwerte sind erforderlich. Die Funktion verwendet ausschliesslich den vorab gewählten Referenzabschnitt. Sie prüft keine Zeitstempel. Die Werte y sind wie in der Detektordokumentation standardisiert und bei ±3 beschnitten.

* Für den Abstand k wird die Summe der Produkte der um ihren Mittelwert bereinigten Werte im Abstand k durch die gesamte Quadratsumme der bereinigten Werte geteilt. Für k von 1 bis 8 führt ein Betrag über 3,3/√B zur Enthaltung, wobei B die Referenzlänge ist. `lag1` enthält den ersten Koeffizienten, `maxLag` den Abstand mit dem grössten Betrag und `maxCorrelation` den zugehörigen vorzeichenbehafteten Koeffizienten.
* Die maximale absolute Teilsumme der mittelwertbereinigten y, geteilt durch die Wurzel ihrer gesamten Quadratsumme, ergibt `trend`. Dasselbe Verfahren für |y| ergibt `spreadChange`. Der zweite Wert misst Änderungen der mittleren absoluten Abweichung vom Referenzmedian. Bei konstantem Betrag setzen wir ihn auf null. Überschreitet einer der beiden Werte 1,65, folgt eine Enthaltung.
* Für unbrauchbare Daten, einschliesslich einer Medianabweichung von null oder einer zu kurzen Referenz, bleiben die fünf numerischen Ausgaben null im Sinne des JSON-Werts `null`.

Die Grenzen wurden vor den folgenden Rechnungen festgelegt. Sie sind heuristisch und liefern kein garantiertes Signifikanzniveau. Seltene Störungen, Abhängigkeiten bei grösseren Abständen und Änderungen nach der Referenz können unentdeckt bleiben.

## Frische synthetische Gegenprobe

`node test_guard.js` erzeugt fünf Gruppen zu je 512 Grundreihen mit je 128 Referenz- und 384 Prüfwerten. Die erste Stichprobe ist standardnormalverteilt. Die weiteren entstehen gemäss xᵢ = βxᵢ₋₁ + √(1−β²) εᵢ mit standardnormalen Innovationen. Der Generator Mulberry32 mit Box-Muller-Transformation verwendet Startwerte ab 0x58464731 in Tabellenreihenfolge, jeweils 512 aufeinanderfolgende Seeds pro Gruppe.

Zu jeder Grundreihe gehören drei gepaarte Fälle mit identischer Referenz und identischem Rauschen. Der erste enthält nur Rauschen. Im zweiten wird am Index 256 ein Impuls von ±9 Standardabweichungen addiert. Im dritten wird für die 128 Werte ab Index 256 eine Verschiebung von ±0,8 Standardabweichungen addiert. Die Vorzeichen wechseln mit der Versuchsnummer. Die 7 680 Fälle beruhen auf 2 560 Grundreihen.

| β | Enthaltung | Alarm in Nullreihe ohne Vorprüfung | Alarm in zugelassener Nullreihe | Impuls erkannt | Pegelwechsel erkannt |
|---:|---:|---:|---:|---:|---:|
| 0 | 5/512 | 9/512 | 9/507 | 503/507 | 505/507 |
| +0,7 | 512/512 | 506/512 | entfällt | entfällt | entfällt |
| −0,7 | 512/512 | 150/512 | entfällt | entfällt | entfällt |
| +0,3 | 264/512 | 155/512 | 86/248 | 247/248 | 223/248 |
| −0,3 | 301/512 | 18/512 | 1/211 | 209/211 | 211/211 |

Alle Fehlalarme unter den zugelassenen Nullreihen stammten aus den Fensterprüfungen. Der Nenner der letzten drei Spalten umfasst jeweils nur die zugelassenen Reihen. Ein Treffer verlangt die passende Alarmart und das richtige Vorzeichen mit erstmaliger Meldung genau am Impuls oder innerhalb der Pegelverschiebung. Derselbe passende Alarm darf in der gepaarten Nullreihe nicht vorliegen. Ein anderer Fehlalarm kann in derselben Reihe auftreten. Bezogen auf alle 512 unabhängigen Rauschreihen, einschliesslich Enthaltungen, wurden 503 Impulse und 505 Pegelwechsel erkannt. Für β = ±0,7 enthält sich das kombinierte Verfahren vollständig. Damit liegt dort keinerlei Nachweis zur Detektionsleistung vor.

## Nachträglicher Stresstest

In 512 zusätzlichen Reihen waren die ersten 128 Werte unabhängig. Ab dem ersten Prüfwert galt β = +0,7. Der Generator setzt die Seedfolge unmittelbar fort. Ohne eingespeisten Impuls oder Pegelwechsel ergaben sich acht Enthaltungen und Meldungen in 491 von 504 zugelassenen Reihen. Die zeitliche Struktur des Rauschens hatte sich tatsächlich geändert. Der Befund zeigt, wie riskant die Zuordnung zu einer konkreten Signalursache wäre. Für den späteren Betriebszustand fehlt in diesem Fall eine passende Referenz.
