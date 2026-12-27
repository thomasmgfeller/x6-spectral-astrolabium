# N61 · Ein unendlicher Weg und die Bedingung für seinen Eintritt

## Übergang

Wir rechnen in der Skalenzeit u von N56, ohne Division durch die Startlücke d aus N59. Setze H = 19/3528. Die Uhrreaktion p ist die Ableitung der Wirkung nach u, dividiert durch H. Die Zusatzwirkung aus N44 mit b = 1/8 und k = 2048 bleibt eine Modellannahme. Ein neuer Ort x trägt den Term

    −w(19 + H Σ Cᵢ(x−vᵢ)²)/2 + 1024(w−1/8)².

Der fortzuschreibende Zustand besteht aus vier streng geordneten Zeiten v₁ < … < v₄ und den vier noch offenen Reaktionen p. Vorherige Gewichte im offenen Intervall (0,1) bleiben im Protokoll, ebenso die festen Eingangsreaktionen. Sie werden nicht als freie Parameter nachgestellt. Alle abgeschlossenen inneren Uhren müssen bereits Reaktion null haben. Ab dem fünften Folgeort wirkt nur die reine Kette, ohne Querverbindungen. Mit C = (−8,16,−9,1), B = Σ Cᵢvᵢ, D = Σ Cᵢ(x−vᵢ)² gilt

    w = (531 + H D)/4096,   x > v₄,    0 < w < 1,
    rᵢ = Cᵢ w (x−vᵢ),       8(x−v₁) w = p₁,
    v′ = (v₂,v₃,v₄,x),     p′ = (p₂+r₂,p₃+r₃,p₄+r₄,Bw).

Die Gewichtsgleichung ist affin in x, da Σ Cᵢ = 0. Für B = 0 bleibt eine lineare Freigabegleichung bei gültigem Gewicht. Das Vorzeichen der Steigung bezieht sich stets auf die Funktion 8(x−v₁)w bei festem Eingangszustand. Es gilt Σ p′ = Σ p und v′·p′ − v·p = −w D. Eine globale Nullsumme verlangt zusätzlich das linke Ende.

Bezeichnet E₀ die im jeweiligen Versuch zugelassenen Zustände und Eₙ₊₁ die Zustände in E₀ mit wenigstens einem Nachfolger in Eₙ, dann erlaubt genau der Schnitt aller Eₙ eine unendliche Folge. Denn bei höchstens zwei Nachfolgern eines Zustands mit beliebig langen Pfaden muss einer wieder beliebig lange Pfade erlauben. Diese Existenzcharakterisierung liefert noch keine lokale Wahlregel. Sie verlangt weder unbeschränktes u noch Stabilität.

## Konstruktion und Zweige

Die gleichförmige Familie von N44 lässt sich in diesen Variablen direkt realisieren. Für a = Hs², s > 0 und a < 531/19 sei

    W = (531−19a)/4096,   vᵢ = t + (i−1)s,   p = sW (32,−16,2,1).

Einsetzen von x = t+4s ergibt B = s, D = −19s², w = W, r = sW(−32,48,−18,1). Somit verschiebt sich t um s und p bleibt gleich. Die Randreaktion summiert sich zu 19sW. Das Moment wächst um 19s²W. Per Induktion wächst u unbegrenzt. Man kann allein aus dem letzten Abstand x = 2v₄−v₃ wählen, solange die Familie vorliegt. Diese Zusatzregel folgt nicht aus der Stationarität.

Bei variablem R = x−v₁ gilt 4096w = 531−11a−2HsR. Die beiden algebraischen Lösungen lauten R = 4s und R = (531−19a)/(2Hs). Die zweite ist genau für a < 531/25 zeitlich zulässig und hat dann Gewicht 8a/4096. Bei a = 531/27 fallen beide zusammen, die Steigung verschwindet. Unterhalb dieses Werts ist die Gitterlösung die kleinere, oberhalb die grössere. Eine Doppelwurzel kann als algebraischer Schritt gelten, sie erfüllt das Einfachheitskriterium des Stabilitätstests N44 nicht.

Eine endliche Präparation besteht aus acht Orten in gleichem Abstand mit vier festen linken Zeiten. Die ersten vier Gewichte seien als Eingaben 1/8, wie bei fest vorgegebenem Rand. Ab Ort fünf folgt jedes Gewicht aus allen vier Vorgängern. Die vier rechten Uhrreaktionen ergeben genau den Zustand oben. Die ersten vier tragen die Gegenreaktion mit Summe −19sW. Alle zusätzlich ins Innere gerückten Orte ab Ort fünf sind frei. Alternativ kann man auch die ersten vier Gewichte aus den verkürzten Spalten bestimmen. Dann entstehen die Zähler 531 + a m mit m = 0,1,−35,109 über 4096. Für diese Variante verlangen wir a < 531/35. Die linken Zeiten bleiben fest. Beide Varianten sind andere Präparationen als N56. Die endlichen Störtests von N45 geben keine Aussage zur nichtlinearen Stabilität dieser ganzen Familie.

## Rückrechnung auf einer Steigungsseite

**Aussage.** Verfolge einen einzelnen unverzweigten Strang mit mindestens zwei direkten Kindern als gemeinsamen Vorgängern des ersten Folgeorts, wie in N56. Die erste Uhr u₁ hat bei Geburt Reaktion null. Am vierten Folgeort koppeln ausser den ersten drei Folgeorten ausschliesslich die Kinder mit Koeffizient −8. Ab Ort fünf gelte der obige Übergang. Dann ist ein exakter Eintritt in die gleichförmige Familie ausgeschlossen, sofern die Steigungen aller Schritte ab Ort fünf bis zum Eintritt und die des Zielgitters gemeinsam nichtnegativ oder gemeinsam nichtpositiv sind. Das gilt auch bei individuell gewählten ersten Abständen und verschiedenen Kinderzeiten.

**Beweis.** Liegt der Folgezustand auf dem Gitter, so enden seine Zeiten mit x und die vorherigen drei liegen um s, 2s und 3s zurück. Der unbekannte frühere Abstand R = x−v₁ ist grösser als 3s. Die zuletzt geborene Reaktion erfüllt

    B = 8R−31s,    w = [531 + H(109s²−8R²)]/4096,
    g(R) = B w = sW.

Hier sind 31 = 16·3−9·2+1 und 109 = 16·9−9·4+1. Wegen w > 0 ist B > 0. Auf R > 31s/8 ist g strikt konkav, denn 4096 g″ = −16H(16R+B).

    g′(R) = 8(w−2HRB/4096).

Das ist zugleich die Vorwärtssteigung, weil bei festen v die Ableitung des Gewichts nach x gleich −2HB/4096 ist. Die bekannte Wurzel R = 4s hat Steigung 8(531−27a)/4096. Auf derselben Steigungsseite gibt es durch strikte Konkavität keine weitere Wurzel. Folglich liegt auch der Vorgänger auf dem Gitter. Die Reaktionen erhält man eindeutig durch Abziehen der rᵢ und p₁ = −r₁. Wiederholung führt bis zu den ersten vier Folgeorten. Dieser Rückschluss verwendet keine Gleichsetzung der vier Anlaufgewichte mit W.

Für die äquidistanten u₁,…,u₄ und Kinderzeiten tⱼ < u₁ setze dⱼ = u₄−tⱼ > 3s. Schon zwei Kinder geben

    0 < 4096w₄ = 531 + H(109s²−8Σ dⱼ²) < 531−35a,
    sW = p₄ = (8Σ dⱼ−31s)w₄ > 17s w₄.

Also W > 531·16/(35·4096) und w₄ < W/17. Wegen der freien Geburt von u₁ müsste p₁/s = w₂−18w₃+48w₄ = 32W gelten. Dann wäre w₂ > (32−48/17)W > 1, im Widerspruch zur Zulässigkeit. Damit ist die Aussage bewiesen.

Die Bedingung an die Steigung ist wesentlich für die Rückrechnung. Der Beweis entscheidet weder über einen Wechsel der Steigungsseite noch über asymptotische Annäherung, andere unendliche Folgen, Seiteneingriffe oder eine veränderte Geburtsreaktion. Aus dem Existenzbeispiel folgt keine dynamische Auswahl der Kette.
