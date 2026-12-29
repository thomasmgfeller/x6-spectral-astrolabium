# N791–792 · Unabhängige Schranke für J

[Programm](kontrolle.py) · [Vorabfestlegung](Pruefplan.md)

Die Gegenprobe braucht weder die Zahl linearer Erweiterungen der beiden Stämme noch eine feste Geburtsgrenze. Für jede zulässige Lage ihrer Verzweigungen zeigt sie

    P_CSG(J | E) ≥ 0,06406726… > 8/125 > 1/18 = P_X6(J | E).

Die linke Dezimalzahl beschreibt die berechnete **Untergrenze**. Ihr exakter Bruch steht in [kontrolle.json](kontrolle.json). Die rechte Seite folgt bei drei frischen gleichverteilten Paarungen durch Test aller 216 Tripel auf drei verschiedene Einträge je Spalte. Die Ableitung der Ziehungsannahmen gehört zu N791.

## 1. Nummerierungen als Volumen

Gib jedem der 207 konkret unterschiedenen Orte unabhängig eine gleichverteilte Hilfsvariable auf [0,1]. Jede der 207! Reihenfolgen hat gleiches Volumen. Die Forderung, dass alle Vorgänger kleinere Werte tragen, liefert das Volumen e(C)/207!. Diese Variablen haben keine Bedeutung als Staubzeit.

Für die hier geprüfte CSG-Gewichtung ist der spezifische Pfadfaktor klassenübergreifend gleich. Daher genügt nach Herausrechnen der gemeinsamen Stammsymmetrien eine Summe über die benannten Kontaktmatrizen M mit allen Rändern drei. Als Gewicht dient 9!/∏ Mᵢⱼ! mal das Volumen. Man kann sich dazu neun unterscheidbare Kontaktorte vorstellen. Genau so viele Zuweisungen der Elternpaare ergeben M. Die gewählten Stammkopien und die Aufzählungen der Zweige erzeugen über alle M dieselbe gemeinsame Vielfachheit pro konkreter Endordnung, da die Kontakte erkennbar sind. Bei dieser Summe entfällt ein zusätzlicher Automorphismendivisor.

## 2. Gemeinsame Verzweigung und ein Hilfsfall ohne p

Fixiere die Hilfsvariablen der ersten 59 Orte jeder Stammkonstruktion aus Order.stem in kern.py, soweit ihre Ordnungsrelationen gelten. Das Wort „ersten“ bezeichnet die Codeindizes. Die Variablen dürfen beliebig mit später konstruierten Orten verzahnt sein. Sei H das Maximum der Variablen an den Armstellen A7 und B7 eines Stamms. Über H liegen drei gleich gebaute Zweige. Jeder enthält zwei Dreierketten e, f, g, das gemeinsame h, zwei Zweierketten k, l und zuletzt die Orte q und r. Der Ort p des Stamms liegt über allen sechs e. Für die Kontakte werden die r verwendet.

Betrachte zunächst die drei Zweige ohne p. Jeder Zweig hat 13 Orte und alle sind unter oder gleich r. Bedingt auf die Zweigordnung erhält man seine Variablen durch Sortieren von 13 unabhängigen Uniformvariablen im Intervall [H,1] und Einsetzen nach einer unabhängig gewählten gleichverteilten linearen Erweiterung. Deshalb hat die normierte Restlänge (1−r)/(1−H) Dichte 13(1−x)¹². Die sechs Zweige sind bedingt auf die beiden Basen unabhängig. Die herausgerechneten Zweigvolumina sind für alle M gleich.

Ein Kontakt mit Enden rᵢ und r′ⱼ liefert beim Integrieren die Restlänge min(1−rᵢ,1−r′ⱼ). Alle neun Kontakte zusammen liefern das Produkt W_M dieser neun Faktoren. Der wieder eingesetzte Ort p multipliziert das Volumen jedes Stamms mit (1−H)Z, wobei Z = 1−max(e_norm) und e_norm = (e−H)/(1−H). Der Faktor 1−H ist allen M gemeinsam. Schreibe Z und Z′ für die beiden normierten Faktoren.

## 3. Warum die Schranke auch mit p gilt

Für fest gewählte lineare Erweiterungen der Zweige sind W_J und ZZ′ jeweils fallende Funktionen der unabhängigen Uniformvariablen vor dem Sortieren. Die Erwartung ihres Produkts ist mindestens das Produkt der Erwartungen. In einer Variablen folgt dies durch Mitteln von (f(x)−f(y))(g(x)−g(y)) ≥ 0 über zwei unabhängige Kopien. Sukzessives Bedingen gibt die Aussage in mehreren Variablen, da bedingtes Mitteln die Monotonie erhält. W_J hängt nur von den Maxima ab und ist unabhängig von den gewählten Zweigerweiterungen. Daher gilt die Schranke nach deren Mittelung weiterhin. Im Nenner verwenden wir ZZ′ ≤ 1.

Im einzelnen Zweig hat das spätere der zwei e unter den 20 möglichen Verflechtungen der Dreierketten die Position L = 2, 3, 4 mit Häufigkeiten 12, 6, 2. Dahinter kommen stets gleich viele Erweiterungen. Die Verteilungsfunktion des normierten späteren e ist somit der Mittelwert der Binomialwahrscheinlichkeiten P(Bin(13,t) ≥ L) über diese 20 Fälle. Bezeichne sie mit F(t). Dann gilt wegen der drei unabhängigen Zweige

    μ = E[Z] = ∫₀¹ F(t)³ dt = 1558613247391 / 2147307876000.

pmean wertet dies exakt über ∫₀¹ tⁱ(1−t)^(39−i) dt = 1 / (40 binom(39,i)) aus. Beide Stämme haben denselben Wert. Der gesuchte Anteil ist folglich mindestens μ² mal dem Anteil im Hilfsfall ohne p, jeweils bei den festgehaltenen Basisvariablen.

## 4. Gleichmässige Kontrolle aller Restlängenverhältnisse

Nenne die kürzere Restlänge der beiden Stämme A und die längere B, also 0 < A ≤ B. Verwende s = A/B. Wir dürfen dank Seitensymmetrie die kurze Seite links ansetzen. Teile alle sechs Endrestlängen durch A, begrenze sie bei eins und kürze den gemeinsamen Faktor A⁹. Links ist die Dichte 13(1−x)¹². Rechts gibt es eine Punktmasse (1−s)¹³ bei eins und auf (0,1) die Dichte

    13s(1−sx)¹² = 13 Σₖ₌₁…₁₃ binom(12,k−1) sᵏ(1−s)^(13−k) (1−x)^(k−1).

Für z rechte Enden im offenen Intervall sortiere die 3+z kontinuierlichen Restlängen aufsteigend. Pro Wort aus L und R gibt es 3! binom(3,z) z! Zuordnungen. Die übrigen rechten Enden liegen bei eins und werden nicht weiter sortiert. Die Summe über alle benannten M samt Gewichten ist gegenüber den Umbenennungen invariant. Bei jedem Kontakt erhält die kleinere der zwei Restlängen einen Exponentenbeitrag eins. Die Exponenten a summieren sich zu neun.

Die Integration beginnt bei der grössten Restlänge. Setze t = 1−x. Die bereits integrierten Orte liefern Terme mit Potenzen tᵈ der nächsten Grenze. Am neuen Ort kommt (1−t)ᵃ t^(k−1) hinzu, links mit k = 13. Entwickle (1−t)ᵃ. Für den Summanden mit Exponent l wird die neue Potenz h = d+k+l, und die Integration teilt durch h. Um ganzzahlig zu bleiben, speichert fold jeden Koeffizienten multipliziert mit d!. Der Übergang benötigt damit den ganzzahligen Faktor (h−1)!/d!. Die maximale Potenz ist 6·13+9 = 87. Am Ende normiert der Code alle Koeffizienten auf den gemeinsamen Faktor 87!.

Es entstehen für J und für die gesamte Masse Polynome in der nichtnegativen Basis sⁱ(1−s)^(39−i) mit i von 0 bis 39. Die 40 Nennerkoeffizienten sind strikt positiv. Als Kontrolle für i = 0 werden die dritten Momente der drei linken Enden direkt eingesetzt. Das kleinste Verhältnis der entsprechenden Zähler- und Nennerkoeffizienten ist

    b = 12123557763052138480 / 99696985363814206743.

Damit gilt für jedes s das Verhältnis der Polynome ≥ b. Nach Einsetzen von p folgt die Schranke μ² b > 8/125. Sie gilt punktweise für alle Basislagen mit positiven Restlängen und deshalb auch beim Integrieren beider Massen über die Basen. Nullvolumige Randfälle ändern das Ergebnis nicht.

Dieser Nachweis prüft die Ungleichheit bei J unter der in N792 begründeten Gewichtung. Er identifiziert keine neue physikalische Dynamik.
