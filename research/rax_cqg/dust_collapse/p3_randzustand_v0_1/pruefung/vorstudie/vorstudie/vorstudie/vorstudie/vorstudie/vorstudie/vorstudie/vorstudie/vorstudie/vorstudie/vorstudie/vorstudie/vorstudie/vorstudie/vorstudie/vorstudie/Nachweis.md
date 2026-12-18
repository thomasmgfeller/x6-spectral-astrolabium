# Herleitung und Grenzen der Zeitmessung

## 1. Welche Unabhängigkeit wird geprüft?

Gesucht sind die Gewichte an 4, 11, 12, 13, 14, 16, 18 und 19. Sie waren in [#545](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/545) Eingaben der Eichung. Die neue Auswertung bekommt keinen dieser Werte, keine gemessenen Kräfte, keine Materialparameter, keine Kennung des Falls, keine Vorgabe von N und keine Messung ausserhalb der strikten Vergangenheit von 8. Sie kennt W, die zwei möglichen Strukturen N25 und N26, die Zuordnung der Zeitkanäle, den Zeitmassstab und die festen Modellkonstanten.

Drei Aussagen sind zu unterscheiden.

1. Im unveränderten Versuch genügt ein Satz früher Zeiten bei bekannter Last, sofern dieselbe Materialsteifigkeit für die drei Randstufen gilt. Der Leser braucht keinen Zahlenwert und keine Vorabgrenzen für κ. Er verwendet die Form des Materialgesetzes.
2. Im zusätzlichen Federversuch genügen frühe Zeiten und zwei bekannte Rückstellterme. Hier entfallen bei der Gewichtsbestimmung auch die drei Materialgleichungen. Diese Intervention verändert den Zustand.
3. Beide Verfahren verwenden die stationäre Rückwirkung der vollständigen Struktur. Eine Messung allein in einer autonom vorwärts entwickelten Vergangenheit ist damit nicht nachgewiesen. Insbesondere bleibt das feste Endgewicht eine Voraussetzung.

Alle Resultate beziehen sich auf rechnerisch erzeugte Gleichgewichte. Die Grenzen umfassen Rundungsfehler der Messwerte und die angegebenen Unsicherheiten der Referenzlösungen. Fehlerhafte Kanten, unbekannte Lasten, falsche Bezugswerte und eine ungenaue Federkonstante sind darin nicht enthalten.

## 2. Früh beobachtbare Zeilen

Die transitive Hülle liefert in beiden Ordnungen dieselbe strikte Vergangenheit

    P = {0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22}.

Im ursprünglichen Modell sind t₀ = 0, t₁ = 1 und t₂ = 2 + 32/K fest, K = 2²¹. Alle anderen 16 Zeiten in P werden abgelesen. Die Kraftkonstanten und die Kantenkoeffizienten C stammen aus der Vorstudie. Die fest vorgegebenen Gewichte sind w₀ bis w₃ = 1/8, w₇ = s, w_T = 2⁻²⁰ mit T = N−1 sowie null an Z = {15,17,20,22}. Alle freien Gewichte liegen strikt zwischen null und eins.

Für die aus dem Volumenterm stammenden Zeitreaktionen und die freien Gewichtsgleichungen ausserhalb der Feldstufen gilt

    Jᵢ = Σₐ,ⱼ (δᵢₐ − δᵢⱼ) Cₐⱼ wⱼ(tⱼ−tₐ),
    Eⱼ = 19 + Σₐ Cₐⱼ(tⱼ−tₐ)² = 0.

Die rechte Seite der jeweiligen Zeitgleichung ist ausserhalb der angetriebenen Zeilen null. An 3 ergibt sie K(t₃−19/6) + 2048−W und für die Rückstellung an 7 gilt K(t₇−7). An i in Z ergibt sie K[(tᵢ−τᵢ)−Σⱼ∈Z(tⱼ−τⱼ)/5]. Die τ-Werte stehen in leser/struktur.json. Die Zeitgleichung an 7 enthält ausserdem eine Materialreaktion. Sie wird im ersten Verfahren durch Summieren von 7 bis 10 entfernt. Im Federversuch wird die gesamte Zeile weggelassen.

### Warum 17 und 20 so empfindlich sind

Die Zeilen der beiden Steller unterscheiden sich bei den ausgehenden Koeffizienten nur um die Korrektur 10⁻¹¹ an der Kante nach 18. Beide haben Gewicht null, und die Sollzeiten sind gleich. Mit Δ = t₁₇−t₂₀ ergibt die Subtraktion exakt

    Δ (K + Σⱼ C₂₀,ⱼ wⱼ) = −10⁻¹¹ w₁₈ (t₁₈−t₁₇).

Bei W = 2042 liegt der Betrag von Δ zwischen 9,337 und 9,417 mal 10⁻²¹. Der Leser verwendet die Differenzzeile an Stelle von 17. In A und F bildet er Δ aus den abgelesenen Zeiten, einschliesslich beider Fehler. In D schneidet er dieses Intervall mit einer eigenen Anzeige des Zeitunterschieds, die vor Rundung der Einzelzeiten erzeugt wird. D benötigt dadurch eine zusätzliche, feinere Zeitmessung. Die fehlenden Stellen lassen sich nicht aus zwei bereits gerundeten Anzeigen zurückgewinnen.

## 3. Rekonstruktion der verborgenen Zeiten

Für 21 und 23 ergeben die freien Gewichtsgleichungen jeweils eine quadratische Gleichung. Mit a = Σᵢ Cᵢⱼ, h = Σᵢ Cᵢⱼ tᵢ und m = 19 + Σᵢ Cᵢⱼ tᵢ² gilt

    tⱼ = (h ± √(h²−am))/a.

Alle benötigten Vorgänger von 21 liegen in P. Für 23 kommt nur 21 hinzu. Weder 21 noch 23 ist Messkanal. Beide Wurzeln an 21 sind in den Hauptversuchen kausal möglich. Für 23 bleibt nur die obere Lösung, weil die kleinere vor einem Vorgänger liegt. N26 enthält zusätzlich das Ereignis 24 mit denselben Vorgängern und derselben einzigen zulässigen Wurzel. Die Zeitgleichungen an 23 und 24 sind bis auf ihr eigenes Gewicht gleich. Der Koeffizient des eigenen Gewichts ist bis aufs Vorzeichen die Quadratwurzel der Diskriminante und verschwindet hier nicht. Somit sind auch die beiden Gewichte gleich. Der Leser zählt in N26 beide Kantenbeiträge und führt nur eine Unbekannte für das Gewicht je Zwilling.

Pro Ordnung und Wurzel bleiben 19 unbekannte Grössen. Dazu gehören zehn frühe freie Gewichte einschliesslich der Hilfsgrössen w₅ und w₆, zwei Gewichte an 21 und 23, drei Kettengewichte, drei Zeitmomente zⱼ = wⱼ tⱼ für j = 8, 9, 10 und die Endzeit t_T. Eine Kante von a zur Kette trägt Cₐⱼ(zⱼ−wⱼ tₐ) bei. Kanten zum Ende tragen CₐT w_T(t_T−tₐ) bei. Alle verwendeten Zeilen sind damit linear in diesen 19 Unbekannten.

## 4. Unveränderter Versuch mit bekanntem W

Die 16 Zeitzeilen aus P ohne 0, 1 und 2 sowie die Gleichungen an 21 und 23 ergeben 18 Zeilen. Zeile 7 bezeichnet hier die Summe der Zeilen 7, 8, 9, 10. Darin heben sich die inneren Kanten und die drei Materialreaktionen auf. Die Reaktion an 7 selbst muss also nicht bekannt sein.

Nach Freistellen von x = w₁₀ ist der verbleibende 18-mal-18-Block in allen Hauptversuchen invertierbar. Damit gilt y = A + D x für alle 19 Grössen. Die reine Zeitbilanz lässt eine Richtung frei.

**Zeugen für diese Freiheit.** Nach Abschluss der Inversion werden für jede ursprüngliche Referenz zwei x-Werte geprüft. Sie liegen um 10⁻⁵ unter und über dem auf sieben Nachkommastellen gerundeten Referenzgewicht w₁₀. Die Intervallrechnung schliesst für beide Belegungen die Verletzung der Ordnung und der Gewichtsgrenzen aus. Für die tatsächlichen frühen Zeiten existiert daher zu jedem x eine Lösung der reduzierten Gleichungen. Die freien Gleichungen Eⱼ für frühe Gewichte bleiben unverändert, da sie nur frühere Zeiten enthalten. In jedem der 63 Paare unterscheiden sich alle acht gesuchten Gewichte um jeweils mehr als 10⁻¹⁴, bei w₄ sogar um mehr als 5,23 · 10⁻⁶. Das sind Zeugen für die reduzierte Bilanz. Sie behaupten keine Mehrdeutigkeit des vollständigen Modells, sobald die noch fehlenden Feldbedingungen hinzukommen.

### Eliminieren von κ

Für j in der Kette sind uⱼ = wⱼ und tⱼ = zⱼ/uⱼ. Wie in #545 werden die freien Gewichtszeilen mit den summierten Zeitzeilen kombiniert. Mit pᵢ = tᵢ−tᵢ₋₁ erhält man

    dᵢ = uᵢ/s − pᵢ,
    Aᵢ = Σⱼ₌ᵢ…₁₀ Σₐ ausserhalb {i,…,j−1} Cₐⱼ(zⱼ−uⱼ tₐ) − sEᵢ/2,
    Aᵢ = κ dᵢ    für i = 8,9,10.

Aᵢ bezeichnet hier eine Randbilanz und ist von dem Vektor A der Geraden zu unterscheiden. Zuerst geht nur die Bedingung A₈ d₉ = A₉ d₈ ein. Ein unbekannter Zahlenwert von κ fällt dabei heraus.

Schon auf 0 ≤ x ≤ 1 scheidet je Ordnung ein Zweig wegen unzulässiger Gewichte aus. Auf den übrigen Zweigen folgt aus z₁₀−xt₇ > 0, dass x < 0,01 gelten muss. Auf dem Intervall von 0 bis 0,01 sind u = u₈ und v = u₉ strikt positiv. Damit ist

    H(x) = (A₈ d₉ − A₉ d₈) u³ v²

ein Polynom vom Grad höchstens sieben. Tatsächlich haben A₈u², d₈u, A₉u²v² und d₉uv höchstens die Grade 3, 2, 5 und 3. In A₈ und A₉ kommt z₁₀ vor, aber keine Division durch x. Erst für den abschliessenden Test an 10 wird eine strikt positive Untergrenze für x verlangt.

Die Auswertung bildet aus acht Werten bei x = j/800 für j = 0,…,7 die Bernstein-Koeffizienten auf dem Gesamtintervall. Die Inverse der Interpolationsmatrix wird rational gebildet. Die Bernstein-Basis ist nichtnegativ und summiert sich zu eins. Daher schliesst die Hülle der Koeffizienten alle Funktionswerte ein. Die entsprechend skalierten Differenzen benachbarter Koeffizienten umfassen die Ableitung. Falls ihre Hülle null enthält, wird mit dem de-Casteljau-Verfahren unterteilt. Bei einem Intervall I mit eindeutigem Ableitungsvorzeichen enthält

    I ∩ (b − H(b)/H′(I))

alle möglichen Nullstellen in I, für jeden Vorschlag b in I. Die Sekantenrechnung wählt nur b. Kein Zweig wird wegen fehlender numerischer Konvergenz als unmöglich gewertet. Anschliessend werden kausale Ordnung und die beiden weiteren Kreuzprodukte mit Zeile 10 geprüft. Die verbleibenden Quotienten Aᵢ/dᵢ werden nur mit nullfreien Nennern geschnitten.

Bei A47, R47 und D34 verbleibt in jedem Fall genau eine Möglichkeit für Ordnung und Wurzelzweig. Auf dem zutreffenden Zweig ist H bereits auf dem gesamten Suchintervall streng monoton. Existenz für die Referenzen folgt aus den separat geprüften Gleichgewichten. Bei endlicher Auflösung gibt das Verfahren eine notwendige Hülle an. Die Rechnung macht keine Aussage über alle denkbaren Materialien, Modellvarianten oder Messzellen.

## 5. Zusätzlicher Versuch ohne Einsatz der Materialgleichungen im Leser

Im zweiten Aufbau wird eine bisher feste Randbedingung verändert. t₀ bleibt fest. Die Zeiten t₁ und t₂ sind neu frei und werden mit zwei bekannten Rückstelltermen an ihre bisherigen Sollwerte gebunden. Für Λ = 2⁵⁶ wird die Wirkung ergänzt um

    −Λ/2 [(t₁−1)² + (t₂−2−32/K)²].

Die zusätzliche Zeitablesung ergibt J₁ = Λ(t₁−1) und J₂ = Λ(t₂−2−32/K). Diese Beziehungen liefern zwei neue Zeilen. Die Konstanten werden im Versuch als exakt bekannt angenommen. Die hohe Steifigkeit wurde nach Vorrechnungen gewählt, um die Reaktion der bisherigen Steller unter der Modellgrenze zu halten.

Aus den 18 Zeilen entfernt man die gesamte summierte Zeile 7 und ergänzt 1 und 2. Das resultierende 19-mal-19-System hat in den geprüften Fällen vollen Rang. Die acht Gewichte folgen aus Linearalgebra, Positivität und Ordnung. Weder die Materialgleichungen an 8 bis 10 noch die Gleichheitsbedingung für κ noch ein angenommener κ-Bereich werden dazu benutzt. kontrolle.py sperrt die nichtlineare Auswertung und den Nullstellensucher zur Laufzeit. Alle 63 F46-Ausgaben bleiben identisch.

Die **Erzeugung** der simulierten Messzeiten verwendet weiterhin das volle Materialmodell. Jeder der 63 Fälle wird bei W = 2042 mit den beiden neuen freien Zeiten und unveränderten Material- und Quellenparametern erneut gelöst. Die 18 Zeiten gehören zu einem eigenen Zustand. Pro Fall liegt die grösste Änderung unter den acht Gewichten zwischen 8,638 · 10⁻¹¹ und 9,624 · 10⁻¹¹. Die Federprobe zeigt eine unabhängige Gewichtsbestimmung im geänderten Aufbau. Sie ist keine rückwirkungsfreie Messung des früheren Zustands.

## 6. Sichere Einschliessung und Referenzkontrolle

Die Rechenintervalle verwenden Ganzzahlen auf einem Raster von 10⁻⁷². Division und Multiplikation runden nach aussen. Bei der Quadratwurzel wird die ganzzahlige Wurzel der skalierten Grenze benutzt. Für jedes lineare Teilsystem M y = b wird eine näherungsweise Inverse R der Mittelpunktmatrix berechnet und anschliessend mit δ = ‖I−RM‖∞ < 1 an der gesamten Intervallmatrix geprüft. Für den Vorschlag y₀ gilt

    ‖y−y₀‖∞ ≤ ‖R(b−My₀)‖∞ / (1−δ).

Dreimaliges Einsetzen in die komponentenweise Fehlergleichung e = R(b−My₀) + (I−RM)e liefert die verwendeten Grenzen. Bei A47, R47, D34 und F46 bleibt δ über alle geprüften Zweige unter 2,51 · 10⁻²². Die angegebenen Ausgaben sind nach aussen auf 10⁻⁴⁸ gerundet.

Die 20 älteren, gekoppelten Fälle der Gruppen F, T, U, V und C hatten in #545 einen Prüfradius von 10⁻³⁸. fein.py prüft dieselben 80 Zustände und die gekoppelten Bedingungen am selben Zentrum erneut. Für die ursprüngliche und eine auf 10⁻⁶² verkleinerte Box ist die Newton-Abbildung kontrahierend und selbstabbildend. Der Defekt ist kleiner als 4 · 10⁻⁵⁸ und die normierte Korrektur kleiner als 8 · 10⁻⁶⁷. Die neue Box schliesst dieselbe Lösung ein. Die übrigen 43 Referenzen behalten den Radius 10⁻⁷⁰.

Für die Federversuche gilt bei gleichem Material für alle zugelassenen Parameter in der jeweiligen Referenzbox ein Radius von 10⁻⁵³. federn.py prüft das erweiterte Gleichgewicht mit einer Näherungsinversen R. Die Unsicherheit der Parameter wird bei F, T, U und V in den Koordinaten (κ, κm, κma, κmb, κmc) und bei C über die drei Quellen fortgepflanzt. Mit Parameterfehler ε, Zustandsradius r, Jacobi-Matrix J, Parameterableitung B und Lipschitz-Schranke L gilt

    α = ‖I−RJ‖∞ + ‖R‖∞ (Lr + 10⁶ε) < 10⁻³⁵,
    β = ‖RF‖∞ + ‖R‖∞ ‖B‖∞ ε,    β + αr < r.

Der Gradient F ist in den jeweiligen Parametern affin. Die zusätzlichen Federterme sind linear im Gradienten, erhöhen also L nicht. Für den gemischten Term genügt dieselbe grobe Schranke 10⁶ wie in der Vorstudie, da sich die vier Materialstufen nicht ändern. Bei exakt festen Parametern ist ε null. Die Referenzprüfung umfasst Gewichtsgrenzen, Kausalordnung und die bisherige Stellerkraftgrenze von 10⁻⁷.

## 7. Weitergabe an die frühere Eichung

Erst nach Abschluss der Gewichtsbestimmung gehen die acht ausgegebenen Intervalle und die ursprünglichen Zeitintervalle an den Rechengang aus #545. Bei F werden die beiden zusätzlich gemessenen Zeitintervalle für 1 und 2 eingesetzt. Das bei A und D intern erhaltene κ sowie die ermittelte Ordnung werden nicht weitergereicht. Die Nachrechnung verwirft damit Korrelationen und kann breitere Intervalle liefern. Sie ist ein Test der Verwendbarkeit und keine zweite unabhängige Bestätigung desselben Materialgesetzes.

Die Zielbreite für κ beträgt 10⁻¹⁵. Dazu ist bei A47, D34 und F46 jeweils das Gewichtsintervall ausreichend. Mit diesem erneut bestimmten κ und 14 auf 19 Stellen gerundeten Zeitwerten am separaten Zielzustand W = 2051 trifft der Leser aus #544 in allen 63 Fällen das richtige Vorzeichen von w₉−w₈. Diese Auslese benutzt spätere Zeiten. Auch nach dem Federversuch wird dazu der ursprüngliche Zielaufbau bei gleichem Material verwendet. Die untersuchten Stellenzahlen bezeichnen die konkrete Rundung in Modelleinheiten und kein universelles Minimum.
