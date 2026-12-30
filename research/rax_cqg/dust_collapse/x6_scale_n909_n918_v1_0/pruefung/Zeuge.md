# N909 · Derselbe Impulsunterschied bei zwei Sollwerten

**Ein Leser, der ausschliesslich den synchronen Einzelwert D_L erhält, kann im ganzen alten Zeitfenster nicht immer zwischen Neutral und Ja unterscheiden.** Das gilt schon ohne Lesefehler. Die Auslösung durch eine Rotormarke schränkt die zulässigen Abfragen ein und fällt deshalb nicht unter diesen Satz.

[Rechnung](zeuge.py) · [Zahlen](zeuge.json) · [Taylor-Gegenprobe](taylor.py) · [Prüfplan](Pruefplan.md)

## Zwei mechanisch zulässige Versuche

Im Nullversuch ist z = 0,50 fest. Die drei gewählten Kanten sind (0,3), (0,3), (1,4) in der dreifachen Diagonalmatrix. Der Signalarm startet mit w′ = −η und c₁ = η. Beide Vergleichsarme starten mit w′ = η und c₁ = −η. Alle übrigen Daten sind nominell. Die unabhängige Fehlerbox mit η = 10⁻⁵ umfasst diesen Start. Die beiden Vergleichsarme bleiben untereinander identisch. Ihre Gegenkräfte heben sich an der ruhenden Mitte auf. Die Eindeutigkeit der Bewegung sichert d = d′ = 0.

Im freien Versuch sind die gewählten Kanten (0,3), (0,3), (0,4) mit genau einem gemeinsamen Elternort. Das Profil einschliesslich der beiden gesperrten Enden ist (1,2,3,0,0). Alle Starts sind nominell. In beiden Versuchen können die beiden Abgriffe gleichzeitig erfolgen. Die Vergleichsarme werden bei festem Eingang durch dieselbe nachgelagerte Gleichung beschrieben wie der Signalarm im Nullversuch, da X und Eingangsschieber hinter dem festgehaltenen Z keinen Einfluss haben.

Die Graphprüfung übernimmt die Ordnungs- und Reaktionskontrolle aus N906. Sie umfasst die beiden konkreten 220-Orte-Graphen mit voller Rückwirkung sowie die Z-Steuerung beim konstanten Eingang. Die Spitzenlast liegt jeweils unter 22 325, die Gewichte zwischen 0,008 und 0,381. Die Kraft an jedem einzelnen Vergleichseingang bleibt unter 25 000. Die ungewählten X bleiben hier in der stationären Nennlage.

## Unabhängige Einschliessung der Dynamik

[zeuge.py](zeuge.py) bildet den Potentialgradienten aus den Spalten der Mechanik. Ein Beitrag c·(xᵢ−xⱼ)² zur Spalte mᵢ liefert die Kraft −c·mᵢ·(xᵢ−xⱼ) am Kind und die entgegengesetzte Kraft am beweglichen Elternort. Kopien werden nach Multiplizität gezählt und die Summenkräfte wieder pro Kopie verteilt. Die Gleichheit innerhalb jeder Dreiergruppe beruht hier auf symmetrischen Starts. Für die beiden Wandler kommen ihre Geschwindigkeitskräfte, Gegenimpulse, Rotordrehmomente und Wärme hinzu.

Für jeden der zwölf Schritte mit Länge h ≤ 0,001 wird in der lokalen Variablen u ∈ [0,1] ein Näherungspolynom P vom Grad höchstens elf konstruiert. Gerundete Mittelpunkte sind nur ein Vorschlag. Die Zertifizierung verwendet den **vollen Rest der Bewegungsgleichung**. Für den Startfehler eᵢ und einen Kandidatenradius rᵢ werden alle Koeffizienten Cᵢⱼ von

    h Fᵢ(P(u) + δ) − Pᵢ′(u),   |δₖ| ≤ rₖ

mit auswärts gerundeten Intervallen auf dem Raster 10⁻⁴⁴ berechnet. Der Fehler δ darf bei jedem u neu gewählt werden. Er geht in den konstanten Term ein, seine zeitliche Ableitung wird nicht benötigt. Die Rechnung verlangt für jede Komponente

    bᵢ = eᵢ + Σⱼ sup|Cᵢⱼ| / (j+1) < rᵢ.

Bis zu einem ersten Austritt begrenzt Integration den Fehler durch bᵢ. Damit ist der Austritt ausgeschlossen. Das polynomiale Feld ist lokal Lipschitz und die Lösung bleibt beschränkt. Als nächste Startbox genügt Pᵢ(1) ± bᵢ. Die grösste bestätigte Radiusgrenze bleibt unter 2,73·10⁻¹⁵. Die Bewegungsrechnung verwendet weder den Taylorrest aus N906 noch dessen Intervallklasse. Die anschliessende Graphkontrolle ist gemeinsam. Eine zweite Berechnung in [taylor.json](taylor.json) unter N909 nutzt den ursprünglichen Einschluss mit Taylorrest.

## Zwischenwertsatz

| Versuch | Hilfszeit | Untere Grenze D_L | Obere Grenze D_L |
|---|---:|---:|---:|
| C1 frei | 0,00548 | −0,00520022255995 | −0,00520022255994 |
| Null | 0,01000 | −0,00523015610787 | −0,00523015610785 |
| C1 frei | 0,00549 | −0,00524784535121 | −0,00524784535120 |

Der wahre Nullwert liegt strikt zwischen den beiden Werten derselben stetigen C1-Bahn. Es gibt also eine Zeit im offenen Intervall (0,00548 bis 0,00549), zu der C1 exakt denselben D_L liefert wie Null bei 0,010. Beide Zeiten gehören zum alten Fenster. Jede eindeutige Funktion des einzelnen Rohwerts müsste am gleichen Argument zwei unterschiedliche Symbole ausgeben. Ein anderer Schwellenwert allein kann dieses Problem im alten Fenster nicht lösen. Der Satz behauptet weder eine Kollision zur selben Zeit noch das Versagen einer Messung mit zusätzlicher Information.
