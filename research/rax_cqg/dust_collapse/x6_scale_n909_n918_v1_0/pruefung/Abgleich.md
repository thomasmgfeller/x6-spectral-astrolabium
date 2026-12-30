# N910–N912 · Gemeinsamer Test und Grenzen

[Plan](Pruefplan.md) · [Skala](Norm.md) · [Taylor](Taylor.md) · [Integral](Integral.md) · [Rechnung](norm.py) · [Zahlen](norm.json)

## Zwei Rotorsignale statt einer laufenden Referenzzeit

Bei positiver Winkelgeschwindigkeit Ω überschreitet die Phase die beiden Markierungen jedes Paars genau einmal im untersuchten Abschnitt. Das Phasenintegral bis zum Durchgang liegt zwischen 0,074998 und 0,075002. Der gleiche Phasenstart fällt beim Vergleich zweier Durchgänge desselben Rotors heraus. Bei Ω > 9 und unabhängigem Nachlauf bis 5·10⁻⁸ ist der Versatz höchstens 2·10⁻⁶/9 + 5·10⁻⁸ < 3·10⁻⁷. Die Rechnung schliesst die Ablesezeiten je Bahn enger ein. Aus den Integralhüllen, nach aussen gerundet, folgen für W und Y 0,007499818 bis 0,007500321 und für L 0,007500448 bis 0,007501372. Die Messungen an beiden Rotoren müssen untereinander nicht gleichzeitig sein. Kein Test steuert den Abgriff über den bekannten Sollwert.

Bei identischem z und identischen lokalen Starts stimmt das Feld hinter z überein. Die Eindeutigkeit liefert Kontrolle A auch nach Verlängerung. Für z konstant und identische Vergleichsarme bei ruhender Mitte gilt d=0 durch Symmetrie. Unabhängige Startfehler brechen diese Symmetrie und sind in beiden Rechnungen zugelassen. Die idealen Ablesevorgänge verändern die Bewegung nicht.

## Sicherheitsprüfung für den Graphen

[graph.py](graph.py) wertet beide vollständigen Bewegungshüllen separat aus. Für jeden der sechs ungewählten X gilt bei x=X−T die Gleichung x″=−16(M+16x²)x. Für R=2·10⁻⁶ bleibt 10⁻⁶+Hη+8(|M|+16R²)RH² streng kleiner als R. Kein erster Austritt bis H. Im Gegensatz zum nominalen N906-Test erhalten diese Orte daher eigene Intervalle. Für die gewählten X und gleichartigen Schieber und Ausgänge umfassen Dreifachsummen beliebige drei Werte in der jeweiligen Hülle. Der Vergleichsmechanismus hat eigene Lastprüfungen ausserhalb des Signalgraphen.

[graph.json](graph.json) kodiert pro Matrix die neun Eintragszahlen in Zeilenfolge und 84 Tripel in lexikographischer Reihenfolge der Kantenkopien. Ein Strich bezeichnet gesperrte Enden, die Ziffern zählen gemeinsame Eltern. Bei jeder der 72 Umbenennungen wandern Kopien und Sperren mit. Die 55 Matrizen führen zu 332 640 transportierten Kombinationen. Auf dem ursprünglichen Satz bleiben 232 + 48 + 16 = 296 Eingaben. Alle späten Spalten schützen die 118 alten Orte und 36 Ziele. Die Reaktionen an 98 und 197 bleiben identisch. Beide Rechnungen liefern Gewichte innerhalb [0,0080428132175 bis 0,3800109843634], die Graphspitze liegt unter 22 325. Zusätzliche Kräfte an Z, W, Y und L werden mit den jeweiligen Graphkräften addiert und gegen 25 000 geprüft. Jede Hülle überdeckt sämtliche fünf Betriebsarten.

## Schwellenabstand

Die folgenden Angaben sind Millionstel des rohen Impulses. Die ungünstigeren Grenzen aus beiden Berechnungen sind nach aussen gerundet. Die Schwelle besitzt bereits ±0,5 % Toleranz.

| Ort | Null höchstens | Schwelle | Nichtnull mindestens | Reserve mindestens |
|---|---:|---:|---:|---:|
| W | 89,159 | 198,014 bis 200,005 | 3391,659 | 108,855 |
| Y | 890,328 | 1825,150 bis 1843,494 | 9523,046 | 934,822 |
| L | 5029,728 | 11543,437 bis 11659,452 | 19857,619 | 6513,709 |

Die Reserven stammen aus den ungekürzten Grenzen. Der gemeinsame hinreichende offene Bereich enthält 9,768 < k < 34,060. Die vorab gewählte 20 liegt darin. Dies ist kein Optimalitätsbeweis. Der Vergleich beruht auf zwei verschiedenen Integrationen desselben Modells mit gemeinsamer Zieldefinition. Keine externe Replikation. Der Wechsel von Auslösezeit und Norm zusammen isoliert keine einzelne Ursache.
