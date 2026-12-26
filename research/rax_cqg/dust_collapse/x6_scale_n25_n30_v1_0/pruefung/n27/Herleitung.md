# N27 · Wann lässt sich aus Zellen eine Oberfläche messen?

**Die zusätzliche Zellstruktur liefert in acht Fällen eine geschlossene Fläche. Ihre Grösse hängt von einem zweiten Eingang ab.** Selbst bei identischer Verklebung ergeben die beiden Streckenmessungen am Quader 52 und 92 L². Die Auflösung wird dabei je Körper viermal gewählt. Die vier Gitter beschreiben denselben Körper zur selben Zeit.

[Plan](Plan.md) · [Programm](test.py) · [Lauf](Lauf.txt) · Im Verzeichnis mit Python 3.12 und `python3 -IBS test.py` reproduzierbar.

## Was gegenüber N21 hinzukommt

In [N21](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/pruefung/n21/Herleitung.md) bilden die Schnittkanten einen bipartiten Graphen. Wer zwei Schnittkanten nur bei gemeinsamem Endpunkt benachbart nennt und alle Cliquen füllt, erhält an den entstehenden Orten keinen Kreis als Link. Das gilt auch bei der Wahl des besetzten Gebietes aus [N23](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/pruefung/n23/Herleitung.md).

Wir ergänzen daher eine dreidimensionale Zerlegung in Zellen. Diese Wahl erlaubt eine lokale Zuordnung. Zwei Zellen teilen eine ganze Vierecksfläche. Wo beide Zellen gefüllt sind, heben sich die beiden entgegengesetzt orientierten Kopien auf. Gegen eine leere Zelle bleibt genau eine Kopie bestehen. Ausserhalb der Box liegen leere Zellen. Zwei erhaltene Flächen sind tangential benachbart, wenn sie eine Seite teilen. An jeder Ecke beschreibt der Link, wie die dort endenden Seiten durch die anliegenden Flächen verbunden sind.

Der Leser erhält nur zyklische Eckenlisten. Er prüft je Kante zwei entgegengesetzte Umlaufrichtungen, an jeder Ecke einen einzigen geschlossenen Kreis sowie den Zusammenhang aller Flächen über gemeinsame Seiten. An diesen regulären Gittern sind das die lokalen Scheibenbedingungen und der globale Zusammenhang einer geschlossenen orientierbaren Fläche. Erst danach wird die Euler-Zahl V−E+F ausgewertet.

## Kontrollen der Form

Für positive ganze n belegen wir 4n × 3n × 2n Zellen. In einer zweiten Variante entfernen wir alle Zellen mit n ≤ i < 2n und n ≤ j < 2n über die ganze Höhe. Der Tunnel verbindet zwei gegenüberliegende Seiten. Die übrigen Wandstärken betragen mindestens n Zellen.

| Oberfläche | Flächenstücke F | Seiten E | Ecken V | Euler-Zahl |
|---|---:|---:|---:|---:|
| Quader | 52 n² | 104 n² | 52 n² + 2 | 2 |
| Quader mit Tunnel | 58 n² | 116 n² | 58 n² | 0 |

Die Zahlen wurden für n = 1, 2, 4, 8 jeweils aus der Verklebung bestimmt. Beim Tunnel entfallen 2 n² Stücke und 8 n² kommen innen hinzu. Jede Seite wird geteilt, somit E = 2 F. Eine weitere Teilung einer einzelnen Seite fügt je eine Ecke und Seite hinzu. Das Einziehen einer Trennlinie in einem Flächenstück fügt je eine Seite und Fläche hinzu. Die Euler-Zahl bleibt unter Verfeinerung erhalten. Die beiden geschlossenen Oberflächen unterscheiden sich also topologisch. Ein Tunnel bedeutet hier keinen offenen Rand.

Entfernt man stattdessen nur ein einzelnes Flächenstück, fehlen vier Nachbarn. Bei zwei Würfeln, die sich ausschliesslich an einer Ecke berühren, stimmt die Kantenzählung. Der gemeinsame Link enthält jedoch zwei getrennte Kreise. Beide Fehler werden erkannt.

## Tangentiale Strecken und Fläche

Die zweite Eingabe besteht aus Intervallen für die Quadrate der Seiten und beider Diagonalen jeder ebenen konvexen Fläche. Gemeinsame Seiten haben denselben Messwert. Die Längeneinheit L und die Planarität sind vorgegeben. Geometrische Koordinaten, rechte Winkel, Sollflächen und Zellweiten gelangen nicht in die Flächenauswertung.

Zur Erzeugung synthetischer Daten setzen wir die Gitterweiten auf (s, 1, 1) L/n für s = 1 oder 2. In Einheiten von L² hat jedes Quadrat den Nenner D = 128 n³. Wir verschieben seinen Zähler je nach Strecke um +1 oder −1 und legen ein Intervall mit Halbbreite 2/D um diesen Messwert. Die Vorzeichen sind feste Testdaten. Beim Umbenennen werden die Messungen mitgeführt. Es gibt keine Annahme statistisch unabhängiger Messfehler.

Je Diagonale zerlegen wir das Viereck in zwei Dreiecke. Für Seitenquadrate x und y und das Diagonalenquadrat z gilt für die Dreiecksfläche B

    16 B² = 4 x y − (x + y − z)².

Die Intervallrechnung schliesst zunächst x + y − z ein. Für dessen Quadrat wird als kleinstmöglicher Wert null genommen, falls das Intervall die Null enthält, sonst das kleinere Endpunktquadrat. Das Maximum ist stets das grössere Endpunktquadrat. Damit bleibt die Rechnung auch bei rechten Winkeln gültig. Eine nichtpositive untere Schranke der Determinante stoppt den Test. Wir addieren die beiden Teilintervalle je Diagonale und schneiden beide Aussagen über dasselbe Viereck. Ein leerer Schnitt wäre ein Abbruchgrund. Eine absichtlich viel zu lange Diagonale wird in allen 16 Versuchen verworfen.

Die Ganzzahlwurzel rundet jede Dreiecksgrenze nach aussen auf ein Raster von 1/(10¹² D) L². Die globalen Summen werden für die Anzeige erneut nach aussen gerundet. Beim Verdoppeln aller Längen vervierfacht sich die Fläche bis auf die geprüfte Rundungsgrenze von sechs Rastereinheiten pro Viereck.

## Ergebnisse und Grenzaussage

Die Aussenmasse betragen 4s, 3, 2 in L. Daraus folgt unabhängig vom Messprogramm A = (40s + 12) L². Der Tunnel entfernt zwei Öffnungen mit zusammen 2s L² und ergänzt vier Innenwände mit zusammen 4(s + 1) L².

| Körper | s | Soll in L² | Intervall bei n = 1 | Intervall bei n = 8 |
|---|---:|---:|---:|---:|
| Quader | 1 | 52 | 51,117 bis 52,765 | 51,891 bis 52,095 |
| Quader | 2 | 92 | 90,936 bis 92,889 | 91,870 bis 92,113 |
| Tunnel | 1 | 58 | 57,013 bis 58,851 | 57,877 bis 58,105 |
| Tunnel | 2 | 100 | 98,852 bis 101,010 | 99,856 bis 100,125 |

Alle 16 Intervalle enthalten die Sollwerte. Ihre Breiten sinken bei jeder Verdopplung von n. Bei gleicher Verklebung bleiben beide Skalenvarianten getrennt. Die Umbenennung und das Umkehren der Eintragsreihenfolge verändern kein Ergebnis.

**Warum die Breite gegen null geht.** Multipliziert man die Streckenquadrate mit n², sind die wahren Seitenquadrate X und Y aus {1, 4}, X + Y ≤ 5, und das Diagonalenquadrat ist X + Y. Jede normierte Intervallgrenze weicht um höchstens e = 3/(128 n) vom wahren Wert ab. Die normierte Determinante ist nach unten durch 4(1−e)² − 9e² > 3 begrenzt. Die Breite ihres Intervalls beträgt höchstens 8(X + Y)e + 9e². Die Wurzel besitzt dort eine beschränkte Ableitung. Nach Rückskalierung ist die Flächenbreite jedes Dreiecks daher von Ordnung 1/n³, einschliesslich des internen Rundungsrasters. Die Summe über höchstens 116 n² Dreiecke hat Breite O(1/n). Dieser Schluss betrifft die internen Intervalle vor der abschliessenden Dezimalanzeige. Eine erste Programmfassung verwendete ein festes Rundungsraster pro Dreieck. Für die Grenzaussage wurde es durch das mit D verfeinerte Raster ersetzt.

Die schrumpfenden Fehler sind eine Annahme über die Kalibrierung. Bei festem relativem Fehler können bereits zwei gleichmässig unterschiedlich skalierte Polyeder bei jeder Auflösung mit denselben Messintervallen verträglich bleiben. Mehr Zellen allein beseitigen diese Unsicherheit nicht.

**Grenze für X6.** Hier wird ein festes Polyeder exakt unterteilt. Wie gut eine unbekannte glatte Oberfläche durch ein Gitter angenähert wird, ist eine andere Frage. Auch gibt es keine Zuordnung dieser Zellflächen zu mitbewegten Ladungen und Uhren. Die in N23 möglichen unterschiedlichen Fortsetzungen derselben frühen Geometrie bleiben deshalb offen. Es folgt weder ein Kollapsgesetz noch eine Freigabe für P3.
