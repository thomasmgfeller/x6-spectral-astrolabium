# N872 · Unabhängige rationale Gegenrechnung des geteilten Anschlusses

[Plan](Pruefplan.md) · [Rechner](gegen.py) · [Daten](gegen.json)

Die Ausführung mit `python3 -IBS gegen.py` braucht nur die Standardbibliothek. Der Rechner erweitert den [Graphaufbau, die Bruchintervalle und die Zählung aus N862](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/19b1e1b200cceef20650647357866e2fc1251440/research/rax_cqg/dust_collapse/x6_scale_n859_n868_v1_0/pruefung/gegen.py). Er importiert weder den Hauptrechner noch dessen Ergebnisse. Beide Prüfungen verwenden dieselben Modellvoraussetzungen und das Referenzrechteck der Stammuhren. Die Existenz der Stammlösung darin ist Voraussetzung. Die Eindeutigkeit der Bewegung gilt bei jeweils festem Stamm.

## Unabhängige Abdeckung

Die 216 Summen von je drei Permutationsmatrizen erzeugen 55 verschiedene Tabellen. Vollständigkeit folgt aus dem Heiratssatz. k Zeilen haben 3k Kanten und damit mindestens k Nachbarspalten. Nach Abzug einer vollständigen Paarung wiederholt sich das Argument bei Grad zwei und eins. Jede Tabelle erhält 84 Dreiermengen, einschliesslich der verschiedenen Kopien einer Zelle. Die 4 324 ausgeschlossenen Mengen würden mindestens einen direkten C-Anschluss verletzen. Die übrigen 296 verteilen sich auf 232, 48, 16 Fälle mit null, einem und zwei gemeinsamen Elternorten. Jede der 72 Zweig- und Stammumbenennungen transportiert auch die beiden C-Enden und die Kopienvielfachheit jeder Dreiermenge. Das ergibt 332 640 Vergleiche einschliesslich der unzulässigen Masken.

Für die Rechnungen genügen die 16 Häufigkeitsvektoren der gewählten X an den sechs Zweigen. Für jeden wird ein vollständiger Graph aufgebaut. Die drei gewählten X stehen an den ersten drei Kontaktpositionen. Alle neun X haben dasselbe ursprüngliche Schichtprofil. Der Einschluss lässt ihre Bewegungen unabhängig voneinander in gleich grossen Intervallen variieren. An einem Zweig mit n gelesenen X liegen stets 3−n ungelesene X vor. Die wirksamen Schichten dieses Zweigs bei Z und den U hängen nur von n und dem festen C-Anschluss ab. Deshalb umfasst die Prüfung auch alle anderen Paarungen mit demselben Vektor. Kopientausch ändert keine Schranke. Die Schnittgrösse dient als nachträgliches Prüfsoll. Die Funktion solve erhält nur die geordneten Elternpaare.

## Gemeinsamer Quader für A, B und C

Der Schnitt aus inklusiver Zukunft und inklusiver Vergangenheit abzüglich der beiden Endpunkte liefert die Anzahl der Zwischenorte. Der Rechner prüft sämtliche direkten Elternmengen. Für jede Spalte summiert er die gewichteten Zeitabstände und deren Quadrate, nach Verschiebungen um den Startwert entwickelt. Die Werte selbst und alle Schranken werden mit rationalen Intervallenden berechnet. Nur die Ausgabe rundet nach aussen in Einheiten von 10⁻¹⁰. Die Dezimalangaben für Startwerte setzen übereinstimmende Rundung beider Enden voraus.

Vom Start bis H = 1/100 lassen wir pro X eine Verschiebung um höchstens 1/40 zu, an Z um 3/200, an W um 1/500 und an jedem u und v um 1/10 000. Die letzten beiden Intervalle sind gleich gross. Eine Gleichsetzung der Schieber mit den Uhren ist damit nicht verbunden. Für die U-Spalte bildet der Rechner den eingehenden Kraftanteil und die Gegenkräfte an den Vorgängern auf dem Intervall von v. Die aus der W-Spalte kommende Kraft trifft alleine u. Die U-Spaltenschranke für das Gewicht gilt auch beim Einsetzen von u, da beide Koordinaten dieselbe Hülle besitzen.

Im ganzen Quader gelten die strikte Ordnung, insbesondere z < u,v < y, und 0,008 < w < 0,381. Die Spalten ab X lassen jede der 118 frühen Reaktionen, die 36 Ziele und beide p unverändert. Die Nulleinschlüsse der Ziele kontrollieren die Konsistenz. Exaktes Verschwinden setzt die Stammgleichungen voraus.

| Grösse | Betragsgrenze | Beschleunigungsgrenze |
|---|---:|---:|
| X | 338 | 338 |
| Z | 215 | 215 auch für Vorgaben |
| W | 33 | 33 |
| U je Ausgang | 1,514 | 1,514 |
| v je Schieber | 913 | 0,913 |

Das Doppelintegral aus Ruhe ist im Betrag höchstens die Beschleunigungsgrenze mal H²/2. Dieser Wert liegt jeweils strikt im Innern der zugelassenen Hülle, ebenso jede Vorgabe |b| H² ≤ 0,01. Ein erster Randkontakt ist ausgeschlossen. Das polynomiale Feld ist lokal Lipschitz-stetig. Beschränkte Geschwindigkeiten und Positionen erlauben die eindeutige Fortsetzung bis H. Für gesteuertes Z bleibt |2b−R_Z| unter 380. Die gehaltenen Stammorte benötigen je den Betrag der dortigen Reaktion. Die Spitze einschliesslich dieser Stützen beträgt höchstens 22 324,0129983418. Ausgänge und Schieber brauchen keine äusseren Kräfte.

## A · Gleiche Vorgabe, gleiche Antwort

Die drei Ausgangsuhren haben gleiche Anfangsdaten und identische Gleichungen unter Vertauschung. Eindeutigkeit hält sie gleich. Mit y für W und u für eine dieser Uhren ergibt die letzte Spalte

    r = y−u,   g = y−z,   F = 3r−8g,   m = 137/2 + 3r²−8g²,
    (y″,u″) = f(y,u,z) = (−m F, m r).

Bei vorgegebenem z bilden y und u ein geschlossenes System mit denselben Anfangsdaten für alle Unterbauten. Es enthält weder v noch die Gewichte der U-Spalten. Eindeutigkeit gibt für jedes der vier b exakt gleiche Bahnen, darunter die gemeinsame Nullreferenz bei b = 0.

## B und C · Zweidimensionaler Vergleich mit der Referenz

X bezeichnet hier den Differenzvektor der beiden Ausgangswerte (y,u) gegenüber der Nullreferenz, d die Änderung von z seit dem Start. Über die Verbindungsstrecke im Quader gemittelte Ableitungen geben X″ = J X + K d. Die nicht gemittelten Ableitungen lauten

    J = ((5m−2F², 3m+6rF), (m+2Fr, −m−6r²)),
    K = (−8m−16gF, 16gr).

Die grösste absolute Zeilensumme von J ist höchstens D < 548, die Maximumsnorm von K höchstens B < 548. Für die erste Komponente gilt −K₁ ≥ N > 547,22. Alle Schranken bleiben nach Mittelung gültig. Im Signalversuch gilt 0 < a ≤ |z″| ≤ A mit festem Vorzeichen. Diese Aussage folgt in B aus z″ = 2b und in C aus der vollständigen Kraftrechnung. Damit ist a t²/2 ≤ |d(t)| ≤ A t²/2.

Doppelintegration aus Ruhe liefert auf [0,t] in der Maximumsnorm

    sup |X| ≤ D H² sup |X|/2 + B A t⁴/24,
    |X(t)| ≤ M t⁴,   M = B A / (24 (1−D H²/2)).

Der Beitrag von J X zur ersten Komponente ist deshalb höchstens D M t⁶/30 im Betrag. Der Beitrag von K₁ d besitzt das entgegengesetzte Vorzeichen zu z″ und mindestens den Betrag N a t⁴/24. Für alle t im Fenster [h,H] mit h = 1/200 ist die Differenz der Schranken positiv. Das Programm prüft für e = X₁

    sign(e) = −sign(z″),    (N a/24 − D M H²/30) h⁴ ≤ |e| ≤ M H⁴.

| Versuch | Eingabe | e in Millionsteln, untere Grenze | obere Grenze |
|---|---|---:|---:|
| A/B | b = 0 | 0 | 0 |
| B | b = −50 | 1,4223 | 23,4707 |
| B | b = +50 | −23,4707 | −1,4223 |
| B | b = +100 | −46,9413 | −2,8447 |
| C | 0 gemeinsame Eltern | 1,9096 | 42,0951 |
| C | 1 gemeinsamer Elternort | −25,2314 | −1,0403 |
| C | 2 gemeinsame Eltern | −50,4489 | −2,5408 |

In C liegt d bei Nein höchstens bei −0,0016792612 und bei Ja mindestens bei 0,0009150473. Der binäre Test erfordert keine Unterscheidung der beiden Ja-Profile.

## Gemeinsame Referenz und Fehler

Für festes Z entwickelt check_reference die Bewegung nach dem Grad in den **Verschiebungen** x von (y,u). Es gilt f = f₀ + J₀ x + Q(x,x) + C(x,x,x). Die Polynome m und (−F,r) haben homogene Anteile mit Normgrenzen (68,4812, 0,8, 20) bzw. (0,34, 8). Daraus folgen die Operatorgrenzen 549 für J₀, 14 für die bilineare Form Q und 160 für die trilineare Form C. Für P = a t² + b t⁴ + c t⁶ verschwinden die Residuen bis Grad vier durch

    2a = f₀,    12b = J₀ a,    30c = J₀ b + Q(a,a).

Die rationalen Koeffizienten beider Komponenten stimmen mit [referenz.json](referenz.json) überein. P bleibt im Quader. Mit |c| < 4 325, |P| ≤ 13 t² und |P−a t²| ≤ 345 t⁴ ist |f(P)−P″| höchstens

    (549 · 4 325 + 14 · 26 · 345 + 160 · 13³) t⁶.

Doppelintegration und Division durch 1−548 H²/2 ergeben einen Modellfehler unter 10⁻¹¹. Die Ableitung des W-Polynoms ist bis H+3·10⁻⁷ kleiner als 1/4 im Betrag. Bei 3·10⁻⁷ Zeitversatz der Referenz, 10⁻⁸ Rechenfehler und 10⁻⁷ Fehler der gemessenen Änderung beträgt die Gesamtgrenze 1,8501·10⁻⁷. Die tatsächliche Ablesung muss im Fenster liegen. Der Nachweis setzt die externe Referenz und die Anfangsanzeige voraus.
