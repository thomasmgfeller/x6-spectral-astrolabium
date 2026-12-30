# N922 · Gegenrechnung zur belasteten Vorstufe

[Plan](Pruefplan.md) · [Rechnung](vorstufe.py) · [Intervalle](vorstufe.json) · [Unabhängiger Integralweg](messung.py)

Die sechs N915-Kontakte und beide Signalrotoren laufen im selben Versuch wie die beiden Vergleichsarme mit bewegter Mitte. Bis H = 0,010 dürfen die Signalrotoren in der Gegenrechnung jederzeit Zusatzmomente beliebigen Vorzeichens mit Beträgen bis 2·10⁻⁵ und 10⁻⁵ erfahren. Die neuen Marken müssen zusammen mit den bisherigen Federn in dieses Budget passen. Dieses Teilresultat setzt die idealen Schalter des Plans voraus. N915 bleibt als physische Impulsanzeige offen.

## Schrittbeweis mit Lasten

Die ungestörten Felder F aus [dritte.py](dritte.py) und [taylor.py](taylor.py) enthalten bereits die internen Wandlerreaktionen, den zweiten Vergleichsarm und die bewegliche Mitte. Ungestört bedeutet hier allein, dass die zusätzlichen Kontakte und Federmomente fehlen. Die Anfangsintervalle aus prep gelten simultan, mit unabhängigen Fehlern bis 10⁻⁶ in den freien Lagen und bis 10⁻⁵ in den Geschwindigkeiten, einschliesslich Gegenkörpern und Rotoren. Wärmen beginnen in [0, 10⁻⁶]. Vorgegebenes Z beginnt exakt bei 0,5 und in Ruhe. Die beiden Arme dürfen voneinander abweichen. Die Mitte startet ebenfalls unabhängig.

Ein Intervall für eine Kopiengruppe gilt für jede Kopie einzeln. So liegt die Summe dreier Werte aus einem Intervall I in 3I, auch bei unterschiedlichen Startwerten. Dasselbe gilt für jede Faltung und für ihre Ableitung nach einer Störung. Beispielsweise umfasst −6zx + 3x² alle drei Beiträge −2zxᵢ + xᵢ², wenn x die drei Einzelwerte einschliesst. Bei der Ableitung erhalten auch die drei Richtungen eigene Werte in derselben Hülle. Die Intervalloperationen setzen keine Gleichheit der Kopien voraus.

Jeder der 16 Schritte der Länge h = 1/1600 beginnt mit dem bisher eingeschlossenen **belasteten** Zustand. Aus jedem solchen Start betrachten wir für einen Schritt zusätzlich die Lösung ohne Zusatzlasten. Die Hilfslösung startet beim nächsten Schritt erneut am tatsächlichen Zustand. Der erweiterte Kasten B mit Radien b erfüllt in jeder Komponente

    h sup_B |Fᵢ| + Uᵢ < bᵢ.

Hier begrenzt U jeden integrierten Zusatzbeitrag ab Schrittbeginn. Pro gemessener Geschwindigkeit erlauben wir selbst in jedem Teilschritt den Betrag 24·10⁻⁹. Für die beiden Signalrotoren gilt h mal das jeweilige Momentbudget. Der erweiterte Kasten hält |p| < 4 an allen Messstellen. Bis zu einem ersten Austritt bleibt die Messkörpergeschwindigkeit v durch exponentielle Mittelung von p und ihrem Startwert ebenfalls unter 4 im Betrag. Daher gilt |3(p−v)| < 24 während höchstens τ = 10⁻⁹. Damit schliesst die strikte Ungleichung einen ersten Austritt beider Lösungen aus. Nach dem jeweiligen Puls ist der Messkörper vom gemessenen Ort getrennt.

Für die Differenz der beiden Lösungen bestimmt shoulder durch Intervallableitung eine zweite strikte Schranke r. Die Klasse Dual wertet gleichzeitig die Feldgleichung und deren Richtungsableitung auf B mit Richtungen aus [−r,r] aus. Die Produktregel liefert Einschliessungen für J_F(B)[−r,r]. Erst die komponentenweise Prüfung

    Uᵢ + h sup |(J_F(B)[−r,r])ᵢ| < rᵢ

akzeptiert die Schranke. Bis zum ersten Erreichen eines Randes gilt nach dem Mittelwertsatz diese Schranke für die integrierte Differenz einschliesslich indirekter Wirkungen. Ein solcher Rand wäre also unerreichbar. Das Hilfsfeld ist polynomial. Sein Taylorpolynom bis Grad sieben mit dem achten Koeffizienten aus B als Rest gilt im ganzen Schritt. Zu dieser Hülle kommt [−r,r] für jede Teilzeit einschliesslich Endzeit. So benötigt die Methode keine höheren Ableitungen an einem Schaltzeitpunkt. Alle Grenzen werden rational oder auf dem Raster 10⁻⁵² nach aussen berechnet. Der zweite Weg in messung.py verwendet eine Integralabschätzung mit Bernstein-Koeffizienten.

## Abgriff, Sicherheit und Fehler

Über die vollständigen Zeitabschnitte gelten 9,94 < Ω < 10,001 und |p| < 4 an den Messstellen. Für einen bisherigen Folger gilt |ψ| ≤ 10⁻⁶ + H(10⁻⁵ + H·10⁻⁶) unter der Beschleunigungsgrenze 10⁻⁶. Das einzelne Federmoment bleibt unter 2,502·10⁻⁶ und erzeugt mit Faktor 0,05 strikt weniger als die angesetzte Beschleunigung. Bei positiver relativer Winkelgeschwindigkeit ergeben der Phasenstart, die 0,075-Marken, der Schaltweg und der Nachlauf inklusive Pulsdauer Endzeiten innerhalb [0,00749, 0,00755]. Je Abgriffpaar fallen die gemeinsame Startphase und die gleiche Pulsdauer aus der Differenz. Der Versatz ist kleiner als 2,724·10⁻⁷.

Während des Pulses gilt für den Schlupf p−v die Abklingrate λ = 3(1+10¹⁰) und die übrige Kraft hat Betrag unter 566. Eine rationale Untergrenze für exp(λτ) liefert die positive Reihe bis Grad 39. Somit bleibt der Endschlupf unter 2·10⁻⁸. Integration der Gleichung multipliziert mit dem Schlupf begrenzt die Wärme je Puls durch 3((4+10⁻⁵)²/2 + 8·566τ)/λ < 8,01·10⁻¹⁰. Die übrigen Wärmen wachsen monoton und bleiben unter 1. Graph und Stützen werden durch [graph.py](graph.py) für alle 55 Matrizen und alle 232 + 48 + 16 Eingaben geprüft. Die Graphspitze bleibt samt Kontaktzuschlag unter 22 349, die Gewichte strikt in (0,1). An den dynamischen Orten sind die Gesamtbeschleunigungen sowie die separaten Kräfte der Vergleichseinheit zusätzlich geprüft.

Die Differenz zum synchronen Plusarm erhält beidseitig 0,00002003 für die bisherigen Fehler, zwei Schlupfschranken und 3·10⁻⁷ mal die maximale Plusarmbeschleunigung inklusive 24 für Kontakt. Die N911-Norm und die Schwelle 20η mit ±0,5 % bleiben unverändert. Für Z gilt in allen Nichtnullfällen auf [0,005, 0,010] gerichteter Abstand von 0,5 über 0,0005. Für identisches vorgeschriebenes Z und identische lokale Starts, Parameter und Schaltfehler stimmen die nachgelagerten Felder und Ereignisregeln überein. Eindeutigkeit zwischen den Ereignissen und die eindeutigen Markendurchgänge sichern die Identitätskontrolle.

| Grösse über alle Profile und Betriebsarten | W | Y | L |
|---|---:|---:|---:|
| Kleinste gesicherte Schwellenreserve | 0,000101798 | 0,000932747 | 0,006497556 |
| Mindestabstand +100 zu +50 bei gleicher Signalzeit, gerichtet | 0,003655670 | 0,009737772 | 0,017569926 |

Die Vorzeichen lauten (−,+,−) bei C1, C2, +50 und +100 sowie (+,−,+) bei C0 und −50. Bei vorgegebenem konstantem Z bleiben alle drei Orte neutral. Im Ergebnis enthält read die drei fehlerbehafteten Intervalle in dieser Reihenfolge. tube und reference folgen der Koordinatenfolge von series und jets mit angehängten Lasten.

## Eintritt in N916

Am Y-Paar ist der Relativgeschwindigkeitsbetrag neutral höchstens 0,000892404 und aktiv zwischen 0,009474370 und 0,024646189. Diese Hüllen schliessen auch die tatsächlichen Geschwindigkeiten ohne Ablesefehler ein. Bis zum jeweiligen Kontakt driften die beiden Messkörper frei. Je Puls zählen höchstens 4τ Weg und für den früher gelösten Körper zusätzlich 4·3·10⁻⁷. Beim gemeinsamen freien Nachlauf bis 5·10⁻⁸ zählt nur noch das Relativtempo. Damit gilt bei der idealen Freigabe

    |q| ≤ 2(10⁻⁶ + H·10⁻⁵) + 8τ + 4·3·10⁻⁷ + 0,025·5·10⁻⁸ = 3,40925·10⁻⁶.

Die Aussage betrifft die mechanischen Zustände. Ein absoluter Impulsfehler bis 10⁻⁵ kann weiterhin jeden Einzelimpuls mit Betrag unter 4·10⁻¹⁰ verdecken.
