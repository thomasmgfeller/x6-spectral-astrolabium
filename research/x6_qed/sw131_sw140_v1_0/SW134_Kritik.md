# SW134 · Kann die analoge Restladung den Fehler verraten?

[Vorabplan](Pruefplan.md) · [Unabhängiges Programm](kritik134.py) · [Ergebnisse](kritik134.json) · [Vorgängerrechnung zu exakten Zeiten](../sw121_sw130_v1_0/SW124_Kritik.md)

## Gemeinsames Paar für V, L, F und VLF

Eine logische Störung von 0,5 ps am D-Knoten kann eine **längere** analoge Spur hinterlassen. Eine Rechnung mit einem 0,5-ps-Rechteck direkt am analogen Eingang von V und L könnte das Signal deshalb unterschätzen. Ausserdem kann ein sehr kleiner Spannungsrest den nächsten regulären Übergang zeitlich verschieben. Wir prüfen beide Einwände an einer geladenen Einpolstufe.

Nehme die intakte 5-ns-Pflichtserie von SW124 mit P, Q und E nominal, J bei +16 ps und allen bisherigen Zweigen intakt. Für die folgenden zwei Varianten jeweils allein den ersten START verändern. An Adresse 23 ist der intakte Pegel b = 0 und die Anforderung liegt bei 3750 ps ab ID-Beginn. An Adresse 26 gilt b = 1 bei 6750 ps. Die regulären Querungen liegen bei rund 5191 und 8188 ps. Q bleibt ungestört. In der Variante liefert der C-Zweig einen kurzen Gegenpegel um die ankommende P-Anforderung und setzt die Schiene für b nach echtem Reset frisch. Bei P liegt 1−b an. Das sind zwei interne Wirkungen eines beliebig defekten Zweigs. Die Zusatzmelder funktionieren alle bestimmungsgemäss.

## 1 · Ansteuerung mit exakt erhaltenen regulären Zeiten

Wähle für beide Verläufe und alle Kandidaten 25 Ω, J mit 15 fF, Zelle mit 7,5 fF und je Abgriff 2,5 fF. Die Altlast (40/ln 2 − 30) fF ist rund 27,708 fF. Damit folgt τ = 1/ln 2 ps. Die Halbwertszeit von 1 ps ist kompensiert. Der Beitrag der drei Abgriffe beträgt beim isolierten Sprung 0,129965 ps. Die unveränderten Lasten und die feste Kompensation ermöglichen den nominellen Arbeitspunkt. Eine allgemeine Hülle für alle Verläufe ist dafür nicht erforderlich.

Zeit t in ps relativ zur Anforderung. Setze X = 2^t und betrachte die Abweichung y vom richtigen Plateau, also v für b = 0 und 1−v für b = 1. Es gilt τ dy/dt = u−y bei Treiberwert u in derselben Orientierung. Auf einem konstant angesteuerten Abschnitt ist y = u + c/X. Vor dem nächsten regulären Treiberwechsel K in dieser Koordinate ist gesund y = ρ/X und danach y = 1−(K−ρ)/X. Hier ist ρ = 0 bei Ruhe, sonst höchstens 2⁻¹⁴⁰⁰. K ist mindestens 2¹⁴⁰⁰. Diese konservativen Abstände folgen aus den oben angegebenen Querungen einschliesslich des kompensierten Pikosekundenversatzes.

Für gewünschte Halbwertsquerungen bei p = −w/2 und q = w/2 setze l = 2^p, r = 2^q. Verwende die Einpolkonstruktion aus SW124 mit der neuen Last.

| X am Schaltpunkt | u danach | y danach |
|---|---:|---|
| a = ρ+l/2 | 1 | 1−l/(2X) |
| c = (l+r)/2 | 0 | r/(2X) |
| d = K−ρ+r/2 | 1 | 1−(K−ρ)/X |

Die Spannung ist an jeder Naht stetig. Für 0 < w ≤ 1 gilt a < l < 1 < c < r < K < d < 2(K−ρ). Bei X = 1 ist y strikt grösser als 1/2. Das Bit wechselt zweimal. Am letzten Schaltpunkt d stimmen die Spannungen wieder exakt überein, noch **vor** der nächsten regulären Halbwertsquerung. Ohne Ausgleich wäre jene Querung bei 2K−r und damit früher als 2(K−ρ). Diese kleine Anpassung der internen Treiberzeit ist eine mathematische Existenzwahl innerhalb C. Sie ist keine Behauptung technisch einstellbarer Zeitpräzision. Weder das externe Signal noch die Versorgung eines unabhängigen Beobachters werden verändert.

## 2 · Eine Schranke für sämtliche Aperturen

Die Dauer der Gegenansteuerung ist log₂(c/a) ≤ log₂(1+2^w) ps. Diese Dauer geht für w gegen null bei ρ = 0 gegen 1 ps. Der Analogbeitrag verschwindet also nicht beliebig. Für 0 < w ≤ 1 gilt dennoch

    log₂(c/a) ≤ log₂ 3 < 8/5, denn 3⁵ < 2⁸.

Zwischen −20 und +20 ps liegen alle möglichen V- und L-Aperturen zur betrachteten Anforderung. Wegen y ≥ 0 ist die Fläche unter y in jeder solchen Apertur höchstens die im ganzen Abschnitt. Integration der Differentialgleichung auf diesem Abschnitt gibt

    ∫ y dt = ∫ u dt + τ [y(−20) − y(20)] ≤ log₂(c/a) + τ ρ 2²⁰ < 1,601 ps.

Für V ist die Abweichung daher auch mit maximalem Fehler kleiner als 1,601/8 + 0,02 < 0,221. Alle 25 Mittelwerte liegen auf derselben freigabefähigen Seite wie in der intakten Kontrolle. Für L ist die Abweichung kleiner als 1,601/32 + 0,01 < 0,061. Das ist strikt unter der Rundungsgrenze 1/16. Beide Fälle gelten auch nach Spiegelung für b = 1. Andere Anforderungen liegen mindestens 1000 ps entfernt. Am Folgeindex ist der Rest im Fenster kleiner als 2⁻⁹⁷⁸, bei späteren Anforderungen ist die Spannung exakt wiederhergestellt. Alle ungestörten Aperturen bleiben im betrachteten nominalen 5-ns-Profil weit von einer regulären Flanke entfernt.

Für F bleibt jeder zusätzliche Kandidat kürzer als h ≥ 2 ps. Bei δ auf einer der Flanken bleibt selbst die längere Auslegung unter h. Der qualifizierte Zustand bleibt b. J sieht weder bei +16 ps noch nach 40 ps einen Wechsel. Die Argumentation gilt für sämtliche zugelassenen relativen Fensterlagen der neuen Melder an diesem Arbeitspunkt. Bereits eine einzige davon genügt als Zeuge.

## 3 · Verbleibende Unterscheidungsversuche

Die analogen Spannungen und Ladungen sind verschieden. Sie werden laut SW131 nur als V-Zustand, L-Endcode und F-Datensatz mit festen Ausgabeterminen zugänglich. Die intern begonnene Flankenqualifikation ändert kein zugängliches Ereignis. Wähle übereinstimmende Uhren und Zeiten der digitalen Schienenwechsel (+105 und +565 ps), gleiches E-Protokoll und dieselben Zeitpunkte der neuen Register (−100, +200, +350, +600 ps). Gleiche Zeiten genügen auch bei beliebig genauer externer Leseruhr. Am ersten und letzten Index ist der Vor- bzw. Nachlauf unverändert. Separate Abzüge, Bindung, Meldungen, Alarme und SW16 erhalten keine unterscheidende Information. Das Veto gegen eine der gestörten Serien allein anhand dieser Daten würde auch die intakte Pflichtkontrolle treffen. Die Gegenprobe ändert weder die elektrische Belegung noch die Statistik.

Eine zusätzliche gemeinsame Fälschung von C und einem unabhängigen Melder wäre ausserhalb des Vertrags. Sie wird hier nicht benötigt. Die gemeinsame Abhängigkeit aller drei Messungen vom selben kurzzeitig veränderten D ist auch bei getrennten Versorgungen vorhanden. Ein offengelegter analoger Rohwert, ein früher verfügbares Signal aus dem Qualifizierer oder ein anders modellierter zeitabhängiger Ausgang würde eine neue Analyse erfordern. Der Einwand gegen die vier Kandidaten trägt keine Aussage über beliebige Sensoren.

## 4 · Kontrollen der Rechnung

Das Programm prüft mit Brüchen 800 Schaltfolgen in X einschliesslich exakter Wiedervereinigung. Davon getrennt integriert es die kontinuierlichen Stücke mit 80 Dezimalstellen bei eingeschwungenem Plateau. Angaben unten bei δ = 0, h = 3 ps und ohne Messfehler. Angegeben sind Beträge der Abweichungen vom richtigen Plateau vor Quantisierung. Die letzte Zeile ist der Kontrollpuls vor der Probe. D ist dort bei der Anforderung korrekt.

| Gegenpegel an D in ps | grösste V-Abweichung | L-Abweichung | Ausgelöste Vetos |
|---|---:|---:|---|
| [−10, 10) | 0,999956 | 0,624648 | V, L, F |
| [−1, 1) | 0,287423 | 0,072560 | V, L |
| [−0,5, 0,5) | 0,196128 | 0,049530 | keine |
| [−0,25, 0,25) | 0,157269 | 0,039736 | keine |
| 0,000001 breit um P | 0,124296 | 0,031250 | keine |
| [−0,75, −0,25) | 0,157759 | 0,039736 | keine |

Die Rechnung ruft keinen der Serienleser auf. Die örtliche Spannungsrechnung und der separate Vollserientest prüfen verschiedene Teile des Nachweises.

```sh
python3 -IBS kritik134.py | cmp - kritik134.json
```
