# N882 · Gegenrechnung durch normierte Integrale

[Prüfplan](Pruefplan.md) · [Mechanik](Algebra.md) · [Rechner](kontrolle.py) · [Daten](kontrolle.json) · [Referenz](Referenz.md)

Die Gegenrechnung verwendet das Intervall- und Stammgerüst aus N872 und die zweite Ebene aus N876. Sie importiert keinen Teil der neuen Hauptrechnung. Alle Intervalloperationen erfolgen mit rationalen Endpunkten. Bei Verschachtelungen erweitert `clean` auf ein Dezimalgitter mit 25 Nachkommastellen. Die Ausgabe rundet Untergrenzen ab und Obergrenzen auf. Alle physikalischen Grenzen und Verhältnisgrenzen in der JSON-Datei stehen in Einheiten von 10⁻¹⁰. Reproduktion mit `python -IBS kontrolle.py`.

## Graph und Lasten

Drei Permutationsmatrizen ergeben durch Addition die 55 Möglichkeiten. Jede reguläre bipartite Mehrfachbelegung vom Grad drei zerfällt so, da sie nach dem Heiratssatz ein perfektes Matching besitzt und der Rest wieder regulär ist. Von 4 620 Dreierwahlen kollidieren 4 324 mit den beiden zusätzlichen C-Anschlüssen. Die Kopien sind einzelne Kontakte. Alle 72 Umbenennungen einschliesslich Seitenwechsel transportieren die C-Enden mit. Die Zählung prüft Belegungen und Vielfachheiten für 332 640 transportierte Wahlen.

Für jede der 16 verschiedenen Häufigkeitslisten der sechs Zweigenden wird ein ganzer Graph ausgewertet. Das genügt, denn jede X-Spalte erhält dieselben Schichten zweier gleich präparierter Zweige. Nur die drei ausgewählten X stehen in den nachfolgenden Spalten und ihre Reaktionen sind untereinander gleich. Bei einem Stammvorgänger von Z bestimmt die Zahl seiner ausgewählten Kontakte die Zahl zusätzlicher Zwischenorte. Erreicht ein Vorgänger mehrere Zweige derselben Seite, summieren sich diese Zahlen, weil jedes X pro Seite genau ein Ende hat. Die beiden Seiten haben getrennte Stämme. Die Reaktionen der X auf einen Stammzweig hängen daher nur von der Zahl der ausgewählten und der übrigen Kontakte dort ab. Die übrigen Spalten und die festen Diagnosewerte bleiben gleich. Erst nach der Rechnung werden die Resultate mit der Schnittmenge der drei Elternmengen verglichen. Die 232, 48 und 16 Fälle liefern innerhalb jeder Gruppe exakt dieselben Ergebnisintervalle.

Die früher eingeschlossenen Startdaten und Stammgleichungen sind Voraussetzungen. `whole` zählt Schichten im inklusiven Vergangenheitskegel, bildet die quadratischen Gewichtsspalten um den Start und addiert alle Reaktionen. Bei einem geteilten Anschluss dient die Ausgangsuhr der Diagnose und als Argument der Nachfolger. Der Schieber trägt die eigene Eingangsspalte. Die acht festen Gewichte bleiben 1/8. Direkte Ordnung impliziert die gesamte Ordnung und die kleineren Radien der Schieber sichern sie auch dort. Keine neue Spalte erreicht die geschützten 118, 36 und 2 Orte. Die 36 Zielreste schliessen null innerhalb ±10⁻⁷ ein. Die exakte Erhaltung der Ziele folgt aus dem unveränderten Stamm.

Bis H = 0,010 gelten die geprüften Verschiebungsradien für X, Z, erste U, W, zweite U und Y in dieser Reihenfolge

    0,025   0,015   0,007   0,002   0,00025   0,012

und 0,0001 für jeden der sechs Schieber. Mit p = w′/t, q = y′/t, d = c/t² und o = (Ω−10)/t³ gelten als Betragsgrenzen 29, 310, 27 und 550 000. Setze α = a/t = p−td, η = b/t = q−td. Ist eine Beschleunigung durch tᵏ mal ein Intervall eingeschlossen, geben eine bzw. zwei Integrationen ab Ruhe die Faktoren tᵏ⁺¹/(k+1) bzw. tᵏ⁺²/((k+1)(k+2)). So geht beispielsweise der Wandlerterm −160 α Ω mit t/2 in q und t³/6 in die Y-Verschiebung ein. Für d und o erhält man (1+160 Ω) α/2000 und 160 α η/3 als Intervalle.

Alle Bilder liegen strikt innerhalb der Startbox. Die normierten Variablen haben stetige Grenzwerte bei null. Dort folgen zuerst p und q aus den Graphkräften, dann d und o aus p und q. Damit liegen auch die Anfangsgrenzwerte im Inneren. Ein erster Austritt ist ausgeschlossen. Die polynomiale Dynamik hat eindeutige Lösungen und die Schranken erlauben Fortsetzung bis H. Winkel, Gegenmassenweg und Wärme folgen durch Integration. Die Z-Vorgaben bleiben im selben Radius. Für freies Z verfeinern fünf erneute Einsetzungen seiner Gleichung die Beschleunigungshülle, jeweils mit den integrierten Verschiebungsgrenzen für X, Z, W und ersten Schieber.

Die natürlichen Einzelreaktionen einschliesslich der für die 198 Halter nötigen Beträge bleiben unter 22 324,013. Die Rechnung prüft auch die Summe der Kraftbeträge je geteiltem Anschluss und die Z-Steuerung einschliesslich 200 für die stärkste Vorgabe gegen 25 000. Die Gewichte liegen innerhalb [0,00804 / 0,38002]. Die sechs zusätzlichen Prüfwerte `abs_forces` betreffen Y-Antrieb, W-Dämpfung, Gegenmasse, Rotordrehmoment und die resultierenden Kräfte an Y und W. Alle liegen unter 523. Der Rotor bleibt in [9,45 / 10,55], Wärme ≤ 0,0002855777. Die zusätzliche Impulssumme ist null. Die Translationsleistung −a²−160abΩ wird genau durch Wärmefluss und Rotorleistung kompensiert.

## Normierte Differenzen zur beweglichen Nullbahn

Bei vorgegebenem Z schliesst sich das System für w, u, s, y, r und Wandler. Dabei sind u und r die beiden Ausgänge der Zwischenorte und s der zweite Schieber. Die Gleichungen und Startwerte hängen von keiner Unterbaugrösse ab. Eindeutigkeit beweist die exakte Gleichheit in A einschliesslich der gemeinsamen Nullbahn. Für die freie Bewegung und die Vorgaben bezeichne B das jeweilige Beschleunigungsintervall für Z, also δz/t² in B/2 gegenüber der Nullbahn. `local` verfeinert achtmal die absoluten Hüllen der fünf Geschwindigkeiten geteilt durch t sowie von d und o.

In `propagate` wird die Differenz zur aktiven Nullbahn komponentenweise normiert.

    Differenz von       w    u    s    y    r    w′    y′    c    Ω
    Potenz von t        4    4    4    5    5     3     4    4    5
    Name               dw   du   ds   dy   dr    dp    dq   dc   do

Die Potenzen folgen durch Koeffizientenvergleich am regulären Start. Der erste äussere Unterschied ist δz von Ordnung zwei. Er wirkt direkt auf w″ und u″. Der Unterschied der W-Geschwindigkeit beginnt frühestens in Ordnung drei, ebenso die Änderung der Wandlerkraft auf Y und Gegenmasse. Bei der Rotorableitung kommt mindestens eine weitere Potenz durch die anfangs verschwindenden Relativgeschwindigkeiten hinzu. Die s- und r-Gleichungen hängen nur von Positionsdifferenzen ab und erlauben sogar höhere Ordnungen.

Für die Graphkräfte wird die Ableitung auf der konvexen Hülle beider Lösungen eingeschlossen und auf die Differenz angewandt. Beispielsweise werden die Abstandsänderungen von W zu u und Z nach Division durch t² zu t²(dw−du) und t²dw−δz/t². Die letzten beiden Kraftzeilen werden stattdessen durch t³ geteilt. Mit Index 0 für die Nullbahn gelten exakt

    da = δa/t³ = dp−t dc,      db = δb/t⁴ = dq−dc
    D = δ(160 a Ω)/t³ = 160 (Ω da + t³ α₀ do).

In den normierten Beschleunigungen von W und Y kommen −t da und −D hinzu. Sind die resultierenden fünf normierten Beschleunigungsintervalle A₁ bis A₅, ergibt die Integration die neue Hülle

    A₁/12, A₂/12, A₃/12, A₄/20, A₅/20,
    A₁/3, A₄/4, (da+D)/4000, 32 (da η + t α₀ db).

Die im Code angegebenen neun Startradien bilden sich strikt ins Innere ab. Bei null bestimmt zuerst δz/t² die ersten drei Zeilen und dp, dann dp die Werte für dy, dq und dc sowie zusammen mit η den Wert von do. Die Zeile für dr verschwindet im Grenzwert. Das schliesst wiederum einen ersten Austritt aus. Neun weitere Einsetzungen verengen die Schranken. Es wird kein Zeitpunkt abgetastet.

## Fensterbefund

`signals` und `normalized` führen e_W, e_Y, e′_W und e′_Y in dieser Reihenfolge. Im Fenster ab h = 0,005 erhält man über alle Nichtnullversuche folgende gemeinsame Betragsuntergrenzen.

| Grösse | W | Y |
|---|---:|---:|
| Uhrkontrast | 0,0000012283 | 0,0000019523 |
| Geschwindigkeitskontrast | 0,0009826976 | 0,0019523298 |

Für die Verhältnisse wird nur die übrig bleibende Potenz t nach unten durch h ersetzt. So gilt zeitgleich |e_Y|/|e_W| ≥ 1,4182185156 und |e′_Y|/|e′_W| ≥ 1,7727731445. Y folgt dem Zeichen von ΔZ, W hat das Gegenzeichen, die jeweiligen Ableitungen stimmen im Zeichen mit dem Kontrast überein. Auch die Vorgaben +50 und +100 sind bei gleichem Zeitpunkt durch den Abstand der normierten Intervalle trotz zweimal 2·10⁻⁷ Fehler trennbar. Jeder Nichtnullfall erfüllt |ΔZ| > 0,0005. Die aktive Nullbahn bleibt innerhalb des neutralen Lesebereichs mit dem in der [Referenzprüfung](Referenz.md) separat belegten Fehlerbudget. Diese Gegenrechnung trifft eine Aussage über den beschriebenen belasteten Nennaufbau im festgelegten Fenster.
