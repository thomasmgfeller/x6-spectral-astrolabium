# NS19 · Nachtest mit breiter verteilten Signalzeiten

**Nachträglicher Prüfplan.** In [evaluation.js](evaluation.js) ergeben die ersten Zufallszahlen benachbarter Xorshift-Startwerte nur 10 bis 12 verschiedene Plateauanfänge je 256 Reihen und Rauschtyp. Der ursprüngliche Versuch bleibt erhalten. Dieser zweite Versuch prüft den unveränderten [AR-Detektor](ar.js) auf neuen synthetischen Reihen. Die Ergebnisse beider Versuche werden getrennt betrachtet. Der Nachtest ändert zugleich Zufallsgenerator, Rauschrealisierungen und Zeitverteilung. Unterschiede lassen sich daher keiner einzelnen Änderung zuschreiben.

## Aufbau

[stress.js](stress.js) erzeugt 11 × 256 Reihen mit je 512 Referenz- und 1 024 Prüfwerten. Jede Reihe hat vier gepaarte Varianten mit identischem Rauschen und identischer Referenz. Sie enthalten kein Ziel, einen Impuls von ±8 σ, ein Plateau von ±0,8 σ über 192 Werte oder beides. σ bezeichnet die nominelle Streuung vor der Einheitenskalierung. Die Rauschmodelle entsprechen dem ersten Versuch. Zahlen stehen für den AR(1)-Parameter bei normalen Innovationen. Beim Wechsel springt er am Beginn der Prüfung von 0 auf +0,7. Die Schwingung hat Periode 31, Amplitude 1,26 und additives Normalrauschen mit Streuung 0,45. Das unabhängige Laplace-Rauschen hat Varianz eins.

- SHAKE256 erzeugt die Zufallszahlen. Die Kennung `x6.ns19.stress/1`, Rauschtyp, Reihennummer, Zweck und Blocknummer legen den jeweiligen Strom fest. Für die gruppenweiten Permutationen ersetzt `null` die Reihennummer.
- Die 833 möglichen Plateauanfänge ab Prüfindex 0 bis 832 bilden 256 aufeinanderfolgende Bereiche von je drei oder vier Werten. Die beiden äusseren Bereiche liefern die Endpunkte, alle anderen je einen zufälligen Anfang. Die Zuordnung zu Reihen wird permutiert.
- Eigene Permutationen verteilen die vier Vorzeichenpaare je 64-mal, drei Einheitenfaktoren und die 192 möglichen Impulsversätze innerhalb des Plateaus. Jeder Versatz kommt mindestens einmal vor, 64 davon zweimal. Der absolute Impulszeitpunkt hängt wegen der Überlagerung vom Plateauanfang ab. Er ist in der Impuls- und Mischvariante derselbe.

## Wertung

Die primäre Zählung `candidate` folgt [evaluation.js](evaluation.js). Meldungen vor einem Stopp bleiben erhalten. **F** zählt Nullreihen mit mindestens einer Meldung, **I** und **P** zählen Treffer bei einzeln eingesetztem Impuls und Plateau. Vorzeichen und Art müssen stimmen. Der erste Alarm einer Meldung muss genau am Impuls oder innerhalb des Plateaus liegen. Dieselbe Bedingung darf in der gepaarten Nullreihe nicht erfüllt sein.

**Beide** verlangt zwei Treffer in derselben Mischreihe. Der Impulstreffer muss in der reinen Plateauvariante fehlen, der Plateautreffer in der reinen Impulsvariante. Zusätzliche Meldungen schliessen einen Treffer nicht aus. Die Quote `bothRate` teilt die gemeinsamen Treffer durch die zugelassenen Reihen Z. Für Z = 0 bleibt sie undefiniert. `bothOverall` teilt durch alle 256 Reihen.

**Sperre** zeigt die zweite Zählung `usable`. Eine gestoppte Zielreihe liefert keine verwendbare Meldung, selbst wenn sie vorher ausgelöst hat. Der Nenner bleibt Z. Der Gegenvergleich behält seine ursprünglichen Meldungen, damit deren Sperre keinen Treffer erzeugt. Die vier Stoppzahlen stehen in der Reihenfolge Null, Impuls, Plateau, Mischung.

| Rauschen | Z / 256 | F | I | P | Beide | Beide / Z | Stopps | Beide nach Sperre |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| 0 | 252 | 3 | 248 | 252 | 242 | 96,0 % | 0/0/0/0 | 242 |
| +0,3 | 255 | 3 | 253 | 249 | 247 | 96,9 % | 0/0/0/0 | 247 |
| −0,3 | 256 | 0 | 254 | 256 | 247 | 96,5 % | 0/0/0/0 | 247 |
| +0,7 | 256 | 1 | 256 | 102 | 102 | 39,8 % | 0/0/0/0 | 102 |
| −0,7 | 253 | 0 | 251 | 251 | 251 | 99,2 % | 2/2/2/2 | 251 |
| +0,9 | 160 | 11 | 160 | 27 | 27 | 16,9 % | 0/0/0/0 | 27 |
| −0,9 | 134 | 0 | 134 | 134 | 134 | 100,0 % | 0/0/3/2 | 132 |
| +0,97 | 0 | 0 | 0 | 0 | 0 | – | 0/0/0/0 | 0 |
| Wechsel | 254 | 117 | 15 | 24 | 10 | 3,9 % | 254/254/254/254 | 0 |
| Schwingung | 0 | 0 | 0 | 0 | 0 | – | 0/0/0/0 | 0 |
| Laplace | 231 | 69 | 222 | 231 | 228 | 98,7 % | 0/0/0/0 | 228 |

**Grenzen.** Starke positive Abhängigkeit erschwert die Pegelerkennung. Bei −0,9 bleiben nach Enthaltung und Sperre nur 132 von 256 gemeinsamen Treffern. Trotz hoher Trefferquote bei Laplace-Rauschen erhielten 69 der 231 zugelassenen Nullreihen mindestens einen Fehlalarm. Beim Wechsel lösten 117 von 254 Nullreihen bereits vor dem Stopp aus. Die Sperre verhindert ihre weitere Verwendung, kann aber einen schon gesehenen Alarm nicht zurücknehmen. Diese Simulation belegt keine Eignung für den Betrieb mit unbekannten Messdaten.

## Reproduktion

`node stress.js --plan` zeigt Plan und SHA-256-Prüfsummen. `node stress.js` berechnet alle 11 264 Auswertungen erneut und vergleicht das Ergebnis exakt mit [stress.json](stress.json). `node stress.js --write` überschreibt die Ergebnisdatei. Der Versuch benötigt Node.js mit SHAKE256 und keine zusätzlichen Pakete.
