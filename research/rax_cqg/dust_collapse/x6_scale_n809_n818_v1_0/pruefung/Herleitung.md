# Physikalische Antwort bei identischer BDG-Wirkung

30.12.2026 · [Vorabfestlegung](Pruefplan.md) · [Grundlagen und Reproduktion](Referenzen.md) · [Unabhängige Rechnung](Kontrolle.md) · [Fachprüfung](Fachpruefung.md) · [Beschluss](N813.md)

## N809 · Welcher Vergleich ist definiert?

In der ersten Ordnung kommt jedes der neun Elternpaare einmal vor. In der zweiten kommen drei disjunkte Elternpaare je dreimal vor. Kann ein Kontakt aus seiner Uhr und seinem Gewicht erkennen, in welcher dieser Ordnungen er liegt? Wir vergleichen diese und alle übrigen Endordnungen mit denselben Zweigsummen. Der konkrete Versuch verschiebt alle sechs Elternuhren um δ = 1/10000. Die Antwort eines Kontakts ist das Wertepaar (Δτ, Δw) gegenüber seiner Lösung ohne Verschiebung.

**Modellannahmen.** Variante II mit vorgegebenem Λ = 0. Zwei 99er-Stämme mit je drei Enden r = 1,8, q = 1,7. Mᵢⱼ zählt die maximalen X am Paar i,j. Jede Zeile und Spalte hat Summe drei. Es gibt keine vorgegebene erste Runde. Das ist der Vergleich von N789–794, anders als die Erweiterung nach I aus N787. Alle früheren Uhren ausser den verschobenen r bleiben fest. Die jeweils vier festen Gewichte pro Stamm bleiben 1/8, alle freien Gewichte werden neu berechnet. Ausgangswerte, Elternstruktur und Intervallrechnung stammen aus [kern.py](kern.py) von #684.

**Vorhandene Gleichungen.** Die Spaltenwirkung aus N720 bestimmt nach Elimination von w die reduzierte Spaltenwirkung 16 − 1024 w². Bei positivem w bestimmt die stationäre Zeitgleichung die Kontaktuhr. Wir behandeln τ zusätzlich als festgehaltenen Wert, um den Einfluss der Randbedingung zu kontrollieren. Reaktionen R sind Ableitungen der Gesamtwirkung und können Nachfolger enthalten. N590 untersucht als gesonderte Hilfsmechanik t″ = R in einem Hilfsparameter. Diese drei Rechnungen haben unterschiedliche Eingaben und Aussagen.

**Realisierung.** Die zwei Randlagen sind als statische Aufgaben zulässig. Die getrennt geprüften Haltekräfte, Schalter und Nachrichtenwege aus N631–708 enthalten keinen belegten gemeinsamen Antrieb für diesen Übergang und keine gemeinsame Registrierung der neun Ausgänge. Die komplette Antwort während eines physikalischen Versuchs ist damit nicht definiert. Auch ein ideal zugängliches stationäres Wertepaar prüfen wir ausdrücklich. Diese günstigere Annahme erlaubt eine Aussage über die Informationsgrenze.

## N810 · Was erreicht einen Kontakt?

Die Kopien jedes Zweigs innerhalb eines Stamms sind isomorph. Die Identifikation zweier einzelner Kontaktvergangenheiten erfordert keine globale Automorphie der fertigen Ordnung. Es genügt, die beiden betreffenden Zweige je Seite aufeinander abzubilden. Für die gemeinsame Verschiebung werden alle Uhren und Gewichte auf den so verglichenen Vergangenheiten erhalten. Eine zusätzliche übermittelte Partner- oder Materiemarke ist nicht definiert. Die vollständigen Reaktionen auf den alten Orten sind in dieser symmetrischen Probe ebenfalls klassenunabhängig, da alle Zweige je drei gleiche Beiträge erhalten.

Ein X hat 64 strikte Vorfahren. Keines der neun X ist strikter Vorfahr eines weiteren Ortes. Genau 198 inklusive Vergangenheiten enthalten kein X, neun enthalten je ein X, keine enthält zwei. Damit fehlt im Kern ein Ort zur paarweisen Gegenüberstellung. Die über alle 36 Kontaktpaare bestimmten Überschneidungen mit 38, 51 und 64 gemeinsamen Vorfahren haben Häufigkeiten 18+D, 18−2D und D. Hier ist D = Σ binom(Mᵢⱼ,2). Eine solche Zählung greift auf mehrere Vergangenheiten zugleich zu.

**Geometriekontrolle.** Jeder alte Abstand bleibt erhalten. Jedes neue Intervall endet an einem X mit demselben Vorfahrenprofil. Beide Rechenwege bestätigen alle 32 besetzten Intervallgrössen von 0 bis 31, 4282 strikte Relationen und (N₀,N₁,N₂,N₃) = (272,312,364,338). Wir zählen strikt dazwischenliegende Orte ab null. [Benincasa und Dowker, Gl. (14)](https://arxiv.org/pdf/1001.2725#page=4) zählen Schichten ab eins. Die Klammer 207 − 272 + 9·312 − 16·364 + 8·338 ist −377. Das ist eine ungewichtete Ordnungsgrösse. Die X6-Antwort folgt aus den gewichteten Uhrgleichungen.

## N811 · Wo erscheint die Kontaktmatrix?

Sei Bₓᵤ die 9×6-Inzidenzmatrix mit einer Eins für jeden der beiden Elternorte u von X. Benutze m für den Spaltenkoeffizienten und M für die Belegungsmatrix. Die nichtverschwindenden Schichten pro Seite enthalten r, q, zweimal ℓ und zweimal v mit Koeffizienten 1, −9, 16 und −8. Für die beiden Elternverschiebungen a,b gilt

    L = 280576/531
    T = (r − 9q + 32ℓ − 16v)/8 ,   u = T−r
    m₀ = 137/2 + 2[(T−r)² − 9(T−q)² + 32(T−ℓ)² − 16(T−v)²] .

Bei festem T ändern nur die quadratischen Elterndifferenzen den Wert. Die Zeitparabel hat quadratischen Koeffizienten 16. Am stationären Punkt reduziert die Verschiebung des Extremums den Koeffizienten um (a+b)²/16. Für h = 0 (fest) oder h = 1 (mitgeführt) folgt exakt

    Δτ = h(a+b)/16
    L Δw = Δm = −2u(a+b) + a² + b² − h(a+b)²/16
    ∂τ/∂r = h B/16 ,    ∂w/∂r = −(2u/L) B   am gemeinsamen Ausgangspunkt.

Hier bezeichnen die letzten Ableitungen die Matrizen bezüglich aller sechs r. Auf den gemeinsamen Eingabevektor wirkt B stets als Zeilensumme zwei. Die exakte nichtlineare Änderung bestätigt das lineare Argument.

| Randbedingung bei a = b = δ | Δτ | Δw gerundet | Änderung des Kontaktanteils an R pro r |
|---|---:|---:|---:|
| Mitgeführt | 1/80000 | −0,000000659102569 | −0,012246368017 |
| Fest | 0 | −0,000000659097838 | −0,013865884623 |

Die letzte Spalte ist 3[m(T+Δτ−r−δ)−m₀u]. Sie erfasst nur die neun neuen Spalten. Die ursprünglichen Stammreaktionen werden gesondert im Kern berechnet. Das Residuum am X beträgt m(1−h)(a+b). Bei festem T müsste eine Stütze dieses Residuum ausgleichen. Für h = 1 gilt bei der gemeinsamen Vorgabe LΔw = −4uδ + 7δ²/4. Dieser Ausdruck ist strikt negativ, weil u > 0,87. Die Gleichheit zwischen Klassen ist eine Identität der Eingaben und Gleichungen, kein Rundungsbefund.

**Gemischte Reaktion.** In der Konvention von N762 ist der Beitrag von X am linken r gleich m(τ−r−a). Ableiten nach b ergibt am Ursprung −2u² + hm₀/16. Der Stamm allein liefert keine Kopplung zwischen den Seiten. Für den gemischten Block der mit L²/4096 skalierten reduzierten Wirkung folgt

    γₕ = hm₀/16 − 2u²
    Gᵢⱼ = γₕ Mᵢⱼ
    ‖G‖²_F = γₕ² Σ Mᵢⱼ² = γₕ²(9+2D).

Die Intervallrechnung ergibt γ₁ ≈ 1,182974024208 und γ₀ ≈ −1,516252968073. Die Norm kann D unterscheiden. Eine gleiche Änderung aller rechten Zweige trifft in jeder Zeile auf dieselbe Summe 3γₕ. Die gemischte Ableitung am früheren linken Ende benutzt einen gemeinsamen Nachfolger beider Enden. Weder der Vorzeichenwechsel noch die Norm liefert einen gerichteten Rückkanal.

**Gegenprobe mit zwei ausgewählten Enden.** Sei W die rechnerische Summe der neun Kontaktgewichte. Bei Einzeländerungen um δ links an i und rechts an j bleiben in der gemischten Differenz nur gemeinsame Treffer übrig.

    Wᵢⱼ − Wᵢ − Wⱼ + W∅ = −h δ² Mᵢⱼ/(8L).

Dies folgt durch Einsetzen in die quadratische Formel, ohne Grenzübergang. Es ist eine exakte Möglichkeit, bei h = 1 die Matrix aus mehreren extern verglichenen Rechnungen zu rekonstruieren. Bei h = 0 verschwindet diese Differenz, obwohl γ₀ ungleich null bleibt. W und die Reaktion R sind verschiedene Ausgaben. Die Rechnung setzt gewählte Eingänge und gemeinsame Kenntnis der Werte voraus.

## N812 · Prüfbereich und Gegenrechnung

* [antwort.py](antwort.py) kombiniert alle Zeilen mit Summe drei, filtert die Spaltensummen und verwendet das unveränderte 207-Orte-Modell. Für jede der 17 Vorgaben werden die beiden Stämme neu aufgebaut und für alle zugehörigen Enden wiederverwendet. Zu diesen Vorgaben gehören Nulltest, gemeinsame Änderung, sechs Einzel- und neun beidseitige Einzelproben. 55 × 17 × 2 ergibt 1870 Endrechnungen. Alle Gewichte liegen im offenen Einheitsintervall, die Schutztests und die Lastgrenze 25 000 sind erfüllt. Bei festem T verletzen 3960 von 8415 Kontaktstellen die freie Zeitgleichung. Bei mitgeführtem T ist die Gleichung analytisch erfüllt.
* Je 36 unabhängige Zweigpermutationen mit und ohne Stammaustausch werden auf die 198 alten Orte gehoben. Nach Transport der Eingaben prüfen wir Trefferzahlen, die die Änderungen der Uhren festlegen, und Kontaktgewichte in 134 640 Vergleichen. Gleich angeschlossene X sind beliebig untereinander vertauschbar. Die Vertretung aller zulässigen Matrixabbildungen folgt aus der Erkennbarkeit der Stämme und Eltern in N740 und N789. Die Anzahlen der benannten Matrizen für D = 0,2,3,5,9 sind 1,18,12,18,6.
* [kontrolle.py](kontrolle.py) baut die Ordnungen aus Elternlisten neu auf und extrahiert die Koeffizienten der Wirkung mit rationaler Polynomrechnung an den Mittelpunkten der Referenzintervalle. Der [Abgleich](abgleich.py) kontrolliert jedes der 16 830 lokalen Paare aus Uhr und Gewicht gegen die zugehörigen nach aussen gerundeten Intervalle. Zwei Methoden liefern dasselbe vollständige Histogramm je Matrix. Über alle 55 Matrizen ist Σ‖M‖²_F = 927.
* Bei den 495 beidseitigen Einzelproben erhalten 0, 1, 2 oder 3 Kontakte beide Änderungen, in genau 180, 171, 108 bzw. 36 Fällen. Das sind Eingabezahlen ohne Pfad- oder Eingabemass. Sind n Kontakte doppelt getroffen, dann sind 6−2n einfach und 3+n gar nicht getroffen. Diese Aufteilung stimmt mit dem jeweiligen Zelleintrag n = Mᵢⱼ überein.
* [gruppen.py](gruppen.py) prüft 141 Ortsgruppen auf identische gerichtete Schichtprofile innerhalb jeder Gruppe und über alle 55 Matrizen. Bei gruppengleichen Anfangswerten bleiben die Kraftgleichungen der Hilfsmechanik N590 in diesem Teilraum geschlossen. Die [Fachprüfung](Fachpruefung.md) begründet die Aussage über lokale Eindeutigkeit und prüft bestehende Geräte. Es fand keine Zeitintegration statt. Eine Last- oder Potentialdifferenz ist keine Bilanz eines ausgeführten Antriebs.

## N813 · STOP

[Beschluss vom 30.12.2026](N813.md) nach drei getrennten Prüfaufgaben. Die Primärantwort trennt die Klassen im statischen Problem exakt nicht. Für den zeitabhängigen Messwert fehlt eine begründete Ausführung. Die mathematische Gegenprobe mit gezielten Zweigen ändert die Entscheidung nicht.

## N814 · NOT_RUN

Vollständige physikalische Klassenauflösung gesperrt.

## N815 · NOT_RUN

Robustheit des physikalischen Versuchs gesperrt.

## N816 · NOT_RUN

Grössere Ordnungen bei gleicher Zwillingszahl gesperrt.

## N817 · NOT_RUN

Verteilungsvergleich der physikalischen Antwort zwischen X6 und CSG gesperrt.

## N818 · Was ist geklärt?

Die Vernetzung verändert die gemischte statische Antwort und die Verteilung der gezielten Eingänge auf die Kontakte. Bei gleicher Verschiebung aller Eltern bleibt hingegen die lokale Antwort wegen der gleichen Schichtprofile erhalten. Selbst bei idealem Ablesen könnte ein einzelnes X die Klasse damit nicht bestimmen. Ein physischer Vergleich mehrerer Antworten bräuchte eine modellierte Quelle und einen zugänglichen Empfänger samt zeitlicher und energetischer Bilanz.

Das Ergebnis begründet keine Aussage über alle denkbaren Anregungen, keinen Staubfluss und keine experimentelle Evidenz. Die bisherige bedingte Endstatistik bleibt von der Frage ihrer Auslese getrennt. [CST-DUST-MC-001 §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/87adc26bfa1afb09fddef7db44f7f525d3ca4805/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md#L27-L49) bleibt unverändert. Für D5 fehlt weiterhin eine physikalisch begründete relationale Auslese. D1–D7 bleiben offen, PST-FB-01 gesperrt und P3 HOLD. Keine neue Phase, Variante III oder unbedingte CSG-Deutung von N616.
