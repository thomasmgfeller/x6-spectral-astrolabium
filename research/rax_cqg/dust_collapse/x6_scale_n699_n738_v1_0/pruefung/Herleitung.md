# X6-SCALE N699–N738 · Was entscheidet die nächste Paarung?

29. Dezember 2026 · Variante II · zwei Stämme mit je drei Zweigen · Λ = 0 vorgegeben · P3 HOLD

Ein Kontakt verbindet je einen Zweig links und rechts. Die Buchstaben A, B, C sind Namen. BB verbindet die beiden B-Zweige. N616 lässt pro Seite nur die am seltensten benutzten Zweige zu. Innerhalb eines Vorschlags wird jeder Zweig höchstens einmal benutzt. Bei sechs Zählern auf 37 endet die Rechnung. Diese Regel prüft eine vorgeschlagene Belegung. Hier untersuchen wir, was eine Wahl, ihre Bestätigung und die nächste Aktivierung erfordern.

Die vier Rechnungen verwenden verschiedene Voraussetzungen. Insbesondere ist das Hilfsgerät aus N699 kein Bauteil des Wahrscheinlichkeitsgesetzes aus N710. Das Interferenzquadrat ist ein ausdrücklich konstruierter Vergleich. Es gibt keine Beobachtungsdaten. Die Zählungen sind exakt, die mechanischen Werte beziehen sich auf dokumentierte Modelleingaben.

[Referenz N698](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/62caf7e677c0c6de0625d9dd94f18875406a1429/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0) · [Prüfplan](Pruefplan.md) · [Entscheidung](Entscheidung.md) · [Reproduktion](README.md)

## N699 · Welches Ereignis soll der Empfänger bestätigen?

Nach AA, BB, CC, AA lautet der Auftrag in beiden Fällen BB. Im Erfolgsfall wird die fünfte Spalte aktiv, beim Ausfall bleibt die Viererbelegung. In N672 konnte die Anweisung schon vor der Ausführung die Wahl des Lesers festlegen. Jetzt erhält der Empfänger nur Bewegung aus dem Ausgang der BB-Rampe. Er prüft die Nettowirkung des ganzen Bausteins. Er kennt den Fehlerzustand nicht. Die nächste Freigabe bleibt bis zum Abschluss gesperrt.

Der untersuchte Ausfall betrifft **gemeinsam** die gesamte BB-Rampe und ihre zugehörige Stütznachführung. Wir vergleichen zwei feste Anlagen mit demselben Startimpuls. Die Fehlerursache selbst wird vorgegeben. Die Störung eines Einzelteils und ein Verlust auf dem Rückweg sind andere Fehler.

## N700 · Anschluss an die bestehende Rechnung

Wir verwenden aus [N675](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/62caf7e677c0c6de0625d9dd94f18875406a1429/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/pruefung/Herleitung.md) nur base → BB. Der bisherige Anschluss des Lesers Z entfällt. [sensor.py](sensor.py) verwendet die rationalen Zeitmittelpunkte aus N681 und die neun Nachkommastellen der Kräfte an den Indizes 85, 86, 89, 90 aus [mechanik.json](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/62caf7e677c0c6de0625d9dd94f18875406a1429/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/pruefung/mechanik.json). Diese Eingaben definieren die reduzierte Rechnung. Die Ausgabe ist gerundet.

An beiden B-Zweigen gibt es zusammen vier Orte mit Zeit v, vier mit ℓ, je zwei mit q und r. Die Koeffizienten c pro Ort sind −8, 16, −9 und 1. Mit x = (r−9q+32ℓ−16v)/8, M = 137/2 + Σ c(x−t)² und z = Mc(x−t) je Ort folgt Σ z = 0. Die Zuordnung von Masse und Energie folgt der Konvention aus N675 mit L = 280576/531. Die Differenzen der aktivierten Spalte und der gespeicherten Federenergie lauten

    ΔV = M²/4 − L²/256,         ΔU(h) = h F·z/10⁶ + h² z·z/(2·10⁶).

Dabei ist F der bisherige Kraftvektor. Für ΔW(h) = h ΔV + ΔU(h) = αh + βh² bestätigt die Gegenrechnung α ≈ −626,594441100 und β ≈ 1,696125862.

## N701 · Ein Träger für beide Ausgänge

Die innere Koordinate s startet bei −1 mit Geschwindigkeit √2. Ihre Masse beträgt eins. Auf [0,1] gilt h(s) = s³(10−15s+6s²), davor null und danach eins. Bei intakter Rampe gilt s″ = −h′(α+2βh). Wegen α+2β < 0 und 0 ≤ h′ ≤ 15/8 liegt die Beschleunigung in [0,1175). Die Bahn gelangt sicher ans Ende. Beim stummen Baustein ist ΔW durchgehend null und s läuft frei.

| Ausführung | ΔV | ΔU am Ende | kinetische Energie am Ausgang |
|---|---:|---:|---:|
| BB ausgefallen | 0 | 0 | 1 |
| BB aktiv | −624,323531808 | −0,574783430 | 625,898315238 |

Der Unterschied entsteht aus der Schaltarbeit auf der vorbereiteten Sollbahn. Die in den Stützfedern gespeicherte Energie und die gewählte Aktivierungsenergie gehören zu den Voraussetzungen. Ein stecken gebliebener Träger würde keine der beiden positiven Meldungen liefern.

## N702 · Rückweg und Last des Empfängers

Zwei zusätzliche innere Koordinaten b und y der Masse eins ruhen anfangs bei 2 und 8. Wir ergänzen das Potential um

    64 [s−b]₊² + 64 [b−y]₊²,        [x]₊ = max(x,0).

Die erste Kopplung greift erst nach der abgeschlossenen Rampe. Im Einzelstoss mit eintreffender Geschwindigkeit u und ruhender zweiter Koordinate ist die positive Differenz während der Kontaktzeit τ gleich u sin(16τ)/16. Sie löst die relative Gleichung mit Frequenz 16. Beide Geschwindigkeiten sind u(1±cos(16τ))/2. Nach π/16 steht die erste Koordinate still und die zweite übernimmt u. Beide liegen dann um uπ/32 über dem Berührungsort. Weil u < 36, ist diese Verschiebung kleiner als sechs. Somit beginnt der zweite Stoss erst nach dem ersten. Anschliessend läuft y frei.

Die Beträge der entgegengesetzten Stosskräfte erreichen 8u < 288. Die Rückwirkung bremst den ankommenden Träger vollständig. Diese Federn gehören ausschliesslich zum mechanischen Hilfsmodell. Die Reihenfolge in der Hilfszeit λ erzeugt noch keine entsprechende Kante in der kausalen Ordnung.

## N703 · Prüfung von Energie und Impuls

Bei jedem Stoss bleiben die Summe der beiden Geschwindigkeiten u und die Summe aus kinetischer und Kontaktenergie u²/2 konstant. Die maximale Federenergie beträgt u²/4. Am Ende beider Stösse gilt

    T_s = T_b = 0,      T_y + ΔW(1) = 1.

Die Rampe selbst beschleunigt s. Die Summe der drei inneren Geschwindigkeiten bleibt während dieser Beschleunigung nicht erhalten. Wie in N676 lässt sich jede innere Koordinate als gerichtete Relativkoordinate zweier Massen 2 mit ruhendem Schwerpunkt realisieren. Die Impulse jedes solchen Paares sind dann entgegengesetzt. Die äusseren Uhren verbleiben auf der gestützten Sollbahn. [sensor.json](sensor.json) enthält die Ergebnisse. Der Code prüft zusätzlich 101 rationale Rampenstellen und je 101 Punkte auf dem rational parametrisierten Halbkreis für jeden Stoss.

## N704 · Wann ist die Meldung abgeschlossen?

Mit R als Durchgangsdauer auf [0,1] gilt R ≤ 1/√2. Die beiden freien Wege nach der Rampe haben Längen 1 und 6−uπ/32. Daher endet der zweite Stoss bei

    λ_Ende = 1/√2 + R + 7/u + 3π/32.

Bei aktivem BB ist u > 35 und λ_Ende < 2. Beim stummen Modul ist u = √2 und λ_Ende < 7. Bei garantierter intakter Rückleitung und einmaliger Abfrage bei λ = 7 trennt die Schwelle 18 die beiden Endgeschwindigkeiten sicher. Die Auswertung setzt eine Uhr und eine Geschwindigkeitsablesung voraus. Die Kraft am Empfänger ist enthalten, der eigentliche Komparator ist nicht konstruiert. Bei beliebiger Verzögerung darf eine Zwischenbewegung des Empfängers nicht als Abschluss gelten.

## N705 · Alte, verlorene und verspätete Meldungen

In einer separaten Protokollprobe bekommt jede fertige Meldung die Versuchsnummer 1. Eine alte Meldung mit gegenteiligem Wert trägt 0. Der Empfänger hat nach der garantierten Abschlussgrenze noch eine Zeiteinheit Spielraum. Wir kombinieren beide Ausgänge mit zusätzlicher Verzögerung 0, 1, 9 oder Verlust, jeweils mit und ohne alte Meldung. Bei acht von 16 Fällen liegt die richtige aktuelle Antwort vor. Acht bleiben offen. Ein Empfänger, der die erste Meldung ohne Nummer übernimmt, irrt in den acht Fällen mit alter Meldung.

Der Test nimmt die Kennzeichnung und eine gebündelte Übertragung des Endwerts an. Bei einer verlorenen Meldung fehlt eine endliche Wartegarantie. Schon ein einziger fehlender Abschluss verhindert die sichere Freigabe. Eine wiederverwendete Nummer schützt ohne Entleerung oder Verzögerungsgrenze nicht dauerhaft.

## N706 · Zwei Grenzen der mechanischen Erkennung

Fällt nur die BB-Spalte aus, während die Stütznachführung aktiv bleibt, entsteht am Sollpunkt bei h = 1 die Fehlkraft −z mit Spitzenbetrag 702,076560470. Diese Bahn ist damit keine Lösung mehr. Die Bewegung nach einem solchen Teildefekt ist offen.

Als zweite Gegenprobe ergänzen wir nur beim aktiven Modul die Energie C h(s) mit C = −α−β ≈ 624,898315238. Die Kräfte an den Uhren bei festem s ändern sich dadurch nicht. Der Träger hat jetzt T = 1 + βh(1−h) und kommt trotz erfolgtem BB mit derselben Geschwindigkeit an wie beim Ausfall. Die Geschwindigkeit allein versagt. Durch die zwischenzeitliche Beschleunigung bleibt die Ankunftszeit verschieden. Der Zusatzterm beschreibt eine andere Aktivierungsarbeit und ist keine gemeinsame Verschiebung des Energienullpunkts.

## N707 · Ein zusätzliches Bit für die einzelne Anfrage BB

Die Frage nach der Zulässigkeit des nächsten BB ist von der Ausführungsbestätigung zu unterscheiden. In allen 704 Profilen stimmen die Minima beider Seiten überein, weil jede Seite T Einsätze möglichst gleichmässig verteilt. Bei gegebenen B-Zählern i und j genügt daher die eine zusätzliche Angabe f, ob i das Minimum links ist. Die Antwort lautet genau dann Ja, wenn i = j < 37 und f gilt.

Der vollständige Test erzeugt die Profile direkt durch Permutationen für T von 0 bis 111. Unter den 112 reinen Zählersichten mischen 36 je sechs Ja und fünf Nein. Das ergibt 180 unvermeidbare Fehler bei fester Antwort allein aus i und j und gleicher Zählung aller Profile. Mit f gibt es null Fehler. Mindestens zwei unterscheidbare Zusatzwerte sind nötig, da beide Antworten bei gleicher Sicht auftreten. Die Gewinnung und rechtzeitige Zustellung von f sowie ein Speicher für beliebige spätere Vorschläge sind getrennte Aufgaben.

## N708 · Was müsste vor der Wiederverwendung geschehen?

Der Impuls im Empfänger und die verschobenen Koordinaten bewahren eine Spur. Um y zur Ruhe zu bringen, muss ein Auslass seine Energie 1 oder 625,898315238 übernehmen oder rückgewinnen. Auch der neue Startimpuls, die Rückführung der Koordinaten, die Haltung der übrigen Stützen und der Umgang mit dem alten Ergebnis brauchen eine Regel. Einfaches Rückwärtslaufen würde im Erfolgsfall die Rampe rückgängig machen und damit den neuen Kontakt entfernen. Ein Zyklus mit Erhalt der erfolgten Annahme wurde nicht nachgewiesen.

Die Rechnung liefert eine kausal geordnete Einzelübertragung in einem vorbereiteten Zusatzgerät für einen definierten Gesamtausfall. Sie lässt den ursprünglichen Leser aus N657 unverändert. Bis zur rechtzeitigen, eigenständig weiterverwendbaren Rückmeldung in X6 bleibt der Nachweis offen.

## N709 · Was muss der Zufall leisten?

Wir testen vollständige Runden im Modell mit drei Zweigen je Seite. Nach m Runden hat jede Zeile und jede Spalte der Kontaktmatrix M die Summe m. Für m < 37 lässt [N616 in der Fassung von N659 und N691](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/62caf7e677c0c6de0625d9dd94f18875406a1429/research/rax_cqg/dust_collapse/x6_scale_n659_n698_v1_0/pruefung/Herleitung.md) jede der sechs Permutationsmatrizen P als gleichzeitigen Dreier zu. Jeder Zweig ist unter den am seltensten verwendeten und tritt einmal auf. Wir setzen das Gelingen des ganzen Dreiers voraus. Ein Ausfall kann den Zustand ausserhalb dieser Rundengrenzen bringen. Für diesen Fall liefert die Rechnung keine neue Freigabe.

## N710 · Die Verteilung am leeren Start

Für jede der sechs Paarungen setzen wir K(P | M) = 1/6. Bei m = 37 geht die gesamte Masse auf den Stopp. Unter jeder der 36 unabhängigen Zeilen- und Spaltenumbenennungen g gilt K(gP | gM) = K(P | M). Denn g permutiert die sechs Ausgänge, und g(M + P) = gM + gP. [partner.py](partner.py) kontrolliert die Wirkung aller Umbenennungen. Bei M = 0 oder der Einsmatrix J bilden die sechs Paarungen einen einzigen Orbit. Dort erzwingt die Kovarianz bei sicherer Wahl eines vollständigen Dreiers die Gleichverteilung. Kein einzelnes P bleibt unter allen Umbenennungen fest. Eine Realisierung braucht weiterhin eine Zuordnung der Partner.

## N711 · Wie viel Koordination steckt in einem Dreier?

| Vorgabe für eine Runde | Vollständige Übereinstimmung |
|---|---:|
| Drei linke Zweige wählen unabhängig je einen gleichverteilten rechten Partner, der die Einladung akzeptiert | 6/27 = 2/9 |
| Beide Seiten ziehen unabhängig je eine vollständige Paarung in denselben Koordinaten | 6/36 = 1/6 |
| Beide Seiten verwenden dieselbe gemeinsame Paarung | 1 |

Im ersten Fall gibt es sechs injektive der 27 Vorschläge. Im zweiten müssen beide Paarlisten genau übereinstimmen. Die letzte Zeile setzt gemeinsame, korrekt adressierte Daten voraus. Selbst bei gleicher Einzelverteilung jedes Zweigs macht die Korrelation einen messbaren Unterschied. Physische Erzeugung, Zustellung, Bestätigung und Rückstellung sind in diesen Anteilen ausgeklammert.

## N712 · Ein Los oder 37 Lose

Nach M → M + P steigen alle sechs Zähler um eins. Ausgehend von null endet daher jede Folge gelungener Runden bei 111 Kontakten. Bei 37 frischen, unabhängigen gemeinsamen Ziehungen haben die 6³⁷ beschrifteten Folgen je das Gewicht 6⁻³⁷. Alternativ genügt eine einzige gemeinsame Ziehung. Nach der ersten Runde liefert M = mP für m > 0 die Paarung P zur Wiederholung. Unter den Symmetrien dieser Matrix ist sie gemäss N693 eindeutig. Die Shannon-Entropie der beschrifteten Folgen beträgt 37 log₂(6) beziehungsweise log₂(6) Bit. Diese Grössen lassen die physische Speicherung, Zufallsquelle und Steuerung offen. Eine auf jeder Seite unabhängig verwendete identische Ziffer ohne abgestimmte Anschlussordnung garantiert keine gemeinsame Paarung.

## N713 · Gewichte der Klassen

Für unabhängige gemeinsame Ziehungen beginne mit einer leeren Folge. Übertrage die Anzahl jeder Ausgangsklasse [M] für jedes P auf [M + P] und addiere bei gleichen Zielen. Wegen N710 ist die Zahl der Übergänge zu jeder Zielklasse unabhängig vom gewählten Repräsentanten. Division durch 6ᵐ ergibt die Wahrscheinlichkeit nach m Runden. Die 36 Folgen nach zwei Runden verteilen sich auf Wiederholung, relativen Tausch und relativen Dreierzyklus im Verhältnis 6 zu 18 zu 12. Bei drei Runden liefern genau 12 der 216 Folgen J. Nach einer beliebigen ersten Paarung bleiben zwei disjunkte Möglichkeiten und danach eine einzige Ergänzung. Die Wahrscheinlichkeit von J ist somit 1/18. Ab J sind alle sechs nächsten Ziehungen zulässig.

## N714 · Wie oft trifft die Zufallsfolge auf eine deterministische Blockade?

Die Gegenrechnung führt parallel eine zweite Zählung. Entferne bei dieser nach jeder Runde m von 1 bis 36 alle Folgen mit zwei gleichen Zeilen oder zwei gleichen Spalten. Nach N692 fehlt dort die nächste deterministische, unter allen Symmetrien der Matrix invariante Paarung. Der leere Start ist ausgenommen. Am Stopp wird keine Fortsetzung verlangt.

Die ungekürzte Rechnung umfasst dieselben 66 092 Klassen und 775 unmittelbar blockierten Klassen inklusive Start wie N697. [partner.json](partner.json) gibt in jeder Schicht die vollen und die verbliebenen Folgezahlen an. Eins minus deren Quotient am Stopp ergibt gerundet **90,9611 %** für mindestens einen solchen Besuch nach dem Start. Die stochastische Regel darf dort weiterziehen. Die einmal gezogene Wiederholung aus N712 trifft nie wieder auf diese Blockade. Die Prozentzahl gilt ausschliesslich für das Gesetz mit frischen gemeinsamen Ziehungen.

## N715 · Kann man die Ziehungen einfach durch Amplituden ersetzen?

Wir testen die Abbildung V|P⟩ = Σ_Q a(P,Q)|P + Q⟩ mit orthonormalen beschrifteten Matrixzuständen. Je zwei verschiedene erste Paarungen P und R haben genau ein gemeinsames Kind P + R. Die Vereinigung zweier verschiedener Paarungen auf drei Zweigen enthält neben etwaigen Doppelbelegungen nur einen alternierenden Zyklus. Seine beiden Färbungen vertauschen die Paarungen. Alle 15 Paare wurden nachgerechnet.

Das Skalarprodukt der Ausgaben ist daher das komplex Konjugierte von a(P,R) mal a(R,P). Bei gleich grossen normierten Amplituden hat es unabhängig von allen Phasen den Betrag **1/6**. Eine Isometrie müsste null liefern. Zu jedem Paar existiert eine Umbenennung, die P und R vertauscht. Bei kovarianten Beträgen müssen daher beide Kreuzamplituden verschwinden, wenn V eine Isometrie auf allen sechs Eingaben sein soll. Dann bleibt nur Wiederholung. Dieses Argument erfasst weder eine einzige fest präparierte Eingabe noch zusätzliche Zustände etwa für die Wegspeicherung. Zum erweiterten Zustandsraum siehe [Aharonov et al., Quantum Walks on Graphs](https://arxiv.org/abs/quant-ph/0012090).

## N716 · Zwei verschiedene Wege auf dem Raum der Klassen

Jetzt nehmen wir eine orthonormale Basis der Umbenennungsklassen als **neue Modellannahme**. Ein P trägt die Einsen an den Stellen (i,P(i)). Setze I als Identität, T = (23), S = (12), C = (123) und W = I + T. Im Folgenden bezeichnen eckige Klammern die Klassen.

- A = W + I und B = W + S haben als grössten Eintrag drei beziehungsweise zwei.
- X = [A + S] = [B + I] enthält zwei Einträge mit Wert drei.
- Y = [A + C] = [B + T] enthält einen Eintrag mit Wert drei.

Als Auslese im Rechenmodell wählen wir die Anzahl dieser Dreien. Ein physischer Leser dafür fehlt. Beide Wege führen in beide Klassen. Die maximalen Anzahlen gemeinsamer Zielklassen zweier verschiedener Eltern sind für m = 0, 1, 2, 3 der Reihe nach 0, 0, 1, 2. Bei weniger als zwei Eltern setzen wir den Wert null. Damit ist dies das erste solche Quadrat im untersuchten Klassengraphen. Die Frage, ob die Zwischenrunden physikalische Ereignisse oder nur Einfügungsschritte sind, bleibt entscheidend.

## N717 · Eine messbare Differenz im erweiterten Modell

Aus [W] präparieren wir ([A] + exp(iφ)[B])/√2 in Zustandsnotation. Eine zweite Abbildung führt [A] auf (X + Y)/√2 und [B] auf (X − Y)/√2. Die Spalten sind orthonormal. Der Code ergänzt beide Schritte auf allen Eingaben der Schichten mit 3, 5 und 9 Klassen durch weitere zulässige, orthogonale Bilder. Das sind zwei Isometrien zwischen verschieden grossen Räumen. Eine unitäre Gesamtdynamik auf einem festen Raum ist damit offen.

Für X folgt (1 + cos φ)/2, für Y der Rest. Bei den Phasen 0, π/2, π, 3π/2 erhält X die Werte 1, 1/2, 0, 1/2. Vollständige Dephasierung zwischen den Schritten erhält die Besetzungen und liefert viermal 1/2. Dasselbe liefert ein klassischer Prozess mit den gleichen Übergangsbetragsquadraten ohne zusätzliches Phasengedächtnis. Ein klassisches Wellenmodell mit Phase kann ebenfalls interferieren. Auch ein klassischer Rechner mit Zugriff auf φ könnte X mit genau dieser Wahrscheinlichkeit ziehen. Der Vergleich ist kein Nachweis von Quantennatur.

## N718 · Was diese Gegenprobe entscheidet

Orthogonale Restspuren der beiden Wege in einer unbeobachteten Umgebung beseitigen den Kreuzterm bei dieser Auslese. Eine symmetrische Mischung und eine kohärente Überlagerung können daher bei der Partnerablesung dieselben Resultate liefern. Nach [Sorkins Quantenmasstheorie](https://arxiv.org/abs/gr-qc/9401003) erfordert die Aufhebung zweier disjunkter Beiträge einen entsprechend negativen Interferenzterm. Eine deterministische Blockade legt diesen Term nicht fest. Auch die sechs Umbenennungen einer Paarung sind in der Klassenbasis nur ein Zustand. Zur mathematischen Zusatzarbeit bei kausalem Wachstum siehe [Surya und Zalel](https://arxiv.org/abs/2003.11311).

Damit genügt bereits ein klassisches gemeinsames Los für die bedingte Fortsetzung. Die Phasen, die gemeinsame Ziehung und die Auslese sind jeweils zusätzliche Eingaben. Für einen physikalischen Vergleich müssten sie aus der Dynamik folgen und ihre Rückwirkungen mitgeführt werden.

## N719 · Was wird vertauscht?

Wie in N698 betrachten wir zwei Stämme mit je 99 Orten, drei r-Zweige pro Seite und Ankerzeiten q = 1,7 und r = 1,8. Die erste vollständige Runde setzt drei unvergleichbare Kontakte X mit je zwei r-Eltern an. ABC steht für AA, BB, CC und CBA für AC, BB, CA. Alle sechs Zuordnungen erfüllen die Zählerregel beim Start. Wir halten die Zeiten der alten Orte für jeden Vergleich fest. Verschiebungen a und b betreffen nur die beiden r-Zeiten eines Paars. Im gestörten Aufbau berechnen wir auch die alten freien Gewichte neu. Die Präparation dieser Verschiebungen ist extern.

## N720 · Wirkung eines Kontakts

Die vier Intervallschichten einer Seite tragen ein r, ein q, zwei ℓ und zwei v mit den Koeffizienten 1, −9, 16, −8 je Ort. Für die Kontaktzeit t ergeben sich mit den Zeitintervallen aus [kern.py](kern.py)

    B(t,a) = (t−r−a)² − 9(t−q)² + 32(t−ℓ)² − 16(t−v)²
    M = A + B(t,a) + B(t,b),   A = 137/2
    S(t,w) = 1024(w−1/8)² − w[19 + z(M−A)]/2,   z = 1062/137.

Bei L = 280576/531 gilt zL = 4096. Die Gewichtsgleichung liefert w = M/L und damit F = 16 − cM², c = 1024/L². M bezeichnet hier den Spaltenkoeffizienten. Die alten Beiträge zur Wirkung sind bei jedem Vergleich der Zuordnungen identisch. Die drei neuen Spalten addieren sich, da keine der anderen neuen Spalten zu ihrer Vergangenheit gehört.

## N721 · Sechs gleiche Wirkungen

Für a = b = 0 verschwindet die Zeitableitung bei T = (r−9q+32ℓ−16v)/8 ≈ 2,670704591. Dort gilt M₀ ≈ 43,187631877 und w₀ ≈ 0,081734120. Jede Runde fügt genau 3(16−cM₀²) ≈ 27,4776071735 hinzu. Die Gesamtwirkung beträgt rund −932,248229748. Gleichheit folgt bereits aus der Summe. Bei einer Störung ausschliesslich links bleibt die Summe ebenfalls gleich, weil jede linke Spalte unabhängig vom rechten Namen genau einmal vorkommt.

## N722 · Welche Stationarität liegt vor?

Bei festgehaltenen Eltern und positivem Gewicht ist die stationäre Zeit t* = T + (a+b)/16. Die Hesse-Matrix von S in den Variablen (t,w) ist dort diagonal mit Einträgen −16zw und 2048. Der gemischte Eintrag verschwindet wegen ∂M/∂t = 0. Im symmetrischen Fall ist der erste Eintrag rund −10,13741731. [wirkung.py](wirkung.py) prüft beide Achsen zusätzlich durch Änderungen um ±0,0001 in der ursprünglichen Wirkung. Die stationäre Stelle ist ein Sattel. Ob ein zeitlicher Prozess zu ihr zurückkehrt, hängt von seiner Bewegungsgleichung ab.

## N723 · Zwei Randbedingungen für dieselben Störungen

Wir vergleichen den festgehaltenen Kontaktzeitpunkt T mit der jeweils stationären Zeit t*. Für die Zwischenrechnung schreiben wir t = T + h(a+b)/16, η = h(2−h), D = T−r. Hier ist h ein Vergleichsparameter zwischen 0 und 1, unabhängig vom gleichnamigen Ort des Stamms. Durch quadratische Ergänzung folgt

    Mₕ = M₀ − 2D(a+b) + a²+b² − η(a+b)²/16.
    Fₕ = 16 − cMₕ².

Bei h = 0 halten wir t fest und lösen nur das Gewicht. Bei h = 1 lösen wir beide Gleichungen. Zwischenwerte beschreiben einen mathematischen Vergleich ohne angenommene zeitliche Relaxation.

## N724 · Vorzeichen des Tauschs

Für a₁ < a₂ und b₁ < b₂ ist die Wirkung der gleich geordneten Paare abzüglich jener der gekreuzten Paare das Doppelintegral von ∂²Fₕ/∂a∂b über das zugehörige Rechteck. Seine Integranden ergeben sich aus

    Mₐ = −2D + 2a − η(a+b)/8,    Mᵦ = −2D + 2b − η(a+b)/8,
    ∂²Fₕ/∂a∂b = −c(2MₐMᵦ − ηMₕ/4).

Auf dem ganzen Quadrat |a|, |b| ≤ 0,001 liegt diese Ableitung bei h = 0 zwischen −0,02230 und −0,02219, bei h = 1 zwischen 0,01729 und 0,01742. Die Grenzen folgen aus Intervallrechnung mit Rundung nach aussen. Sind die drei Abweichungen auf beiden Seiten streng aufsteigend, kann man jede falsch geordnete Nachbarschaft durch Tausch verbessern. Bei festem T besitzt ABC die kleinste Wirkung, bei stationären Zeiten CBA. Die jeweils andere Zuordnung hat die grösste Wirkung.

## N725 · Gegenprobe an vollständigen Ordnungen

Auf beiden Seiten verwenden wir in der Reihenfolge A, B, C die Verschiebungen (−δ, 0, δ). Die Tabelle zeigt S(ABC) − S(CBA) gerundet.

| δ | T fest | t* je Kontakt |
|---|---:|---:|
| 0,001 | −8,897738 × 10⁻⁸ | +6,941977 × 10⁻⁸ |
| 0,0001 | −8,897738 × 10⁻¹⁰ | +6,941977 × 10⁻¹⁰ |

Für diese vier Versuche und zwei Kontrollen berechnet [wirkung.py](wirkung.py) alle sechs Zuordnungen zusätzlich durch Zählen der Zwischenorte in der jeweiligen vollständigen Ordnung mit 201 Orten. Bei festen Zeiten sind im kleinsten Fall ABC nur die Zeitgleichung des mittleren Kontakts und alle drei Gewichtsgleichungen erfüllt. Bei h = 1 erfüllen alle sechs Zuordnungen sämtliche neuen Gleichungen. Die Intervalle der Vollrechnung bestätigen die beiden extremen Zuordnungen. Eine weitere Gegenrechnung nutzt u = δ² und für h = 0 oder 1 die ausmultiplizierte Differenz −cu[32D² − hM₀ − 15hu/8]. Mit den gerundeten Mitten aus der Ausgabe weicht sie um weniger als 10⁻¹⁷ von den vier angegebenen Differenzmitten ab. Die [Ergebnisdatei](wirkung.json) gibt zusätzlich die engeren Differenzen über die drei neuen Spalten an.

## N726 · Wie robust ist das Vorzeichen?

Das Tauschrechteck der äusseren Zweige hat Fläche 4δ². Damit verschwindet der Unterschied quadratisch, obwohl die Rangfolge bei festem h = 0 oder 1 unter kleinen, ordnungserhaltenden Verschiebungen erhalten bleibt. Im Zentrum a = b = 0 wechselt die gemischte Ableitung das Vorzeichen bei η = 32D²/M₀, also für 0,33 < h < 0,35. Auf dem ganzen Störquadrat ist sie bei h = 0,30 negativ und bei h = 0,40 positiv. Die Rechnung lokalisiert keinen universellen Umschlagspunkt für beliebige Störungen.

## N727 · Reagieren die alten Orte?

Jeder r-Elternort erhält in der Reaktionsnorm des Referenzkerns den Zusatz M(t−r−a) beziehungsweise M(t−r−b). Beide sind positiv. Im ungestörten Fall erhält jeder genau denselben Zusatz von rund 37,60366933. Die sechs r-Reaktionen unterscheiden dort die Zuordnungen nicht. Die Vollrechnung prüft die Änderung an allen Eltern, die Bilanz der Reaktionen, die bisherigen Zielbedingungen und die Lastgrenze von 25 000 in allen 36 Ordnungen. Das Bestehen der Lastgrenze bei gehaltenen Zeiten erlaubt keine Aussage über freie Gesamtstationarität.

## N728 · Kann die Wirkung selbst auswählen?

Bei jeder der 36 unabhängigen Umbenennungen beider Seiten werden die Zeiten und die Paarung gemeinsam übertragen. Alle 1 296 Vergleiche der Zusatzwirkung stimmen innerhalb der Intervallgrenzen überein. Eine Änderung der Zuordnung bei festgehaltenen unterschiedlichen Daten ist dagegen ein anderer Versuch. Es gibt keine strikte Rangfolge aller sechs Werte. Bei gleichen Listen liefern etwa die zueinander inversen Zuordnungen BCA und CAB dieselbe Wirkung. Die eindeutigen Extremwerte aus N724 setzen unterscheidbare Eingaben auf beiden Seiten und eine gewählte Randbedingung voraus. Selbst dann wäre die Auswahl des kleinsten Werts eine weitere Regel. Die Gleichungen für t und w liefern weder diese Regel noch eine Wahrscheinlichkeit oder ein Verfahren zur Herstellung des ersten Kontakts. Der autonome Start bleibt offen.

## N729 · Welche Teile lassen sich wirklich verbinden?

Eine vollständige Dreierannahme aus N709 verlangt das Gelingen aller drei Kontakte. Der Empfänger aus N699 liefert einmalig einen Hinweis auf die Arbeit eines vorbereiteten BB-Moduls. Er liefert keine drei unabhängigen Quittungen und kann nicht erneut starten. Bei einer Teilannahme stimmen die gemeldeten Paarungen und die tatsächlich belegten Zweige möglicherweise nicht mehr überein. Daher stoppen wir den geschlossenen physikalischen Versuch vor Ausführung. Die folgenden Rechnungen prüfen ein engeres Protokoll mit idealisierten Nachrichten sowie die Bedingungen für einen kohärenten Ersatz.

## N730 · Erneute Freigabe im idealen Protokoll

Ein gemeinsamer Verwalter speichert die sechs bestätigten Zähler s. Anfangs sind sie null. Er wählt links und rechts je einen minimalen Zweig unter 37 gleichverteilt und unabhängig. Ein einziger Auftrag bleibt offen. Der tatsächliche Ausgang ist entweder Annahme mit beiden Zählererhöhungen oder bestätigter Ausfall ohne Änderung. Ein korrekt zugeordnetes Abschlusssignal übermittelt genau diesen Ausgang. Bei Erfolg übernimmt der Verwalter die beiden Erhöhungen. Bei Ausfall probiert er dieselbe Verbindung erneut. Bleibt die Bestätigung aus, wartet er. Nach der 111. bestätigten Annahme endet die Folge.

Unter diesen Voraussetzungen sind beide Zustände vor jeder erneuten Freigabe gleich. Das gilt zu Beginn und bleibt bei jeder empfangenen Antwort erhalten. Während des Wartens kann die Anlage bereits einen Kontakt mehr haben. Schon ein verlorenes Ja mit irrtümlicher Freigabe ist gefährlich. Nach dem ersten tatsächlichen AA wäre AA aus Sicht des leeren Speichers noch erlaubt, für die Anlage bereits gesperrt. Ein abgelaufenes Zeitlimit allein genügt nicht.

## N731 · Vollständige Kontrolle der Zwischenschritte

[folge.py](folge.py) durchläuft alle 112 Ebenen vom leeren Zustand bis 111. Auf eine volle Runde folgen neun mögliche Profile nach einem Kontakt und neun nach zwei Kontakten. Jedes Profil einer Ebene hat hier dasselbe Gewicht. Insgesamt ergeben sich 704 Profile und 37(9 + 9·4 + 9) = **1 998** zulässige Kombinationen aus Profil und Einzelauftrag. Für jede Kombination prüfen wir beide Ausgänge jeweils mit und ohne zugehörige Bestätigung. Die 7 992 lokalen Prüfungen betreffen den Abgleich und die Sperre. Ein Kanal, der eine falsche Bestätigung schickt, verletzt die Voraussetzungen.

Bei Erfolg gibt es pro Runde 9·4·1 = 36 gleichwahrscheinliche Reihenfolgen. Jede der sechs vollständigen Paarungen tritt in sechs Reihenfolgen auf. Das ergibt wieder die Rundenverteilung aus N710. Die Koordination steckt hier im gemeinsamen Speicher und in der Serialisierung. Die Reihenfolge dient der Steuerung. Die unvergleichbaren X in der Referenz erhalten dadurch keine neue kausale Ordnung.

## N732 · Was kostet ein verlorener Abschluss?

Setze in einer ausdrücklich synthetischen Kontrolle die konstante Erfolgswahrscheinlichkeit p > 0 für jeden Versuch und die Verlustwahrscheinlichkeit q für jede Quittung. Beide Ereignisse und alle Versuche seien unabhängig. Eine zugestellte Nachricht komme nach endlicher Zeit an. Bedingt auf einen anstehenden Kontakt gilt für seine bestätigte Fertigstellung

    r = (1−q) p + (1−q)(1−p) r,      r = p(1−q) / [p + q − pq].

Die Wahrscheinlichkeit aller 111 Bestätigungen einschliesslich der letzten ist r¹¹¹. Ohne Verlust beträgt sie eins, bei q = 0,01 und p = 1 rund 32,77 %, bei q = 0,01 und p = 1/2 rund 10,86 %. Bei p = 1/2 ohne Verlust sind 222 Versuche im Mittel nötig. Weder p noch q sind Messwerte. Die Wiederholungen betreffen ausdrücklich bestätigte Ausfälle. Die Verlustregel verbietet jeden blinden Neustart.

## N733 · Was muss ein exakter Speicher behalten?

Separat vom Erzeuger fragen wir wie in [N619–N626](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/5945133a3618594f5fc466a2c9f74e136b40190b/research/rax_cqg/dust_collapse/x6_scale_n619_n658_v1_0/pruefung/Herleitung.md) nach einem Prüfer für beliebige Folgen von Angeboten. Er hat feste Zweigbezeichnungen und keine externe Rundenuhr. Er antwortet Ja oder Nein, bei Ja wird gebucht. Aus den 33 nichtleeren möglichen Paarlisten ohne Zweigwiederholung berechnet der Code für jeden Zustand den Vektor aus Antwort und bisheriger Klasse des Nachfolgers. Der Startvergleich bei Tiefe null unterscheidet nichts. Nach d Fragen, 1 ≤ d ≤ 37, hat die Verfeinerung **1 + 19d** Klassen. Bei ausschliesslichen Einzelangeboten trennen sich alle 704 erstmals bei Tiefe 109.

Auch analytisch gibt es 19 aktive Maskenpaare. Bei gleicher Maske und m ganzen Runden kann man den Stopp frühestens nach 37−m Fragen erreichen, indem man jeweils die verbliebene Runde abschliesst. Erst die nächste Frage unterscheidet den Stopp von einer noch möglichen Fortsetzung. Pro Maske gibt es daher min(d,37) Klassen und dazu den Stopp. Bei Einzelangeboten und k bereits benutzten Zweigen pro Seite in der aktuellen Runde trennen sich zwei gleiche Masken mit m < m′ nach spätestens 3(37−m′)−k+1 passenden Angeboten. Für m = 0, m′ = 1 und k = 0 bleibt bis zur 108. Antwort alles gleich.

Ein exakter Quantenprüfer ohne weitere zustandsabhängige Ressourcen braucht ebenfalls mindestens 704 Dimensionen, also bei binären Quantenregistern mindestens zehn Qubits. Für jedes Paar gibt es eine feste trennende Fragenfolge. Diese Folge samt Auslese ist eine Messung, die beide Speicherpräparationen fehlerfrei trennt. Der Ja-Effekt hat auf den beiden Trägern die Eigenwerte 1 bzw. 0, sie sind orthogonal. Das gilt paarweise. Die Aussage betrifft das gesamte zugängliche Gedächtnis bei fehlerfreier Antwort. Sie begrenzt weder approximative Verfahren noch allein die Grösse eines Lesers mit weiterer zugänglicher Umgebung.

## N734 · Kann Verschränkung eine fehlende Nachricht ersetzen?

Seien B und Z Kontaktmodul und Leser in einem gemeinsamen Anfangszustand ρ. Die unbeobachtete lokale Operation am B-Modul für eine frei gewählte Einstellung e habe Operatoren Kₖ mit Σ Kₖ†Kₖ = I. Für jeden Leseeffekt E an Z ergibt sich

    Σₖ tr[(Kₖ†Kₖ ⊗ E)ρ] = tr[(I ⊗ E)ρ].

Ohne Einflusskanal bleibt die lokale Antwortverteilung gleich. Bei gleichen Chancen der beiden Einstellungen ist die beste Trefferquote 1/2. Das betrifft eine kontrollierte Änderung am entfernten Modul bei gleicher Präparation. Früher gemeinsam erzeugte Korrelationen oder konditionierte Teilensembles sind andere Fälle. Für die 36 mehrdeutigen B-Sichten aus N707 verursacht jede gleiche Antwortverteilung mit Ja-Anteil u mindestens 6(1−u)+5u ≥ 5 erwartete Fehler je Sicht bei gleicher Zählung der Profile.

[MERA](https://arxiv.org/abs/quant-ph/0610099) stellt bestimmte Vielteilchenzustände dar. [Prozesstensoren](https://arxiv.org/abs/1512.00589) beschreiben Mehrzeitkorrelationen unter Eingriffen. [Prozessmatrizen](https://arxiv.org/abs/1105.4464) erlauben allgemeinere Annahmen zur Kausalordnung. Ein solcher Wechsel müsste den X6-Vertrag erweitern. Keines dieser Werkzeuge erzeugt unter obiger Annahme einen lokalen Zugriff auf e. Siehe auch [Beckman et al.](https://arxiv.org/abs/quant-ph/0102043).

## N735 · Was meldet ein dunkler Detektor?

[Kontextualität](https://arxiv.org/abs/quant-ph/0406166) beschränkt nichtkontextuelle Modelle. Sie liefert keinen Anschluss an BB. Eine [schwache Messung](https://doi.org/10.1103/PhysRevLett.60.1351) mit geringer Kopplung und die [interaktionsfreie Abfrage](https://arxiv.org/abs/hep-th/9305002) sind verschiedene Versuche. Für ein ideales balanciertes Einteilcheninterferometer trage ein Arm die komplexe Durchlassamplitude t mit |t| ≤ 1. Bei passender Strahlteilerkonvention erhält man am dunklen und hellen Port die Amplituden (1−t)/2 und (1+t)/2. Der Rest ist Verlust.

| Arm | Dunkel | Hell | Verlust |
|---|---:|---:|---:|
| Offen, t = 1 | 0 | 1 | 0 |
| Vollständig absorbierend, t = 0 | 1/4 | 1/4 | 1/2 |
| Reiner Phasenfehler, t = exp(iπ/3) | 1/4 | 3/4 | 0 |

Ein dunkler Klick kann im kalibrierten Zweifallversuch einen Absorber ohne Absorption bei diesem Klick anzeigen. Der gleiche Dunkelanteil entsteht bei einem Phasenfehler. Ein ausgefallener Kontakt kann je nach Realisierung sogar dem offenen Arm entsprechen. BB müsste selbst eine rechtzeitige Spur in t erzeugen. Für einen fairen Versuch braucht es eine direkt gemessene Spur sowie eine dephasierte Kontrolle bei gleicher Präparation und gleichem Verlustbudget. Energieaufwand, Rückwirkung und Hardware sind hier ungemessen. Ein [Zeno-Protokoll](https://arxiv.org/abs/quant-ph/9909083) ändert den Versuchsaufbau.

## N736 · Kann die X6-Wirkung das fehlende Vorzeichen liefern?

Im Quadrat aus N716 bezeichne K die vier Übergangsamplituden von A, B nach X, Y. Überprüfe die besonders einfache Hypothese: Die Phase jeder Kante ist die Differenz einer reellen Zustandsfunktion θ, etwa einer eindeutig festgelegten Wirkung dividiert durch eine Wirkungsskala. Die Beträge r seien positiv. Dann gilt

    Kᵥᵤ = rᵥᵤ exp(i(θᵥ−θᵤ)),
    K_XA K_YB conj(K_XB K_YA) = r_XA r_YB r_XB r_YA > 0.

Die Phasen kürzen sich vollständig. Für zwei orthogonale Spalten mit genau diesen beiden gemeinsamen Ausgängen müssen die beiden Beiträge zum Skalarprodukt entgegengesetzt sein. Das Produkt muss dann negativ reell sein. Bei vier Beträgen 1/√2 liefert die Differenzregel +1/4 und den Betrag 1 für das Skalarprodukt, N717 dagegen −1/4 und null. [folge.py](folge.py) kontrolliert beide Fälle mit je 256 Belegungen der vier Eckphasen durch vierte Einheitswurzeln. Die Identität gilt für beliebige Phasen.

Das ist eine Einschränkung für reine Endpunktdifferenzen auf dieser Basis. Eine allgemein pfadabhängige Wirkung, zusätzliche Freiheitsgrade, andere innere Produkte oder weitere gemeinsame Ausgänge liegen ausserhalb des Beweises. Insbesondere ist damit kein allgemeines Pfadintegral widerlegt. Die unterschiedliche Zuordnung eines Zwischenzustands kann auch blosse Einfügungsreihenfolge sein. Beim Ausgang X addieren wir zu W einmal I und einmal S in vertauschter Reihenfolge. Auch Y ist betroffen. Die Vertauschung der Zeilen 2 und 3 lässt W erhalten, tauscht I mit T und bildet C auf S ab. Die Ergänzungen (I,C) und (S,T) stimmen damit bis auf Umbenennung und Reihenfolge überein. An beiden Ausgängen können wir ohne physikalische Rundenmarken dieselbe unmarkierte Ordnung doppelt zählen. Unverwechselbare Rundenmarken wären zusätzliche Struktur und könnten ihrerseits eine Wegspur hinterlassen.

## N737 · Was bleibt von der Interferenzhypothese?

Für disjunkte Ereignisse E und F eines Historienraums mit hermiteschem Dekohärenzfunktional D und μ(E)=D(E,E) folgt durch Biadditivität

    μ(E ∪ F) = μ(E) + μ(F) + 2 Re D(E,F).

Der Stopp einer klassischen Auswahlregel erzwingt weder μ(E)=0 noch einen negativen Kreuzterm. Schon ein diagonales D mit gewöhnlichen Wahrscheinlichkeiten liefert einen Gegenfall. Für QMT wären ein physisch begründeter Historienraum, ein normiertes, positives und konsistentes Funktional, die Vergröberung und eine Ausleseregel anzugeben. Nichtkommutative Geometrie ist ein anderes mathematisches Programm. Die Zählmatrix allein spezifiziert weder eine Observablenalgebra noch deren Dynamik.

Eine überprüfbare Alternative muss für dieselbe zugängliche Auslese vorab unterschiedliche Werte vorhersagen. Beim konstruierten Quadrat wäre das die Zahl der Dreien im Ausgang. Bei gleicher verfügbarer Phase kann aber bereits eine klassische Welle denselben Kontrast zeigen. Nur eine Ableitung der Phasen, Ressourcen und Rückwirkung aus dem Kandidatenmodell könnte hier einen spezifischen X6-Test begründen.

## N738 · Entscheidung

Das ideale Protokoll erreicht den Stopp bei gelingenden Bestätigungen. Es setzt Speicher, Ansteuerung, Zufallsquelle und Rückkanal voraus. Die Einzelmechanik bilanziert ihre Bewegung, erklärt weder den gesamten Rückweg im Kausalset noch das erneute Laden bei erhaltener Paarung. In der symmetrischen Wirkung fehlt ein Auswahlmechanismus. Die interferierende Konstruktion setzt ein zusätzliches Vorzeichen voraus, das reine Wirkungsdifferenzen nicht liefern.

Damit bleibt der geschlossene X6-Lauf **NOT_RUN**. Eine Fortsetzung mit einem weiteren vorgegebenen Steuersignal würde dieselbe offene Annahme wiederholen. Entscheidendes Prüfkriterium ist ein aus der Dynamik erzeugter, wiederverwendbarer und zugänglicher Unterschied bei gleichen externen Startdaten. [Entscheidung, Grenzen und Abbruch](Entscheidung.md) · [Reproduktion](README.md)
