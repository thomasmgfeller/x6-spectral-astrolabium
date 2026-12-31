# SW24 · Unabhängige Gegenbeispiele und Rückwirkung

[Festlegung](Pruefplan.md) · [Rechnung](kritik.py) · [Ergebnisse](kritik.json)

Der Vergleich prüft physisch unterschiedliche Verläufe am Anschluss. Jeder Versuch bleibt im Register. Die beiden Rückleser sind intakt, alle festen Verzögerungen kompensiert und beide Uhren fehlerfrei, soweit nicht anders angegeben. Der Beobachter erhält allein die Marken. Die angegebenen elektrischen Querungen dienen nur der Gegenrechnung.

## Zwei ununterscheidbare Paare in P

| Leitung | Rechteckbeginn in ns | Reale steigende Querungen bei 250 mV in ns | H | W |
|---|---|---|---|---|
| START | 4,50 | 4,604087 | 5 | 5 |
| START | 4,50 und 7,75 | 4,604087 und 7,822910 | 5 | 5 |
| Gleichbleibender Ereignisport | 27 | 27,104087 | 27 | 27 |
| Derselbe Port | 27 und 33 | 27,104087 und 33,104087 | 27 | 27 |

Beim Doppel-START fällt der Pegel vor dem zweiten Puls während 0,25 ns auf unter 100 mV. Beide Flanken sind getrennt, liegen in [2,8) und erreichen den Aktoreingang. Beide Zweige bestätigen genau die vorgesehene einzelne Marke 5. Daraus folgt keine Aussage über die Zahl emittierter Photonen. Beim Doppelereignis liegen beide Querungen in regulären, verschiedenen Takten. Der richtige Status ist mehrfach, die erfasste Ausgabe jedoch ein einzelnes gültiges Zeichen. Keiner der Fälle erfordert manipulierte Dateien, einen Ausfall der Treuhand oder eine kompromittierte Uhr.

Die Zeitabstände liegen im Innern beider Sperrintervalle. Die Laufzeiten bis zum Anstieg nehmen bei festen Impulsen monoton mit der Schwelle zu. Selbst bei 225 und 275 mV liegen die zweiten Querungen vor dem frühesten Ende der Erholung. Die Zeugen sehen also auch bei verschiedenen Schwellen im erlaubten Band jeweils nur die erste Flanke. Ein späterer vollständiger Datenabgleich kann aus diesen zwei identischen Markenfolgen keine eindeutige Zahl der Anschlussereignisse gewinnen.

## Weitere Abgrenzung

- Bei Beginn 27 und 35,5 ns sieht H beide Flanken, W nur eine. Der Abgleich sperrt. Löscht ein einzelner fehlerhafter Hauptzweig die zweite Marke schon vor A und B, stimmen die Spuren wieder überein. Bei 27 und 39 ns sehen beide Zweige den Doppelimpuls. Bei Beginn 27 und 29 ns ist das durchgehende Hoch nur ein Impuls.
- Zeitfehler +0,5 und −0,5 ns ergeben für das Paar 27 und 33 die Marken 28 und 27 im selben Takt. Der Konflikt bleibt verborgen. Schon ohne Drift kann eine einzelne physisch zu frühe START-Querung bei 1,804087 ns als 2 ns erscheinen. Die Anwendung der Fensterregel auf gerundete Marken garantiert die physische Fensterregel an der Grenze nicht.
- Ausserhalb P kann eine gemeinsame Verschiebung von +10 ns beide Marken von 27 auf 37 verlagern. Ebenso ist die gemeinsame Unterdrückung eines Ereignisports bei weiterlaufenden STARTs und vollständigen Leeraufzeichnungen von echter Leere ununterscheidbar. Bei Fehlen ganzer Aufzeichnungen muss der Prüfer sperren. Eine gemeinsame Spannungsstörung wird hier nur in ihrer möglichen Wirkung auf die Ausgänge modelliert.

## Eigenständige Kontrolle der Belastung

Die dezimale Rechnung mit 48 Stellen benutzt geschlossene Ausdrücke für höchstens zwei Impulse. Für Plateau A und Zeitkonstante τ sei B = A(1−exp(−3/τ)) der Scheitelwert in Volt bei Zeiten in ns. Liegt das Tal L = B exp(−g/τ) nach einer Pause g unter der Schwelle V, dauert der zweite Anstieg ab dem erneuten Einschalten τ ln((A−L)/(A−V)). Bei nichtpositiver Pause gibt es nur eine zusammenhängende Ansteuerung. Die Rechnung rundet erst zur Bildung der Zeitmarken und zur Ausgabe.

| Grösse eines isolierten Pulses | Hauptlast allein | Mit Zeuge |
|---|---:|---:|
| Plateau in V | 0,500000 | 0,498753 |
| Zeitkonstante in ns | 0,100000 | 0,149626 |
| Abfallzeit vom Scheitel auf 250 mV in ns | 0,069315 | 0,103339 |
| Energie aus der Quelle in pJ | 31,000000 | 31,567341 |

Die Quelle liefert 20·(3−A·f) pJ mit f = 3−τ(1−exp(−3/τ)) bei diesen Zahlenwerten. Der 10-kΩ-Widerstand setzt einschliesslich Abklingen A²·f/10 = 0,070904 pJ um. Die zusätzliche Quellenenergie ist grösser, weil auch das Ladeverhalten des Knotens verändert wird. Die Elektronik hinter dem Eingang ist in diesem passiven Vergleich nicht enthalten.

**Rückwirkung an der Auflösungsgrenze.** Bei einer Pause von 0,09 ns fällt die Hauptlast allein unter 250 mV. Mit angeschlossenem Zeugen bleibt der Pegel darüber. Bei 275 mV entstehen im belasteten Fall wiederum zwei Querungen. Damit kann schon die Anwesenheit des Zeugen die Zahl der Schwellenquerungen verändern. SW21 bezieht sich auf den belasteten Anschluss. Für die Widerlegung genügen die beiden deutlich getrennten Flankenpaare oben unabhängig von diesem Grenzfall.
