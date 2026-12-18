# Herleitung der Materialmarke an Ereignis 16

## 1. Welche Frage wird entschieden?

Es gibt drei verschiedene Anforderungen. Eine ankommende Marke darf am Knoten weder verloren gehen noch dupliziert werden. Die Verteilung auf ausgehende Kanten muss aus einer Regel folgen. Für eine nur vorwärts bestimmte Markierung muss die Regel zudem ohne spätere Randdaten auskommen. Die vorliegende Rechnung trennt diese Anforderungen.

Grundlage sind die veröffentlichten V25−- und V26−-Präparationen aus #547 und #548, je bei W = 2042 und 2054. Der Fall V25− bei 2042 ist der Leitfall. Das Programm gleicht sein gesamtes Ausgangszentrum und das Federpaar mit dem hinterlegten Datensatz ab. Alle Mengen und Zeiten sind Modellwerte. Die Kontrollen sind interne Vergleiche an bekannten Präparationen.

## 2. Was sich aus den bisherigen Gleichungen ableiten lässt

**Zeitstrom.** Mit Jᵢⱼ = Cᵢⱼ wⱼ(tⱼ−tᵢ) gilt bei positiver Besetzung und geordneten Zeiten auf der reduzierten Gabel

    J₂,₁₆ = −9 w₁₆ (t₁₆−t₂) < 0
    J₁₆,₁₈ = (1−10⁻¹¹) w₁₈ (t₁₈−t₁₆) > 0
    J₁₆,₁₉ = w₁₉ (t₁₉−t₁₆) > 0.

Ein nichtnegativer Teilstrom aus Anteilen dieser drei gerichteten Terme kann die Gleichung Eingang = Ausgang nur mit null erfüllen. Das gilt auch bei gemeinsamer Vorzeichenumkehr. Auf dem vollen Weg 2→15→16 ist der erste Term wegen w₁₅ = 0 null. Andere Quellen wie 1→16 oder zusätzliche Reaktionskanäle sind durch diesen Test nicht ausgeschlossen. Der vollständige stationäre Gradient an 16 enthält weitere Terme.

Für die 252 Referenzzentren aus #547 benutzen wir die dortigen Radien und bei den zwei Federlasten zusätzlich die dort bestätigte Verschiebungshülle von 10⁻⁵. Das deckt auch die 13 104 Federkonfigurationen ab. Der Betrag des Eingangs übersteigt die Summe der beiden Ausgangsbeträge um mehr als 0,89972 und um einen Faktor grösser als 44,78. Auch w₁₆−w₁₈−w₁₉ bleibt grösser als 0,03084. Die unveränderten Beträge und die Knotengewichte bilden auf dieser Gabel jeweils keine erhaltene Menge. Ein eigener Teilstrom unter Kapazitätsschranken wäre eine andere Regel.

**Weltlinienstrom.** Die in Wirkung.json archivierte Regel optimiert einen separaten nichtnegativen Strom q auf den direkten Links des abgeschlossenen Ordnungsintervalls [0,10]. Die Quelle 0 ist minimal, die Senke 10 das maximale Ereignis mit der grössten strikten Vergangenheit. Kein Material fliesst über die übrige Grenze des Intervalls. Die Modellwirkung minimiert −Σ qₑ τₑ bei vorgegebener Gesamtmenge M. Ursprünglich gilt τₑ = 1. Der Betrag M ist eine Kontrolle. Er ist keine gemessene Gravitationsmasse.

Jeder zulässige Strom ist eine nichtnegative Summe von Wegen. Man folgt einem positiven Ausgang bis zur Senke, zieht die kleinste Wegmenge ab und wiederholt dies bis zur Erschöpfung. Wegen der azyklischen Ordnung bleibt kein Kreisstrom. Auf beiden Ordnungen gibt es 13 Wege und 33 benutzbare Links im Korridor. Zwei Wege über 4 oder 5 haben jeweils elf Links. Die Wege über 16 haben je neun. Im linearen Optimum ist der Durchsatz an 16 deshalb null.

**Scharfe Störgrenze.** Bei den verglichenen Wegen sind fünf Links gemeinsam. Bleibt jede Linkdauer in [1−ε,1+ε], beträgt der Vorsprung eines langen Wegs vor einem Weg über 16 mindestens 6(1−ε)−4(1+ε). Bis ausschliesslich ε = 1/5 kann 16 nicht optimal werden. Die Schranke ist scharf. netz.py verlängert alle Links eines gewählten Wegs durch 16 um ε, verkürzt alle anderen um ε und prüft den Gleichstand gegen sämtliche Wege. In der nach Entfernen der Nullorte neu gebildeten Ordnung ergibt sich analog 1/3. Für jedes zusätzliche Potential h ergibt die Summe von hⱼ−hᵢ auf einem Weg genau h₁₀−h₀. Diese Randänderung trennt die Wege nicht.

Die Schranke gilt auch bei rückwirkenden Feldern, sofern für jedes festgehaltene Feld die Transportwahl linear und frei bleibt und die Dauerschranke gilt. Die Prüfung in raum.py löst zusätzlich den linearen Fall mit der Feldkopplung aus Abschnitt 3 bei g = 2⁻³⁸. Die beiden langen Wege teilen sich die Menge dort zu gleichen Teilen als symmetrischer Zeuge. Der Austausch 4↔5 lässt sämtliche Koeffizienten und diese Präparation invariant. Das geprüfte Zentrum und seine Box sind ebenfalls invariant, daher gilt Gleichheit der beiden Dauern an der lokal eindeutigen Feldlösung. Der Vorsprung vor jedem anderen Weg ist grösser als 0,99. Diese Wahl ist kein Beweis der Eindeutigkeit des linearen Transports.

## 3. Wann überhaupt Material bis 16 kommt

Wir führen versuchsweise eine quadratische Strafe für die Konzentration des Stroms ein. Sie ändert das Materialmodell. Das ursprüngliche lineare Gesetz für druckfreien Transport liefert diesen Term nicht. X bezeichnet alle X6-Variablen mitsamt den Federn aus #547. Auf einem direkten Link e = (i,j) setzen wir

    fₑ(X) = wⱼ (tⱼ−tᵢ)²/2
    S₁ = S_X6(X) + Σₑ [γ qₑ²/2 − qₑ(1+g fₑ(X))].

f übernimmt die Zeit- und Gewichtsabhängigkeit eines Feldterms. Die neue Stromkopplung verwendet keinen signierten Schichtkoeffizienten. q ist eine eigene auf dem Link integrierte Menge. Sie darf auf dem Weg über 15 fliessen, obwohl das X6-Knotengewicht w₁₅ null bleibt. Die Benutzung eines solchen Ortes ist eine wesentliche Annahme der Weltlinienregel. Ein Verbot sämtlicher Nullorte auf direkten Links sperrt den Zulauf über 2.

Sei Bₚ die 33×13-Matrix der Weginzidenz mit Spalten in der Reihenfolge von daten/Netz.json. Dann ist q = Bₚ y, y ≥ 0 und Σ y = M. Exakte Elimination zeigt Rang 13. Bei g = 0 und γ > 0 hat der Transport ein eindeutiges Minimum. Für γ = 1, Weglängen D und G = Bₚᵀ Bₚ lauten die Bedingungen auf dem aktiven Indexsatz I

    Gᵢ y − Dᵢ + ν = 0    für i in I
    Gᵢ y − Dᵢ + ν ≥ 0    für die restlichen i mit yᵢ = 0.

Mit der Summengleichung ist die Lösung auf jedem aktiven Satz affin in M. netz.py bestimmt die vollständigen Zulässigkeitsintervalle durch Vorzeichenprüfung aller 13 Einträge bzw. Restgradienten. Die neun Intervalle schliessen lückenlos aneinander an und reichen bis unendlich. Für beliebiges γ > 0 gilt die Skalierung u = γM, zunächst für die Wegmengen γy lösen und danach durch γ teilen.

    γ F = 0                  für 0 ≤ u ≤ 3/7
    γ F = (7u−3)/13          für 3/7 ≤ u ≤ 19/27
    γ F = (151u−63)/292      für 19/27 ≤ u ≤ 1065/1037.

F ist der Strom durch 16. Oberhalb 3/7 bleibt er im ungekoppelten quadratischen Modell positiv. 3/7 ist keine Schwelle der bereits gekoppelten Gleichungen. M = 3/4 und γ = 1 sind bewusst innerhalb des positiven Bereichs gewählt. Vor Feldkopplung und ohne Leser ist F = 201/1168. Das Minimum öffnet den Durchgang ohne erzwungene Mindestmenge an 16. Diese Menge wird später auf ausreichende Kapazität für eine präparierte Marke geprüft.

## 4. Lokale Erhaltung und fehlende Eindeutigkeit

Nur Weg 6 und Weg 7 durchlaufen 16. Sie teilen die Sequenz 0→1→2→15→16, verlaufen dann über 18 bzw. 19 nach 7 und gemeinsam über 8 und 9 nach 10. Die Wegnummern beginnen mit null. Bezeichne die Wegmengen mit A = y₆ und B = y₇. Die einzige Eingangskante von 16 trägt F = A+B. Am Anfang präparieren wir eine teilbare markierte Menge a = 1/16 auf dem benannten Zulauf. Die Zugehörigkeit dieses Zulaufs zur Aussenfläche ist offen.

Mit dem unbekannten Anteil z über 18 ist der markierte Strom m genau a z auf Weg 6 plus a(1−z) auf Weg 7. Alle übrigen Wege tragen keine Marke. An 16 folgt

    m₁₅,₁₆ = a = a z + a(1−z) = m₁₆,₁₈ + m₁₆,₁₉.

Dies ist die Parametrisierung sämtlicher erhaltender Aufteilungen auf diesen beiden Wegen. Sie folgt aus dem Verbot lokaler Erzeugung oder Speicherung der Marke und aus der gewählten Präparation. Die Existenz des markierten Zulaufs selbst wurde als Eingabe festgelegt. Die Gleichung gilt an jedem inneren Ort in Form von Eingang = Ausgang. Auch der Rest q−m ist erhalten. Die direkte Wegprüfung zählt pro Ordnung 396 vergangenheitsabgeschlossene Teilmengen des Korridors mit 0 darin und 10 ausserhalb. Jeder der 13 Wege überschreitet jeden solchen Schnitt genau einmal. Für alle zulässigen z betragen die Flüsse auf jedem Schnitt M, a und M−a.

Bei A,B > 0 und 0 < a < F ist der mögliche markierte Betrag über 18 das Intervall [max(0,a−B),min(a,A)]. Dessen Breite ist min(A,B,a,F−a). In sämtlichen gekoppelten Gabelproben liegen beide Äste über a. Die volle Spanne 0 ≤ z ≤ 1 wäre somit zulässig. Jede Wirkung, die nur X und den Gesamtstrom sieht, bleibt bei diesem Tausch mitsamt ihren Feldableitungen unverändert. Das ist ein exaktes Hindernis auch bei vollständiger stationärer Rückwirkung.

## 5. Eine zusätzliche Mischregel und ein reagierender Leser

Als Materialannahme verlangen wir bei ungestörter Durchmischung denselben markierten Anteil an beiden Ausgängen. Aus a z/A = a(1−z)/B folgt Fz = A. Um einen endlichen Widerstand gegen Abweichungen zu modellieren, verwenden wir die quadratische Strafe r²/2 mit r = Fz−A. Ihre Stärke ist in den untersuchten Modelleinheiten eins. Diese Wahl ist nicht durch die Grundgleichungen festgelegt.

Bei 18 treffen zwei direkte Links von Nullorten ein, bei 19 keiner. Mit den Zahlen k₁₈ = 2 und k₁₉ = 0 liefert die mit der Marke gewichtete Anzeige aus #548 in normierter Form (k₁₈ m₁₆,₁₈ + k₁₉ m₁₆,₁₉)/(2a) = z. Für den Modellversuch nehmen wir an, dass die beiden Meldungen mit der Marke bei 7 eintreffen. 17 und 20 sind mit 16 unvergleichbar. Ihre Information darf nicht als bekannte Eigenschaft der Zukunft bei 16 eingesetzt werden.

Sei s die Einstellung des Lesers, h sein vorzeichenbehafteter Zeiger und η seine Stärke. Die vollständige stationäre Ergänzung lautet

    S = S₁ + r²/2 + η [h²/2 − h(z−s)] + λ(t₁₀−t₇).

Für η > 0 folgt h = z−s. Wir eliminieren h exakt, einschliesslich seines Beitrags −η(z−s)²/2. Bei s = 0 ist |h| der Anteil über 18, bei s = 1 derjenige über 19. Für η = 0 entfällt das Gerät. Die Kopplung ist eine bewusste Modellwahl für einen Leser mit Reaktion. Ein anderer mechanischer Aufbau kann anders reagieren.

Die Gleichung für z und die Beiträge zu den Weggradienten 6 und 7 lauten

    F r = η(z−s),    ∂A S_mix = (z−1)r,    ∂B S_mix = z r.

Hier bezeichnen die letzten beiden Ableitungen die Mengen A und B. Im geprüften aktiven Bereich sind die Wege 0, 1, 2, 3, 5, 6, 7 belegt. Kein anderer belegter Weg nutzt die beiden Gabeläste. Subtraktion der Weggleichungen ergibt für Δf = Σ₆ fₑ − Σ₇ fₑ

    2(A−B) − g Δf − r = 0
    (4F²−5η)(z−1/2) = g F Δf + 5η(1/2−s).

Bei jedem Prüffall wird diese letzte Identität unabhängig kontrolliert. Sie erklärt, warum der Leser die stationäre Aufteilung beeinflusst. Bei η = 0 gilt z = A/F. Die lokalen Erhaltungsgleichungen allein hätten dieses Verhältnis nicht ausgewählt.

## 6. Was vollständig zurückwirkt

Wir halten die festgelegte Ordnung, M, die drei Kopplungen, die Materialparameter, die Quellen und die Sollwerte des jeweiligen Versuchs fest. Das ursprüngliche Feld X hat 43 freie Komponenten auf N25 und 45 auf N26. Frei sind alle Zeiten ausser t₀, die in #547 variablen Gewichte und vier Randvariablen. Einschliesslich sieben aktiver Wegmengen, ν und z ergeben sich 52 bzw. 54 Gleichungen nach exakter Elimination des Zeigers. Die übrigen sechs Wege werden durch die strikten Ungleichungen geprüft.

Für den neuen Term −g qₑ wⱼ(tⱼ−tᵢ)²/2 erhält jede freie Zeitzeile i den Beitrag +g qₑ wⱼ(tⱼ−tᵢ), jede freie Zeitzeile j sein Negatives. Die freie Gewichtszeile j erhält −g qₑ(tⱼ−tᵢ)²/2. Die Wegzeile hat den Beitrag −g Σ fₑ. Sämtliche gemischten Ableitungen stehen in der Jacobi-Matrix. Am Leser werden die Kräfte auf z und die Rückkopplung auf die beiden Wegmengen mitgelöst. Das Programm prüft die Symmetrie der Matrix sowie die ersten und zweiten Richtungsableitungen der Zusatzwirkung durch eine unabhängige exakte Differenzenformel für Polynome bis Grad vier.

**Minimum des Transportteils bei festem Feld.** Für eine zulässige Konkurrenzlösung mit Strichen sei Δ die Differenz zur geprüften Lösung. Mit d² = ‖Bₚ Δy‖₂² + (Δr)² gilt

    Δr = F Δz + (z′−1) ΔA + z′ ΔB
    F |Δz| ≤ |Δr| + √(ΔA²+ΔB²) ≤ √2 d.

Die beiden Links aus 16 tragen A und B, weshalb ihre Differenzen in der Norm vorkommen. Die exakte Wirkungsdifferenz nach Elimination des Zeigers ist die Summe aus dem nichtnegativen linearen Beitrag der Optimalitätsbedingungen, d²/2, r ΔF Δz und −η(Δz)²/2. Mit |r| ≤ η/F und |ΔF| ≤ √2 d folgt

    ΔS ≥ (1/2 − 3η/F²) d².

In sämtlichen geprüften Lösungen ist F² > 6η. Aus dem Rang von Bₚ und F > 0 folgt bei d = 0 die Identität beider Lösungen. Damit ist die Auswahl des Transport- und Markierungsteils bei festem X global eindeutig. Das vollständige stationäre Feldproblem ist nur lokal eingeschlossen.

## 7. Numerischer Nachweis

Die Lösungssuche nutzt Newton-Schritte. Die anschliessenden Prüfungen der Ungleichungen verwenden rationale Arithmetik. Sei U der freie Vektor, L(U) der zusammengesetzte Gradient einschliesslich Summenbedingung und ν, H seine Ableitung. R ist die rational gerundete Näherungsinverse. Die Norm ist die Maximumsnorm bzw. ihre maximale absolute Zeilensumme. Die fünf transformierten Materialparameter (κ, κm, κma, κmb, κmc) haben wie in #547 Radius ε = 10⁻⁶². Der neue Term ist von ihnen unabhängig. T bezeichnet die Parameterableitung am Zentrum. Für den Radius ρ = 10⁻⁴⁸ werden geprüft

    α = ‖I−RH‖ + ‖R‖ 10⁶ (ρ+ε)
    β = ‖R L(U)‖ + ‖R‖ ‖T‖ ε
    α < 1,    β + αρ < ρ.

Die Abbildung U ↦ U−R L(U) kontrahiert damit in der jeweiligen Box und bildet sie in sich ab. Die Fehlergrenzen berücksichtigen die gemischte Ableitung in den fünf Materialparametern aus #547. Für die neuen Zustandsterme ist die Reserve 10⁶ sehr gross. Die alte Ableitung hat Lipschitzkonstante unter 640. Für r²/2 reichen ‖Dr‖₁ ≤ 35 und die Summe 4 der Absolutwerte der zweiten Ableitungen von r, also höchstens 420 für die Änderung der Hesse-Matrix pro Abstandseinheit. Bei den 33 Kopplungen genügt für die dritten Ableitungen zusammen 33 |g| · 24 · 221 · 13 · 4 / 2 < 0,046. Dabei sind die vier linearen Faktoren qₑ, wⱼ, Δt, Δt in der kleinen Box je unter 221 im Betrag und ihre Ableitungsnormen höchstens 13, 1, 2, 2. Die unbesetzten Wege haben im geprüften Bereich keine Mischterme.

Über die 36 Gabelproben liegen α unter 5,46 · 10⁻³⁸ und β unter 1,47 · 10⁻⁵⁷. Die freie Zeitordnung, positive Gewichte unter eins, alle Nullorte, die Wegmengen, Inaktivitätsreserven und die Steller werden gesondert geprüft. Für die linearen Gegenproben wird der X-Block bei festem symmetrischem Wegpaar separat zertifiziert.

daten speichert die Zentren exakt als Brüche. Jede freie Komponente einschliesslich z hat höchstens den Fehler ρ, F höchstens 2ρ. Unterschiede zweier z-Werte haben höchstens 2ρ Fehler. Für das Verhältnis A/F genügt 100ρ, für eine der vier ursprünglichen Stellerreaktionen 2Kρ mit K = 2²¹. Bei Feldänderungen relativ zum ursprünglichen Federzustand kommen dessen 10⁻⁵⁴ hinzu. Die gerundeten Berichtswerte zeigen weniger Stellen als rechnerisch aufgelöst.

## 8. Kontinuierlicher Wechsel des Lesers

Einzelne stationäre Lösungen könnten auf verschiedenen Zweigen liegen. Deshalb prüft raum.py zusätzlich eine gemeinsame Umgebung je Präparation für jedes s in [0,1] und jede Stärke η in [0,2⁻¹²] bei g = 2⁻³⁸ und ohne spätere Last. Das Zentrum ist die Lösung ohne Leser. Die Radien sind X₀ = 10⁻¹⁰ für die Feldvariablen, verschärft auf 10⁻¹⁶ für die vier Zeiten der Steller, Y = 10⁻³ für die aktiven Wegmengen und ν sowie Z₀ = 10⁻² für z. Die Norm teilt jede Komponente durch ihren Radius.

Das Programm begrenzt die Zeilensummen der Änderung von H nach Multiplikation jeder Spalte mit ihrem Radius. Für ein Produkt dreier linearer Faktoren mit zentralen Betragsgrenzen a,b,c und Änderungsgrenzen u,v,w genügt

    2(a v w + b u w + c u v) + 3 u v w.

Man erhält diese Schranke durch Ausmultiplizieren der drei ersten Ableitungen. Bei der Feldkopplung gelten |Δt| < 16, w ≤ 1, qₑ ≤ 1 am Zentrum. Die Argumentradien sind 2X₀, X₀ und höchstens 7Y. Für den Mischterm braucht man nur die Zeilen A, B und z. Mit V = max(z,1−z) am Zentrum ändert sich r höchstens um Y+FZ₀+2YZ₀. Die Blockschranken folgen direkt aus den Ableitungen von r²/2. Die Stärke η erhöht die Schranke im Eintrag zz um bis zu 2⁻¹². Der zusätzliche zentrale Rest der z-Zeile ist höchstens 2⁻¹² V.

Nach Multiplikation mit |R| und Division durch den jeweiligen Zeilenradius liegen die Kontraktionsschranke unter 0,11 und der normierte zentrale Rest unter 0,52. Ihre Summe bleibt unter eins. Das ergibt einen durchgehenden, lokal eindeutigen Zweig über dem ganzen Parameterrechteck. Die kleinen Boxen für Leser aus, Leser 18 und Leser 19 liegen darin. Die inaktiven Weggradienten ändern sich um weniger als 80Y, da höchstens elf Links mit je sieben aktiven Mengen, der Multiplikator und die kleine Feldkorrektur beitragen. Die Stellgrenze und die Kapazität der Marke bleiben eingehalten.

## 9. Was die Gegenversuche entscheiden

Für die drei Leserfälle gilt γ = 1 und g = 2⁻³⁸. Bei W = 2042 auf V25− ändert die Wahl s = 1 gegenüber s = 0 den Anteil über 18 von rund 50,5206 % auf 49,4794 %. Bereits die geschlossene Formel in Abschnitt 5 zeigt den direkten Einstellterm. Die Verschiebung ist eine Folge der angenommenen Kopplung. Sie ist kein empirisch geschätzter Naturwert.

Für eine separate Gegenprobe greift die ausgeglichene Last λ(t₁₀−t₇) erst an Orten strikt nach 16, 18 und 19 an. Von λ = −10⁻⁶ zu +10⁻⁶ ändert sich z im Leitfall ohne Leser um rund −3,20 · 10⁻²² und mit Leser 18 um rund −2,71 · 10⁻²². Der Unterschied ist mathematisch von null getrennt. Seine physikalische Messbarkeit ist unbekannt. Die getrennte Rechnung im Ordner lasttest untersucht die ursprüngliche Zeitstromnormierung bei einem anderen Lastintervall bis ±10⁻⁵. Sie hat eine andere Messgrösse und wird nicht mit z gleichgesetzt.

Bei g = 0 bleibt das ursprüngliche X6-Feld im Einschluss unverändert, auch wenn der Leser intern wirkt. Der Aufbau mit doppeltem g = 2⁻³⁷ überschreitet für alle vier Präparationen die Stellergrenze 10⁻⁷. Im Leitfall wurde auch die grössere Stärke 2⁻³⁰ vorab erprobt und verworfen. Der kleinere Wert 2⁻³⁸ ist explorativ gewählt. Die vier ursprünglichen Steller begrenzen weder alle anderen Randkräfte noch den Energiebedarf des Lesers.

**Konsequenz.** Die Erhaltung ist exakt im erweiterten Modell. Die Aufteilung reagiert auf die Wahl späterer Randbedingungen. Das ist eine Eigenschaft des gemeinsamen stationären Problems. Die frühere Feldkonfiguration ist selbst veränderlich. Hieraus folgt keine Nachricht in die Vergangenheit. Für die nächste Prüfung muss ein vorwärts fortgeschriebenes Anfangswertmodell die eingehende Menge und die ausgehende Aufteilung aus bereits verfügbaren Daten festlegen. Die spätere Auslese darf die vorher protokollierten Anteile nicht nachträglich ändern. Der Zusammenhang mit einer äusseren Schale, Gravitationsmasse, Staubeigenzeit und Arealradius bleibt offen.
