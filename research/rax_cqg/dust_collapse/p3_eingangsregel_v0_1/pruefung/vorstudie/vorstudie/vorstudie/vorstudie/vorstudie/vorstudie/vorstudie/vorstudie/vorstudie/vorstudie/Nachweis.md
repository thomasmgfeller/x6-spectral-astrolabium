# Randimpuls aus der früheren Dynamik

## 1 · Fragestellung und zulässige Daten

Bei der reinen Vorwärtsregel aus #550 fehlten die Wirkungsbeiträge der noch nicht festgeschriebenen Kette. Ohne Leser wich im Leitfall die Zeit an 10 um −0,076398… von der früheren Lösung ab. Gesucht ist deshalb die Reaktion dieser Kette auf den bereits erreichten Zustand. Zwei Fragen müssen getrennt werden. Was lässt sich für die unbelastete Fortsetzung aus der Vorbereitung rekonstruieren? Welche Kräfte gelten bei einem neu gewählten Eingriff?

P ist die einschliessliche Vergangenheit von 7. In beiden Ordnungen gilt

    P = {0,1,2,3,4,5,6,7,11,12,13,14,15,16,17,18,19,20,22}.

Die Nummern sind Kennungen. 21 liegt ausserhalb von P. Die Haupteingabe enthält genau die 19 Zeitintervalle, κ, H = κm und A = Hα. Ihre übrigen Voraussetzungen sind das frühere X6-Gesetz, die Anschlüsse der drei vorgesehenen Trägerorte, K = 2²¹, das feste Gewicht S = w₇, die Trägermenge M = 3/4 und g = 2⁻³⁸. Der Hauptleser bekommt weder N noch die historische Last W, keine gemessenen Gewichte, keine Wege, keine Endkraft und keine Vergleichszeiten. Der zweite Leser erhält zusätzlich die zuvor festgelegte Endkraft B = Hβ. Die lineare Kontrolle hat einen eigenen Datensatz.

Die Materialgrössen stammen aus der früheren stationären Eichung der Fälle V25− und V26− in t3pair/edge.json. Die skalierten Parameter werden um 10⁻⁶² aufgeweitet. Die verwendete Eichung basiert auf frühen Kraft- und Zeitanzeigen in einem älteren Modell. Sie ist keine neue Bestimmung anhand der Orte 8 bis 10. In der vollständig auf P beschränkten Wirkung treten diese Materialparameter gar nicht auf. Deshalb ist die Kenntnis des Materials eine ausdrückliche Voraussetzung.

Die vier vollständigen Ausgangszustände ohne Leser aus #549 haben W = 2042 oder 2054. Für W = 2045 und 2051 wurden nach Festlegung des Rechenkerns vier zusätzliche Gleichgewichte mit derselben Wirkung und denselben Materialparametern erzeugt. Der Referenzlöser darf dazu einen älteren Gesamtzustand als Newtonstart benutzen. Der Vorhersagelauf hat hiervon getrennte Daten und beginnt mit gleich langen Schritten. Alle acht Zustände werden in Boxen mit Radius 10⁻⁴⁸ erneut geprüft. Sie sind synthetische stationäre Gleichgewichte. Auch in einem frühen Messwert kann die alte Randwertaufgabe schon Information über den weiteren Verlauf enthalten.

## 2 · Der gesamte Impuls an 7

Cᵢⱼ bezeichnet den alten X6-Koeffizienten einschliesslich der archivierten Korrekturen. Für den Trägerstrom qᵢⱼ sei φᵢⱼ = gqᵢⱼ. In der stationären Lösung ohne Leser lautet die frühe freie Gewichtsgleichung

    Eⱼ = 19 + Σᵢ Cᵢⱼ (tⱼ−tᵢ)²,
    Eⱼ + Σᵢ φᵢⱼ (tⱼ−tᵢ)² = 0.

Bei den fünf Empfängern 4, 5, 6, 16, 19 ist jeweils nur eine eingehende Trägerkante möglich. Ihre Sender sind 3, 3, 3, 15, 16. Daher gilt exakt φᵢⱼ = −Eⱼ/(tⱼ−tᵢ)². Die Beiträge werden mit [0,gM] geschnitten. Alle hier benötigten Zeiten liegen in P.

Erhaltung an den Verzweigungen gibt a₁₄ = φ₃₄+φ₃₅+φ₃₆, a₁₆ = φ₁₅,₁₆ und a₁₉ = φ₁₆,₁₉. Mit Dⱼ = t₇−tⱼ und δ = gM−a₁₄−a₁₆ ≥ 0 liegt der Stromeintrag bei 7 im Intervall

    F₇ = a₁₄ D₁₄ + a₁₉ D₁₉ + (a₁₆−a₁₉) D₁₈
         + δ · Hülle(D₁₈,D₂₂).

Denn die übrigen Wege enden am Paarort über 18 oder 22. Die unabhängige Schranke gM mal die Hülle aller vier letzten Zeitdifferenzen verschärft dieses Intervall. Die Eigenschaften der 13 Wege werden im Quellprüfer kontrolliert. Es muss kein Materialweg nach seiner zukünftigen Zeit ausgewählt werden.

Im Vorzeichen der X6-Zeitgleichung ist die gesamte aus der Fortsetzung benötigte Reaktion

    R₇ = K(t₇−7) + S [Σᵢ Cᵢ₇ Dᵢ + F₇].

Die Summe läuft über frühere Orte. Der Beitrag der bereits festgehaltenen Seite zur Zeitgleichung an 7 ist −R₇. Im Leitfall ergibt sich R₇ ≈ 0,3479718144046045. Das ist eine dimensionslose verallgemeinerte Kraft. Sie enthält mehr als den reinen Materialterm κ(U₈−e₈). Die Herleitung setzt die bekannte Rolle der Trägerkanten und ein vollständig vorbereitetes Gleichgewicht voraus.

## 3 · Randgleichungen der verbleibenden Kette

Für i aus {8,9,10} seien dᵢ = tᵢ−tᵢ₋₁, eᵢ = dᵢ−1, vᵢ = wᵢ/S−1, Uᵢ das frühere Randfeld, HU₇ = A. An der Kette gilt cₚᵢ = Cₚᵢ + gM für den direkten Trägervorgänger und cₚᵢ = Cₚᵢ sonst. Lᵢ ist eine bei i eintreffende additive Zeitlast. Mit Pᵣᵢ = Σₚ cₚᵢ(tᵢ−tₚ)ʳ für strikte Vorgänger und pᵢ = κ(Uᵢ−eᵢ) sind die rein eingehenden Terme

    fᵢ = −wᵢ P₁ᵢ + pᵢ + Lᵢ,
    gᵢ = −S(19+P₂ᵢ)/2 + κ(Uᵢ−vᵢ),
    hᵢ = H(Uᵢ−Uᵢ₋₁) − pᵢ − κ(Uᵢ−vᵢ).

Die vollständige alte Zeitzeile ergänzt bis vor 10 den ausgehenden Beitrag Tᵢ. Die Materialzeile ergänzt entsprechend Vᵢ. Die Vorzeichen ergeben sich durch Ableiten der Verbindungsterme −cᵢⱼwⱼ(tⱼ−tᵢ)²/2, −κ(Uⱼ−eⱼ)²/2 und H(Uⱼ−Uᵢ)²/2.

    Tᵢ = Σⱼ>ᵢ cᵢⱼ wⱼ(tⱼ−tᵢ) − pᵢ₊₁,     Vᵢ = H(Uᵢ−Uᵢ₊₁),
    T₁₀ = 0,                                V₁₀ = −B.

Hier läuft die ausgehende Summe ausschliesslich über die weiteren Trägerorte. Die Gleichungen lauten fᵢ+Tᵢ = 0, gᵢ = 0 und hᵢ+Vᵢ = 0. Für 7 ist die Zeitbilanz −R₇+T₇ = 0. Damit kann man die fehlenden Randantworten auch direkt als −fᵢ und −hᵢ aus dem neu entschiedenen Ort ausgeben. Die beiden Formeln werden gegeneinander geprüft.

## 4 · Zwei mögliche Randbedingungen

Die Vorwärtsrechnung besteht aus drei Entscheidungen bei i = 8, 9, 10. Zum jeweiligen Zeitpunkt bleiben alle bereits ausgegebenen Werte fest. Der Rechner kennt die Länge und die Kopplungen der Restkette. Er bestimmt ihre interne, unbelastete Fortsetzung gleichzeitig mit der neuen Zelle. Für spätere Orte stehen die äusseren Zusatzlasten dabei auf null. Nur der aktuelle Ort wird gespeichert. Die übrigen Hilfswerte werden verworfen. Bei der nächsten Entscheidung wird die nun kürzere Restaufgabe mit der jetzt eintreffenden Last neu gelöst.

**Früher Impuls.** Die Zeitbilanz des letzten festgeschriebenen Ortes i−1 wird als Eingangsbedingung verwendet. Am ersten Schritt ist das T₇ = R₇. Hinzu kommen die Zeit- und Gewichtszeilen von i bis 10 sowie die Materialzeilen von i bis 9. Die letzte Materialzeile ist frei. Die am Ende benötigte Kraft B folgt als Ausgabe h₁₀. Das ergibt nacheinander 9, 6 und 3 skalare Gleichungen für ebenso viele Unbekannte. Eine Endkraft wird hier zu keinem Zeitpunkt eingelesen.

**Feste Endkraft.** Hier gilt bereits vor Beginn die frühere Materialvorgabe B. Die letzte Materialzeile h₁₀−B = 0 ersetzt die Zeitbilanz des letzten festen Ortes. Das übrige System bleibt gleich. Die Endkraft wird weder aus den Zielzeiten bestimmt noch nachträglich verändert. Diese Regel hält einen anderen Teil der alten Bedingungen fest. Sie braucht R₇ nicht zur Lösung.

Die stationäre Ausgangslösung erfüllt unbelastet beide Systeme. Mit neu eintreffenden Lasten sind es zwei verschiedene Entscheidungen darüber, welche Randgleichung weiter gelten soll. Die erste kann eine andere Kraft am Ende erfordern. Die zweite kann die Bilanz am unmittelbar vorherigen Ort ändern. Die Regeln sind gegenüber neu eintreffenden Eingriffen kausal, weil identische bisherige Eingaben und die feste Auswahlregel induktiv zu denselben Ausgaben führen. Eine unbekannte spätere Last kommt in keiner früheren Eingabe vor. Die Existenz der Restkette ist dagegen vorgegeben. Dies ist keine rein lokale Vorschrift für eine beliebig wachsende Kausalordnung.

## 5 · Zweite Herleitung über zwölf frühe Gleichungen

Eine getrennte Kontrolle erhält die frühen Zeiten, Gewichte und auf frühen Kanten zusammengefassten Ströme, W und die Ordnung. Sie erhält weder κ noch H, A, B oder das Endgewicht. Seien Jᵢ die auf P beschränkten Zeitzeilen einschliesslich der Strom-, Last- und Stellerterme. Für die frühen Zeilen

    3, 4, 11, 12, 13, 14, 15, 16, 17, 18, 19, 22

gibt es keine direkten Materialterme und keinen zusätzlichen ausgehenden Trägerstrom über den Schnitt. Fasse die späteren Orte in die sechs Gruppen 8, 9, 10, 21, die Gruppe von 23 bis vor N−1 und den letzten Ort N−1 zusammen. Die beiden Zwillinge in N26 haben auf den gewählten Zeilen dieselben Spalten. Mit Yⱼ = Σ wₚtₚ, Wⱼ = Σ wₚ je Gruppe ergeben sich zwölf lineare Gleichungen

    Σⱼ Cᵢⱼ (Yⱼ−tᵢ Wⱼ) = −Jᵢ.

Der zusätzliche bekannte Antrieb an 3 liefert gegenüber der elfzeiligen Eichung aus #545 die zwölfte Zeile. Das Endgewicht ist jetzt selbst eine Ausgabe. Ein Defekt kleiner als 1 sichert die Invertierbarkeit. Aus den ersten drei Paaren folgen die Zeiten Yⱼ/Wⱼ. Alle 24 Zeitintervalle sind mit den Referenzen verträglich. Der direkte Vergleich von −J₇ mit dem aus Zeiten abgeleiteten R₇ bestätigt den Impuls in allen Fällen. Diese Kontrolle nutzt die stationäre Rückwirkung über die Schnittfläche. Ihre Ausgaben gelangen zu keinem Zeitpunkt in die beiden Vorwärtsverfahren.

Warum die Seitenbeiträge wichtig sind, zeigt eine einfachere Rechnung. Nur die Zeilen 11, 12, 13, 14, 18 sind unter diesen frühen Zeilen frei von Seitentermen. Ihre drei Hauptspalten lauten (−8,0,0), zweimal (16,−8,0) und zweimal (−9,16,−8). Die beiden Zeitabstände innerhalb der Paare sind ungleich null. Es bleibt genau die freie Richtung

    ΔW = λ(1,2,23/8),     ΔY = t₁₁ ΔW.

Die zusätzlichen Zeilen dürfen daher nur zusammen mit den ebenfalls unbekannten Seitenmomenten ausgewertet werden.

## 6 · Schutz vor Anpassung an die Zielzeiten

Der frühe Datensatz wird im vorbereitenden Prozess erzeugt. Ein zweiter Python-Prozess erhält nur die drei Module für die Fortschreibung, die gemeinsamen Koeffizienten und die Eingaben über die Standardeingabe. Er hat weder eine Falltabelle noch die Daten der Vorstudie in seinem Arbeitsordner. Erst nach seiner Antwort auf eine Zelle wird der nächste Eingriff übermittelt. Der Hilfsstart für Ort j ist immer t₇+j−7, vⱼ = 0, Uⱼ = 0. Im Hauptverfahren stehen keine früheren Schätzwerte der späteren Zeiten als Startwerte zur Verfügung. Die neue Kette wird aus den Gleichungen berechnet.

Der Vorbereitungstest ersetzt sämtliche Zeiten und Gewichte ausserhalb von P sowie die späten Feldwerte in einer Kopie durch nichtnumerische Sperrwerte. Die erzeugten Eingaben müssen unverändert bleiben. Der Hauptleser weist die Felder N, W, Endkraft sowie zusätzliche Zeitangaben an 8, 9, 10 und 21 ab. Die lineare Kontrolle läuft getrennt und erst nach beiden Vorwärtsverfahren. Die Ausgabe wird vor dem Zielvergleich mit SHA-256 festgehalten.

Die vier alten Referenzfälle waren aus früheren Untersuchungen bekannt. Vor der Erzeugung der vier zusätzlichen Fälle wurden Methoden und Versuchsplan lokal mit SHA-256 erfasst. Bei der ersten Ausführung fiel ein vertauschtes Vorzeichen in der separaten Prüfung von Vᵢ auf. Die Prüfung verwendet jetzt H(Uᵢ−Uᵢ₊₁). Die Gleichungen, Startwerte und Lösungswahl blieben gleich. Der Prüfer rekonstruiert den älteren Dateistand durch Rücknahme dieser einen Änderung und vergleicht beide Prüfsummenlisten. Es gab keine externe Verblindung, unabhängige Replikation oder öffentliche Zeitstempelung.

## 7 · Existenz und Genauigkeit

Die Intervallarithmetik rechnet mit nach aussen gerundeten ganzzahligen Grenzen in Schritten von 10⁻⁷². Für jeden Restblock seien F die Gleichungen, x das numerische Zentrum und D die auf diesem Gitter berechnete Näherungsinverse. Die Maximumsnorm und die maximale absolute Zeilensumme liefern für den Würfel X vom Radius r

    b = ‖D F(x)‖∞,
    a = sup auf X ‖I − D F′(X)‖∞,
    a < 1,     b + ar < r.

Die Parameterintervalle und die bereits festgeschriebenen Eingangsintervalle sind dabei eingeschlossen. Die Abbildung y ↦ y−D F(y) ist für jede zulässige Belegung kontrahierend und selbstabbildend. D ist invertierbar, weil der Defekt strikt kleiner als eins ist. Deshalb existiert in diesem Würfel genau eine Lösung. Für alle 336 Hauptschritte gilt die Prüfung sowohl im grossen Würfel mit r = 0,01 und a < 0,149 als auch in einer engeren Box. Alle neuen Gewichte liegen zwischen 0 und 1, alle Zeiten liegen nach den Vorgängern. Es gibt keine Aussage über weitere Lösungen ausserhalb der Würfel.

Nach der Vorhersage werden die vollständigen Referenzboxen in den Koordinaten (t, w/S−1, U) mit den grossen Würfeln verglichen. Alle 48 unbelasteten Restaufgaben enthalten die zugehörige Referenzbox im Eindeutigkeitsbereich. Die stationäre Referenz löst die unbelasteten Gleichungen mit ihren wahren Eingaben. Die Aussage folgt schrittweise auch für die nächsten Orte. Für den Ableitungsvergleich werden je Ausgangsfall zwei künstliche Störungen aller neun Variablen vorgenommen. Der vollständige frühere Gradient und seine Matrix liefern in den 96 Systemen die gleichen Zeilen und 4 032 kompatible Matrixeinträge. Die Skalierung von Zeilen und Spalten der Gewichte wird berücksichtigt.

Die Differenzintervalle zwischen Rechnung und Referenz sind für die Zeit beim Impulsverfahren betragsmässig kleiner als 4,21 · 10⁻³⁴ und bei fester Endkraft kleiner als 5,09 · 10⁻⁴⁷. Das sind Einschlussgrenzen der synthetischen Modellrechnung. Sie geben keine physikalische Messgenauigkeit an.

## 8 · Empfindlichkeit und Entscheidungstest

Jede frühe Zeit wurde gesondert auf d Dezimalstellen gerundet. Die Eingabe erhält den Radius 0,5 · 10⁻ᵈ + 10⁻⁴⁸. Die Materialparameter bleiben gleich genau. Die Tabelle zeigt konservativ aufgerundete **Intervallbreiten** über alle acht Präparationen und drei Schritte.

| Dezimalstellen | Früher Impuls | Feste Endkraft |
|---:|---:|---:|
| 12 | Nachweis ab 9 offen | ≤ 4,99 · 10⁻¹¹ |
| 16 | Nachweis ab 10 offen | ≤ 4,99 · 10⁻¹⁵ |
| 20 | ≤ 4,20 · 10⁻⁶ | ≤ 4,99 · 10⁻¹⁹ |
| 24 | ≤ 4,20 · 10⁻¹⁰ | ≤ 4,99 · 10⁻²³ |
| 30 | ≤ 4,20 · 10⁻¹⁶ | ≤ 4,99 · 10⁻²⁹ |
| 40 | ≤ 4,20 · 10⁻²⁶ | ≤ 4,99 · 10⁻³⁹ |

Der frühe Impuls enthält den stark verstärkten Term K(t₇−7). Im Impulsverfahren kommt die wiederholte Weitergabe von Intervallgrenzen hinzu. Die festen Eingangsmengen können dabei Abhängigkeiten verlieren. Offene Fälle sind Grenzen dieses Nachweises, kein Beweis für die Nichtexistenz einer Lösung oder eine notwendige Stellenzahl. Die zweite Regel verfügt über eine zusätzliche sehr genau vorgegebene Randgrösse. Ihre engen Schranken setzen diese Information voraus.

Im Leitfall N25 bei W = 2042 ergeben sich bei einer positiven Einzelstörung L₈ = 10⁻⁶ die folgenden Änderungen gegenüber dem jeweiligen unbelasteten Lauf.

| Bedingung | Δt₈ | Δt₉ | Δt₁₀ |
|---|---:|---:|---:|
| Früher Impuls | −8,11732 · 10⁻⁷ | −2,44849 · 10⁻⁶ | −4,91163 · 10⁻⁶ |
| Feste Endkraft | +7,14559 · 10⁻⁹ | +4,77110 · 10⁻⁹ | +2,39144 · 10⁻⁹ |

Bei der ersten Wahl ändert sich die benötigte Endkraft um rund −3,45630 · 10⁻⁴. Bei der zweiten ist ihre Änderung exakt null. In allen 48 Paarvergleichen haben die Reaktionen ab dem Belastungsort entgegengesetzte Vorzeichen. Frühere Ausgaben sind bytegleich. Im unbelasteten Leitfall sind die in Abschnitt 3 definierten zusätzlichen Kräfte (Tᵢ,Vᵢ) an 8 etwa (−0,169241, −6,741348), an 9 etwa (+0,472640, −5,529030) und an 10 etwa (0, −7,108214).

Für eine Einzelstörung erstmals an j wird die ältere Zeitzeile i = 16, 12 oder 18 für j = 8, 9 oder 10 kontrolliert. Bei festgehaltenem Seitenzustand und unverändertem Strom ist die Änderung dort jeweils

    ΔFᵢ = −8 Δ[wⱼ(tⱼ−tᵢ)].

Spätere Orte haben in der gewählten Zeile den Koeffizienten null. Alle vorherigen Beiträge sind gleich. Das Intervall schliesst bei allen 96 Einzelstörungen null aus. Für eine volle stationäre Fortsetzung mit denselben früheren Werten wären daher zusätzliche Ausgleichskräfte nötig. Dass die früheren gespeicherten Werte fest bleiben, beweist keine vollständige dynamische Schliessung.

Die Vorzeichen trennen die Regeln in diesem Versuch klar. Die frühe Vorbereitung und das unbelastete Ergebnis allein wählen keine davon aus. Die vollständige alte Wirkung ist ein Randwertmodell. Ein zeitlich gerichtetes Gesetz für den Umgang mit einer überraschenden Last folgt daraus bisher nicht eindeutig. Ein entscheidender weiterer Test wäre eine unabhängig bestimmte Beziehung zwischen Endkraft und Randbewegung unter einer vorher festgelegten Einzelstörung. Die zu prüfende Antwort darf dafür nicht als Kalibrierwert dienen.
