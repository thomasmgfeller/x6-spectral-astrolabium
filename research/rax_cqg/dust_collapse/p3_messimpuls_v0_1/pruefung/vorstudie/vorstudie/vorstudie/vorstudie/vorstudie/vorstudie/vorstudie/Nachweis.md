# X6 · Herleitung des offenen Schalthubs und Prüfung der Fortsetzungen

## 1 · Welche Daten dürfen die neue Zelle erreichen?

Die unveränderte Geschichte endet auf dem Materialträger bei 10. Ein neuer maximaler Ort X darf jede nach unten abgeschlossene Vergangenheit mit 10 als maximalem Element haben. Die maximalen Elemente dieser Vergangenheit sind die direkten Vorgänger. Die Aufzählung in #555 ergibt vier Möglichkeiten in N25 und sechs in N26. Die Rechnung übernimmt **alle**. Es werden keine Eltern nach dem beobachteten Energievorteil ausgesucht.

Für jede Vereinigung zählen wir für a in der Vergangenheit alle Ereignisse zwischen a und X genau einmal. Für 0, 1, 2, 3 Zwischenereignisse ist C gleich 1, −9, 16, −8. Sonst ist C null. Die vier Zeitanteile 7, 8, 9 und 10 bleiben immer aktiv. Die zusätzlichen Anteile und die Wirkung auf den Betrag des Materialimpulses stehen in der Tabelle. Ein positives μ verkleinert hier den Betrag, weil der Ausgangsimpuls negativ ist und nie überschossen wird.

| Ordnung | Direkte Vorgänger | Zusätzliche Koeffizienten mit Adresse | Zulässige Bereiche | Freies μ, nach aussen gerundet |
|---|---|---|---:|---:|
| beide | 10 | keine | 56 | −0,002050 bis −0,001779 |
| beide | 10, 21 | +1 an 21 | 56 | +0,0829 bis +0,0866 |
| beide | 10, 23 | −9 an 21 und +1 an 23 | 56 | −0,7395 bis −0,7114 |
| N25 | 10, 24 | +16 an 21, −9 an 23, +1 an 24 | 24 von 28 | +0,8838 bis +0,8840 |
| N26 | 10, 24 | −9 an 21 und +1 an 24 | 28 | −0,7395 bis −0,7119 |
| N26 | 10, 23, 24 | +16 an 21, je +1 an 23 und 24 | 28 | +1,4675 bis +1,5271 |
| N26 | 10, 25 | −8 an 21, je −9 an 23 und 24, +1 an 25 | 28 | −1,7457 bis −1,6710 |

Insbesondere kehrt sich die Reaktion für dieselben Kennungen 10 und 24 zwischen N25 und N26 um. In N25 liegt 23 vor 24. In N26 sind 23 und 24 unvergleichbar. Die Änderung betrifft die gesamte aktive Schichtstruktur.

Bei den vier gesperrten N25-Fällen mit 10 und 24 und der früheren Feldregel Eingang wäre t_X um rund 0,01487 früher als t₂₄. Die Gleichungen haben eine algebraische Lösung, aber X darf an diesem Punkt nicht entstehen. Es gibt keine Umbuchung auf der Bank. Der Vergleich lässt alle vier Fälle schon vor dem Einschalten aus.

### Seitenzeiten und Material

Die früheren Zeitlasten an 8, 9 und 10 variieren unabhängig zwischen −10⁻⁶ und +10⁻⁶. Die Seitenorte 21 und 23 bis N−1 sind mit dieser Kette unvergleichbar. Ihre Werte stammen ausschliesslich aus der unbelasteten Präparation in #552. Die Kontrollrechnung benutzt die alten Koeffizienten einschliesslich der Korrektur an 22 → 21. Für innere Seitenorte folgt die Zeit aus 19 + Σ Cₐᵢ(tᵢ−tₐ)² = 0. Am Seitenende gilt die separate Randgleichung mit w = 2⁻²⁰. Alle 28 archivierten Zeitintervalle liegen in den neu berechneten Einschliessungen.

Bei 21 sind zwei Wurzeln zeitlich zulässig. Die hier verwendete Auswahl der unteren Wurzel im N25-Archiv und der oberen im N26-Archiv ist eine mitgelieferte Präparationsangabe. Es wird keine Ableitung dieses Bits aus lokaler Ordnung behauptet. Die spätere Anzahl von Ereignissen wird am neuen mechanischen Kontakt nicht benötigt.

Die 13 alten Materialwege liefern zusammen 3/4 an 10. Ohne neue Quelle und Umverteilung abgeschlossener Kanten kann allein 10 diesen Strom an X abgeben. Die passive Marke 1/16 bleibt erhalten. Die Seiten tragen Zeitkontakte und keinen erfundenen Materialwert. Für sie stehen höchstens vier zusätzliche Zeitrotoren mit Anfangsimpuls null bereit. Die Stärken sind cₐ = Cₐ + (3/2⁴⁰)·1[a=10]. Insbesondere wird der Trägeranteil nicht mit der Zahl der Eltern vervielfacht.

Eine globale Neuoptimierung wäre ein anderes Problem. Der im Wegmodell von #549 an 19 ankommende Weg 7 könnte bei mindestens einem Seitenelternort über 21 umgelenkt werden. Würde man k Kanten von 21 bis zu diesem Elternort durchlaufen, hätte die neue Teilroute 2+k statt 5 Kanten. Die Differenz der Ableitungen des quadratischen Stromanteils ist −k−y₇, wobei y₇ > 0,08604 bis auf den zertifizierten Radius. Die entfernten Feldterme korrigieren dies nach oben um höchstens 5·2⁻³⁸·16²/2. Eine Umlenkung von 1/100 unmarkierter Menge senkt diesen alten Wirkungsanteil bei festem Feld um mehr als 0,00051. Das Skript prüft 40 topologische Alternativrouten unter Voraussetzung eines zulässigen X. Die Variation würde bereits 19 → 7 ändern. Sie steht der zukunftsgerichteten Regel nicht zur Verfügung. Es handelt sich um einen Vergleich im Wegmodell, nicht um eine zusätzliche Variation der mechanischen Kopplung.

## 2 · Unveränderte lokale X6-Wirkung

Wir bezeichnen mit u den festgehaltenen Materialwert an 10. d = t_X−t₁₀, v = w/S−1 und U sind die drei freien Felder von X. Es gelten S = w₇, H = κm, rₐ = t₁₀−tₐ sowie

    c = Σ cₐ              A = Σ cₐ rₐ               D = Σ cₐ rₐ²
    P₁ = A+c d           P₂ = D+2A d+c d²
    p = κ(U+1−d)         b = κ(U−v)                μ = H(U−u).

Aus der in #552 angegebenen Wirkung folgt für eine neue Zelle ohne Last und Endkraft, mit dem festen Volumenterm 19,

    G(d,v,U) = −w(19+P₂)/2 + H(U−u)²/2
               −κ(U+1−d)²/2 −κ(U−v)²/2.

Die drei partiellen Ableitungen lauten

    G_d = p−wP₁       G_v = b−S(19+P₂)/2       G_U = μ−p−b.

Im freien Fall verschwinden alle drei. Damit gilt exakt

    μ = wP₁ + S(19+P₂)/2.

Dies erklärt den Einfluss zusätzlicher Vorgänger. Ein positiver zeitlicher Nebenbeitrag kann die Reaktion umkehren, obwohl kein Material vom Seitenort kommt. Es ist die gemeinsame Lösung aller drei Zeilen, die das Vorzeichen entscheidet.

Für B = L = 0 ist b = S(19+P₂)/2, U = [H u + κ(1−d) + b]/(H−κ) und w = S(1+U−b/κ). Die zulässige Lösung ist eindeutig. Aus (m−2)U = m u + 1 − d − v folgt bei d > 0 und v > −1 zunächst U < 1,019. Wegen A > −103 und c ≥ −25 gilt p > −103−25d. Mit κ > 104 folgt d < 5. Auf [0,5] prüft Intervallrechnung die strikt negative Ableitung von p−wP₁ sowie verschiedene Vorzeichen bei 0,9 und 1,1. Intervall-Newton schliesst die eindeutige Nullstelle ein. Zuletzt werden 0 < w < 1 und t_X > tₐ für jeden Elternort geprüft.

## 3 · Was die alte Wirkung über einen Schalter aussagt

G enthält keine Rotorwinkel, keine mechanische Laufzeit und keinen Schaltweg. Fügt man nur freie Rotorenergien an, bleiben die Rotorimpulse konstant. Auch die negative Ableitung nach einem mitgeführten Eingang bestimmt zunächst eine Kontaktreaktion. Wie sie während eines endlichen Wegs mechanische Arbeit leistet, folgt daraus nicht. Die Bank aus #554 und #555 traf dafür bereits zusätzliche Annahmen.

Eine Rückwirkung benötigt eine Kopplung. Ist die Ableitung einer glatten Zusatzwirkung nach allen neuen Feldern auf einem offenen Bereich identisch null, dann verschwinden dort auch die gemischten Ableitungen dieser Feldzeilen nach den mechanischen Variablen. Diese Zusatzwirkung kann in diesem Bereich keine reziproke Feldreaktion vermitteln. Es besteht daher eine echte Lücke zwischen dem Feldgesetz und einer selbsttätigen mechanischen Rückgewinnung.

## 4 · Eine explizite Erweiterung für einen Hub

Die folgenden Festlegungen sind ein prüfbarer Modellvorschlag. Die zeitlichen Einzelreaktionen sind ℓₐ = −cₐ w(d+rₐ). Als Übersetzung benutzen wir die negativen Ableitungen der **ursprünglichen** Wirkung nach den mitgeführten Eingängen bei festem neuem t_X, v und U. Je ein Gegenrotor schliesst die Summe des Sektors.

    Jₜₐ = ℓₐ + p·1[a=10]           Jₜ* = wP₁−p
    Jᵤ₁₀ = μ                      Jᵤ* = −μ.

Andere Beiträge sind null. Im freien Fall verschwindet Jₜ*. In der gekoppelten Lösung darf dieser Anteil nicht weggelassen werden. Die positive Spannenergie der einzelnen Federn bei K = 2H ist

    C(z) = (Σ ℓₐ² + p² + μ²)/(4H),       z = (d,v,U).

Der schon in #554 vorhandene relative Vorratswinkel φ durchläuft eine Einheit. Die beiden gegenläufigen Schwungräder haben zusammen die Energie q²/2 mit q = φ̇ > 0. Die Arbeits- und Gegenrotoren haben Trägheit eins, Winkel θ und kinetische Energie ‖θ̇‖²/2. Für den Weg 0 ≤ φ ≤ 1 wählen wir glatte Profile

    s = 10φ³−15φ⁴+6φ⁵          h = 64φ³(1−φ)³.

Vorher gilt s = h = 0, danach s = 1 und h = 0. Wert, erste und zweite Ableitung passen an den Übergängen. Die Kennlinien nutzen den vorhandenen Winkel, keine von aussen eingespeiste Uhrzeit. Der Anfang am Ort X bleibt eine vorgegebene Kontaktgelegenheit. Die Profile wählen keine Ereignisse aus.

Mit der freien Lösung z₀, der Schaltbarriere W = 1 und Λ = H oder 4H lautet die **erweiterte** Lagrangefunktion

    ℒ = (‖θ̇‖² + φ̇²)/2 − Λ[G(z)−G(z₀)] − s J(z)·θ̇ − h[C(z)+W].

Die Faktoren Λ sind bewusst gewählte Umrechnungen in Modellgrössen. Weder ihre Werte noch die Kennlinien folgen aus G. Der Referenzwert G(z₀) setzt die Energiedifferenz am Beginn auf null. Die absolute Erzeugungsenergie einer neuen Zelle ist dadurch nicht bestimmt.

Da θ zyklisch ist, ist der kanonische Impuls P = θ̇−sJ konstant. Der mechanische Impuls ist Π = P+sJ. Beim offenen Kontakt wirkt somit auch der Term s(DJ)ż in der Impulsänderung. Die Summe der mechanischen Impulse jedes Sektors bleibt erhalten. Im Startzustand ist P genau die aus #554 übernommene Belegung.

Nach Eliminieren der zyklischen Geschwindigkeiten bei festem P lautet das reduzierte Potential

    Ψ = Λ[G(z)−G(z₀)] + ‖P+sJ(z)‖²/2 + h[C(z)+W].

Alle drei Feldgleichungen werden gleichzeitig für jeden Schaltwinkel gelöst.

    Λ∇G + s(DJ)ᵀΠ + h∇C = 0.

Die drei Felder sind algebraische Freiheitsgrade ohne zusätzliche eigene Trägheit. Vollständige Rückwirkung meint hier alle Variationen dieser erweiterten lokalen Wirkung nach d, v und U. Die unveränderlichen früheren Kopien und ihre Energieversorgung werden nicht nachträglich variiert. Würde man sie selbst beweglich machen, enthielte die Ableitung der Gesamtwirkung auch die Ableitungen von J und C nach den Kopien. Die gewählte mechanische Übersetzung J ist nicht diese gesamte Ableitung.

### Ausgeschriebene Gleichungen

Definiere Rₐ = Πₜₐ−Πₜ*, Rᵤ = Πᵤ₁₀−Πᵤ* und

    Aₐ = s Rₐ + h ℓₐ/(2H)
    Aₚ = s R₁₀ + h p/(2H)
    Aᵤ = s Rᵤ + h μ/(2H).

Damit folgen die drei gekoppelten Zeilen

    Λ(p−wP₁) − w Σ cₐ Aₐ − κAₚ = 0
    Λ[b−S(19+P₂)/2] − S Σ cₐ(d+rₐ)Aₐ = 0
    Λ(μ−p−b) + κAₚ + H Aᵤ = 0.

Die letzte Zeile benutzt beide Rotorimpulse nach der momentanen Übertragung. Addiert man erste und letzte Zeile, erhält man

    μ [1+(2s²H+h/2)/Λ]
      = wP₁ + b + w Σ cₐAₐ/Λ − sH(Pᵤ₁₀−Pᵤ*)/Λ.

Die vorhandene negative Relativbewegung liefert den positiven Rückkopplungsbeitrag. Der neue Impuls wird nicht durch eine nachgereichte Liste von Gegenstössen eingestellt.

### Was der mathematische Nachweis sichert

Die Rechnung verwendet p, b und μ als Koordinaten mit U = u+μ/H, d = 1+U−p/κ und v = U−b/κ. Den in Aₚ explizit enthaltenen Anteil an p bringt sie in der ersten Zeile nach links. Sein Nenner ist 1−κ(2s²+h/(2H))/Λ > 0. Die zweite Zeile liefert b, die vorstehende Summe liefert μ. Diese Umstellung erhält die Lösungen.

Auf der Box |p| ≤ 4, |b| ≤ 3, |μ| ≤ 12 prüft das Programm die strikte Selbstabbildung für acht Teilbereiche von s und unabhängig 0 ≤ h ≤ 1. Für alle Parameter zusammen bleibt die Lipschitzschranke in Maximumsnorm unter 0,02. Das garantiert genau eine Lösung in dieser Box und eine stetige Fortsetzung der freien Startlösung. Über entferntere Zweige wird keine Aussage gemacht.

Die Krümmung der reduzierten Wirkung in U ist positiv, die in v bleibt negativ. Für die zweite Aussage verwendet der Test die obere Schranke −Λκ + (1+1/(2H)) Σ[S cₐ(d+rₐ)]² + [Σ S cₐ(d+rₐ)]². Der stationäre Punkt ist ein Sattel. Die gute Konvergenz der Fixpunktrechnung beweist keine dynamische Stabilität physischer Felder mit zusätzlicher Trägheit.

## 5 · Schaltenergie, Wärme und Zeit

Der Vorrat enthält zu Beginn des neuen Kontakts

    V₀ = 64 − ‖P‖²/2 − Q_alt,         Q_alt = (C₈ + C₉ + C₁₀)/16.

Die alten Wärmemengen bleiben gebunden. Zusätzliche anfangs leere Plätze besitzen keine kinetische Energie. Für den vorwärts laufenden Winkel legen wir folgende Wärmeabgabe je Winkeleinheit fest. Ein Strich bezeichnet die Ableitung nach φ. Der positive Teil wird mit [·]₊ bezeichnet.

    Q′ = [W s′ + C(z) [−h′]₊]/16,    Q(0) = 0.
    φ̇ = q,        q̇ = −∂φ Ψ|z − Q′
    ∂φ Ψ|z = s′ Π·J + h′(C+W).

Diese Zusatzkraft ist ein lokales, dissipatives Gesetz. Sie wirkt auf den Schaltwinkel. Die Wärme kommt zur reversiblen Schaltbarriere W h hinzu. Nur die durch das fallende Profil ausgelöste Entspannung wird anteilig dissipiert. Die Änderung von C durch die Felder ist bereits in der stationären Variation enthalten. Die Zahlen 1 und 1/16 sind Annahmen. Die Reibung wird nicht aus der konservativen X6-Wirkung hergeleitet.

Multiplikation der Winkelgleichung mit q liefert wegen ∇Ψ·ż = 0 exakt

    V(φ) + Ψ(z,φ) + Q_alt + Q(φ) = 64,     V = q²/2.

Das ist eine lokale Bilanz einschliesslich Wärme. Auf dem positiven Zweig bestimmt q = √(2V) die Bewegung ohne vorgegebenen Zeitplan. Die Höhe der Schaltbarriere erreicht eine Einheit. Dieser Anteil kehrt beim Absenken vollständig zurück. Die Schaltwärme pro Hub beträgt genau 0,0625. Die Federwärme ist ein Integral über die gesamte fallende Flanke und hängt von den mitbewegten Feldern ab.

Die Änderung der kinetischen Energie im Zeitsektor ist die Summe der Terme sJᵢ(Pᵢ+sJᵢ/2) über alle Zeitadressen einschliesslich Gegenrotor. Im Materialsektor ist sie sμ(Pᵤ₁₀−Pᵤ*+sμ). Das führt am Hubende zu

    ΔV = −ΔE_Zeit − ΔE_Material − Λ ΔG − 1/16 − Q_Feder.

Alle Differenzen beziehen sich auf denselben offenen Anfangszustand. Für numerische Stabilität liefert die Expansion um z₀ mit ∇G(z₀) = 0 folgende exakte Formel. Das Gewicht w im letzten quadratischen d-Term ist das jeweils aktuelle Gewicht. So bleibt auch der gemischte kubische Term enthalten.

    2 ΔG = (Δμ)²/H − [(Δp)²+(Δb)²]/κ
            − w c (Δd)² − 2 S Δv P₁(z₀) Δd.

Beim freien Vergleich aus #555 gibt es keinen Schaltwinkel. Dort wird der kinetische Zuwachs nach Übertragung von J(z₀) samt C(z₀)/16 vom Vorrat abgezogen. Die Schaltrechnung und die freie Übertragung sind alternative Fortsetzungen desselben Anfangsbestands.

**Durchgehende Kontrolle.** In jedem von 16 Teilintervallen des Hubs wird der ganze Feldzweig eingeschlossen. s steigt durchgehend. h steigt bis zur Mitte und fällt danach. Auf einer fallenden Teilstrecke wird die Spannweite von C mit der bekannten Abnahme von h multipliziert und durch 16 geteilt. Die Grenzen werden über die Strecken addiert. Die Berechnung kontrolliert für jedes Intervall die Zeitordnung, das Gewicht, die Krümmung und den Vorrat einschliesslich zwischenzeitlich gespeicherter Energie. Für Λ = H gilt durchgehend V > 15,38, für Λ = 4H gilt V > 11,85. Beides liegt über der Mindestreserve 1. Zudem gilt V < 38. Der Schalter bleibt unterwegs nirgends stehen.

### Passt der Schaltvorgang in das Zeitfenster?

Die Zeitordnung verlangt t_X > max tₐ über alle direkten Vorgänger. Unabhängig davon beträgt die mechanische Laufzeit des Winkelhubs

    τ = ∫₀¹ dφ / √(2V(φ)),     1/√(2V_max) ≤ τ ≤ 1/√(2V_min).

Als **nachträgliche Zusatzprüfung** nehmen wir an, der Hub starte beim spätesten Vorgänger, müsse bis zum endgültigen t_X abgeschlossen sein und eine mechanische Einheit entspreche einer Einheit des Feldzeitwerts. Dann reichen die jeweiligen Schranken für eine strikte Entscheidung in allen 276 Bereichen. Pro Skala erfüllen 252 die Bedingung. Bei N25 mit den Vorgängern 10 und 24 sind die 24 zeitlich zulässigen Fenster zu kurz. Der Abstand liegt dort bei etwa 0,0942 beziehungsweise 0,0924, während selbst die grobe untere Zeitschranke 1/√76 über 0,114 liegt. Die vier schon vorher gesperrten Fälle sind separat zu zählen. Eine unabhängige Eichung der beiden Zeiten fehlt. Die algebraische Ordnung allein beweist daher keinen rechtzeitig abgeschlossenen mechanischen Hub.

## 6 · Was nach der Rückstellung bleibt

Am Ende des untersuchten Hubs sind s = 1, h = 0 und beide Profilableitungen null. Das Drehmoment auf die Vorratswelle verschwindet. Die Felder bleiben mit den belasteten Arbeitsrotoren gekoppelt. Es gilt weiterhin

    Λ∇G + (DJ)ᵀ(P+J) = 0.

Der Winkel ist als fortlaufende Wegkoordinate verwendet. Eine selbsttätige Verriegelung oder die kostenfreie Löschung dieser Kopplung wurde nicht vorausgesetzt.

Zur Gegenprobe verlängern wir die Profile auf dem Weg von 1 bis 2 mit s(2−φ) und h(2−φ), während der Kontakt noch offen ist. Die Schaltwärme verwendet jetzt W|s′|/16. Die fallende Flanke von h liegt auf dem zuvor ansteigenden Stück. Beide Wärmeintegrale werden separat eingeschlossen. Der Vorrat des Vorlaufs abzüglich der gesamten Zykluswärme liegt überall über 1. Deshalb kann auch dieser Rückweg durchlaufen werden.

Am Ende ist s = h = 0. Der kanonische Impuls ist konstant geblieben, also ist Π wieder genau P. Die eindeutige Lösung im geprüften Bereich ist erneut z₀. Beide kinetischen Sektoren und der Feldanteil haben ihre Ausgangsenergie. Im Vorrat fehlen jetzt genau die Verluste des Zyklus, in allen Fällen **mehr als 0,125 und weniger als 0,126** Einheiten.

Allgemein gilt für diese Form der Geschwindigkeitskopplung bei konstantem P, dass ein am Ende identischer Wert von sJ auch die ursprünglichen mechanischen Impulse wiederherstellt. Hier kehrt zusätzlich die Feldenergie zum Startwert zurück. Der Befund betrifft diesen geschlossenen Weg im selben Kontakt. Eine Wechselwirkung mit einem weiteren Speicher, eine irreversible Übergabe oder ein Wechsel des Feldzweiges wäre gesondert herzuleiten und zu bilanzieren. Nach der Festschreibung von X darf eine Rückstellung seine Werte nicht mehr ändern.

## 7 · Resultate und Gegenrechnungen

Die acht Präparationen kombinieren N25 und N26 mit den vier früheren Werten 2042, 2045, 2051 und 2054. Dieses Präparationskennzeichen W ist vom Barrierenwert W = 1 zu unterscheiden. Jede Präparation wird mit sieben früheren Feldregeln und allen möglichen direkten Vorgängersätzen geprüft. Die vier N25-Präparationen liefern je 28, die vier N26-Präparationen je 42 Bereiche. Jeder Bereich umfasst drei unabhängige kontinuierliche Lasten. Es handelt sich um alternative Modellrechnungen, keine statistische Stichprobe.

* **Freier Kontakt.** Bei mehreren direkten Vorgängern sinkt der Betrag des Materialimpulses an 10 in 108 der 220 zulässigen Bereiche. In 112 wächst er. Vier weitere sind gesperrt. Bei 10 allein wächst er in allen 56 Bereichen. Der stärkste freie Abbau liegt in N26 mit 10, 23 und 24 zwischen 20,628 und 21,485 Prozent. In den 108 entlasteten und zusätzlich in den 56 Bereichen mit einzigem Vorgänger 10 gewinnt der Vorrat Energie.
* **Zusatzwirkung mit Λ = H.** Der Betrag sinkt um 29,32 bis 45,98 Prozent. Der Vorratsgewinn liegt zwischen 4,985 und 14,630 Energieeinheiten. Davon ist die gebundene Feldenergie von 1,319 bis 7,565 bereits abgezogen. Alle drei neuen Felder ändern sich gegenüber z₀. Für Δd gelten die Schranken 0,00214 und 0,01171, für Δv 0,00392 und 0,00929, für ΔU 0,00393 und 0,00923. Es gilt Δw = S Δv.
* **Kontrolle mit Λ = 4H.** Bei 248 Bereichen steigt der Vorrat. Die 28 Bereiche in N26 mit den Vorgängern 10 und 25 verlieren zwischen 5,487 und 6,217 Einheiten, obwohl der Betrag des Materialimpulses um 2,89 bis 2,99 Prozent sinkt. Kein getesteter einzelner Vorwärtshub entlädt Kanal 10 vollständig.

Ein Zahlenbeispiel zeigt den Grund. Für N26, Präparation 2042, feste Quelle und die Eltern 10 und 25 gibt der Materialsektor bei Λ = H rund 13,249 Einheiten ab. Die Zeitrotoren nehmen 0,361 auf, das neue Feld bindet 7,560 und rund 0,063 werden zu Wärme. Der Vorrat gewinnt rund 5,265. Bei Λ = 4H gibt das Material nur rund 1,704 ab, während das Feld schon rund 7,669 bindet. Einschliesslich Zeitrotoren und Verlusten sinkt der Vorrat um rund 6,208.

### Prüfverfahren

Die Intervallrechnung nutzt die nach aussen gerundeten Festkommazahlen der Vorstudie. Gemeinsam auftretende frühere Lasten werden, wo verfügbar, über dieselben linearen Koeffizienten mit Restschranken in A und D ausgewertet. Die Seitenbeiträge kommen anschliessend hinzu. Für die 56 Fälle mit 10 allein wurde die Überlappung mit den publizierten Intervallen für d, w, U, μ und Nettoenergie kontrolliert.

Ein zweiter Lösungsweg berechnet die drei Feldgleichungen mit einem Newton-Verfahren direkt in verschobenen Feldkoordinaten. Er startet ohne die Resultate der Intervalllösung. Für jede der 280 Konfigurationen werden die 27 Lasttripel aus −10⁻⁶, 0 und +10⁻⁶ geprüft. Von 7 560 Kombinationen sind 7 452 zeitlich zulässig und 108 dienen nur der Diagnose. Die drei Alternativen ergeben 22 680 Lösungen. Ein komplexer Differenzschritt kontrolliert 68 040 Komponenten des Gradienten von G beziehungsweise Ψ/Λ mit einer Toleranz von 10⁻¹⁰. Für d, v, U und μ erfolgen 90 720 Vergleiche mit den Intervallen bei derselben numerischen Toleranz.

Weitere 11 592 Komponenten werden an sieben inneren Winkelstellungen für beide Kopplungsskalen in den 276 freigegebenen Bereichen direkt aus der skalaren Wirkung geprüft. Diese Zusatzsonden verwenden Mittelwerte der Eingangsintervalle. Sie müssen keiner einzelnen früheren Lastfolge entsprechen. Die Nachrechnung teilt Eingangsarchiv und Modellannahmen mit dem Hauptverfahren. Sie ist eine interne Kontrolle und keine externe Replikation.

**Offene Frage.** Kann ein weiterer lokaler Freiheitsgrad den geänderten Impuls beim Abschluss des Kontakts dauerhaft übernehmen, während der Schalter wiederverwendbar wird und die Energie dieses Vorgangs vollständig mitgezählt wird? Dafür braucht es auch eine unabhängig festgelegte Beziehung zwischen Laufzeit und Feldzeit. Die gemeinsame Auswertung von Masse, Eigenzeit und Arealradius an einem einzigen Zustand bleibt offen.
