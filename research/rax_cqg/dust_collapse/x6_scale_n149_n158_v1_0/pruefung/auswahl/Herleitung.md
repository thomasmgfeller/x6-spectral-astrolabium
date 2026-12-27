# N154 · Welche Alternativen zählt das Integral?

[Prüfer](test.py) · [Ausgabe](Lauf.txt) · [Hessematrizen](../variation/Herleitung.md) · [Gegenprobe](../kontrolle/Herleitung.md)

## Exakte Gleichheit auf dem freien Raum

Die beiden 41-Orte-Fortsetzungen I und II aus N146 verwenden dieselben 23 alten Orte. Die Zeiten der 18 neuen Spitzen sind auf 13 festgelegt. Jede Spitze hat die Eltern Aᵢ, Bⱼ mit 5 ≤ i,j ≤ 9. Die letzten vier Vorfahren pro Arm tragen bei, alle übrigen haben Schichtkoeffizient null. Der früheste beitragende Armrang ist 2. Damit kommt keine der drei freien Uhren F, A₁ und B₁ im Beitrag einer Spitze vor. Die alten Terme bleiben unverändert, weil Spitzen keine alten Intervalle unterteilen.

Mit z = 1062/137 und s = i+j ist der Spitzenterm als Funktion des noch nicht eliminierten Gewichts w exakt

    D = 2s − 74
    fₛ(w) = 1024(w−1/8)² − w(19 + zD)/2
           = 1024(w−wₛ)² + 16 − 1024wₛ²
    wₛ = z(4s−11)/8192.

I und II enthalten für jedes s genau gleich viele Spitzen. Ordnet man sie nach s einander zu, sind die beiden Wirkungen auf dem gesamten Raum der 40 freien Variablen **dasselbe Polynom**. Strikte Zeitordnung und 0 < w < 1 liefern dieselbe Domäne. Dies gilt auch für höhere Ableitungen und für konvergente Integrale bei demselben transportierten Mass, Integrationsgebiet und Integranden aus diesen Feldern. Ein Eingriff an den festgehaltenen Uhren liegt ausserhalb dieses Satzes.

## Lokale stationäre Phase

Eine mögliche mathematische Zusatzprobe ist das Integral über diese 40 reellen Koordinaten mit glatter Amplitude a von kompaktem Träger nahe der gemeinsamen inneren stationären Lösung. Für einen positiven dimensionslosen Parameter λ → ∞ und exp(+iλS) ergibt sich der führende Term

    (2π/λ)²⁰ a(x*) exp(iλ S* + iπ·34/4) / √|det H_f|.

Die Signatur ist 37−3 = 34, der Signaturfaktor ist i. Die nächste absolute Ordnung ist O(λ⁻²¹). Das gilt lokal bei hinreichend kleinem Träger, vergleiche [Stanford, Stationary Phase Lemma, Gl. (9)](https://math.stanford.edu/~andras/205C-2.pdf). Beide haben S* = 13208915799/38438912 und dieselbe von null verschiedene Determinante. Würde man nur die reduzierte 3×3-Matrix einsetzen, fehlten Mass-, Phasen- und Normierungsfaktoren der 37 Gewichte. Die gemeinsame Zeitverschiebung ist durch die vorgegebenen Randzeiten ausgeschlossen. Die Nullrichtung der Probe mit eingefrorenen Gewichten ist keine nachgewiesene Eichfreiheit. Eine endliche Umbenennung erzeugt keine infinitesimale Nullrichtung.

Ein Mass von eins je unmarkierter Klasse gibt für I und II bei gleichem Feldintegral gleiche Beiträge. Das alternative Mass 1/|Aut| gibt den relativen Vorfaktor 92 160/128 = 720 für I gegenüber II. Dieses Verhältnis folgt auch aus der relativen Zahl der Beschriftungen, wenn man alle gleich gewichtet. Bei punktweise festem Präfix entfällt der Faktor zwei auf beiden Seiten. Die Wahl des Masses steht offen. Es gibt weder eine vorgeschriebene Summe über Ordnungen noch eine Messvorschrift, ein physisches Wirkungsquantum oder ein hergeleitetes Eichverfahren. Insbesondere ist 720 kein Verhältnis gemessener Wahrscheinlichkeiten.

## Explorative Zusatzfrage · Sind I und II die einzigen Möglichkeiten?

**Klasse.** Feste N146-Gabel, beliebige nichtnegative ganzzahlige Vielfachheiten Mᵢⱼ unvergleichbarer neuer Spitzen bei Zeit 13, nur Elternränge 5 bis 9. Die Gewichte nehmen die stationären Werte an. Wir verlangen alle alten Uhrlasten von I. Weder Armsymmetrie noch die Anzahl der Spitzen wird im Suchalgorithmus vorausgesetzt.

1. In Einheiten z/8192 sei gᵢⱼ = 4(i+j)−11. Schreibe rᵢ = Σⱼ Mᵢⱼ gᵢⱼ. Die neue Zeitlast an Aₖ ist z²(10−k) Σᵢ cᵢ₋ₖ rᵢ /8192. Für k = 9 bis 5 liefert dies ein Dreieckssystem mit von null verschiedener Diagonale. Auf B gilt dasselbe für die Spalten. Die alten Lasten sind also genau dann gleich, wenn beide gewichteten Randsummen den Vektor (82,172,270,188,98) ergeben.
2. Der Prüfer enumeriert je Zeile alle Lösungen der positiven ganzzahligen Summe. Jeder nächste Eintrag liegt zwischen null und dem abgerundeten Quotienten aus Rest und Koeffizient. Nur Rest null am Zeilenende zählt. Die Zahlen der zulässigen Zeilen sind 2, 7, 18, 7, 2. Von 3 528 Produkten überstehen exakt drei die Spaltenbedingungen. Alle drei sind symmetrisch und besitzen je 18 Spitzen. Der Bestand an Elternpaaren ist auf der gegebenen Gabel bis auf Transposition invariant, weil nur der Armtausch die beiden alten Ketten vertauscht.
3. Die dritte Matrix hat folgende Zeilen in der Reihenfolge 5 bis 9.

       0 0 1 0 1
       0 1 0 3 0
       1 0 4 0 1
       0 3 0 1 0
       1 0 1 0 0

4. Die Häufigkeiten für g = 37, 41, 45, 49, 53 sind in I und II (2,4,6,4,2), in III (3,0,12,0,3). Die Summe der g² ist jedes Mal 36 834. Sie folgt auch unmittelbar aus Σᵢⱼ Mᵢⱼ gᵢⱼ [(4i−11)+4j] und den gewichteten Randsummen. Zusammen mit der gleichen Anzahl folgt derselbe Wirkungszuwachs 39088750887/153755648. Nur I und II stimmen zusätzlich in der Gewichtsliste und den zugeordneten neuen Zeitreaktionen überein. III hat zwar dieselbe freie Hesseform, doch die Gewichte sind anders zentriert. Bei beschränktem Integrationsgebiet darf die globale Integralgleichheit nicht auf III übertragen werden.

## Eine Probe an zwei alten Uhren

Verschiebe die Uhr A₈ um a und B₈ um b. Alle übrigen Randzeiten bleiben unverändert. Kein alter Wirkungsbeitrag enthält beide Uhren. Keine freie Uhr tritt gemeinsam mit einer dieser beiden Zeiten in einem gewichtseliminierten Term auf, da der Abstand mindestens sieben Armränge beträgt. Daher bleibt auch die lokale stationäre Lösung der drei freien Zeiten unverändert. Für die vollständig getrennten Arme würde allein der direkte gemischte Term null liefern. Nach stationärer Elimination der Gewichte ergibt das Produkt der beiden Ableitungen von D jedoch einen Beitrag.

Eine Spitze erfasst beide Uhren nur für i,j ≥ 8. Hier ist einzig (8,8) belegt, mit Vielfachheit 0, 2 bzw. 1. Bei einer solchen Spitze haben beide D-Ableitungen den Wert −4. Aus der quadratischen Ergänzung folgt

    R = (2048/z²) ∂ₐ∂ᵦ S_red = −4 M₈₈ = 0, −8, −4.

Bei eingefrorenen Gewichten ist R durchweg null. Für stationär nachgeführte Gewichte berechnet der Prüfer den alternierenden Vierpunktquotienten bei (±h,±h), geteilt durch 4h² und normiert wie oben. Nach der Elimination ist die einzige in beiden Verschiebungen ungerade Potenz das Produkt ab. Der Quotient ist also exakt für die verwendeten Schritte 1/64, 1/256 und 1/1024. Die Berechnung verwendet die Zuwächse, weil die alten Beiträge im Quotienten wegfallen. Der gesonderte Kontrollweg benutzt das gesamte Modell.

**Auflösungsgrenze.** Bei einem absoluten Fehler ≤ ε je Wirkungswert kann der normierte Quotient um höchstens 2048 ε/(z²h²) abweichen. Die drei Zielwerte haben Mindestabstand vier. Eindeutige Zuordnung durch den nächsten Wert ist also für ε < z²h²/1024 garantiert. Diese Worst-Case-Schranke ist für unabhängige Fehlerintervalle scharf, denn alternierende Fehler erreichen sie und ein Fehler von zwei erlaubt einen Gleichstand. Bei h = 1/64 beträgt die Schwelle etwa 0,0000143268 in Modellwirkungseinheiten. Kleinere Schritte verschärfen die Anforderung. Die Rechnung setzt Zugriff auf vier Wirkungswerte und exakte Vorbereitung voraus. Sie konstruiert kein physikalisches Messgerät.
