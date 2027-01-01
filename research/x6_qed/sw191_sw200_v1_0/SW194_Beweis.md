# SW194 · Unabhängige Prüfung der These T

[Festlegung SW191](Pruefplan.md) · [Rationale Gegenrechnung](gegen194.py) · [Ergebnisse](gegen194.json)

Für den Widerspruch genügt eine einzige obligatorische Serie. Ich verwende einen Zusatzpuls mit zwei exakt entgegengesetzten Stromabschnitten. So lässt sich die Faltung auch durch direktes Paaren der Abschnitte abschätzen. Die Rechnung behält die Restspannung der intakten Zelle bei. Alle Zeiten im Folgenden in ps, falls keine andere Einheit angegeben ist.

## 1 · Ein einziges geändertes Eingangsbit

Fixiere Gerät, Leser und eine zulässige interne Zufallswahl. Wähle die [Kontrolle 6901 mit START bei 5 ns](../sw181_sw190_v1_0/SW184.md) mit 36 000 IDs, mindestens 47 ns Ruhe, allen fünf Leitungen zu je 2 880 060 Proben samt Vor- und Nachlauf. Belasse die äussere Anregung, den Plan, die Uhren und alle Bauteile im Paar gleich. Die 25 ps optischer Transport liegen auch im Bezug. Zur oberen Schranke von 50 ps und zur Erholung von 900 ps genügt hier der zulässige Lauf ohne Drift mit 32-µs-Marken und 1000 ps Probenabstand. Wähle wie im [J-Vergleich](../sw101_sw110_v1_0/SW104.md) +16 ps für J und sonst nominelle Zeiten. Eine Universalgarantie muss auch diese Lage abdecken.

Setze den Ursprung an die wirklich ankommende P-Anforderung an START 23 oder alternativ 26, also 3750 oder 6750 ps nach Beginn der ersten ID im kompensierten Bezug. Der intakte Pegel b ist 0 bzw. 1. Am Arbeitspunkt aus SW191 hat die Zelle mit allen passiven Abgriffen bei 25 Ω und 40/ln(2) fF die Zeitkonstante 1/ln(2) ps. Die freie Last enthält den Ausgleich für die Abgriffe. Die vorherige reguläre Flanke fehlt oder liegt selbst am linken Rand des Bereichs ±40 ps über 500 ps zurück, vgl. [SW164](../sw161_sw170_v1_0/SW164.md) und [SW184](../sw181_sw190_v1_0/SW184_Kritik.md). Daher gilt dort für die wirkliche Spannung v₀

    |v₀−b| ≤ ε = 2⁻⁵⁰⁰.

Für 0 < d ≤ 10⁻⁶ wähle A = 13/25 und

    p(s) = A max(1−|s|/d, 0)
    Δ(s) = (1−2b) p(s)
    v₁(s) = v₀(s) + Δ(s).

Für b = 0 liegt v₁ auf der Stütze in [0,A+ε], für b = 1 in [1−A−ε,1]. Bei null beträgt der Abstand zur Schwelle auf der falschen Seite mindestens 0,02. Der Puls hat die Fläche A d. Die Gesamtvariation von Δ ist 2A, das Integral von Δ′ ist null. Die Rückkehr ist exakt. Eine lokale Zusatzquelle mit Strom

    i_zus = U (C_D dΔ/dt + Δ/(25 Ω))

erfüllt die Knotengleichung, denn der Portstrom ändert sich um −UΔ/(25 Ω). Hier ist t in Sekunden, also dΔ/dt = 10¹² Δ′ bei s in ps. An den drei Knicken gilt die integrierte Gleichung. Es gibt weder Spannungssprünge noch Stromimpulse unendlicher Höhe für ein festes d. Masse, Gegenelektroden, Substrat und optischer Träger dürfen ruhig bleiben. Die Quelle sitzt lokal hinter der Isolation. Der [erlaubte Fehler in C](../sw111_sw120_v1_0/Pruefplan.md) lässt nach echtem 00 die bisherige Schiene 01 bzw. 10 setzen und Q auf dem alten Verlauf. Alle anderen Zweige arbeiten innerhalb ihrer Spezifikation. Die Quelle erfordert keine zweite Manipulation. Ihr Spitzenstrom wächst jedoch für d gegen null unbegrenzt. Der Vertrag enthält dafür keine Schranke.

## 2 · Die unverschleierten Alarme und Zeiten der Basis

* Die steigenden 250-mV-Querungen am äusseren Anschluss bleiben erhalten, ebenso Träger und Versorgung des optischen Empfängers. Die Anforderung ist vorhanden. J tastet 16 ps nach der lokalen Änderung ab. Die gesamte Störung dauert höchstens 2d, also weniger als das kleinste Alter 2 ps des F-Kandidaten und die 40 ps Qualifikation von F und J. Die reguläre Flanke liegt weit entfernt. Kein laufender Kandidat wird durch die Änderung verlängert oder an einer regulären Flanke unterbrochen. Weder bestätigte Zeiten noch Pegelwort ändern sich.
* Für [V und L](../sw131_sw140_v1_0/Pruefplan.md) bleibt der Abstand vom alten Plateau unter ε + A d/8 + 0,02 bzw. ε + A d/32 + 0,01. Das liegt strikt unter 1/4 bzw. 1/16. Beide [M-Hypothesen](../sw141_sw150_v1_0/SW143.md) bleiben an ihren Endcodes. Für jedes [W-Mittel](../sw151_sw160_v1_0/Pruefplan.md) ist der Abstand höchstens ε + A d/0,4 < 0,20. Beide Flags bleiben gleich. Beim [Dreiecksgewicht R](../sw171_sw180_v1_0/Pruefplan.md) ist die Abweichung von null einschliesslich Fehler höchstens 2ε + A d/0,24 + 0,005 < 0,10. Das folgt durch partielle Integration mit dem beidseits verschwindenden Gewicht.
* Der [SW181-Alarm](../sw181_sw190_v1_0/Pruefplan.md) liegt vor dem neuen Fehlerquader. Für das gleitende Mittel des Stroms ist der Zusatz (Δ(s)−Δ(s−τ))/τ. Die Spitzenhöhe bleibt unter Einbezug von v₀ höchstens (A+2ε)/0,18 < 5 pro ps, auch im verzögerten Nachlauf. Anderswo ist die reguläre RC-Steigung höchstens ln(2) pro ps. Für jedes der Fenster von höchstens 8 ps gilt pro Richtung vor Totzone die Schranke (A d + 16ε)/0,18. Der jeweilige positive Teil der Differenz ist durch eine der beiden Kopien von p beschränkt. Der Überlauf bei 2 bleibt aus. Mit Messfehler +0,002 bleibt der Wert unter 0,005. A, B und C erhalten jeweils nur Nullcodes der Ladung, auch bei verschobener Teilung. Die beiden Referenzen von C sind unberührt und runden bei Nullfehler auf b. Die Hülle reicht von 0 bis 0,05 bzw. von 0,95 bis 1. Sie liegt ganz auf der gespeicherten Seite und schliesst den wirklichen Momentanwert aus.
* Die Schienen wechseln wie zuvor bei +105 und +565, E meldet bei −170, +125, +275, +425 und +585. Die Zusatzrahmen der Basis behalten −100, +200, +350 und +600. Selbst ab +4,02 und nach 64 ps Transport bleibt die früheste SW181-Ausgabe bei +190 erreichbar. Nach Reset spätestens +610 und 150 ps Erholung ist die nächste Leerprüfung bei frühestens +890 sicher. Der Schluss wartet mindestens 2 µs und auf alle vorgeschriebenen Kontrollen. Die Kopien, Bindungen, Speicherinhalte, Quittungen, Rücklesungen und alle zugänglichen Zeiten sind für die Basis gleich wählbar.

## 3 · Was die Faltung an Information bewahrt

Sei μ die Ableitung der Änderung, bei absolut stetigen Bahnen μ(du) = Δ′(u) du. Allgemeiner gilt die Rechnung für das Ableitungsmass einer Funktion beschränkter Variation mit Rückkehr, einschliesslich der Randbeiträge der Nullfortsetzung. Dann ist μ auf [−d,d] getragen, μ(ℝ) = 0 und |μ|(ℝ) ≤ V. Für einen fest gewählten Kern h in L¹(ℝ) folgt durch Subtraktion von h(s) unter dem Integral

    h*μ(s) = ∫ [h(s−u)−h(s)] μ(du)
    ‖h*μ‖₁ ≤ ∫ ‖h(·−u)−h‖₁ |μ|(du) ≤ V ω₁(h,d)
    ω₁(h,d) = sup_{|u|≤d} ‖h(·−u)−h‖₁.

Die erste Identität gilt fast überall. Die rechte Doppelintegration ist durch 2V‖h‖₁ beschränkt. Für eine endliche Linearkombination g beschränkter Intervallindikatoren ist ω₁(g,d) höchstens 2d mal die Summe der Koeffizientenbeträge. Solche g approximieren h in L¹ beliebig gut, durch Abschneiden, Approximation durch einfache Funktionen und Approximation der Mengen endlichen Masses durch endliche Intervallvereinigungen. Wegen ω₁(h,d) ≤ 2‖h−g‖₁ + ω₁(g,d) geht die Schranke gegen null. Die Rechnung verwendet die ganze Zeitachse. Ein vor der Faltung abgeschnittener Strom hätte im Allgemeinen keine verschwindende Gesamtmasse.

Eine direkte Kontrolle für das gewählte Dreieck liefert sogar

    h*p′(s) = (A/d) ∫₀ᵈ [h(s+u)−h(s+u−d)] du.

Das ergibt die kleinere Grenze A ‖h(·)−h(·−d)‖₁. Für beschränkte gleichmässig stetige Stromkerne gilt derselbe Schluss in der Supremumsnorm. Allgemein ersetzt man ω₁ durch den gleichmässigen Stetigkeitsmodul auf ganz ℝ. Bei den Stromsignalen aus Abschnitt 1 sind für jedes d auch die absoluten Eingänge beschränkt, sodass die erlaubten Faltungen wohldefiniert sind.

Für rohe Spannung und Portstrom sind die L¹-Differenzen A d und (U/25 Ω) A d. Ein L¹-Filter multipliziert diese Grenzen höchstens mit seiner L¹-Norm, für Punkt- und Spitzenwerte ein beschränkter Filter höchstens mit seiner Supremumsnorm. Die bekannte Ansteuerung bleibt gleich. Bei den alten SW172-Zusatzwerten ist die Differenz höchstens (‖k‖∞ + ‖h′‖∞) A d nach partieller Integration. Die stetige Nullfortsetzung des Stromgewichts beseitigt den Randterm auch beim Schnitt genau durch den Puls.

Eine gleichmässig Lipschitz-stetige Funktion mehrerer Kanäle hat punktweise Differenz höchstens L mal die Summe der Kanaldifferenzbeträge. Für ein gewichtetes Integral reicht daher L‖w‖∞ mal die Summe der L¹-Grenzen. Das umfasst Teilfenster, Totzone, Gleichrichtung und Begrenzung. Für eine Spitze gilt |sup f−sup g| ≤ sup |f−g| auf demselben Fenster, entsprechend für Beträge und Minima. Hier genügen die Supremumsgrenzen der zugelassenen Pfade, ebenso für Einzelzeitpunkte. Die Stelle des Maximums ist kein ausgegebener Spitzenwert. Ein endlicher Verstärkungsfaktor ändert keinen der Grenzübergänge.

## 4 · Die Zeit der nächsten Frage

Betrachte zuerst allein den intakten Lauf mit sämtlichen neuen Fehlern null. Verwirft der Leser ihn, verletzt er schon die Nutzungspflicht. Sonst liegt bis zur Frist eine endliche Liste konkreter Fragen samt Fenstern, Zeitpunkten und Parametern vor. Für genau diese Liste schreibe Yᵢ(d) für den idealen Zusatzwert am geänderten Verlauf und Yᵢ(0) für den intakten. Jede Differenz geht nach Abschnitt 3 gegen null. Wähle ein gemeinsames positives d innerhalb der Grenze aus Abschnitt 1, sodass für jede Komponente

    |Yᵢ(d)−Yᵢ(0)| < ηᵢ

mit den positiven Halbbreiten des gemeinsamen Fehlerquaders gilt. Eine leere Liste stellt keine Bedingung. Weder ein Mindestfehler über alle denkbaren Pfade noch eine maximale Verstärkung über alle Leser wird gebraucht.

Setze im gestörten Lauf vorab den Fehlervektor auf Y(0)−Y(d). Die gemeinsame Zulässigkeit einschliesslich nominaler Basis folgt aus SW191. Das erste äussere Ereignis und alle bisherigen Basismeldungen sind gleich. Bei gleichem bisherigen Protokoll folgen dieselbe nächste Frage, derselbe Zeitpunkt und dieselben Parameter. Die korrigierte Antwort ist exakt gleich, daher auch jede davon oder von der Uhr abgeleitete Verzögerung, Schwelle, Folgefrage und Abbruchentscheidung. Gleichzeitige Fragen lassen sich als Vektor behandeln. Induktion führt bis zum identischen vollständigen Protokoll einschliesslich Entscheidungszeit und aller digitalen Kopien. Es genügt, einen solchen Lauf zu konstruieren. Die Fehlerquelle benötigt keinen laufenden Zugriff auf private Zufallsbits. Eine positive Wahrscheinlichkeit für genau diesen Lauf wird nicht behauptet.

Damit muss der Leser die geänderte Serie wie die Kontrolle behandeln. Bei der Kontrolle gilt für SW16 strikt 5856 > 4174 und 5856 > 4000. Zuordnung und Ergebnis bleiben bei unveränderten Aufzeichnungen gleich. Eine einzige falsche Schiene relativ zum tatsächlichen D verletzt bereits die Freigabepflicht. Eine korrigierende Ausgabe müsste im intakten Lauf dasselbe Bit ändern und wäre dort falsch. Die Wahl eines anderen Zufallsbands, das Weglassen von IDs oder eine generelle Sperre lösen den Widerspruch unter den festgelegten Pflichten nicht. Damit folgt T für die angegebene Klasse.

## 5 · Exakte Gegenproben

Das eigenständige [Programm](gegen194.py) rechnet mit Brüchen am Nullplateau. Es prüft die folgenden lokalen Filteraussagen. Die gesonderte Übertragung auf die vollständige Serie steht oben.

**Sprünge beider Vorzeichen.** Der Kern hat die Werte 3, −2, 1 auf [0,1), [1,3), [3,4), sonst null. Für d ≤ 1 ist ω₁ = 12d. Die Rechnung integriert die beiden Stromabschnitte direkt über Schnittlängen und vergleicht an allen Knicken mit der Summe verschobener Dreiecke mit Koeffizienten 3, −5, 3, −1. Sie zerlegt für den Betrag zusätzlich bei Nulldurchgängen. Für d ≤ 1/2 ergibt sich ‖h∗p′‖₁ = 12 A d, aber die Spitze bleibt 5 A. Ein solches Spitzenwort wäre ausserhalb von F. Das zulässige gemischte Integral von |h∗p′−2p| ergibt 10 A d. Bei d = 3/4 überlappen die Kopien und das reine Betragsintegral beträgt nur 169/40 gegenüber 117/25 bei getrennter Summation. Die breiten Pulse testen allein die Filter.

**Unbeschränkter Kern.** Auf (2⁻ᵏ⁻¹, 2⁻ᵏ] für k ≥ 2 habe h die Höhe 2ᵏ⁺²/[k(k+1)], sonst null. Die Stufenmassen 2/[k(k+1)] summieren sich zu eins. Auf der positiven Achse ist h monoton fallend im schwachen Sinn. Für d = 2⁻ⁿ, n ≥ 2, ist die Masse bis d genau 2/n. Die L¹-Distanz zur Verschiebung um d ist zweimal diese Masse, da der Verlust am Anfang dem Gewinn auf dem Rest entspricht. Für den Ausgang y = h*p′ gilt

    y(0) = 2 A/(n d)
    ∫₋d⁰ y(s) ds = (A/d) ∫₀ᵈ (d−u) h(u) du ≥ A/(n+1)
    A/(n+1) ≤ ‖y‖₁ ≤ 8 A/n.

Die untere Grenze nutzt nur u ≤ d/2, die obere die allgemeine Variationsschranke. Selbst ein einzelner fester L¹-Kern erlaubt hier keine Potenzrate in d. Bei n = 64 liegt das Integral des Betrags noch mindestens bei 1/125. Ein Punktwert dieses Kerns wäre unzulässig.

**Stetiger Kern mit steilem Anfang.** Für r(s) = √s−s auf [0,1], sonst null, ist der Stetigkeitsmodul höchstens √d+d. Das folgt auch an den Rändern durch Projektion auf [0,1]. Der zulässige Punktwert (r*p′)(0) ist exakt A(2√d/3−d/2). Die Rechnung verwendet gerade n und damit rationale Wurzeln.

**Adaptive Zeitwahl.** Die erste Antwort ist das gemischte Betragsintegral aus dem Sprungtest auf [−1,0]. Der zweite Kanal faltet fortlaufend mit dem festen Stromkern r(s−1)+2r(s−4). Abgetastet wird sein Ausgang bei 1 ps, wenn die erste Antwort null war, sonst bei 4 ps. Der Test integriert beide Terme direkt bis zum jeweiligen Abtastzeitpunkt. Für n = 64 wechselt der Abfragezeitpunkt ohne Messfehler tatsächlich. Mit den Halbbreiten 2⁻⁴⁸ und 2⁻³⁰ und den im [Protokoll](gegen194.json) angegebenen Gegenfehlern lautet die gemeinsame Folge aus Antwort, Zeitpunkt und Antwort exakt (0,1,0). Es ist wichtig, den zweiten Fehler am intakten Abfragezeitpunkt zu bestimmen.

## 6 · Ergänzende Randprüfung und Reichweite

Die [40 Spitzen](../sw181_sw190_v1_0/SW184_Kritik.md) lassen sich bei festem T = 4/19, δ = −0,005 und τ = T auch gemeinsam verschmälern. Für die Zentren kT mit −20 ≤ k ≤ 19 und Halbbreite D ≤ 0,004 reduziert sich die Differenz der beiden Kopien exakt auf je ein Dreieck bei −20T und +20T mit entgegengesetzten Vorzeichen. Beide liegen ganz ausserhalb von [L,H] = [−4,005,3,995]. Die Referenzintervalle haben modulo T die Lage [−0,205,−0,005], strikt zwischen −T+D und −D. Die Teilfenster enthalten je 19 vollständige Dreiecke, die Mitte liegt zwischen den Spitzen. Die tatsächliche Variation je Richtung im Gesamtfenster bleibt 38·0,53 = 20,14 bis auf ε. Für die zusätzlichen F-Kanäle ist die Schranke aus Abschnitt 3 auf jedes einzelne verschobene Dreieck anzuwenden und dann zu summieren. Der Stützdurchmesser der ganzen Gruppe schrumpft nicht. Für die Basis genügen bei D ≤ 10⁻⁶ die Flächenschranken aus Abschnitt 2 mit 40·0,53 D statt A d. Die disjunkten Gegenpegel erreichen einzeln kein Mindestalter. Auch ausserhalb des Fensters liegt der zusätzliche Betrag des SW181-Mittels höchstens bei 0,53/T, weit unter der Sättigungsgrenze. Diese Fortsetzung ist eine analytische Gegenprobe.

Direkt vor der Faltung getrennte Stromrichtungen könnten je A erhalten. Ein Zeitstempel der echten D-Querung oder ein präziser Schnitt des Rohstromintegrals bei null könnte das Paar unterscheiden. Auch das exakt fehlerfreie gemischte Integral des lokalen Tests trennt bereits jeden positiven d vom Nullplateau. Eine noch so kleine **feste positive** Halbbreite auf einem endlichen Pfad reicht dagegen für Abschnitt 4. Bei aktiven Eingriffen müsste die Erreichbarkeit der beiden Spannungsverläufe unter der geänderten Knotengleichung erneut gezeigt werden. Aus diesen Grenzen folgt keine Garantie für ein anderes Gerät oder für einen realen Aufbau.

Reproduktion im Studienverzeichnis mit der Python-Standardbibliothek.

```sh
python3 -IBS gegen194.py | cmp - gegen194.json
```
