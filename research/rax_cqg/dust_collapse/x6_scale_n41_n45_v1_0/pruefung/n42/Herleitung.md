# N42 · Wie viel Vergangenheit lässt ein Rand zu?

Die Aussagen betreffen die feste, offene Kette N37. Uhren und Randableitungen sind Teil des Zustands. Ein Rückwärtsschritt entfernt ein Ereignis aus der Beschreibung. Er ist keine zusätzliche zulässige Geburt.

## Das Bild des Vorwärtsschritts

Seien u=(t₁,t₂,t₃,y) streng aufsteigend und q der ausgehende Gradient. Schreibe Dᵢ=y−tᵢ. Für den ausgeschiedenen ältesten Wert liefert F=0

    R = (19 + 16D₁² − 9D₂² + D₃²)/8
    D₀ = √R,    t₀ = y − D₀
    B = 8D₀ − 16D₁ + 9D₂ − D₃
    w = q₃/B
    p = (8D₀w, q₀−16D₁w, q₁+9D₂w, q₂−D₃w).

Die Bedingungen R>D₁², B≠0 und 0<w<1 sind notwendig und hinreichend für genau ein Urbild des regulären Übergangs. R ist wegen D₁>D₂>0 positiv. Nur die positive Wurzel kann t₀<t₁ liefern. Einsetzen gibt F=0, und wegen B≠0 ist y die eindeutige N37-Lösung. Die Formel für p kehrt alle vier Gleichungen um und stellt damit auch die Bilanzen wieder her. Vorwärts gelten bei streng wachsenden t die Bedingungen B≠0, y>t₃ sowie 0<p₀/(8D₀)<1. Beide Richtungen sind auf ihren jeweiligen offenen Bereichen glatt. Weder die Uhren allein noch die Summe P=Σq ersetzen q.

Drei Grenzen verdeutlichen die Bildbedingung. Bei D₁,D₂,D₃ gleich 100,99,1 ist R<D₁². Bei Einheitsabständen ist B=1, ein negatives q₃ führt zu negativem w. Multipliziert man (31/8,3,2,1) mit √(152/89), dann gilt F=0 und B=0. Auch q₃=0 liefert dort keinen regulären Vorwärtsschritt.

## Eine unendliche Rückwärtsgeschichte bei festen Uhren und fester Summe

**Satz.** Für je drei aktuelle Uhrabstände im abgeschlossenen Würfel 1±0,001 und P=19/8 gibt es genau einen Gradienten q mit dieser Summe, der beliebig viele reguläre Rückwärtsschritte erlaubt. Am Einheitsraster ist er (32,−16,2,1)/8. Dort gilt allgemeiner q=(32,−16,2,1)P/19 für jedes 0<P<19. Für jedes solche feste P gilt Existenz und Eindeutigkeit auch in einer hinreichend kleinen Umgebung.

**Uhren.** Für Abstände x,z,h des Ausgangsrands ist (D₁,D₂,D₃)=(x+z+h,z+h,h). Die neue älteste Lücke ist G=D₀−D₁. Im Würfel weichen D₁,D₂,D₃ von 3,2,1 um höchstens 0,003, 0,002 und 0,001 ab. Die Formel für R liefert |R−16|<0,046, somit |D₀−4|<0,006. Die drei partiellen Ableitungen von G haben den gemeinsamen Nenner 8D₀. Die Zähler lauten

    16D₁−8D₀,   16D₁−9D₂−8D₀,   16D₁−9D₂+D₃−8D₀.

Ihre Absolutsumme ist höchstens 16,096+2,114+1,115. Der Nenner ist mindestens 31,952. Der Quotient ist kleiner als 5/8. Damit hat G gegenüber 1 höchstens 5/8 der bisherigen maximalen Abweichung. Der Würfel bleibt unter (x,z,h) ↦ (G,x,z) invariant. Nach drei Rückwärtsschritten beträgt der maximale Abstandsfehler höchstens 5/8 seines Ausgangswerts. Auch B bleibt positiv, denn |B−1|≤0,115. Die gemeinsame Zeitverschiebung ist frei.

**Ableitungen.** Nummeriere die inversen Schritte mit k≥0. Schreibe q(k+1)=p(k) und wₖ für das entfernte Gewicht. Indizes in Klammern geben den Rückwärtsschritt an. Die Inversion liefert

    q₃(k) = B(k) wₖ
    q₂(k) = q₃(k+1) + D₃(k) wₖ
    q₁(k) = q₂(k+1) − 9D₂(k) wₖ
    q₀(k) = q₁(k+1) + 16D₁(k) wₖ.

Durch Summieren ergibt sich P = A₀ wₖ + A₁ wₖ₊₁ + A₂ wₖ₊₂ + A₃ wₖ₊₃ mit

    A₀ = 8D₀(k)
    A₁ = (8D₀−16D₁)(k+1)
    A₂ = (8D₀−16D₁+9D₂)(k+2)
    A₃ = B(k+3).

Umgekehrt rekonstruieren die vier Zeilen aus der Gewichtsfolge alle q. Die fehlende Bedingung q₀(k+1)=8D₀(k)wₖ folgt aus der identischen Summe an zwei aufeinanderfolgenden Rändern. Es wurden keine Gleichungen fallengelassen.

Im Würfel liegen die A um höchstens (0,048, 0,096, 0,114, 0,115) neben (32,−16,2,1). Löse jede Summengleichung nach wₖ auf und fasse alle rechten Seiten als Abbildung T auf den beschränkten reellen Folgen auf. Ihre Lipschitzkonstante in der Supremumsnorm ist höchstens 19,325/31,952 < 5/8. Die Iterierten jeder beschränkten Startfolge konvergieren wegen der geometrischen Schranke gleichmässig zum einzigen beschränkten Fixpunkt. Für die konstante Folge b=P/19 gilt

    ‖Tb−b‖∞ ≤ 0,373 b / 31,952
    ‖w−b‖∞ ≤ 0,373 b / (31,952−19,325) < b/32.

Damit liegen beim gewählten b=1/8 alle Gewichte streng in (0,1). Da jeder zulässige unendliche Verlauf beschränkt ist, folgt die Behauptung. Die Abschätzung gilt ebenso auf jedem späteren Rest der Folge mit den dortigen, gegen null gehenden Koeffizientenfehlern. Daher wₖ → b. Verkleinern des Würfels macht den Fehler für jedes feste b in (0,1) kleiner als min(b,1−b). Am exakten Raster ist die konstante Folge selbst der Fixpunkt.

## Die ausgewählten Ableitungen gehören zu einer Randfunktion

Eine zusätzliche analytische Folgerung klärt, ob die je Rand einzeln gefundenen q zusammenpassen. Schreibe ψ für die inverse Uhrenabbildung, Y für die jüngste Uhr und hₖ für den jüngsten Abstand nach k Rückwärtsschritten. Dann ist

    χ(u) = lim_{n→∞} (Y(ψⁿu) + n) = Y(u) + Σ_{k≥0}(1−hₖ).

Auf den Abständen hat ein inverser Schritt in der Maximumsnorm Ableitungsnorm höchstens eins. Nach drei Schritten sind alle drei alten Komponenten durch neu berechnete mit Ableitungsnorm höchstens 5/8 ersetzt. Somit fallen sowohl die Summanden als auch ihre Ableitungen nach den ursprünglichen Abständen mindestens geometrisch in Dreierblöcken. Die Reihe und ihre ersten Ableitungen konvergieren gleichmässig. Im Würfelinnern ist χ stetig differenzierbar, mit stetigen Grenzwerten der Ableitungen am Rand.

Aus χ(ψu)=χ(u)−1 und χ(u+a·1)=χ(u)+a folgen für q(u)=P∇χ(u) die Identitäten q(u)=Dψ(u)ᵀ q(ψu) und Σq(u)=P. Dies ist genau die Transformation aus N37, denn p=q(ψu) und q·du=p·dt bei t=ψu. Die linearen Gleichungen für die Ableitungen gelten algebraisch auch vor der Prüfung von 0<w<1. Weil der Gradient beschränkt und B von null getrennt ist, ist die Folge wₖ=q₃(ψᵏu)/B(k) beschränkt. Der Eindeutigkeitsbeweis identifiziert sie mit der zulässigen Folge. Die Funktion Pχ liefert also die gesuchten Randableitungen. Ihre Auswahl verlangt die zusätzliche Bedingung einer beliebig langen rechnerischen Vorgeschichte. Auch diese spezielle Randfunktion ändert F=0 nicht.

## Endliche Kontrollen

Die Nummerierung im Protokoll beginnt bei null. Der Start (1,2,3,4) ist die um eine Einheit verschobene Referenz aus N40. Bei allen acht Störungen einer einzelnen Uhr um ±10⁻⁶ kehren fünf Vorwärts- und fünf Umkehrschritte exakt zum gesamten Startzustand zurück. Für diesen Test prüft das Programm jede rationale Quadratwurzel durch Quadrieren. Startet man stattdessen vom gestörten Rand direkt rückwärts mit unverändertem Referenzgradienten, sind acht bis zehn Schritte zulässig. Der nächste scheitert jeweils am Gewicht. Im Versuch mit sechs reinen Gradientenstörungen gleicher Summe gelingen vorwärts alle 32 getesteten Schritte, rückwärts acht oder neun vor der Gewichtsverletzung.

Für die direkte Rechnung mit irrationalen Wurzeln verwendet das Programm geschlossene Intervalle auf dem Gitter 10⁻¹⁸⁰. Es rundet Produkte, Quotienten und Wurzeln mittels ganzzahliger Unter- und Obergrenzen nach aussen. Eine Gewichtsverletzung wird nur gezählt, wenn das gesamte Intervall neben dem offenen zulässigen Bereich liegt. Eine unklare Intervallgrenze würde die Rechnung mit einem Prüffehler stoppen. Bei Intervallen wird kontrolliert, dass die Bilanzreste null enthalten. Die exakten Identitäten folgen aus der Herleitung.

Als getrennte Kontrolle berechnet das Programm aus den Uhren zuerst 99 inverse Distanzvektoren. Für w₉₆ bis w₉₈ setzt es den gesamten Bereich [0,1] an. Dann löst es die 96 Gleichungen für k von 95 bis 0 mit Intervallen und rekonstruiert die vier aktuellen Ableitungen. Für jede der acht Uhrstörungen schliesst jedes der vier resultierenden Intervalle die jeweilige Referenzkomponente aus. Der Beweis sichert die Existenz einer unendlichen Geschichte in diesen Einschliessungen. Die endliche Rechnung allein könnte nur notwendige Bedingungen liefern.

## Bedeutung

Bei denselben Uhren und demselben P muss jede andere Ableitung rückwärts nach endlich vielen Schritten eine Gewichtsgrenze verletzen. Die Uhrabstände bleiben dabei geordnet. Vorwärts zeigt N40 auf dem exakten Raster dagegen ganze offene Bereiche zulässiger Anfangssteigungen. Rückwärts wären für die volle Geschichte speziell auf die Uhren abgestimmte Daten nötig. Das ist eine mathematische Verträglichkeitsbedingung. Sie liefert weder die physikalische Präparation dieses Gradienten noch eine Auswahl der Zeitrichtung. Eine Rückrechnung von einem späteren Rand aus darf nicht als kausale Anfangsdatenquelle für einen früheren Schritt verwendet werden.
