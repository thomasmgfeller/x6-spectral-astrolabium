# N18 · Vorabplan für eine spätere Kontrolle der Beschleunigung

## Reichweite und Eingaben

Falls N17 keine gemeinsam geeichte X6-Geschichte liefert, bleibt die native Prognose gesperrt. Wir prüfen dann eine notwendige methodische Vorstufe. Wie stark trennen sich bei längerer Beobachtung vier aus denselben drei frühen Radien folgende Prognosen? N12 endete bei τ = 1 und testete nur die Radien. Als positive Kontrolle für die beiden gravitativen Verfahren ist die Familie der Zielgesetze bekannt. Ein Treffer beweist keine Entstehung von Gravitation und unterscheidet die radiale Bewegung auch nicht von Newtons Nullenergiefall.

Die klassische Referenz von N12 gilt in G = c = 1. Mit Anfangsradius 10 wird R^(3/2) = 10^(3/2) − 3τ√(2M)/2 verwendet, dazu die positive Einwärtsbeschleunigung a = M/R². Auch für M = 1,8 ist R(8) > 2M. Der Vakuumtest verwendet konstant 10 und a = 0. Zeiten sind exakt. Radien werden auf 10⁻⁹ und Beschleunigungen auf 10⁻¹² gerundet, nächste ganze Taktzahl mit geradem Gleichstand. Rechenpräzision 80 Dezimalstellen. Die Kontrolle muss die Lage der wahren Referenzen in den jeweiligen Rundungsintervallen unabhängig bestätigen.

Vor der Auswertung wird ein 32-Byte-Startwert einmal aus dem Betriebssystem bezogen. Das Raster [0,15, 1,80) mit Schritt 10⁻¹² wird in 24 gleich breite Bänder geteilt. Python 3.12 random.Random mit dem hexadezimal als Integer gelesenen Startwert zieht in aufsteigender Bandreihenfolge je eine ganze Position in jedem Band. Vakuum wird angefügt, dann mischt derselbe Generator einmal. Keine Neuziehung. Identifikatoren sind laufende Nummern nach dem Mischen.

## Prognosen und Öffnung

Die Eingabe ist je Fall die ID und nur die drei Radien R₀, R₁, R₂ zu 0, h = 1/8 und 2h. Prognosen gelten für τ = 1, 4, 8. Die beiden letzten Zeiten liegen ausserhalb der N12-Prüfung. Keine Änderung der Modelle, Messregeln oder Zeitskalen nach Öffnung.

1. Gerade G durch R₀ und R₂, a = 0.
2. Parabel P durch alle drei Werte. Die Einwärtsbeschleunigung ist A = (2R₁ − R₀ − R₂)/h².
3. Kontrollmodell D mit M_D = A R₁². Die gemittelte Beschleunigung wird näherungsweise dem Mitteltakt zugeordnet. Fortsetzung ab R₀ mit dem marginal gebundenen Referenzgesetz und dieser frühen Massenschätzung. Die Anfangsgeschwindigkeit ist darin bereits gebunden.
4. Kontrollmodell Y mit M_Y = (2/9)[(R₀^(3/2) − R₂^(3/2))/(2h)]². Dasselbe Gesetz linearisiert in R^(3/2). Diese Kontrolle kennt die genaue Modellfamilie und kann aus zwei Radien die Masse schätzen.

Die Referenz erzeugt zuerst ausschliesslich die Eingaben. Plan, Programme, Seed-Prüfsumme, Eingaben und Prognosen werden vor der ersten Zielerzeugung mit SHA-256 festgehalten. Der Seed liegt bis zur Öffnung ausserhalb des Prognoseordners, anschliessend wird er für die Reproduktion offengelegt. Die Trennung erfolgt organisatorisch in derselben Arbeitsumgebung. Sie ist weder externe Verblindung noch unabhängige Präregistrierung.

## Entscheidung

Je positive Masse und Termin berechnen wir den relativen Wegfehler |R_prognose − R_ziel|/(R₀ − R_ziel) und den relativen Beschleunigungsfehler |a_prognose − a_ziel|/a_ziel. Bezugsgrössen sind die gerundeten Anzeigen. Ein Verfahren besteht die interne Schwelle nur dann, wenn beide Fehler in allen positiven Vergleichen höchstens 0,1 % betragen und das Vakuum exakt konstant bleibt. Die Schwelle dient der Modellunterscheidung, sie ist kein P3-Kriterium. Wir veröffentlichen alle Überschreitungen und alle Rohwerte. Zusätzlich prüfen wir vorab die Vermutung, dass P beim Weg bis 1 noch für alle Fälle unter 0,1 % bleibt, bis 8 aber mindestens einmal darüber liegt. Die Zeiten desselben Falls sind abhängig, die gezogenen Fälle keine Beobachtung realer Sterne. Die vollständige Prognose wird auch bei Fehlschlag publiziert.
