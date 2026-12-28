# Zwei entlastete Spitzen und die Last an der dritten Uhr

[Rechnung](test.py) · [Rationale Schranken](Lauf.txt) · [Elternbelegung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a9bcc2b18d09885c1c489a5e9e8f06ccb116c408/research/rax_cqg/dust_collapse/x6_scale_n159_n168_v1_0/pruefung/code/Lauf.txt) · [Ausgangsgleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/a9bcc2b18d09885c1c489a5e9e8f06ccb116c408/research/rax_cqg/dust_collapse/x6_scale_n169_n178_v1_0/pruefung/lokal/Herleitung.md)

## N179 · Tatsächlich belegte Zweige

Variante II enthält sechs Spitzen mit Elternabständen (3,3). Wir wählen zwei davon. Jede hat ihre eigene Kette e ≺ f ≺ g. Die beiden g sind die einzigen direkten Eltern des neuen Ortes h. Diese Auswahl, die Reihenfolge der Anbauten und alle Uhrzeiten werden vorgegeben. Alte Zeiten bleiben fest. Jede Zeile der Rechnung beschreibt den Zustand nach Hinzufügen eines maximalen Ortes. Ein Zeitverlauf zwischen diesen Zuständen ist damit offen.

Mit z = 1062/137 messen wir Gewichte in z/4096 und Wirkungsableitungen in z²/4096. Abstände beziehen sich auf die Uhr 13 an e. Für x = 1/64 bei f folgt aus N169

    U = 45/2,   V = 37/2 − 12x − x²,   W = 201/2 + x² + (64−2x)y + 8y²,
    E₀ = 2U + xV − 9yW = 0,
    F₀ = V(6+x) + W(y−x),   G₀ = −W(32−x+8y).

E, F, G bezeichnen die gesamten Reaktionen an e, f, g **je Zweig**. Die Gleichung für E₀ fällt für y > 0 streng und liefert y ≈ 0,04855757580528 an g. Beide Zweige teilen die älteren Eltern. Von diesen bis h liegen jeweils mindestens sechs Zwischenorte. Der zugehörige Koeffizient ist null. Bei t = 1/4 gilt daher

    H = 137/2 + 2[(t−y)² − 9(t−x)² + 16t²] ≈ 69,592389,
    E = 16tH ≈ 278,369554,   F = F₀ − 9(t−x)H,   G = G₀ + (t−y)H.

Der Faktor zwei im Gewicht entsteht durch die zwei Zweige. In der Ableitung nach einer der beiden e-Uhren trägt nur ihr eigener Zweig bei.

## N184 · Eine Last lässt sich weiterreichen

Ein Ort k folgt allein auf h bei v > t. Mit den Schichtkoeffizienten 1, −9, 16, −8 ergibt sich

    K(v) = 137/2 + (v−t)² + 2[−9(v−y)² + 16(v−x)² − 8v²],
    Eₖ = E − 8vK,   Fₖ = F + 16(v−x)K,   Gₖ = G − 9(v−y)K.

Beide e werden zugleich frei, wenn vK(v) = 2tH. Das kubische Polynom vK(v) − 2tH hat den Leitkoeffizienten −1 und negativen Wert bei null. Daher hat es mindestens eine negative Nullstelle. Die beiden positiven Vorzeichenwechsel im Prüfprotokoll erfassen somit alle positiven Lösungen. Beide sind gewichtszulässig.

| v, gerundet | K | Eₖ | Fₖ | Gₖ |
|---:|---:|---:|---:|---:|
| 0,508751616164 | 68,39525 | 0 | 506,42 | −3623,90 |
| 8,140829698583 | 4,27428 | 0 | 522,45 | −3651,92 |

Die exakten Nullen beziehen sich auf die Wurzeln. Beim kürzeren Abstand fügen wir anschliessend einen Ort ℓ allein über k an. Dann gilt

    L(w) = 137/2 + (w−v)² − 9(w−t)² + 2[16(w−y)² − 8(w−x)²],
    Eℓ = Eₖ,   Fℓ = Fₖ − 8(w−x)L,   Gℓ = Gₖ + 16(w−y)L.

Ein Vorzeichenwechsel von Fℓ belegt eine zulässige Wahl w ≈ 0,8603102103. Beide e und beide f sind dann zugleich frei. An jedem g verbleibt eine Reaktion zwischen −2651 und −2650. Die Konstruktion setzt passende Zeiten voraus. Sie liefert keine Regel, welche davon entsteht.

## N187 · Eine Schranke für jede weitere Fortsetzung über h

Betrachte D = 3E + 2F + G. Vor h ist D < −3127 und unmittelbar nach h ist D < −2571. Alle weiteren Geburten seien oberhalb von h mit positiven Gewichten, ohne zusätzliche Verbindungen zu den alten Zweigen ausserhalb der Vergangenheit von h. Verzweigungen und Wiedervereinigungen über h sind erlaubt. Die Zeiten der bestehenden Orte und ihre Gewichte bleiben erhalten.

Für einen neuen Ort bei u > t mit d Zwischenorten ab h sind die offenen Intervalle ab e, f, g jeweils um 3, 2, 1 grösser. Einsetzen der vier Schichtkoeffizienten gibt für die Änderung von D, geteilt durch das neue positive Gewicht,

| d | Beitrag pro Gewicht |
|---:|---:|
| 0 | −u + 9y − 32x < 0 |
| 1 | 16(x−y) < 0 |
| 2 | −8(u−y) < 0 |
| ≥ 3 | 0 |

Somit gilt auch für jedes mit nichtnegativen Gewichten normierte Mittel über solche Zustände **3⟨E⟩ + 2⟨F⟩ + ⟨G⟩ ≤ −2571**. Ein gemeinsames Verschwinden aller drei Mittel ist ausgeschlossen. Selbst der grösste der drei Absolutbeträge der Mittel ist mindestens 2571/6 = 428,5. Hier zählen die gesamten Reaktionen einschliesslich der Ausgangslasten von f und g.

Für e allein gelingt ein Ausgleich sogar ohne exakte Wahl einer der zwei Nullstellen. Bei v = 3/4 liegt Eₖ zwischen −131 und −130. Hält man erst den Zustand nach h und dann den nach k für Dauern Tₕ und Tₖ, verschwindet das Mittel von E bei Tₖ/Tₕ = E/(−Eₖ) zwischen 2 und 2,2. Die Dauern sind externe Gewichte. Die Rechnung sagt nichts über die Übergangszeiten, die Haltearbeit oder ein autonomes Langzeitmittel. Bewegliche Uhren, andere Anschlüsse und weitere Reaktionsquellen liegen ausserhalb der Schranke.

Der Prüfer schliesst die Wurzeln durch rationale Endpunktproben ein. Er überträgt die Intervallbreiten auf alle Folgegleichungen mit exakter Bruchrechnung. Der zulässige Bereich jedes normierten Gewichts ist (0, 4096/z).
