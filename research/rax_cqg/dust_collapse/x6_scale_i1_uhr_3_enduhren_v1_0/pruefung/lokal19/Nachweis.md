# I1.19 · Früh gesetzte Uhr mit drei beschränkten Enden

Eine frühe Uhr kann mit den stationären Gleichungen verträglich sein, ohne dass die Gleichungen genau diese Uhr auszeichnen. Die beiden Grundvorschriften und ihre affine Verbindung wirken jeweils auf einem kontinuierlichen Teil des Präparationsbereichs L. Die Bezeichnungen A, B und C in der Tabelle sind Namen der Rezepte. Alle verwenden den **Modus L** und die offene Variante A.

| Rezept | Bereich von D | Vorgabe für Z bei der Geburt |
|---|---|---|
| A | 1942,74 bis 1942,76 | −3 + (3−s)/24 |
| B | 1940,99 bis 1941,01 | −3 + (7−2s)/50 |
| C | 1941 bis 1942,75 | Z_B + 4(D−1941)(Z_A−Z_B)/7 |

Es gelten beide Schalterstellungen s = ±1, der ganze Bereich |a| ≤ 1,5 · 10⁻⁹ und die Normierung W = 2049. Die Rezeptwahl muss vorab feststehen. In der Funktion `frueh` gibt es dann nur einen variablen Eingang, den bei Ereignis 2 festgelegten Schalter s. Die affine Fortsetzung C verwendet zusätzlich D. Sie verbindet die Grundwerte von B bei D = 1941 und A bei D = 1942,75. Ihre Koeffizienten waren vor der Intervallprüfung der Verbindung festgelegt. C ist eine eigene Vorschrift über das ganze Zwischenintervall. Sie wechselt nicht je nach Ergebnis zwischen A und B.

Wird D nicht mitgeteilt, reichen s und die am Schalter bereitgestellte Sollgrösse j₂ im bekannten Modus L aus. Einsetzen der Schalterformel ergibt exakt

$$
D=1941+\frac{j_2-0.3585245-0.0298695s}{0.00635995+0.00004045s}.
$$

Dazu wird die Vorgabe j₂ verwendet. Die realisierte Gesamtreaktion würde spätere Ausgänge einbeziehen. Bei 3 wird die Uhr

$$
t_3=19/6+(Z+\eta)/2^{21}
$$

gesetzt. Die eigentliche Vorschrift verwendet η = 0. Zur Gegenprobe erlauben wir **jede** vorab gewählte Abweichung |η| ≤ 10⁻⁴. Die Abweichungen werden für unterschiedliche Lösungen unabhängig von D und a variiert.

## Architektur und Existenz

Der Stamm und die Zeitäste folgen I1.15. Das bisherige Ende wird durch drei unvergleichbare offene Enden ersetzt. Ihr Gesamtgewicht ist H = 2⁻²⁰. Das Hauptende empfängt alle gemeinsamen Kinder ab 23, also 23 in N25 und 23, 24 in N26, und trägt H/2. Die beiden Hilfsenden haben die direkten Eltern (2,17) und (2,20) und tragen je H/4. Für ihre Uhren legen wir die Summe U + V = 16 fest. Das ist eine zusätzliche Bedingung. Die Bezeichnungen N25 und N26 kennzeichnen die Herkunft der Stämme. Die neuen Ordnungen enthalten insgesamt 27 und 28 Ereignisse.

Für jeden Punkt des jeweiligen angegebenen Bereichs und beide Schalterstellungen existiert eine positive stationäre Fortsetzung auf den vorgesehenen Ästen mit

- 16,52 < T < 16,56 in N25 und 11,58 < T < 11,61 in N26 für die Hauptuhr,
- 8 − 10⁻¹¹ < U < 8 < V < 8 + 10⁻¹¹.

Auch die strengere Bedingung, dass **jede** Enduhr kleiner als 17 ist, reicht somit in dieser Klasse zur Eindeutigkeit von t₃ nicht aus. Bei gleichen Präparationsdaten und identischen Anschlüssen liegen die beiden Extremwerte von t₃ um 2 · 10⁻⁴ / 2²¹ = 9,5367431640625 · 10⁻¹¹ auseinander. Eine Vorhersage ohne Auswahl von η verfehlt mindestens eine dieser zwei Lösungen um mindestens die halbe Spanne. Das ist eine Untergrenze für die grössere Klasse und die genaue Minimaxgrenze für das konstruierte Uhrenintervall. Die gewichtete mittlere Uhr aller drei Enden wird hier nicht festgehalten.

## Rationale Nachrechnung

`python3 -IBS lokal19/lokal.py` baut die Schichtzahlen zu den drei Enden aus vollständigen Vergangenheiten auf. Die unveränderten 12 bzw. 13 F-Zeilen und 21 bzw. 22 J-Zeilen erhalten die vorab gesetzte Uhr als Eingang. Die zusätzliche Summengleichung ergibt 34 bzw. 36 Gleichungen in ebenso vielen Unbekannten. Für 8 bis 10 verwendet der Prüfer Xᵢ = wᵢtᵢ. Nach Multiplikation mit den positiven Nennern kontrolliert er die strikte Zeitordnung jeder Relation. Er prüft die Wurzelvorzeichen, alle vier Nullgewichte und 10⁻⁷ < wᵢ < 1 sonst.

Der Prüfer normiert D, a, η auf drei unabhängige Variablen in [−1,1]. Er wählt zuerst einen rationalen Mittelpunkt und ergänzt die lineare Parameterantwort. Für die Korrektur v zum affinen Zentrum c(p) bildet er aus den Gleichungen F die Abbildung v ↦ v − R F(c(p) + v,p) mit rationaler Näherungsinverser R. Zu jedem Monom addiert er den Betrag des Koeffizienten multipliziert mit den Radien seiner Korrekturfaktoren. Parameterfaktoren tragen höchstens eins bei. Sind A, B, C die Zeilensummen nach Korrekturgrad 0, 1, 2, dann sind (A+B+C)/rᵢ und (B+2C)/rᵢ die Schranken für den Bildradius und die Lipschitzkonstante in der gewichteten Maximumsnorm. Die Maxima liegen für A und B unter 0,801 und 5,6 · 10⁻⁷, für C unter 0,801 und 8,5 · 10⁻⁶. Alle Korrekturradien sind positiv und kleiner als 3,1 · 10⁻¹² bei A und B bzw. 6,3 · 10⁻¹⁰ bei C. Die Radiusvorschläge benutzen Gleitkommaarithmetik, die Ungleichungen prüft der Rechner mit Brüchen.

Die Kontraktion liefert für jede Parameterwahl einen eindeutigen Fixpunkt in der jeweiligen Box. Da die Ableitung der Fixpunktabbildung Norm kleiner als eins hat, ist R mal die Jacobi-Matrix invertierbar. Somit ist auch die quadratische Matrix R invertierbar und der Fixpunkt löst die Originalgleichungen. Ausserhalb der Box wird keine Eindeutigkeit behauptet. Die drei ausgegebenen ganzen Zahlen je Fall sind für die Bandmitte strikte Untergrenzen der mit 10¹⁸ multiplizierten Enduhren T, U, V. Die jeweils um eins grösseren Zahlen sind strikte Obergrenzen.

## Auswahl und Grenzen

Die Architektur, die Gewichte, die Summe 16, die rationalen Vorschriften und die Bereiche wurden **explorativ** festgelegt. Eine numerische Suche variierte Z und D und betrachtete die zulässige Zeitordnung und die Gewichte beider Zweige. Anschliessend wurden einfache rationale Werte innerhalb der gefundenen Bereiche ausgewählt und mit dem separaten Boxbeweis geprüft. Die Bandmitten sind daher keine unabhängigen Vorhersagen für neue Präparationen. Die Hilfsuhren benötigen eine sehr feine Abstimmung. Eine Robustheit gegen unabhängige Störungen beider Enduhren ist nicht erwiesen.

Bei 3 ist nur die vorgeschlagene Uhr lokal gesetzt. Die übrigen Felder und die drei Enduhren werden durch die gemeinsame stationäre Rechnung bestimmt. Die Konstruktion begründet weder die physikalische Herkunft der Rezepte noch die ursprüngliche Paarregel. Für die unveränderte Endarchitektur ergibt sich hieraus keine Freigabe.
