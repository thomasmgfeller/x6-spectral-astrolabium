# N909, N910 und N912 · Taylor-Einschlüsse

[Prüfplan](Pruefplan.md) · [Berechnung](taylor.py) · [Intervalle](taylor.json) · [Norm](Norm.md)

Die Berechnung verwendet die [Signalgleichungen aus N906](dritte.py) und erweitert die rückwirkende Vergleichseinheit aus N892 um die dritte Stufe. Alle Dezimalangaben sind in Modellgrössen. Die angegebenen Grenzen sind Einschliessungen.

## N909 · Zwei Eingänge, derselbe Rohwert

Am konstanten Z startet S mit w′ = −η und c₁ = +η. Beide Vergleichsarme starten mit w′ = +η und c₁ = −η. Sonst gelten Nennwerte. Im freien C1-Versuch starten alle drei Gruppen nominell. Die beiden Vergleichsarme sind innerhalb jedes Versuchs gleich präpariert und d = d′ = 0. Die beiden Kräfte an der Mitte kompensieren sich durch Eindeutigkeit. Sie sind einzeln geprüft. Die Bewegung der Vergleichsarme hinter dem konstanten Eingang hängt von keinem vorgeschalteten X ab. Für die Graphprüfung dieser Zeugen setzt collision die sechs ungewählten X in Ruhe, kontrolliert die 232 zulässigen C0-Einbettungen der Nullprobe und die 48 C1-Einbettungen des Ja-Versuchs. Gleichzeitige Abgriffe ohne Lesefehler sind im alten Fenster zugelassen.

| Versuch | Zeitpunkt | D_L untere Grenze | D_L obere Grenze |
|---|---:|---:|---:|
| C1 frei | 0,00548 | −0,005200228263 | −0,005200216766 |
| konstantes Z | 0,01000 | −0,005230170041 | −0,005230142174 |
| C1 frei | 0,00549 | −0,005247851072 | −0,005247839539 |

Der ganze mittlere Einschluss liegt unter dem ersten und über dem dritten. Der freie Rohwert ist stetig. Folglich nimmt er zwischen den angegebenen freien Abgriffen den tatsächlichen Wert des konstanten Versuchs an. Eine Funktion dieses einzelnen Wertes müsste dort zugleich Ja und neutral ausgeben. Das widerlegt die garantierte Entscheidung aus D_L allein im ganzen früheren Zeitfenster. Der Beweis setzt verschiedene zulässige Abgriffzeiten voraus. Er trifft keine Aussage über die zusätzliche Bedingung einer lokalen Rotorphase.

## Simultane Fehler und Kräfte

Die Anfangsintervalle in prep umfassen alle freien Lagen, Geschwindigkeiten, Rotoren, Gegenkörper und Wärmespeicher im Prüfplan. Nur vorgeschriebenes Z inklusive seiner Ableitung bleibt exakt. Die Vergleichseinheit beginnt mit unabhängigen Intervallen für d, d′ und beide vollständigen Arme. Ihre Bewegung erfüllt 1000d″ = R₊ − R₋ mit R = −8m_W(w−z) und z = 0,50 ± d. Diese Gleichung wird zusammen mit beiden Armen in jeder Taylorordnung ausgewertet. Die beiden Vorzeichenmuster des N906-Nullversuchs liegen in dieser Box.

Eine gemeinsame Intervallzeile für drei Kopien begrenzt jede Kopie einzeln. Wenn die Beiträge der Kopien in [a,b] liegen, liegt ihre Summe in [3a,3b], auch bei unabhängiger Störung. Das gilt für jeden Koeffizienten der Faltungen. Beispielsweise umfasst −27 mal das Intervall von (g−r)² die Summe der drei Beiträge −9(gⱼ−rᵢ)² bei festem j. Die Reaktion am einzelnen rᵢ verwendet −27 mal das Produktintervall von m_G und (g−r), da dort über die drei Schieber j summiert wird. Bei m_Z stehen −6zx + 3x² innerhalb der Intervallrechnung für die Summe von −2zxᵢ + xᵢ². Die gleiche Argumentation gilt für die drei gewählten X, die drei Schieber und Ausgänge jeder Stufe und die Faltungen der Rückkräfte. Die Rechenvorschrift erzwingt damit keine Gleichheit der Kopien. Die gesonderte Graphprüfung muss zusätzlich die sechs ungewählten X und die Halter einschliessen.

Die 16 Schritte der Länge 1/1600 beginnen mit einem erweiterten Zustandskasten. In jeder Komponente liegt Schrittweite mal maximaler Feldbetrag strikt unter der Erweiterung. Ein erster Austritt innerhalb des Schritts ist unmöglich. Die polynomialen Felder sind lokal Lipschitz, die endliche Folge der Einschlüsse sichert Existenz und Eindeutigkeit bis 0,010. Die Grade 0 bis 7 stammen aus dem Anfangskasten des Schritts. Grad 8 auf dem erweiterten Kasten umfasst den Taylorrest. Jede Intervalloperation auf dem Raster 10⁻⁵² rundet nach aussen. Die geschlossenen Schritte werden mittels Horner-Auswertung vollständig erfasst.

Im Signalarm enthält tube zuerst elf Lagen, elf Geschwindigkeiten und zweimal (c, Ω, Q), danach die 13 Lasten aus dritte.series. Über alle Betriebsarten sind die dort aufgeführten Kräfte und Drehmomente im Betrag kleiner als 361. Die Wärmen bleiben unter 0,000065. Wärme beginnt nichtnegativ und hat eine quadratische, nichtnegative Ableitung, auch wenn ein Einschluss eine kleine negative Untergrenze besitzt. Die Drehgeschwindigkeiten bleiben zwischen 9,94 und 10,01. Für Nichtnull prüft run die gerichtete Z-Trennung über 0,0005 auf dem ganzen alten Fenster.

In reference folgen auf d,d′ die Zustände von + und − mit je 22 Einträgen ab Index 2 und 24. Ab 46 und 78 folgen die je 32 Prüfwerte für beide Arme. Jede Liste enthält die Eingangskraft R, vier einzelne Wandlerkräfte, die 14 Beiträge F vor Division durch die Trägheiten, fünf Spaltengrössen und acht Ordnungsabstände. Die zwei weiteren Abstände y−s und l−g werden direkt kontrolliert. Alle diese Kräfte und Momente bleiben im Betrag unter 248, die Einzellasten an der Mitte unter 28 und ihre Differenz unter 0,056. Die Spaltengrössen liegen zwischen 68 und 69. Die Drehgeschwindigkeiten bleiben zwischen 9,96 und 10,01, die Wärmen unter 0,000038.

## N910 · Das Ereignis legt das Zeitintervall fest

Für jeden Rotor in S wird die eingeschlossene Geschwindigkeitsreihe schrittweise integriert. Auch der variable Restbeitrag liegt nach Integration zwischen den Integralen seiner beiden Koeffizientengrenzen, weil die lokale Schrittzeit nichtnegativ ist. Die aufsummierte Phasenänderung wächst strikt. Sie beginnt bei null und überschreitet bis H die gesamte durch Anfangs- und Markenfehler erweiterte Zielspanne von 0,074998 bis 0,075002 rad. Eine zweite Umdrehung ist ausgeschlossen.

events verengt die zeitliche Untergrenze nur bei einer nachgewiesenen Phase unterhalb der ganzen Zielspanne, die Obergrenze nur bei einer Phase darüber. Der Nachlauf erweitert sie anschliessend um 5·10⁻⁸. Für beide Abgriffe eines Orts gilt derselbe Anfangsphasenfehler. Ihre Zeitdifferenz ist daher höchstens 2·10⁻⁶ geteilt durch die untere Winkelgeschwindigkeit zwischen den Marken plus 5·10⁻⁸. Über alle 15 Kombinationen von Profil und Betrieb beträgt diese Grenze weniger als 2,502·10⁻⁷. Alle Abgriffe liegen zwischen 0,007499819 und 0,007501324 und somit innerhalb der N904-Hülle. W und Y verwenden Rotor 1, L Rotor 2 des Signalarms. Die Grenzen gelten je Paar. Eine Gleichzeitigkeit der zwei Rotoren wird nicht benötigt. Die Abfrage bleibt ideal kraftfrei.

## N912 · Ablesung

raw umfasst die Differenz der synchronen Reihen über das jeweilige Ereignisintervall. Zum Rohwert kommen für read beidseitig 0,00002003 und 3·10⁻⁷ mal die absolute Beschleunigungsschranke des Plusarms. Die benötigten Einträge in reference liegen bei 52, 55 und 58, gezählt ab null. Die folgenden Grenzen enthalten diese Fehler. Die Toleranz der Schwelle und die Reserve werden anschliessend gegen die Grenzen geprüft.

| Betriebsart | W | Y | L |
|---|---:|---:|---:|
| Null, Betrag höchstens | 0,000087907 | 0,000872308 | 0,004946893 |
| −50, Betrag mindestens | 0,003773992 | 0,010690564 | 0,022734649 |
| +50, Betrag mindestens | 0,003774179 | 0,010691017 | 0,022735544 |
| +100, Betrag mindestens | 0,007636445 | 0,022254680 | 0,050417459 |
| C0, Betrag mindestens | 0,005964273 | 0,017234718 | 0,038359759 |
| C1, Betrag mindestens | 0,003393852 | 0,009539495 | 0,019938530 |
| C2, Betrag mindestens | 0,007507932 | 0,021855000 | 0,049417457 |

Bei positiven Vorgaben und C1/C2 lauten die Vorzeichen (−,+,−), bei −50 und C0 (+,−,+). gap_lower vergleicht +100 gegen +50 polaritätskorrigiert zum gleichen Signalzeitpunkt über die ganze N904-Hülle. Nach beidseitigen Fehlern und bei unabhängigen Vergleichsarmen verbleiben mehr als 0,002733 an W, 0,006355 an Y und 0,009084 an L. Beide positiven Vorgaben erzeugen dasselbe Richtungssymbol.
