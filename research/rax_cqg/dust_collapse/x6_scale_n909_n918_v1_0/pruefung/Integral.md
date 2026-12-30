# N910 und N912 · Direkte Integration mit Bernstein-Polynomen

[Prüfplan](Pruefplan.md) · [Rechnung](integral.py) · [Daten](integral.json) · [Schwellenprüfung](norm.json)

Die Rechnung verwendet dieselben Bewegungsgleichungen und Präparationsgrenzen wie die Taylorprüfung. Sie implementiert das Feld und die Intervallarithmetik separat. Sie übernimmt weder Bahnen noch Ableitungen aus der Taylorprüfung. Ausführbar mit `python3 -IBS integral.py`. Die erzeugte JSON-Datei verwendet nach aussen gerundete Dezimalgrenzen mit 15 Nachkommastellen, die interne Rechnung ein ganzzahliges Raster mit 30 Nachkommastellen.

## Von der Bewegung zur Integralhülle

Der Zustand X erfüllt X′ = F(X). Jeder der 160 Schritte hat Länge h = 1/16 000. Zuerst erweitern wir die Startbox E um die komponentenweisen Radien r zu D. Die strikte Prüfung h max |Fᵢ(D)| < rᵢ schliesst einen ersten Austritt im Schritt aus. Das polynomiale Feld ist lokal Lipschitz. Damit bestehen Existenz und Eindeutigkeit auf dem ganzen Schritt. Zweimaliges Einsetzen von E + [0,h] F(D) für D verengt die Hülle unter Erhalt der Einschliessung. Das gilt für die vollständige Bewegung bis 0,010.

Für 0 ≤ s ≤ 1 liegt X(sh) in der linearen Intervallhülle

    (1−s) E + s (E + h F(D)).

Die Steigung des tatsächlichen Weges muss dabei nicht konstant sein. Für jeden Zeitpunkt genügt die Inklusion des mittleren Feldwerts bis dahin in F(D). Wir setzen diese lineare Hülle in das kubische Feld ein. Die Bernstein-Basis Bᵢ,ₙ(s) = C(n,i) sⁱ (1−s)ⁿ⁻ⁱ ist auf dem ganzen Schritt nichtnegativ. Für ein lineares Glied mit Koeffizienten a₀, a₁ und einen Faktor vom Grad n−1 mit Koeffizienten bᵢ ist der Produktkoeffizient vom Grad n

    ((n−i) a₀ bᵢ + i a₁ bᵢ₋₁) / n,

mit entfallenden Randgliedern. Setzen von a₀ = a₁ = 1 ergibt die Gradanhebung für Summen. Nach aussen gerundete Intervalloperationen liefern daher an jedem s eine untere und eine obere Polynomgrenze des Felds. Da das Integral jeder Basisfunktion auf [0,1] genau 1/(n+1) beträgt, reicht für den nächsten Zustand E plus h mal das arithmetische Mittel der Koeffizientenintervalle. Das Verfahren hat keinen abgeschnittenen Reihenrest. Die Lösung selbst wird dabei nicht als Polynom vorausgesetzt.

## Präparation, Gegenkräfte und Eingaben

Die 55 Matrizen entstehen als Summen dreier Permutationsmatrizen. Jeder reguläre bipartite Multigraph hat nach der Hall-Bedingung ein perfektes Matching. Durch dreifaches Abziehen erhält man die gesuchte Zerlegung. Die Rechnung wählt drei kopiengenaue Kontakte, verwirft Tripel an den gesperrten Enden und zählt 232, 48 und 16 anwendbare Fälle. Die 16 Häufigkeitslisten reduzieren sich auf drei sortierte Profile, weil die Stammbeiträge an Z und am ersten Schieber nur als Summen der Schichtkoeffizienten auftreten. Die drei gewählten X haben je zwei Enden mit derselben Stammgeometrie. Die sechs nicht gewählten X wirken nicht auf die gewählte Dreiergruppe. Die Prüfung der Einbettung mit den Haltern und den übrigen X erfolgt gesondert für die ausgegebenen Hüllen.

Jeder Repräsentant einer Dreiergruppe umfasst alle drei Elemente. In der Intervallrechnung ist die dreifache Summe desselben Intervalls gleich seiner Multiplikation mit drei. Eine solche Summe schliesst unabhängig wechselnde Einzelwerte ein. Auch bei Produkten zwischen verschiedenen Gruppen verwendet die Rechnung für jede Operandenstelle die ganze entsprechende Hülle. Beispielsweise steht −27(g−r)² im Schiebergewicht für −9 mal die Summe dreier Quadrate. Damit setzt die Rechnung keine Gleichheit von Startfehlern voraus.

Die Vergleichsbewegung integriert beide Arme gemeinsam mit d und d′ der Mitte. Die Eingänge sind 0,50 ± d und die Kraft auf die Mitte ist R₊ − R₋ bei Masse 1000. Für jeden Arm werden die fünf Spaltenfaktoren zwischen 68 und 69 sowie positive Anschlussabstände geprüft. In der Datenliste `reference` folgen auf 46 Zustandsintervalle die zwei Eingangslasten, ihre Differenz, die Wandler- und Empfängerbeiträge sowie die beiden Listen der unskalierten Kraft- und Speicherraten. Der grösste Betrag dieser Einträge liegt unter 247. Bei den Signalprofilen enthält `tube` die 28 Zustandsintervalle und danach 13 Lastintervalle in der Reihenfolge von N906. Letztere bleiben unter 360. Jede Nichtnullbahn erfüllt |z−0,50| > 0,0005 über [0,005 bis 0,010]. Alle Rotoren bleiben zwischen 9,9445 und 10,00002. Jeder Wärmeinhalt bleibt unter 0,000065 und ist wegen des nichtnegativen Anfangswerts und der quadratischen Rate nichtnegativ. Geringfügig negative Untergrenzen in den Daten sind Einschlussfehler bei Produkten um null.

## Messzeit und Entscheidung

Für jeden Rotor im Signalarm integrieren wir die Winkelgeschwindigkeit über die Schritthüllen. Die relative Sollmarke liegt in 0,075 ± 0,000002. Für jeden möglichen Trefferschritt teilen wir die verbleibende Winkelspanne durch dessen positive Geschwindigkeitsgrenzen, schneiden mit der Schrittdauer und addieren den Nachlauf zwischen 0 und 0,00000005. Die positive Geschwindigkeit und der am Ende überschrittene Zielwinkel sichern genau einen ersten Durchgang. Beide Abgriffe am selben Rotor teilen die Startphase. Ihre Differenz bleibt deshalb unter 2·10⁻⁶/9 + 5·10⁻⁸ < 3·10⁻⁷, wobei die erste Schranke als Obergrenze zulässig ist. Über alle Versuche liegen die Zeiten für W und Y zwischen 0,0074998187 und 0,0075003203, für L zwischen 0,0075004482 und 0,0075013716.

Im jeweiligen Zeitfenster integrieren wir die Beschleunigungsdifferenz beider Arme vom Schrittanfang bis zur gemeinsamen Signalzeit. Für den abweichenden Zeitpunkt des Plusarms ergänzen wir 3·10⁻⁷ mal seine absolute Beschleunigungsgrenze über alle Schritte, die das Fenster berühren. Beide Abgriffe und das ganze Zwischenstück liegen in dieser Hülle. Hinzu kommen 0,00002003 für Ablesung, Speicherung und Auswertung. Die Schwellentoleranz wird erst in [norm.py](norm.py) berücksichtigt.

| Ort | Nullbetrag höchstens | Gerichteter Nichtnullwert mindestens | Reserve mindestens |
|---|---:|---:|---:|
| W | 0,000089159 | 0,003391659 | 0,000108855 |
| Y | 0,000890328 | 0,009523046 | 0,000934822 |
| L | 0,005029728 | 0,019857619 | 0,006513709 |

Die Zusatzkontrolle `gap_lower` vergleicht +100 mit +50 bei gemeinsamer Signalzeit im gesamten Intervall [0,006818 bis 0,008334]. Sie umfasst unabhängige Vergleichsarme und zweimal das Fehlerbudget. Die polaritätskorrigierten Abstände sind grösser als 0,002731, 0,006331 und 0,008861. Das Feld `gap` vergleicht zusätzlich die Antworten in ihren jeweils eigenen tatsächlich ausgelösten Zeitfenstern. Beide positiven Vorgaben erhalten weiterhin dasselbe Symbol. Der ideale, kraftfreie Phasenabgriff bleibt eine Modellannahme.
