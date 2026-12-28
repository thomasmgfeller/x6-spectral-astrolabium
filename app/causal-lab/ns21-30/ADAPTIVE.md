# NS21–NS23 · Anpassung bei wechselndem Rauschen

[Detektor](adaptive.js) · [Entwicklungsprüfungen](test_adaptive.js) · [Vorgängermodell](../ns11-20/AR.md)

**Fragestellung.** Lässt sich eine Messreihe nach einer Änderung der Rauschstruktur wieder auswerten, ohne den ursprünglichen Nullpunkt zu verschieben? Die Anpassung umfasst die Abhängigkeit zwischen aufeinanderfolgenden Werten und die Streuung der Vorhersagefehler. Jede Anpassung kostet mindestens 160 unbeurteilte Werte. Eine Pause kann auch bis ans Ende der Messung dauern. Frühere Alarme bleiben sichtbar und können falsch sein.

## NS21 · Referenz und Zeitrichtung

Für eine gleichmässig abgetastete, endliche Messreihe gelten 512 oder mehr ungestörte Referenzwerte B, mindestens 128 Prüfwerte und insgesamt höchstens 100 000 Werte. Die anfängliche Prüfung übernimmt [das feste AR(1)-Verfahren](../ns11-20/ar.js). Diese Schnittstelle benötigt zusätzlich 128 Werte. Dafür wird der letzte Referenzwert wiederholt. Die Ergebnisse auf diesen Platzhaltern werden verworfen. Kein späterer Messwert beeinflusst die erste Schätzung oder die Zulassung.

Das Referenzmittel M und die Referenzstandardabweichung S bleiben fest. Wir schreiben yᵢ = (xᵢ − M)/S. Anfangs stammen die Steigung φ und die normierte Innovationsstreuung τ aus der Referenz. Für die Unsicherheit des Nullpunkts verwenden wir als Näherung die feste Grösse

    a = τ₀ / ((1 − φ₀) √(B−1)).

Dies ist eine Modellnäherung an den Standardfehler des Mittelwerts im stationären AR(1)-Modell. Sie ist keine garantierte Schranke. Ein verschobener Mittelwert soll später erkennbar bleiben. Für den Rauschvergleich selbst werden lokale Mittelwerte herausgerechnet.

Die Referenz trägt das Merkmal schwerer Verteilungsschwänze, wenn die Pearson-Kurtosis K der unbeschnittenen Innovationen bei n = B−1 die Schwelle 3 + 3,5√(24/n) übersteigt. Das ist ein Warnkriterium aus NS11–NS20, kein Nachweis einer bestimmten Verteilung. Das Merkmal erhöht die Impulsschwelle und bleibt nach erstmaligem Auftreten aktiv.

## NS22 · Wann pausieren und wieder einsetzen?

Alle acht Werte seit Beginn der aktiven Auswertung werden die jeweils verfügbaren zurückliegenden 16, 32, 64, 128 und 256 Beobachtungen einschliesslich des aktuellen Werts geprüft. Ein als Impuls eingestufter Wert wird für diesen Vergleich durch die Vorhersage ersetzt. Innerhalb eines Abschnitts von m Werten arbeiten wir mit Teilblöcken der Länge w. Bei φ < −0,3 beträgt w immer 16, sonst min(m,64). Die kürzere Zentrierung soll bei negativer Korrelation verhindern, dass ein lokaler Pegelsprung sofort als geändertes Rauschen erscheint. Die Länge ist eine Entwicklungsentscheidung.

Für jeden Teilblock bilden wir die w−1 Vorgänger-Nachfolger-Paare. Vorgänger X und Nachfolger Y werden innerhalb des Teilblocks jeweils um ihr eigenes Mittel zentriert. Die summierten Quadrate und Kreuzprodukte über die Teilblöcke sind XX, YY und XY. Damit berechnen wir

    n = m (w−1)/w
    p = XY/XX
    r = (YY − p XY)/(n τ²)
    G = n (r − 1 − ln r) + XX ((φ − p)/τ)².

G lässt sich direkt aus den beiden bedingten Gauß-Anpassungen gewinnen. Die Residuenquadratsumme der freien Steigung ist YY − p XY. Die feste Steigung erhöht sie um XX (φ − p)². Setzt man beim freien Modell zusätzlich die Varianz gleich der Residuenquadratsumme geteilt durch n, ergibt sich die obige doppelte Differenz der Log-Likelihoods. Ersetzungen, kurze Teilblöcke, wiederholtes Prüfen und geschätzte Parameter erlauben hier keine einfache Signifikanzinterpretation.

Bei G > 30 für m = 16 oder G > 20 für eines der anderen Fenster beginnt sofort eine Pause. Das gilt auch bei degenerierter lokaler Anpassung. Der aktuelle Index gehört bereits zur Pause. Beide Meldearten sind gesperrt. Die vorherigen Meldungen werden nicht zurückgenommen.

**Wiedereinstieg.** Nach 160 gesperrten Werten und bei Bedarf alle weiteren 16 Werte wird die Steigung p mit freiem Achsenabschnitt auf den jüngsten 160 rohen, normierten Pausenwerten berechnet. Verglichen werden n = 159 Paare. Die neue Steigung φ = p + (1+3p)/n enthält eine heuristische Korrektur für kurze Stichproben. Die neue Varianz τ² ist (YY − p XY)/(n−2). Es gelten gemeinsam diese Regeln.

- |φ| ≤ 0,90 und 10⁻⁶ ≤ τ ≤ 10⁶.
- Jedes standardisierte Residuum u = (Y − φX)/τ der zentrierten Paare hat Betrag höchstens 5,5.
- Die Summe der Produkte von Residuen im Abstand k bleibt im Betrag höchstens 3,5√n für k von 1 bis 8.
- Beide Hälften bestehen den obigen Vergleich mit der neu geschätzten Steigung und Streuung. Für diese Halbprüfung gilt m = 80 und w = 80, bei φ < −0,3 gilt w = 16.

Nur bei bestandener Prüfung wird der **nächste** Wert wieder ausgewertet. Die Kurtosiswarnung kann sich anhand der 159 Residuen einschalten. Alle Pegelfenster werden geleert. Als erster Vorgänger dient der letzte Pausenwert. Der Nullpunkt M und die Grösse a bleiben unverändert. Der Wiedereinstieg ist eine modellinterne Entscheidung auf bereits beobachteten Werten. Die Werte können echte Störungen enthalten. Eine Prüfung gegen einen unabhängigen Referenzkanal wäre stärker.

## NS23 · Zwei Arten von Meldungen

Für den laufenden Wert gilt eᵢ = (yᵢ − φ y*ᵢ₋₁)/τ. Bei einer Impulsmeldung wird y*ᵢ gleich der Vorhersage φ y*ᵢ₋₁ gesetzt, sonst gleich yᵢ. So wird ein entgegengesetzter Folgeimpuls durch den ersten Ausreisser weniger wahrscheinlich.

- **Impuls.** Grundschwelle c = 5,65 zu Beginn, 6,1 nach einer Neuschätzung, 8,5 bei aktiver Kurtosiswarnung. Der Faktor F ist mindestens 1. Für seine Berechnung werden die bis zu 24 vorherigen Innovationen seit dem letzten Neustart auf ±4 begrenzt, Impulse als null gewertet. Ist Q ihre zentrierte Quadratsumme, gilt F = max(1,√(Q/40)). Ohne Vorgeschichte gilt F = 1. Ein Impuls wird bei |eᵢ| ≥ F √(c² + 4 ln k) gemeldet.
- **Pegel.** Impulse gehen als null ein, die übrigen Innovationen werden auf ±3,5 begrenzt. Für die letzten w Werte wird die Summe dieser Beiträge durch √(w + (w (1−φ) a/τ)²) geteilt. Vollständige Fenster mit w aus 64, 96, 160, 192 und 256 stehen zur Wahl. Ab dem grössten Betrag von mindestens √(c² + 4 ln k) wird ein Pegel gemeldet. Hier gilt c = 4,55 zu Beginn und 4,9 nach Neuschätzung. Die ersten 63 aktiven Werte nach jedem Start können nur einen Impuls melden.

Die Blocknummer k = 1 + ⌊(i−B)/1024⌋ zählt ab dem ersten Prüfwert und läuft auch während Pausen weiter. Der Zuschlag dämpft die Zahl später Meldungen. Keine dieser Schwellen garantiert ein bestimmtes Fehlalarmbudget. Die Trennung von Impuls und Pegel kann bei langen, starken Änderungen scheitern.

Direkt aufeinanderfolgende gleichgerichtete Impulse bilden eine Gruppe. Bei Pegelmeldungen sind bis zu acht unbelegte Positionen zwischen gleichgerichteten Meldungen erlaubt. Eine Pause trennt Gruppen. Beginn und Vorzeichen sind zum Meldezeitpunkt fest. Ende, stärkster Betrag, dessen Index und Fenster können sich mit weiteren Daten ändern. Der Beginn der Meldung ist ein Reaktionszeitpunkt.

## Entwicklungsfälle und Grenzen

Die folgenden Daten dienten der Auswahl der Parameter. Insbesondere wurden kürzere Pegelfenster, verschiedene Blockzentrierungen, Nachlerndauern und Schwellen verglichen. Die Tabelle beschreibt den endgültigen Stand auf denselben Entwicklungsfällen. Sie hat **keinen** unabhängigen Bestätigungswert.

Je Zeile erzeugen die Startwerte 1 bis 200 eines linearen Kongruenzgenerators 1 536 Werte mit normalverteilten Pseudozufallsinnovationen. Der Ausgangszustand ist null, die nominelle stationäre Standardabweichung eins. Nach 512 Werten wechseln gegebenenfalls φ und ein äusserer Skalenfaktor s. Bei zugelassener Referenz wird zusätzlich dieselbe Reihe mit +8s am Index 1111 und +0,8s an den Indizes 1050 bis 1241 analysiert. Die letzten beiden Spalten zählen jeweils einen positiven Treffer an der Impulsstelle bzw. während des Plateaus. Eine gleichartige Meldung in der Kontrolle wird hier nicht abgezogen. Alle drei Spalten zur Pause, Wiederaufnahme und Fehlmeldung betreffen die jeweilige Nullreihe. Sie zählen ganze Reihen.

| φ vorher → nachher | s | Zugelassen / 200 | Pause | Wiederaufnahme | Fehlmeldung | Impuls | Pegel |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 → 0 | 1 | 198 | 7 | 6 | 0 | 197 | 197 |
| 0 → 0,7 | 1 | 198 | 198 | 198 | 1 | 186 | 84 |
| 0,7 → 0,7 | 1 | 198 | 12 | 9 | 0 | 195 | 77 |
| −0,7 → −0,7 | 1 | 198 | 19 | 16 | 0 | 189 | 192 |
| 0,8 → 0,1 | 1 | 197 | 197 | 197 | 10 | 184 | 117 |
| 0 → 0 | 2 | 198 | 198 | 198 | 15 | 180 | 182 |
| 0 → 0 | 0,5 | 198 | 198 | 198 | 0 | 186 | 184 |
| 0 → 0,85 | 3 | 198 | 198 | 198 | 88 | 188 | 33 |

**Gegenbeispiel.** Ein gleichzeitiger Sprung von Abhängigkeit und Streuung erzeugt bei 88 von 198 zugelassenen Nullreihen eine Fehlmeldung. Auch ruhige Abschnitte können irrtümlich pausiert werden. Die Wiederaufnahme garantiert weder eine stabile Fehlalarmrate noch die Erkennung einer in der Pause eingetretenen Änderung. Verlässliche Echtzeitfreigaben oder eine Identifikation der Ursache folgen aus diesen Ergebnissen nicht.

## Schnittstelle und Reproduktion

Im Browser zuerst das bisherige AR-Modul, dann das neue Modul laden. Der Aufruf X6Adaptive.analyze(values, baseline) setzt ohne zweite Angabe B = 512. In Node genügt require('./adaptive.js').analyze(values). Der Status ok betrifft die Erstprüfung. Bei Ablehnung bleibt die Reihe ohne Wertung. Die Intervalle in masks sperren beide Meldearten einschliesslich der angegebenen Indizes. In updates bezeichnet at den ersten Wert der neuen Auswertung. Bei einem numerischen Problem gilt ab stopAt eine endgültige Sperre. Jeder Index beginnt bei null. phi und innovationScale auf der obersten Ebene beschreiben die Referenz. diagnostics.finalPhi und diagnostics.finalInnovationScale geben den jeweils letzten aktiven Parametersatz an.

Die Prüfroutine läuft aus diesem Ordner mit Node.js und ohne Zusatzpakete.

~~~sh
node test_adaptive.js
~~~

Sie kontrolliert 1 794 Präfixe von zwei konstruierten Messreihen, die Sperrintervalle, die Aktualisierung ohne den ersten neuen Wert, die fehlende Gegenmeldung nach einem isolierten Impuls, Vorzeichen, Skalierung, ungültige Referenzen, den numerischen Stopp, die Browser-Schnittstelle und die Tabelle. Vor der getrennten Auswertung festgelegter SHA-256 des Detektors ist f7713f16bfe7820572332fe86d4c861f6b72b60a0583dc45b7a1140b5757bfea. Der Hash ermöglicht einen Versionsvergleich. Er ist kein unabhängiger Zeitstempel.
