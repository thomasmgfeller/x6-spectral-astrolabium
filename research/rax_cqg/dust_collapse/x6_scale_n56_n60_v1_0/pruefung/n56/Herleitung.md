# N56 · Wenn die Kinder verschiedene Zeiten tragen

Die Messgrösse ist die normierte Uhrableitung p der N52-Wirkung. Wir übernehmen H = h² = 19/3528, C = (1, −9, 16, −8) bei null bis drei Zwischenorten und C = 0 bei grösseren Intervallen. Die neun Zeilen von Arme.txt sind neun separate Geometrien. Jede enthält die Wurzel bei 0, sechs Arme mit Zeiten 17, 32, 48, 56 und neun Kinder an den angegebenen Armpaaren. Die N54-Gruppen sind alle Fünfermengen mit Armhäufigkeiten 1,1,2,2,2,2 in sortierter Reihenfolge. Jeder Strang besteht aus vier Folgeorten. Es gibt keine Querverbindungen.

## Rechnung je Strang

Seien tᵢ die fünf Kinderzeiten, m ihr Mittel und V = Σᵢ(tᵢ−m)². Die Kinder sind bei der Präparation frei und haben jeweils Gewicht 493/4096. Denn pro Arm verschwinden die Momente der Ordnung null und eins der rückwärts gelesenen Koeffizienten, das zweite Moment ist −3528. Das gilt für alle tᵢ > 56.

Die erste neue Spalte erfüllt Σ c(u₁−t) = 0 über ihre gekoppelte Vergangenheit. Die Summe der Koeffizienten ist 35. Die fünf Kinder liefern 5m zum gewichteten Zeitmoment und die Arme zusammen 2064. Deshalb ist u₁ = (5m+2064)/35, d = u₁−m. Für m = 64 folgt d = 144/35. Nur diese freie Startgleichung wird am ersten Ort bei seiner Erzeugung verlangt. Die gewählte Erweiterung von N53 setzt u₂ = m+2d und u₃ = m+3d. Weder die Wahl des Mittelwerts noch die Wiederholung folgt aus der Wirkung.

Die Gewichtsgleichung einer neuen Spalte j liefert

    Fⱼ = 19 + H Σᵢ cᵢⱼ(uⱼ−tᵢ)²
    wⱼ = 1/8 + Fⱼ/4096.

Setze u₄ = m+xd. Die vierte Spalte enthält die fünf Kinder mit Koeffizient −8 und die ersten drei Folgeorte mit 16, −9, 1. Aus Σᵢ(tᵢ−m)=0 folgt

    W(x) = w₄ = [531 − H(d²(32x² + 2x + 11) + 8V)]/4096
    P = (w₁−18w₂+48w₃)/8
    A(x) = w₁−9w₂+16w₃−8W(x)
    rᵢ = 8d(P−xW(x)) + A(x)(m−tᵢ).

Hier bezeichnet rᵢ den Beitrag des ganzen Strangs am Kind i. Jede gemeinsame Nullstelle muss auch den Mittelwert der Beiträge zum Verschwinden bringen, also xW(x) = P erfüllen. Für x > 3 ist xW(x) strikt konkav, da die zweite Ableitung −Hd²(192x+4)/4096 negativ ist. In jedem getesteten Fall weisen rationale Vorzeichenprüfungen zwei Wurzeln nach, je eine in (5,6) und (9,11). Auf beiden Klammern gilt 0 < W < 1 und A > 0. Dafür reichen die Endpunkte wegen der strengen Abnahme von W. Es bleibt rᵢ = A(m−tᵢ). Verschiedene Zeiten innerhalb eines Strangs schliessen somit die gemeinsame Freigabe dieses Strangs aus.

## Reichen die Überlappungen aus?

Bei der hier gewählten Regel verschwindet der Mittelwert **je Strang**. Für die neun summierten Reaktionen Rᵢ = Σ_{g mit i∈g} rᵢᵍ folgt nach Vertauschen der Summen

    Σᵢ tᵢ Rᵢ = − Σ_g A_g Σ_{i∈g} (tᵢ−m_g)².

Der rechte Ausdruck ist strikt negativ, sobald eine einzige Gruppe unterschiedliche Zeiten enthält. Dieser Ausschluss gilt auch für eine beliebige Mischung der zwei geprüften Zweige. Alle Fünfermengen unter neun Kindern schneiden sich paarweise, und die ausgewählten Gruppen überdecken in jeder Geometrie alle Kinder. Also verlangt R = 0 bei positiven A_g hier Synchronität. Wegen der strikten Vorzeichen im synchronen Fall bleibt die Argumentation in einer offenen Umgebung gültig. Sie betrifft die lokale Mittelvorschrift. Eine gleichzeitige freie Wahl der vierten Zeiten über mehrere Stränge kann von ihr abweichen.

## Gesamtprüfung

Das Programm zählt die Zwischenorte im transitiven Abschluss der vollständigen Ordnung neu. Es prüft alle vergleichbaren Zeiten, alle Gewichte und für j ab den Kindern die Gleichung −Fⱼ/2+2048(wⱼ−1/8)=0. Die ersten 25 Gewichte bleiben fest bei 1/8. Jede Spalte addiert wⱼ cᵢⱼ(uⱼ−tᵢ) zu pᵢ und zieht denselben Betrag von pⱼ ab. Der Vektor an den Kindern wird mit der obigen geschlossenen Formel verglichen. Über alle Orte einschliesslich der 25 Eingänge und der vier offenen Uhren jedes Strangs prüft das Programm

    Σ pⱼ = 0
    H Σ tⱼ pⱼ = Σ wⱼ(19−Fⱼ).

Die Nullsumme allein schliesst entgegengesetzte Reste an einzelnen Kindern nicht aus. Dies sind Bilanzen der Wirkungsableitungen. Eine physikalische Energiebilanz ist offen.

## Befund und Protokoll

Die synchrone Kontrolle besteht in allen neun Geometrien. Bei allen 54 gestörten Präparationen scheitert die gemeinsame Freigabe. Weder Zeitordnung noch Gewichtsgrenzen fallen aus. Auf dem kleinen Zweig reichen die Maximalbeträge je gestörter Präparation von 0,00069504 bis 0,66892019 (gerundet nach aussen). Bei einer einzelnen verstellten Uhr enthalten 260 von 465 Gruppen unterschiedliche Zeiten, bei der Rampe und der Wechselstörung jeweils alle 465.

Lauf.txt gibt je Zeile den Fall, die Zeile der Armeingabe, den einheitlichen Zweig (1 primär, 2 Kontrolle), die Zahlen der Gruppen und gemischten Gruppen, max|R|, die Extremwerte von A, die Summen der Eingangs- und der offenen Reaktionen und R für alle neun Kinder aus. Der Zahlenteil des Fallnamens ist der Nenner von ε. Die numerische Auswertung benutzt 80 Dezimalstellen und 230 Halbierungen, die Bilanzkontrollen eine Toleranz von 10⁻⁵⁴. Beträge unter 10⁻³⁰ erscheinen als null. Die rationalen Vorzeichenprüfungen sind von diesen Rundungen unabhängig. PASS bezeichnet die korrekte Reproduktion auch der gescheiterten Abschlüsse.
