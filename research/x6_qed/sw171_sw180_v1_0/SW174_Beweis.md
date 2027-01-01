# SW174 · Unabhängige Prüfung der Fensterklasse

[Vorabplan](Pruefplan.md) · [Eigenständige Stromrechnung](gegen174.py) · [Daten](gegen174.json)

## I. Änderung der Probe bei verschwindender Fernwirkung

Fixiere ein Gerät der Klasse T aus SW171 und den nominalen Versuch mit 36 000 IDs aus [SW164](../sw161_sw170_v1_0/SW164.md), Variante 6901 mit allen STARTs bei 5 ns. Die Stellvertretung eines ungestörten Plateaus durch genau 0 oder 1 wäre für einen Gleichheitsbeweis riskant. Wir behalten deshalb die genaue Lösung v₀ bei. Wähle nur eine Probe 23 oder 26, ihre Anforderung ist der Zeitnullpunkt. In I = (−0,1 ps, +0,1 ps) gilt |v₀−b| < ε = 2⁻⁵⁰⁰, mit b = 0 bzw. 1. Die Vorflanke fehlt oder liegt mehr als 500 ps zurück, die Zeitkonstante ist 1/ln 2 ps. Die kapazitive Rückwirkung aller passiven Abgriffe ist enthalten. T fordert die Erreichbarkeit dieses Arbeitspunktes.

Nimm einen nichtnegativen, symmetrischen, auf [−d,d] getragenen Impuls p mit Spitzenwert 0,52 bei null, monoton auf jeder Flanke, 0 < d < 0,06 ps. Zum Beispiel p(s) = 0,52 (1−s²/d²)³ im Inneren. Setze Δ = (1−2v₀)p. Die Änderung v₁ = v₀ + Δ ist eine konvexe Mischung von v₀ und 1−v₀. Sie kehrt exakt zurück und wechselt bei der Anforderung die Seite der Schwelle. Die lokale Quelle U(C_D Δ′ + Δ/R) in SI-Einheiten liefert bei unverändertem Treiber die nötige Differenz nach der Knotengleichung. Der Zweig setzt nach Reset weiterhin die alte richtige Schiene für b und behält Q bei. Das zählt als **ein** erlaubter defekter C-Zweig. Keine zweite falsche Meldung. Die gegensinnigen Stromspitzen können bei d gegen null wachsen, ebenso die Verlustenergie in einem ergänzten Widerstandsmodell. SW171 begrenzt diese Grössen im Fehlerpfad nicht. Dies ist ein Gegenverlauf im Vertrag, kein Bauteilnachweis.

Die alten Melder bleiben im gleichen Zustand. Der W-Abstand vom Plateau ist höchstens ε + 1,04 d/0,4 < 0,20, V und L erhalten mit 8 und 32 ps grössere Nenner und bleiben auch nach ihren Fehlern in den Endcodes. M ändert seine Entscheidung gegenüber beiden Bezugshypothesen nicht. F und J qualifizieren den Gegenpegel in weniger als 0,12 ps nicht, J bei +16 ps sieht das Plateau. Die späteren regulären Übergänge sind identisch. Optischer Träger, Versorgung und Gegenelektroden bleiben fest. Externe Zeiten, elektrische Zuordnung, Speicherprotokoll und Statistik folgen damit wie im Vergleichspaar von SW164. Das Eingangsziel D weicht dennoch ab.

## II. Ein gemeinsames Präfix für adaptive Abfragen

Verlängere h durch null. Wegen der stetigen Randwerte ist die Fortsetzung Lipschitz mit Konstante L, auch bei einem Fenster, dessen Rand direkt durch die Probe geht. Für den Stromterm ziehen wir den **konstanten** Wert h(0) auf der ganzen Pulsstütze ab. Die Gesamtänderung von Δ ist null. Somit gilt je Abfrage

    |∫ k Δ ds| ≤ 1,04 d ‖k‖∞
    |∫ h dΔ| = |∫ (h−h(0)) dΔ| ≤ L d TV(Δ)
    TV(Δ) ≤ 1,04 + 1,04 ε.

Die letzte Schranke folgt aus der Produktregel, |1−2v₀| ≤ 1 und der monotonen Restbewegung. Der Faktor d vor TV ist wesentlich. Die absolute Ladung selbst verschwindet nicht.

Für das feste Gerät gibt es eine gemeinsame endliche Schranke B für die Summe der Faktoren vor d und eine positive Halbbreite η im zulässigen gemeinsamen Messfehlerquader. Wähle d so klein, dass Bd < η. Auf der Pflichtserie wähle alle neuen Fehler null. Im gestörten Versuch wähle je Abfrage den negativen Messunterschied. Das ist eine zulässige gemeinsame Realisierung der Messunsicherheiten, kein zusätzlicher Melderdefekt. Auch exakte übermittelte Zahlen stimmen danach überein. Induktiv erzeugt das gleiche Präfix dieselben nächsten Fragen, ihre Zeiten sowie dieselben Rückgaben und Wartebedingungen. Das legt bei fester Strategie den ganzen endlichen Fehlervektor vorab fest. Abfragezeiten dürfen keine weitere analoge Messung codieren. Für eine Garantie für jede Ausführung kann man das interne Zufallsband fixieren. Eine Aussage über stochastische Restwahrscheinlichkeiten folgt daraus nicht.

Die intakte Serie muss freigegeben werden, die gestörte darf es nicht. Die Schnittbedingung aus [SW122](../sw121_sw130_v1_0/SW122.md) ist verletzt. Damit trägt T für die definierte Klasse. Die Quantoren sind pro Gerät und danach Wahl der Breite, keine einzige positive Breite für alle Geräte.

## III. Zusätzliche Gegenprüfung bei exakt festgehaltenem Messfehler

Sogar bei identisch festgehaltenen Fehlern lässt sich für **einen festen endlichen Abfragepfad** unter dem idealisierten stetigen RC-Verlauf an 26 ein stärkeres Resultat herleiten. Das hohe Plateau erreicht dort die Eins in endlicher Zeit nie. Auf einem abgeschlossenen kleinen Teilintervall von I um null bleibt v₀ also mit positivem Abstand von 1 und 1/2. Dieser Abstand zur Eins kann weit unter jeder numerischen Auflösung liegen. Nenne das offene Innere J₀.

Schreibe F für den Vektor aller neuen Abfragen auf dem intakten Pfad, angewandt auf Spannungsänderungen in J₀. Partielle Integration macht jede Komponente zu einem Integral gegen die beschränkte Funktion k−h′. F ist damit stetig auf L¹(J₀). Glatte Testfunktionen mit kompakter Stütze in J₀ ohne den Punkt null sind dicht in L¹(J₀), da ein beliebig kleines Intervall um null ausgeschnitten werden kann. Ihr Bild ist ein linearer Teilraum im endlichdimensionalen Ziel und damit abgeschlossen. Es ist folglich das ganze Bild von F.

Wähle endlich viele solche Testfunktionen, deren Bilder eine Basis bilden. Ihre Stützen halten gemeinsam positiven Abstand von null. Der oben konstruierte Hauptpuls kann innerhalb dieses Abstands liegen. Weil F(Δ) gegen null geht, gehen die Basiskoeffizienten von −F(Δ) gegen null. Addiert man die entsprechende Linearkombination der Testfunktionen zu Δ, verschwindet die gesamte beobachtete Differenz exakt. Für genügend kleines d ist die Korrektur samt Ableitung beliebig klein, verletzt weder Spannungsgrenzen noch alte Meldeschwellen und ändert D bei null nicht. Die gleiche lokale Stromgleichung gilt für die Summe. Die adaptive Abfrage verbleibt induktiv auf dem gewählten Pfad.

Das ist eine Existenzrechnung mit beliebig genauer Zweigwirkung. Sie setzt keine numerische Auslöschung des Plateaurests voraus. Bei exakter Sättigung des Pegels an der Schiene oder beschränktem Fehlerstrom wäre diese zusätzliche Konstruktion neu zu prüfen. Sie liefert keine einzelne Korrektur für alle zufälligen Pfade. Abschnitt II bleibt davon unabhängig.

## IV. R direkt aus dem Nettostrom

Für δ als gemeinsamen Versatz gilt bei allen sechs SW165-Profilen d+|δ| < a. Auf der Pulsstütze ist links nur die fallende Hälfte des ersten Gewichts aktiv, rechts nur die steigende Hälfte des zweiten. Am idealen Plateau ergibt sich für Adresse 23

    links = ∫ von −∞ bis δ p(s) ds / a
    rechts = −∫ von δ bis +∞ p(s) ds / a.

An 26 sind die Vorzeichen umgekehrt. Für den genauen Verlauf v₁ gilt |v₁−b−(1−2b)p| ≤ ε im gesamten Messfenster. Wegen der Gesamtvariation 2 des Dreiecksgewichts kostet der Rest höchstens 2ε je Wert. Für den grösseren der beiden Beträge liegen Minimum und Maximum über alle a und δ bei (0,26 ps, 0) bzw. (0,24 ps, ±0,02 ps). Das folgt aus Symmetrie und Nichtnegativität, selbst wenn δ ausserhalb des Pulses liegt. Die Rechnung bezieht sich auf den festen Arbeitspunkt beider START-Adressen.

| SW165-Profil | Grösserer Betrag nominal ohne Fehler, Plateau | R über alle Fensterlagen, Breiten und Messfehler |
|---|---:|---|
| SW155 | 9/64 | immer Veto |
| SW155_short | 9/4 000 000 | immer ruhig |
| smooth155 | 24/175 | immer Veto |
| small | 39/625 | beides möglich |
| smooth | 1248/21 875 | beides möglich |
| narrow | 13/13 671 875 | immer ruhig |

Die beiden mittleren Fälle small und smooth sind nominal ruhig. Bei maximaler Asymmetrie und a = 0,24 ps erreicht der stärkere Wert 91/900 bzw. 188032/1913625 im Betrag vor Messfehler. Weitere 0,005 in gleicher Richtung genügen bei beiden. Bei den beiden sehr kurzen Profilen bleibt selbst das Maximum mit Messfehler unter 0,006.

Die [Rechnung](gegen174.py) bestimmt die Hüllen rational und prüft separat den Stromterm durch direkte Mittelpunktsquadratur von h(d x) dp/dx in der Koordinate x = s/d. Je 1024 Schritte pro glattem Teilstück, fünf Breiten, neun Versätze, beide Polaritäten und neun Fehlerkombinationen pro Paar ergeben 810 Entscheidungen je Profil am Grenzplateau. Die Abweichung der Quadratur von der rationalen Lösung bleibt an den Rasterpunkten unter 10⁻⁶. Die kontinuierliche Aussage folgt aus den Extremwerten. Die 4860 Rasterentscheidungen betreffen die lokalen Werte und sind keine weiteren Vollserien oder Häufigkeitsschätzungen.

## V. Trennlinie

Ein am Anforderungszeitpunkt abrupt abgeschnittenes Stromintegral könnte den Wert Δ(0) direkt enthalten. Einzelrichtungsmessung vor Summation, Integration des Absolutstroms, unabhängige Ereigniszeiten oder ein aktiver Eingriff mit geänderter Knotendynamik sind ebenfalls separat zu untersuchen. T bewertet diese Methoden nicht. Der Zusatzkanal R trennt zwei der sechs Profile schon bei nomineller Einstellung und erfüllt dennoch die Bedingungen von T. Seine reale Bandbreite und Beherrschbarkeit des relativen Versatzes sind offen.

```sh
python3 -IBS gegen174.py | cmp - gegen174.json
```
