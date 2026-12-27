# N125–N127 · Was zeigt der Speicher an?

## N125 · Ein lokales Register kann im Idealfall die Schicht verraten

Wir verwenden exakt die geschlossene Anfangsbelegung aus [N121](../speicher/Herleitung.md). Das Register von A nach j Schritten hat für j ≥ 1 den vollständig gekürzten Nenner **5ʲ**. Denn z_A(1) = 4/5. Alle Komponenten nach m Schritten haben Nenner, die 5ᵐ teilen, da jede Mischung den Nenner höchstens um Faktor fünf erweitert. Die Leitung bringt an A bei j ≥ 3 einen Ausgang aus dem Schritt j−3 an. Sein Nenner teilt 5^(j−2). In den Schritten 1 und 2 ist der Eingang null. In

    5^(j+1) z_A(j+1) = 3 · 5ʲ z_A(j) + 4 · 5ʲ u_A(j)

ist der zweite Summand für j ≥ 1 durch fünf teilbar, der erste nach Induktion nie. Damit ist das Alter seit der Präparation aus einem einzigen exakten Bruch erkennbar. Die volle Zustandsfolge kann sich ebenfalls nie wiederholen.

Diese Kodierung verlangt beliebig grosse Nenner bei beschränkter Amplitude. Schon die Abbildung auf ganzzahlige Klassen floor(128·(1+z_A)) liefert für Schicht 19 und 23 dieselbe Klasse 110. Jede endliche Zahl von Anzeigen wiederholt sich irgendwann. Auch bei unendlicher Genauigkeit sind dieselben Zustände mit beliebiger positiver Dauer je Übergang vereinbar. Ein normierter Schritt oder die vorgegebene Zeitdifferenz 1/16 ist eine zusätzliche Eichung. Weder eine physikalische Ablesung ohne Rückwirkung noch Eigenzeit folgt daraus.

## N126 · Versuch mit einer zusätzlichen lokalen Rate

Die Stationsgraphen schreiben zwei Ereignisse je neuer Schicht vor. Der Übergang produziert weder die nächste Schicht noch ein physisches Volumenelement. Wir testen daher getrennt eine ausdrücklich postulierte Ausleseregel. Auf Intervall j sei h die Phase von 0 bis 1 und η=(j+h)/256 eine von aussen gesetzte konforme Koordinate. Die positive Intensität pro konformem Vierervolumen sei

    f(η) = 1 + z_A(j)² h³ (1−h)³.

Die Regel nutzt nur das zu Beginn bekannte Register. Sie erzeugt C²-Anschlüsse, da der Zusatz an beiden Enden bis zur zweiten Ableitung verschwindet. Die Energiebilanz gibt 1 ≤ f ≤ 65/64. Pro konformer Raumzelle vom Volumen eins ergibt sich als erwartete Zahl im Intervall (1 + z_A(j)²/140)/256 durch direkte Integration. Es handelt sich um ein mögliches zusätzliches Poisson-Modell ohne Rückwirkung. Es wurde kein Ereigniswachstum aus der Wirkung hergeleitet. Insbesondere ist f keine physikalische Dichte.

## N127 · Auch die zusätzliche Rate wählt keine Geometrie aus

Wie im [Vergleich N114–117](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/14990cc30f98a7f21a3797430b3a280a814a8481/research/rax_cqg/dust_collapse/x6_scale_n109_n118_v1_0/pruefung/skala/Herleitung.md) wählen wir flache konforme Metriken a²(−dη² + d𝐱²), dT=a dη. Alle drei erhalten dieselbe Registerfolge und für η ≥ 0 dieselbe Funktion f. Mit c in {0,1,2} setzen wir

    a = 1 + η + c η²/2,     n = f/a⁴.

Das definiert drei positive Dichtegesetze. Sie können auch lokal durch n′ = n(f′/f − 4a′/a) mit n(0)=1 realisiert werden. Alle haben n′(0)=−4 und H(0)=1. Ordnung und Poisson-Mass in den konformen Koordinaten stimmen überein. Aus q = −a (d²a/dT²)/(da/dT)² = 1 − a a″/(a′)² erhält man rechtsseitig am Anfang q = 1−c. Also sind Abbremsen, gleichförmige Expansion und Beschleunigung **am Anfang** verträglich. Die Dichten sind gezielt zum Vergleich konstruiert. Ein unabhängig vorgegebenes Dichtegesetz oder eine Messung physischer Zeit könnte sie trennen.

Der [Test](test.py) kontrolliert 257 Registerwerte und 3 084 rationale Stichproben einschliesslich gemeinsamer Intervallgrenzen. Die Identitäten gelten durch die obige Rechnung auf dem ganzen Bereich. Keine astronomischen Daten, keine eigenständige Druckvorhersage.
