# N39 · Was ändert sich, wenn die alten Gewichte anders verteilt sind?

**Der Rand legt hier die neuen Gewichtssummen je Arm fest. Er lässt offen, auf wie viele Kinder sie sich verteilen.** Das gilt sogar für ein ganzes Intervall von Präparationen mit unterschiedlicher Verteilung der alten Gewichte bei gleicher alter Summe und gleicher gesamter Zielreaktion.

[Plan](Plan.md) · [Programm](test.py) · [Lauf](Lauf.txt) · [N32 bis N35](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/7d7162ba1703cca75a7f0f165e94bb000b6cc7a4/research/rax_cqg/dust_collapse/x6_scale_n31_n35_v1_0/pruefung)

## Welche Wahl kann man testen?

Auf einer vorgegebenen Kette ist die Geometrie bereits gewählt. Wir untersuchen daher gesondert die erste Schicht des reduzierten N32-Modells. Die unmarkierte Wirkung lautet I = gD − Σ wⱼ Fⱼ/2 mit D = N − Σ cᵢⱼ, Fⱼ = 19 + Σᵢ≺ⱼ cᵢⱼ(tⱼ−tᵢ)². Die Koeffizienten sind 1, −9, 16, −8, dann null nach Zahl der Zwischenorte. Die Reaktion Jᵢ = ∂I/∂tᵢ ist der ausgehende minus der eingehende Strom cᵢⱼ wⱼ(tⱼ−tᵢ) über alle Paare. Wir rechnen in t = hu, h² = 19/3528, mit j = J/h.

Die Wurzel u = 0 hat zwei Arme A und B. A führt durch 17, 32, 48, 56. B durch 8, 17, 32, 48, 56. Jede Spitze erhält mindestens ein Kind, alle bei 64, ohne Beziehungen untereinander. Für ein Kind mit diesen vier letzten Vorgängern liefern die Abstände (47,32,16,8) mit c = (−8,16,−9,1) die Summen Σ c = Σ c Δu = 0 und Σ c Δu² = −3528. Daher gelten F = J = 0 für jedes Kind unabhängig von seinem positiven Gewicht. D wächst um eins pro Kind.

**Eingriff.** Wir variieren alte Gewichte als vorgeschriebene Daten des gesamten alten Randes. Die ursprüngliche markierte S1-Präparation erlaubt diese Freiheit nicht ohne Weiteres. Das feste Ziel j* ist j des alten Gebiets mit allen w = 1/8, erhöht um (−94,128,−36,2) auf den letzten vier Orten jedes Arms. Wurzel und Ort 8 erhalten keinen Zuwachs. Für die Varianten bleibt j* fest, während der nötige Zuwachs gegenüber ihrem jeweiligen alten Zustand variiert. Das prüft Randverträglichkeit. Eine kausale Versorgung dieser Lasten ist nicht vorausgesetzt oder hergeleitet.

## Konstruktion und Vorwärtstest

Sei U die Gewichtssumme aller Kinder eines Arms. Ihre Reaktionsspalte pro Einheit ist b = (−376,512,−144,8) auf den letzten vier Stellen und sonst null. Für einen alten Nichtwurzelort i auf diesem Arm setze eᵢₖ = cᵢₖ(uₖ−uᵢ) und dᵢ = Σₗ≺ᵢ eₗᵢ. Die lineare Reaktion lautet

    jᵢ = −dᵢ wᵢ + Σ über alte k nach i eᵢₖ wₖ + bᵢ U.

Die Werte d auf A sind (17,−273,505,−32), auf B (8,−144,311,−7,32). Weil alle von null verschieden sind, lässt sich für eine Einheit Änderung von U die kompensierende alte Änderung z eindeutig von der Spitze zurück berechnen.

    zᵢ = (bᵢ + Σ über alte k nach i eᵢₖ zₖ) / dᵢ.

Die Wurzelgleichung folgt aus Σ j = 0 und den freien Kindern. Schreibe s_A und s_B für die Summen der beiden z-Vektoren. Beide sind ungleich null. Wähle r = s_B und s = −s_A. Dann hat der alte Änderungsvektor v = (0, r z_A, s z_B) Summe null. Sei M das Maximum der Beträge aller Einträge von (v,r,s). Setze für −1/16 ≤ λ ≤ 1/16

    w_alt = (1/8,…,1/8) + λ v/M.

Alle alten Gewichte bleiben zwischen 1/16 und 3/16 bei Summe 5/4. Diese Familie ist gezielt auf das feste Randproblem zugeschnitten. Ein beliebiges w muss damit nicht verträglich sein. Beim Vorwärtstest folgt allein aus den vorbereiteten alten Daten und dem festen Ziel an jeder Spitze

    U = (j*₅₆ − j₅₆(alt))/8.

Das ergibt U_A = 1/4 + λ r/M und U_B = 1/4 + λ s/M, beide in [3/16,5/16]. Die neuen Gewichte summieren sich bei verschiedenen Präparationen nicht zwingend zur selben Zahl. Die Wirkung liefert keine Erhaltung dieser Gewichtssumme.

## Was unabhängig vom Wert von λ offen bleibt

Für m ≥ 2 und a = 1,…,m−1 verteile U_A gleich auf a Kinder und U_B gleich auf m−a Kinder. Alle Reaktionen und freien Gleichungen stimmen. Jede Aufteilung hat I = I(alt) + gm. Die Zahl maximaler Orte mit fünf strikten Vorgängern ist a, die übrigen haben sechs. Damit unterscheiden sich die Geometrien auch nach Vergessen aller Namen. Bei gegebener Gesamtzahl m fehlt der stationären Rechnung eine Auswahl zwischen diesen m−1 Möglichkeiten. Selbst ein Vergleich allein der Wirkungswerte ergibt Gleichstand. Ein Mass über Lösungen, etwa zur Berücksichtigung der Entartung, wäre gesondert zu begründen.

An den beiden Intervallenden und in der Mitte bestanden je 28 Aufteilungen für m von 2 bis 8. Das Programm zählt die Paarterme nochmals über die Vorfahren und prüft die Reaktionen nach Umbenennungen. Bei festgehaltenem U_A = U_B = 1/4 verletzen beide veränderten Präparationen das Ziel. Das Experiment reagiert folglich auf die Präparation, obwohl der Unterschied der beiden Geometrien bei m = 3 unentschieden bleibt.

Für m = 3 kann man etwa eine faire Wahl oder als **Zusatzgesetz** die Wahrscheinlichkeit p für zwei Kinder auf A gleich der alten Gewichtssumme auf A relativ zur Summe auf beiden Armen ohne Wurzel setzen. Diese Vorschrift ist unter Umbenennung invariant. Sie benötigt beide Armsummen, deren lokale Verfügbarkeit hier offenbleibt. Der totale Variationsabstand der beiden Ausgangsgesetze an den Intervallenden beträgt bei fairer Wahl null, beim Gewichtsgesetz |0,502225 − 0,386664| ≈ 0,115561. Keines dieser Gesetze ist durch Stationarität vorgeschrieben.

## Abgleich mit Modellladung und früheren Kontrollen

Der unveränderte [N26-Test](n26/test.py) samt [Plan](n26/Plan.md) und [Protokoll](n26/Lauf.txt) aus N34 wurde nochmals ausgeführt. 1 680 Vergleiche der N15/N19-Regel ergeben dieselbe Geometrie. Die zusätzlich gekoppelte Regel verdoppelt die Linkzahl auf vier Kreisen. Auch der Test der alten Gewichtsspalten besteht.

Unabhängig von w geben wir der Wurzel Modellladung Q = 1 oder 1/7, aufgeteilt im Verhältnis x zu 1−x bei x = 1/4, 1/2, 3/4. Jeder Arm leitet seine Menge weiter und teilt sie am Ende gleich. Ausgehende Ladung plus Endbestand ergibt in allen 672 Schnittprüfungen (112 Ideale bei sechs Präparationen) die eingebrachte Menge. Die N33–N35-Kontrollen liefern beim Wechsel der äusseren Anteile für die faire, lineare und kubische Markenregel die Abstände 0, 1/2 und 11/16. Beim Zusammenfassen zweier Drittel beträgt p(2/3)−2p(1/3) linear null und kubisch 2/9. Verlangt man bei der mittleren Gewichtspräparation für Q = 1 zusätzlich w = q/2 an den Enden, erzwingt das feste Ziel x = 1/2. Die beiden anderen Aufteilungen sind dann unzulässig.

Bei festen Zeiten 64h scheitern für m = 3 alle 14 beschrifteten Elternwahlen der beiden Ausgänge am freien Folgeschritt aus N35. Die Diskriminantenbedingung hängt hier nur von den Uhren und der Ordnung ab. Die neuen Präparationen heben diese Grenze nicht auf. Keine physikalische Masse wurde geeicht und keine autonome Kopplung aus der markierten Wirkung hergeleitet. P3 bleibt gesperrt.
