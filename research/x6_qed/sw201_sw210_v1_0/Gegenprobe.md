# SW203–204 · Unabhängige Gegenrechnung am belasteten Eingang

[Prüfplan](Pruefplan.md) · [Programm](gegenprobe.py) · [Zahlen](gegenprobe.json) · [Vergleichsserie und Restspannung](../sw181_sw190_v1_0/SW184_Beweis.md)

**Ergebnis.** Der lokale G200-Einschluss gilt unter seinen Annahmen. Im Ausgangsraum der Zelle Z201 kann ein einziger C-Fehler die nötige Steigungsgrenze verletzen, ohne dass einer der neuen Wächter anschlägt. Das gespeicherte Bit kann dann vom tatsächlichen Eingangsbit abweichen. Der Nachweis betrifft das konzentrierte Modell. Die extremen lokalen Ströme sind keine gemessenen Bauteileigenschaften.

## Bedingte Garantie

Bei absolut stetigem v mit |v′| ≤ 2,5 fast überall gilt |v(t+s)−v(t)| ≤ 2,5 |s|. Die mittlere Entfernung vom Zielzeitpunkt im Rechteckfenster ist

    D(w,δ) = [δ |δ| − (δ−w) |δ−w|] / (2w).

Sie ist für festes w konvex in δ, weil sie ein Mittel verschobener Betragsfunktionen ist. Das Maximum liegt an einem Rand. Der negative Rand hat punktweise mindestens so grosse Entfernung wie der positive. Dort wächst D = 0,02 + w/2 bis auf 0,10 ps bei w = 0,16 ps. Somit ist der Abstand des gemeldeten Werts vom Punktwert höchstens 2,5 · 0,10 + 0,015 = 0,265. Auch am jeweils letzten freigebbaren Code 23 oder 77 bleiben noch 0,005 Hub Abstand zur Schwelle. Die exakte Bruchrechnung prüft zusätzlich alle 101 Codes und 9 801 Fensterlagen im 0,0005-ps-Raster. Für die Zwischenlagen gilt das Konvexitätsargument.

## Gegenverlauf im Ausgangsraum

Nimm die intakte Kontrolle 6901 mit START bei 5 ns am nominellen Arbeitspunkt und störe **entweder** START 23 (b = 0) **oder** START 26 (b = 1). In der lokalen Umgebung der Anforderung beträgt die intakte Restspannung |v₀−b| ≤ ε = 2⁻⁵⁰⁰. Zeiten s in ps relativ zur tatsächlich ankommenden Anforderung. Wie bei SW184 setze

    p(s) = 0,52 · max(0, 1−(s/d)²)³
    v(s) = (1−p(s)) v₀(s) + p(s) (1−v₀(s)).

Die Mischung bleibt zwischen den Schienen und kehrt nach d exakt zu v₀ zurück. Bei s = 0 hat v−½ das umgekehrte Vorzeichen von v₀−½. Der C-Zweig darf dabei die alte Schiene b wählen und deren Q-Verlauf liefern. Die notwendige lokale Zusatzquelle hinter den Widerständen hat pro Volt Hub in mA/V den Verlauf C_D (v−v₀)′ + 40 (v−v₀), mit C_D in fF. Da nur die Differenz angeregt wird, braucht es keinen zweiten Fehler. Alle übrigen Messungen laufen nominell.

Untersucht werden das vorgegebene Profil narrow und eine zusätzliche Verbreiterung um Faktor 900. Die unabhängige Integration trennt die Stützgrenzen ab und nutzt auf dem Polynomgrad sechs eine geschlossene Siebenpunktformel mit Gewichten (41, 216, 27, 272, 27, 216, 41)/840. Das Ergebnis stimmt als Bruch mit der Fläche F = 0,52 · d · 32/35 überein.

| Grösse | narrow | Zusatzprobe |
|---|---:|---:|
| Halbbreite d in ps | 0,000001 | 0,0009 |
| Gesamtdauer in ps | 0,000002 | 0,0018 |
| F in ps, gerundet | 0,00000047543 | 0,00042789 |
| Verschiebung des nominalen Mittels am idealen Plateau, gerundet | 0,000001829 | 0,001645714 |
| Betrag der Verschiebung für alle zugelassenen Fenster, obere Schranke einschliesslich ε | 0,00000476 | 0,00428 |
| Strikte Untergrenze der maximalen Steigung in Hüben/ps | 519 999 | 577 |
| Strikte Untergrenze des kapazitiven Spitzenstroms in A/V | 29 639 | 32 |

Die letzten beiden Zeilen folgen bereits aus der Spannungsänderung von −d bis 0. Der maximale Betrag der Steigung erreicht mindestens (0,52−2ε)/d. Es gilt C_D = 40/ln(2) > 57 fF, daher übersteigt schon der Nettostrom die erlaubte Betragsstromsumme. Die Schranken sind absichtlich grob. Der Verlauf ist glatt genug, dass die Überschreitung auf einem Intervall positiver Länge vorliegt. Die Zusatzprobe ist ein analytischer Vergleich, kein weiterer experimenteller Durchlauf.

## Sichtbare und verborgene Grössen

* Der aktive Begrenzer und der Widerstandswächter sehen am Port höchstens 40 (0,52+ε) < 20,81 mA/V während der Störung. Auf regulären Flanken sind es höchstens 40 mA/V. Die Klemmen leiten nie. Ein interner Stromalarm gehört gemäss Plan nicht zur Zelle.
* Das Ruheplateau liegt ausserhalb des mittleren Spannungsbands. Selbst die volle Stützdauer 2d bleibt unter 0,04 ps, daher kann der Verweilwächter nicht auslösen. Öffnung und Schluss bleiben nominell, die Zeitreplik hat keine Abweichung.
* Die Abweichung jedes Rechteckmittels von b beträgt höchstens ε + F/0,10. Bei nominell null Analog- und Bezugsfehler bleibt der Hundertstelcode 0 bzw. 100, auch bei ganz erfasster Stütze. Am Nennfenster endet die Integration genau bei P und erfasst die halbe Fläche. Es wird keine zusätzliche fehlerhafte Auskunft benötigt.
* Für den alten Ladungswächter C sind die Richtungsintegrale je höchstens (F+16ε)/0,18. Selbst nach Zusatz von 0,002 bleiben sie unter 0,005. Die Spitzen nach Mittelung liegen unter (0,52+2ε)/0,18 < 5. Beide Endreferenzen bleiben am Plateau. Der R-Abstand ist höchstens F/0,24 + 2ε + 0,005 < 0,10. Die älteren Mittelwerte W, V, L und M bleiben in ihren Endbereichen. Die kurze Änderung erreicht keine Qualifikationszeit und endet vor der J-Probe bei +16 ps. Siehe [SW174](../sw171_sw180_v1_0/SW174_Beweis.md) und [SW143](../sw141_sw150_v1_0/SW143.md).

Die Gegenrechnung liefert die lokale Gleichheit der Meldungen. Zum Übergang auf die ganze Serie sind zusätzlich der intakte Lauf, die Bindung aller Adressen, alte Vetos, Fristen und die tatsächliche Auswertung erforderlich. Bei nominal unveränderten übrigen Adressen und denselben Rahmenzeiten lässt sich die Gegenprobe direkt mit dem [SW184-Vergleich](../sw181_sw190_v1_0/SW184.md) verknüpfen. Das Programm selbst ist ein unabhängiger lokaler Test. Es liest keine archivierten Ergebnisse ein und erzeugt keine Messdaten.

Reproduktion mit Python 3.12 und Standardbibliothek, deterministisch und ohne Zufallszahlen. Alle Vergleiche nutzen rationale Werte. Dezimaldarstellung erfolgt nur bei der Ausgabe.

```sh
python3 -IBS gegenprobe.py | cmp - gegenprobe.json
```
