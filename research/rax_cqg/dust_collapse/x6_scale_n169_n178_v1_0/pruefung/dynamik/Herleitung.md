# Wie weit trägt ein mechanischer Impuls?

[Rechnung](test.py) · [Protokoll](Lauf.txt) · [Stationäre Konstruktion N160](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/d11444de98324a612299c38a67e45fc31792ce2c/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/reaktion/Herleitung.md)

**Ergebnis.** Ein vorbereitetes System aus drei Massen kann die beiden Sollzeiten durch Kontakte markieren. Der Impuls läuft mit endlicher Geschwindigkeit. Der zweite freie Abstand enthält bereits die aus den Elterndaten errechnete Sollzeit. Die Kontaktmechanik liefert weder diese Präparation noch die kausale Ordnung, die Gewichte und die Haltelasten der neuen X6-Orte.

## N171 · Was löst den zweiten Kontakt aus?

Wir ersetzen den Versuch einer direkten Kopplung an N161 durch eine überprüfbare Teilaufgabe. N161 beschreibt die Bewegung einer maximal bleibenden Spitze. Bereits nach dem ersten Anbau wäre deren Potential verändert. Eine Vorschrift für diesen Wechsel fehlt. Wir prüfen daher, ob eine passive, nach dem Start zeitunabhängige Mechanik ohne zusätzliche Taktsignale die gewünschten zwei Zeitmarken erzeugen kann.

Die Zeit des Geräts beginnt bei der Spitze e. Die Zuordnung einer verstrichenen Gerätezeit r zur Modelluhr 13+r ist eine Annahme. Verwende die 22 geordneten Elternabstandspaare a,b aus 1 bis 5 mit a²+b² < 73/2, den gesetzten Abstand x=1/64 und die zugehörige Nullstelle y aus N160. Alle Angaben sind in eigenen Einheiten.

Drei Körper A, B, C der Masse eins mit Kontaktdurchmesser D=1/1024 bewegen sich auf einer Geraden. Ihre Mittelpunkte liegen anfangs bei 0, D+x und 2D+x+h. A läuft mit v>0 nach rechts, B und C ruhen. Für den Sollwert v=1 bereiten wir den zweiten freien Spalt vor als

    h = y − x − δ/2,    δ = 1/512.

Die Grössen a,b sind schon bei e verfügbar. Das Herstellen des Abstands aus diesen Daten würde eine eigene Vorrichtung oder eine frühere Präparation erfordern. Der Versuch setzt diese Geometrie zu Beginn voraus. Er braucht keine Messung eines späteren Ereignisses.

Für einen Abstand l der Mittelpunkte gilt das Paarpotential k·max(0,D−l)²/2 mit k=π²/(2δ²). Bis zur Berührung wirken keine Kräfte. Während des Kontakts ist die Kompression nach der Zeit u

    q(u) = v sin(ωu)/ω,    ω = √(2k) = π/δ,    0 ≤ u ≤ δ.

Das folgt aus q″=−2kq, q(0)=0 und q′(0)=v. Die Schwerpunktgeschwindigkeit ist v/2. Nach δ hat sich jeder Körper um vδ/2 in Flugrichtung bewegt. Der einlaufende Körper ruht, der zweite läuft mit v weiter. Die Gegenkraft wirkt auf den ersten Körper während des gesamten Kontakts. Der übertragene Impuls ist v. Das Signal erreicht C, weil B sich bewegt. Die Kontaktanfänge definieren die Marken f und g. Die Kraft selbst ist am Beginn null und steigt danach stetig. Reale Detektorschwellen sind offen.

## N172 · Laufzeit, Rückweg und Geschwindigkeitsfehler

Der erste Kontakt beginnt bei r=x/v. Nach seiner Dauer δ bleibt die freie Strecke h−vδ/2. Somit beginnt der zweite Kontakt bei

    s = r + δ + (h−vδ/2)/v = (y−δ/2)/v + δ/2.

Bei v=1 folgen exakt r=x und s=y. Eine Variation der Zielzeit verändert die Vorbereitung, keine Kraft vor dem zugehörigen Kontakt. Für die drei geprüften Geschwindigkeiten 0,99, 1 und 1,01 gilt stets h>vδ/2. Die Kontakte überlappen nicht. Die maximale Kompression vδ/π bleibt unter D. Alle Körpergeschwindigkeiten liegen im Betrag höchstens bei v. Dies ist ein klassisches Kontaktmodell im gewählten Bezugssystem. Eine relativistische Ausbreitung im Material wird nicht behauptet.

Optional stehen links und rechts feste Anschläge im freien Abstand L=1/64 zu den äussersten Körpern der Anfangslage. Ihre einseitigen Federn haben Steifigkeit π²/δ². Eine Reflexion dauert δ, kehrt die Geschwindigkeit um und führt bis an die Kontaktstelle zurück. Die grösste Kraft an einem Anschlag ist vπ/δ < 1626, im Paarkontakt die Hälfte davon. Die ruhenden Anschläge werden als ideal feste Randbedingungen behandelt. Beim ersten Wandkontakt zur Zeit t_R=s+δ/2+L/v läuft nur C. Nach dessen Reflexion kehrt sich damit die gesamte Bewegung um. A durchläuft seinen Ursprung nach 2t_R+δ mit Geschwindigkeit −v, trifft links auf den Anschlag und kehrt zurück. Die Periode ist

    T = 2t_R + 2δ + 2L/v.

Bei Sollgeschwindigkeit gilt 0,109821 ≤ T ≤ 0,440259. Der Rückweg erzeugt weitere Kontakte in umgekehrter Reihenfolge. Ein Gerät, das nur Vorwärtskontakte protokolliert, bräuchte eine Richtungsselektion. Der Versuch benutzt die erste Passage und erzeugt keine fortlaufende Kette neuer Orte.

**Fehlerprobe.** Mit der unveränderten Erstanordnung verändern wir ausschliesslich v. Für die tatsächlich erreichten Zeiten berechnet der Test die normierte Reaktion der ursprünglichen Spitze

    U = 69/2 − 2(a+b)
    V = 73/2 − a² − b² − 2(a+b)r − r²
    W = 73/2 + (s−r)² − 9s² + 8[(a+s−1)²+(b+s−1)²]
    B(r,s) = 2U + rV − 9sW.

Bei v=0,99 ist B für alle 22 Paare negativ, bei v=1,01 für alle positiv. Insgesamt gilt 0,352582 ≤ |B| ≤ 0,622161 bei den beiden Störungen. Die tatsächliche stationäre Reaktion ist z²B/4096 mit z=1062/137. Der Test erhält keinen Ausgleich durch Nachstellen. Bei verändertem v ändert sich auch die Anfangsenergie.

## N173 · Was bezahlt das Gerät?

* **Antrieb.** Der Anfangsimpuls v mit Energie v²/2 ist vorgegeben. Der Start der Rechnung liegt auf einer bereits laufenden Bahn. Die Quelle der Präparation bleibt offen.
* **Rückwirkung.** Im Paarkontakt sind Schwerpunktenergie v²/4 und relative Energie q′²/4+kq²/2=v²/4 konstant. Beim Anschlag ist q′²/2+π²q²/(2δ²)=v²/2. Der feste Träger nimmt rechts den Impuls 2v, links −2v auf. Die Reaktion am unbewegten Fusspunkt verrichtet keine Arbeit. Ein beweglicher Träger wäre ein anderes Modell.
* **Auslauf.** Ohne Anschläge trägt C nach dem zweiten Austausch den gesamten Anfangsimpuls und die gesamte kinetische Energie fort. Diese Variante stellt sich nicht zurück.
* **Rückstellung.** Mit beiden Anschlägen reproduziert die Bahn nach T alle Anfangsorte und Impulse. Die Vorrichtung gibt über einen Zyklus keine Nettoarbeit ab. Eine Entnahme für weitere Aufgaben müsste in der Bahn berücksichtigt werden. Bei endlicher Anfangsenergie und einer positiven Mindestentnahme ε pro Zyklus ohne Zufuhr reicht der Vorrat für höchstens ⌊v²/(2ε)⌋ Entnahmen.
* **Steuerung und Halten.** Die Geometrie ist fest, die Kräfte hängen nur vom momentanen Abstand ab. Keine nachträgliche Schaltarbeit im Kontaktmodell. Die Rechnung liest die Zeitpunkte rein mathematisch ab. Die technische Erzeugung des Spalts, laufende Auslese, Speicherung, Rücksetzung eines Zählers und das Halten der X6-Randuhren sind im Gerät nicht enthalten. Dafür wurde kein physischer Nullverbrauch nachgewiesen.

**Gegenprobe zur Kopplung.** N161 setzt eine reduzierte Wirkung als normiertes Potential ein. Nimmt man zusätzlich dieselbe Umrechnung eins zu eins für neu zugeschaltete Orte an, bei unveränderten alten Uhren und stationären Gewichten, beträgt der Potentialsprung L*(w)=16−1024w² je Ort. Bei v=1 gilt für f mit w=zV/4096 bereits 11,650442 ≤ L* ≤ 15,981437. Selbst die gesamte Geräteenergie 1/2 könnte diese erste Einschaltung nicht decken. Für g mit w=zW/4096 ist der Sprung in vier Fällen positiv und in 18 negativ. Die Summe über f und g ist bei acht Paaren positiv und bei 14 negativ. Eine spätere Gutschrift finanziert keinen früheren Fehlbetrag ohne Zwischenkredit.

Diese Schranke gilt ausschliesslich für die genannte Zusatzannahme. Ein konstanter Zusatz pro Ort lässt die Feldableitungen bei fester Ordnung unverändert, verschiebt jedoch jede Einschaltbilanz. Die Wahl des Energienullpunkts zwischen verschiedenen Ortzahlen wäre physikalisch zu begründen. Auch die Lasten an f und g aus N160 werden durch die Federkontakte nicht gehalten. **Physische Gesamtkopplung und volle X6-Energiebilanz bleiben NOT_RUN.**

## Rechenkontrolle

Die Nullstelle wird je Paar durch 56 rationale Intervallhalbierungen auf Breite unter 2⁻⁵⁸ eingegrenzt. Für jedes Intervallende und jede der drei Geschwindigkeiten führt das Programm die Kontaktkarten aus den Positionen bis zum Austritt bzw. zur vollständigen Rückkehr aus. Das sind je 132 Randläufe. Die Flüge und die Karten sind bei festem v affin im Spalt. Die Kontaktfolge ist durch strikt positive freie Wege abgesichert. Für festes r ist W positiv und wächst mit s, denn ∂W/∂s=16s−2r+16(a+b−2)>0. Die Randwerte begrenzen deshalb B und L* auf dem ganzen jeweiligen Intervall. Die ideale Sollzeit folgt algebraisch, die Prüfung der Enden sichert die angegebenen Fehlerschranken ab.
