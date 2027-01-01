# SW184 · Welche Bewegungen kann der Eingang schon vor der Zählung verlieren?

[Vorabplan](Pruefplan.md) · [Unabhängiges Prüfprogramm](kritik184.py) · [Exakte Ergebnisse](kritik184.json) · [Vergleichsserie aus SW164](../sw161_sw170_v1_0/SW164.md)

Die Gegenprobe betrifft jedes der drei getrennten Geräte. Sie verwendet weder eine fehlende Stromleitung noch eine bewegte Masse. Ein erlaubter interner Fehler trifft die gemeinsame physikalische Grösse, von der alle drei Messungen abhängen. Die erste Rechnung prüft einen glatten Verlauf aus SW174. Die zweite prüft eine unabhängige Folge mit **grosser** tatsächlicher Ladung.

## 1. Ort des Fehlers und Bezug

Wähle wie in SW164 die isolierte 5-ns-Kontrolle mit 36 000 IDs und ausschliesslich die Umgebung einer einzigen START-Anforderung bei 23 oder 26. Der Generator legt diese Störstelle fest. Die Auswertung umfasst alle IDs. Die 25 ps optische Verzögerung sind im Bezug kompensiert. Der 25-Ω-Port ist intakt. Neben den bisherigen 30,60 fF und 0,10 fF neuer Last bleiben 40/ln(2) − 30,70 ≈ 27,008 fF freie Last. Die Zeitkonstante ist 1/ln(2) ps. Der vorherige reguläre Impuls fehlt oder die letzte Flanke liegt mehr als 500 ps vor dem Untersuchungsbereich. Für |s| ≤ 40 ps gilt daher bei ruhenden Gegenelektroden |v₀(s)−b| < ε = 2⁻⁵⁰⁰ mit monotoner Restbewegung, b = 0 an 23 bzw. 1 an 26.

Nimm v₁ = v₀ + (1−2b)g mit 0 ≤ g ≤ 0,53, g(0) > ½ + ε und kompakter Stütze in diesem Bereich. Beide Verläufe liegen im Hub. Setze Δ = v₁−v₀. Bei unveränderter Ansteuerung genügt der bidirektionale lokale Zusatzstrom U(C_D dΔ/dt + Δ/25 Ω) in SI-Einheiten, denn der Portstrom ändert sich um −UΔ/(25 Ω). Für stückweise lineare Spannungen genügt die integrierte Knotengleichung an Knicken. Die Wahl der Schiene für b nach echtem Reset und das intakte Q-Protokoll sind mit demselben fehlerhaften C-Zweig vereinbar. Die unabhängigen Beobachter arbeiten spezifikationsgemäss. Eine zweite Störung wäre keine gültige Begründung.

## 2. Einzelner glatter Gegenpegel über das gesamte neue Toleranzband

Für das SW174-Profil narrow mit d = 0,000001 ps setze g = 0,52·max(0,1−(s/d)²)³. Die beiden Kopien in j haben disjunkte Stützen. Jede Richtung liefert vor Abzug der Totzone höchstens

    (32/35)·0,52 d / 0,18 + ε < 0,00000265.

Der Restbeitrag liegt unter ε, weil v₀ monoton ist und die Mittelung nur Werte innerhalb dieses Plateaus umfasst. Die Schranke gilt ebenso für jedes Teilfenster. Schon (0,52+ε)/0,18 < 5 schliesst den Sättigungsalarm aus. Selbst mit +0,002 Integralfehler bleibt jeder Code null. Der Eingang von C an den Referenzen ist unverändert. Dieser Schluss gilt für alle τ und δ des neuen Abgriffs bei festgehaltener Nennlast. Im exakten SW174-Mischmodell mit (1−2v₀) statt (1−2b) wächst die Schranke höchstens um einen vernachlässigbaren Zusatz von 2ε. Die Freigabegrenzen bleiben strikt.

## 3. Viele Lade- und Entladebewegungen bei gleichem Rohsignal

Setze T = 4/19 ps, D = 0,004 ps und

    g(s) = 0,53 Σ max(0, 1−|s−kT|/D)     für k von −20 bis 19.

Die Summe bezeichnet 40 disjunkte Dreiecke. Wähle τ = T und δ = −0,005 ps. Beide sind zugelassen. Auf [L,H] stimmen g(s) und g(s−T) exakt überein. Die erste Kopie beginnt früh genug, damit auch der Anfang des Fensters abgedeckt ist. Die letzte endet ausserhalb des rechten Fensterrands. Der Eingang j ist im gesamten Messfenster derselbe wie in der intakten Serie. Ausserhalb des Fensters bleibt der Zusatzbetrag von j unter 0,53/0,18, also auch dort ohne Sättigung. In den Referenzfenstern [L−0,20,L] und [H−0,20,H] verschwindet g identisch. Ihre Lage modulo T fällt vollständig zwischen zwei Dreiecke.

In den beiden Teilfenstern liegen jeweils 19 vollständige Dreiecke. Die positiven und negativen Variationen von Δ betragen je 19·0,53 = 10,07 pro Teilfenster. Weil die Variation von v₀ kleiner als ε bleibt, liegt die wirkliche normierte Ladung je Richtung im Gesamtfenster bei **20,14 bis auf ε**. Die ideale Vorzeichentrennung löst den Überlauf aus. Die konkrete Vorfilterung liefert dagegen vier Nullen für B und je zwei Nullen für A und C. Ein veränderter Zeitpunkt der Teilung innerhalb des Gesamtfensters kann diese verlorene Information nicht zurückholen.

Die Rechnung erfordert keine exakte Abstimmung. Für |τ−T| ≤ 0,000001 ps und −0,006 ≤ δ ≤ −0,0045 ps bleiben die beiden Referenzen unverändert, weil −T + D < δ−0,20 und δ < −D. Auf dem gesamten Ladungsfenster gilt wegen der Steigungsgrenze der Dreiecke

    |j| ≤ [(0,53/D)·|τ−T| + ε] / τ < 0,001 pro ps.

Damit bleibt der Gleichrichter in seiner Totzone. Die rationale Gegenrechnung zerlegt die Zeitachse an allen Ecken beider Kopien, einschliesslich Fensterenden und Teilung. Sie prüft an neun Parameterpaaren die exakten Extrema der stückweise linearen Beiträge und die Richtungsvariation. Der maximale Zusatz im Messfenster auf diesem Raster ist 5035/7999962 pro ps. Die stetige Garantie im angegebenen kleinen Rechteck folgt aus der Ungleichung.

Der Spitzenwert allein des kapazitiven Zusatzstroms beträgt im Modell rund 7,65 A je Volt Hub, der zusätzliche Widerstandsterm höchstens 21,2 mA je Volt. Solche Werte und Zeiten sind keine Bauteildaten. Der Vertrag enthält keine Stromgrenze für die lokale Quelle. Eine reale Erzeugbarkeit ist offen.

## 4. Die übrigen Meldungen und die tatsächliche Freigabe

* Die Gesamtfläche der Folge beträgt 40·0,53·0,004 = 0,0848 ps. V sowie L und M bleiben in den Endcodes, auch mit 0,02 bzw. 0,01 Messabweichung. Jede W-Apertur bis 0,60 ps umfasst höchstens die Fläche von drei Perioden. Sie bleibt mit 3·0,53·0,004 / 0,40 + ε < 0,20 auf dem Plateau. Jede Hälfte des SW171-R-Kerns umfasst höchstens die Fläche von zwei Perioden. Die Differenz der beiden Flächen geteilt durch a bleibt selbst mit 0,005 Fehler unter 0,10. Für den Einzelpuls sind die Flächengrenzen noch kleiner.
* Kein Gegenpegel hält 2 ps oder 40 ps durch. Die vorherige Rückkehr löscht jeden laufenden F- oder J-Kandidaten. J bei +16 ps sieht das Plateau. Der elektrische Anschluss, der optische Träger, alle regulären Ausgangsflanken sowie sämtliche externen Zeiten bleiben identisch. Nur an der betroffenen P-Anforderung wechselt D. Neue Ladebewegungen enden lange vor der nächsten Anforderung.
* Bei identischer Referenzmessung sind alle Codes gleich. Ohne Referenzfehler sind l = h = b und die Hüllen von C lauten [0 bis 0,05] bzw. [0,95 bis 1]. Bei beliebigen zulässigen Referenzfehlern können die Codes höchstens 0,01 nach innen abweichen. Die Hüllen bleiben nichtleer auf der gespeicherten Seite. Bei b = 0 erreicht D tatsächlich einen Pegel über 0,5, bei b = 1 unter 0,5. C bescheinigt damit gerade im Gegenfall eine falsche Grenze.
* Zu b passende Schienenereignisse und alle Rahmenzeiten sind wie im gesunden Lauf möglich. Der Leser erhält gebundene Codes und die vorgesehenen Rahmenzeiten. Zusätzliche analoge Ereigniszeiten sind für ihn nicht zugänglich. Die Folge liefert deshalb dieselbe Entscheidung wie die zwingend nutzbare Vergleichsserie, einschliesslich der Abzüge, Alarme, Quittungen, Rücklesung und SW16. Das ist eine analytische Übertragung auf die vollständige Serie. Das lokale Programm zählt die Folge **nicht** als weiteren ausgeführten Vollserienlauf.

## 5. Einwand gegen eine Übertragung auf ideale Zähler

Bei exakter Erfassung von q± über [L,H] und bekanntem v(L) gilt immer v(L)−q− ≤ v(s) ≤ v(L)+q+ auf diesem Fenster. Die analoge Aussage mit v(H) verwendet die umgekehrten Vorzeichen. Ein kausales Spannungsmittel über die Vorgeschichte bei L liefert ohne weitere Begrenzung jedoch keine Punktschranke für v(L).

Es gibt eine bedingte Alternative. Zählt man die wahren Richtungsvariationen schon ab L−0,20 und bis H, so gelten die Schranken auch mit der linken Mittelwertreferenz für s ≥ L. Für jeden Zeitpunkt der linken Referenz umfasst das erweiterte Fenster den ganzen Weg bis s. Mitteln erhält die Ungleichung. Analog gilt die rechte Abschätzung für s ≤ H−0,20. Die Anforderung liegt in der Schnittmenge. Messfehler benötigen dabei zertifizierte äussere Schranken. Das schliesst eine logische Lücke bei den Referenzen, setzt aber eine tatsächlich durchgesetzte obere Schranke für die **ungefilterten** Richtungsvariationen voraus. Die Geräte A, B und C erbringen diese Garantie nicht. Diese Alternative wäre ein eigener Entwurf. Es folgt kein Ausschluss sämtlicher Sensoren.

Reproduktion mit Python 3.12 und Standardbibliothek ohne Zufall oder Studienimporte.

```sh
python3 -IBS kritik184.py | cmp - kritik184.json
```
