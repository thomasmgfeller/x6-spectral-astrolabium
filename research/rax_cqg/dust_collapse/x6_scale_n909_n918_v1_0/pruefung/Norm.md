# N911 · Welche Störungen erreichen die Anzeige?

Vor der systematischen Berechnung N912 festgelegt am 30. Dezember 2026. [Prüfplan](Pruefplan.md).

Die direkte Geschwindigkeitsableitung allein erfasst bei L den Fehler des ersten Wandlers zu spät. Wir behalten die kinetische Metrik von N901 und nehmen an allen drei Anschlüssen den zweiten Zeitgrad des Geschwindigkeitsflusses bei eingefrorenen Lagen hinzu. Er erfasst den kürzesten Weg W → Y → L. Der bewegliche Gegenkörper gehört jeweils zur Kopplung. Die Gerätegeometrie einschliesslich der zwei aneinander angeschlossenen Wandler ist bei der Konstruktion bekannt. Das verlangt bei L auch die Daten des vorgelagerten Wandlers. Die Norm braucht im Betrieb weder dessen Zustand noch eine gemeinsame externe Zeit.

Für v=(w′, y′, l′, c₁, c₂) seien a=w′−c₁ und b=y′−c₂. Aus den Wandlerkräften bei Ω₁=Ω₂=10 und dem Gegenimpuls folgt

    Av = (−a, −1600a−b, −1600b, 1,601a, 1,601b).
    M = diag(1,1,1,1000,1000)
    rᵢ(t) = eᵢ (I+tA+t²A²/2)
    gᵢ² = (1/H) ∫₀ᴴ rᵢ(t) M⁻¹ rᵢ(t)ᵀ dt, H=0,010.

Die Rotorableitungen nach den Geschwindigkeiten verschwinden am Nennstart ebenso wie die Kraftableitungen nach den Rotorfehlern. Das Quadrat des Zeilenfunktionals maximiert sich auf der kinetischen Einheitskugel nach Cauchy–Schwarz zum Integranden. Zwei getrennte Arme verdoppeln Zähler und Anfangsnorm. Die führende Fernwirkung an L ist 1600²t²a/2. Das ist eine Konstruktionsskala für die Auslegung. Sie ersetzt weder die volle nichtlineare Mechanik noch deren Fehlerprüfung.

Für die gemeinsame normierte Schwelle kη sei Nᵢ die Nullobergrenze nach Lesefehlern und Sᵢ die gerichtete Nichtnulluntergrenze nach Lesefehlern. Mit m=10⁻⁶ und ε=0,005 ist der hinreichende offene Bereich

    maxᵢ (Nᵢ+m)/((1−ε)gᵢη) < k < minᵢ (Sᵢ−m)/((1+ε)gᵢη).

**Einziger Kandidat k=20.** Die bekannte gestörte Null bei Y im Vorblock beanspruchte bis rund 14 normierte Fehlereinheiten. Für die zusätzliche Rückwirkung setzen wir vorab die nächste volle Zehnerstufe an. Zur Grössenprüfung am dritten Anschluss liefert der bekannte Fehler 4η im ersten Relativtempo zum Markenzeitpunkt 0,0075 im führenden Term etwa 288η roh, bei g_L um 58 etwa 5η normiert. Das sind Entwurfsargumente und keine Fehlerschranken. Weder die Zahl 20 noch die Zeitgradwahl folgen zwingend aus der Dynamik. Keine Änderung nach N912. Neutral bis einschliesslich 20ηgᵢ, sonst polaritätskorrigiertes Vorzeichen.
