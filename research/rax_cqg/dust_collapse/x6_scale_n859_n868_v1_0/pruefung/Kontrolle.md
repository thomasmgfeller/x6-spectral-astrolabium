# N862 · Rationale Gegenrechnung ohne Zeitschritte

[Plan](Pruefplan.md) · [Rechner](gegen.py) · [Daten](gegen.json)

Die Ausführung mit `python3 -IBS gegen.py` braucht nur die Standardbibliothek. Der Rechner erweitert den [Graphaufbau, die Bruchintervalle und die Zählung aus N852](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/984bccf4a0d797012e48e79ab456247ff304f860/research/rax_cqg/dust_collapse/x6_scale_n849_n858_v1_0/pruefung/gegen.py). Er importiert weder den Hauptrechner noch dessen Ergebnisse. Beide Prüfungen verwenden dieselben Modellvoraussetzungen und das Referenzrechteck der Stammuhren. Die Existenz der Stammlösung darin ist Voraussetzung. Die Eindeutigkeit der Bewegung gilt bei jeweils festem Stamm.

## Unabhängige Abdeckung

Die 216 Summen von je drei Permutationsmatrizen erzeugen 55 verschiedene Tabellen. Vollständigkeit folgt aus dem Heiratssatz. k Zeilen haben 3k Kanten und damit mindestens k Nachbarspalten. Nach Abzug einer vollständigen Paarung wiederholt sich das Argument bei Grad zwei und eins. Jede Tabelle erhält 84 Dreiermengen, einschliesslich der verschiedenen Kopien einer Zelle. Die 4 324 ausgeschlossenen Mengen würden mindestens einen direkten C-Anschluss verletzen. Die übrigen 296 verteilen sich auf 232, 48, 16 Fälle mit null, einem und zwei gemeinsamen Elternorten. Jede der 72 Zweig- und Stammumbenennungen transportiert auch die beiden C-Enden und die Kopienvielfachheit jeder Dreiermenge. Das ergibt 332 640 Vergleiche einschliesslich der unzulässigen Masken.

Für die Rechnungen genügen die 16 Häufigkeitsvektoren der gewählten X an den sechs Zweigen. Für jeden wird ein vollständiger Graph aufgebaut. Die drei gewählten X stehen an den ersten drei Kontaktpositionen. Alle neun X haben dasselbe ursprüngliche Schichtprofil. Der Einschluss lässt ihre Bewegungen unabhängig voneinander in gleich grossen Intervallen variieren. An einem Zweig mit n gelesenen X liegen stets 3−n ungelesene X vor. Die wirksamen Schichten dieses Zweigs bei Z und den U hängen nur von n und dem festen C-Anschluss ab. Deshalb umfasst die Prüfung auch alle anderen Paarungen mit demselben Vektor. Kopientausch ändert keine Schranke. Die Schnittgrösse dient als nachträgliches Prüfsoll. Die Funktion solve erhält nur die geordneten Elternpaare.

## Gemeinsamer Quader für A, B und C

Der Schnitt aus inklusiver Zukunft und inklusiver Vergangenheit abzüglich der beiden Endpunkte liefert die Anzahl der Zwischenorte. Der Rechner prüft sämtliche direkten Elternmengen. Für jede Spalte summiert er die gewichteten Zeitabstände und deren Quadrate, nach Verschiebungen um den Startwert entwickelt. Die Werte selbst und alle Schranken werden mit rationalen Intervallenden berechnet. Nur die Ausgabe rundet nach aussen in Einheiten von 10⁻¹⁰. Die Dezimalangaben für Startwerte setzen übereinstimmende Rundung beider Enden voraus.

Vom Start bis H = 1/100 seien die Beträge der Verschiebungen auf 1/40 je X, 3/200 an Z und 1/500 an W begrenzt. Alle anderen Uhren bleiben fest. Die Rechnung prüft im ganzen Quader die strikte Ordnung, innere Gewichte und Lasten. Kein späterer Beitrag ändert die 118 frühen Reaktionen, die 36 Ziele oder beide p. Die Zielnullen folgen aus den Stammgleichungen und der Abschirmung. Die numerischen Nulleinschlüsse dienen der Konsistenzprüfung.

* Für alle freien Uhren gelten |R_X| < 338, |R_Z| < 215 und |R_W| < 33. Das Doppelintegral aus Ruhe ist im Betrag höchstens die jeweilige Grenze mal H²/2. Das liegt strikt innerhalb aller drei Radien. Auch die vier Vorgaben |b| H² ≤ 0,01 liegen im Innern.
* Ein erster Randkontakt ist somit ausgeschlossen. Das polynomiale Feld ist lokal Lipschitz-stetig und die Geschwindigkeiten sind bis H beschränkt. Die Lösung existiert eindeutig bis H.
* Die gehaltenen U benötigen je |G_U| < 914. Bei Steuerung von Z gilt |2b−R_Z| < 380. Die Stammstützen gleichen die jeweilige Reaktion aus. Die Spitzenlast einschliesslich aller Stützen liegt bei höchstens 22 324,0129983418.

## A · Identität bei vorgegebenem Verlauf

Die W-Spalte enthält exakt Z mit Koeffizient −8 und die drei U mit je +1. Für z = tZ, y = tW und u = T+0,53 gilt

    F = 3(y−u) − 8(y−z)
    m = 137/2 + 3(y−u)² − 8(y−z)²
    y″ = f(y,z) = −m F.

Die U-Gewichte treten hierin nicht auf. Bei vorgeschriebenem z ist dies dieselbe skalare Gleichung mit denselben Anfangswerten für alle Graphen. Eindeutigkeit beweist die Gleichheit für jedes der vier b und insbesondere die exakte Null nach Subtraktion bei b = 0. Die Haltekräfte dürfen graphabhängig sein und werden dem Leser nicht zugeführt.

## B und C · Vergleich mit der Nullreferenz

Mit z₀ = T+1/2, der Nullbahn y₀ bei z = z₀ und e = y−y₀ liefert der Mittelwertsatz entlang der Strecke im Quader

    e″ = P(λ) e − N(λ) (z−z₀)
    P aus ∂f/∂y = 5m−2F²
    N aus −∂f/∂z = 8m+16(y−z)F.

Der Graphentest gibt 341,88 < P < 342,40 und 547,22 < N < 547,87. In B ist z″ = 2b, in C ist z″ = R_Z durch die vollständige Graphrechnung eingeschlossen. Bei jedem nichtkonstanten Test hat z″ ein durchgehend festes Vorzeichen. Für a ≤ |z″| ≤ A folgt a λ²/2 ≤ |z−z₀| ≤ A λ²/2.

Doppelte Integration der e-Gleichung aus Ruhe ergibt eine Volterra-Gleichung. Der lineare Teil besitzt einen nichtnegativen Kern (λ−s)P(s) und Supremumsnorm höchstens P_max H²/2 < 1. Die konvergente Neumann-Reihe erhält daher das Vorzeichen des Quellterms, und ihr erster Summand allein liefert bereits die untere Schranke. Für h = 1/200 und alle λ in [h,H] gilt

    sign(e) = −sign(z″)
    N_min a h⁴/24 ≤ |e| ≤ N_max A H⁴ / (24 (1−P_max H²/2)).

Die folgenden äusseren Schranken des W-Signals sind in Millionsteln einer Uhreinheit angegeben.

| Versuch | Eingabe | Untergrenze | Obergrenze |
|---|---|---:|---:|
| A/B | b = 0 | 0 | 0 |
| B | b = −50 | 1,4250 | 23,2253 |
| B | b = +50 | −23,2253 | −1,4250 |
| B | b = +100 | −46,4506 | −2,8501 |
| C | 0 gemeinsame Eltern | 1,9145 | 41,6539 |
| C | 1 gemeinsamer Elternort | −24,9660 | −1,0432 |
| C | 2 gemeinsame Eltern | −49,9198 | −2,5467 |

Für C bleibt die Z-Änderung bei Nein ≤ −0,0016793406 und bei Ja ≥ 0,0009151201. Beide W-Klassen erfüllen den vorgeschriebenen Mindestabstand von 0,4 Millionsteln. Die beiden Ja-Profile müssen untereinander nicht unterschieden werden.

## Alternative Schranke zur Referenzgenauigkeit

Das primäre Fehlerbudget steht in [referenz.py](referenz.py). Hier folgt eine separate hinreichende Aufteilung derselben Gesamtgrenze.

Für Y = y₀−y₀(0) sind q = f(y₀(0),z₀)/2 = 11,641804 und P₀ = 342,1748 exakt. Die gemeinsame Referenzänderung lässt sich als q λ² + q P₀ λ⁴/12 approximieren. Aus |Y| ≤ 33 λ²/2 und P < 343 folgt |Y−q λ²| ≤ 343·33 λ⁴/24. Ein zweites Einsetzen mit |P−P₀| < 0,6 liefert

    |Y−q λ²−q P₀ λ⁴/12| ≤ 0,6 q λ⁴/12 + 343²·33 λ⁶/720 < 1,2·10⁻⁸.

Wegen |y₀′| ≤ 0,33 genügt beispielsweise eine relative Verschiebung der Referenzzeit gegenüber der Messzeit um höchstens 2·10⁻⁷ Hilfszeiteinheiten bei beiden Zeiten im Fenster. Zusammen mit sonstigen Fehlern bis 10⁻⁷ ergibt das höchstens 1,78·10⁻⁷. Diese Abschätzung setzt eine synchronisierte Referenz und eine verfügbare Anfangsanzeige voraus. Sie liefert keinen physikalischen Zeitgeber.
