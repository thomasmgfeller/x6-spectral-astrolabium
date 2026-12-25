# N14 · Kann eine gemeinsame Endbedingung den Versatz auswählen?

**Ein reiner Summenhalter lässt keine der geprüften Lösungen mit freier Differenz zu. Eine lineare Rückstellung kann je Stamm genau einen Versatz auswählen. Die dafür erforderlichen Steifigkeitsbereiche beider Stämme sind disjunkt.** Die beiden Aussagen beziehen sich ausschliesslich auf die vorab festgelegten Anschlussmodelle und die zertifizierten Bänder.

## Ein zusätzlicher virtueller Freiheitsgrad

In [I1.36](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/x6_scale_i1_40_v1_0/pruefung/a36/Herleitung.md) besitzen die Hilfsenden U und V die Uhrwerte 8−δ und 8+δ sowie dasselbe Gewicht w = 2⁻²². Der Schalter legt k = 896 für N25 und k = 505 für N26 fest. Wir belassen die bisherigen Gleichungen und suchen innerhalb ihrer Lösungen nach der Verträglichkeit mit einem weiteren Anschluss. Es gilt

    δ = (k+η) 10⁻¹⁴,   −1 ≤ η ≤ 1,
    1941 ≤ D ≤ 1942,75,   |a| ≤ 1,5 · 10⁻⁹.

Ein idealer Halter der Summe übt an beiden Enden dieselbe Reaktion aus. Bei der virtuellen Verschiebung (−dδ,+dδ) leistet er deshalb keine Arbeit. Bleibt diese Richtung frei, muss zusätzlich die Differenz der beiden Endableitungen verschwinden. Das ist eine neue physikalische Randannahme. Die Definition des Versatzbands selbst liefert sie nicht. Sämtliche übrigen Variablen werden bei dieser **partiellen Variation** festgehalten. Es wird keine totale Ableitung entlang einer Familie mit beweglichen offenen Ausgängen benutzt.

## Die beiden Spalten der Wirkung

Die Enden sind maximal. Nur ihre eingehenden Terme hängen explizit von U oder V ab. Für U sind die Koeffizienten an 0, 1, 2 und 17 gleich −8, −9, 1 und 1. Bei V steht 20 anstelle von 17. Aus der Wirkung mit Vorzeichen wie in [N11](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/41a80711225001fc3fcaef4713e744079c5bf102/research/rax_cqg/dust_collapse/x6_scale_n7_n12_v1_0/pruefung/n11/Herleitung.md) folgt für jeden Endort j

    Jⱼ = −w Σᵢ cᵢⱼ (tⱼ − tᵢ).

Die Summe der Koeffizienten ist jeweils −15. Mit S = 2²¹ und den beiden Quellenwerten t₁₇,₂₀ = 39/8 + (a ∓ D/10¹⁷)/(4S) gilt identisch

    G = t₂₀ − t₁₇ = D/(2 S 10¹⁷) > 0,
    Jᵥ − Jᵤ = w (30δ + G).

Die übrigen Eingänge fallen aus der Differenz. Die symbolische Kontrolle benötigt deshalb keine Werte für w₁₆ oder w₁₉. Bei freier Differenz müsste δ = −G/30 gelten. Dieser Wert ist negativ. Die erlaubten Bereiche sind positiv. Keine Wahl des gemeinsamen Summenhalters beseitigt diesen Widerspruch.

## Symmetrischer linearer Anschluss

Der zusätzliche Randterm −κ(V−U)²/2 mit κ ≥ 0 hängt nur von der Differenz ab. Er ändert keine innere Gleichung bei festgehaltenen Enden. Die zusätzliche Stationaritätsbedingung lautet

    0 = w(30δ + G) − 4κδ,
    B = κ/w − 15/2 = G/(4δ).

Für festes positives B wird genau ein δ = G/(4B) ausgewählt. Für B ≤ 0 gibt es keine positive Lösung. Mit den Extremwerten δ₋, δ₊ und G₋, G₊ der jeweiligen Bereiche gilt für B

- bei wenigstens einem D das Intervall [G₋/(4δ₊), G₊/(4δ₋)],
- für sämtliche D gemeinsam das Intervall [G₊/(4δ₊), G₋/(4δ₋)].

Die zweite Zeile erlaubt, dass der gewählte Versatz mit D variiert. Die folgenden **äusseren** Grenzen sind auf ganze Einheiten ab- bzw. aufgerundet. Der Test entscheidet mit den ungerundeten Brüchen. Zur Auswahl einer Steifigkeit eignen sich die gerundeten Randwerte nicht.

| Stamm | (Jᵥ − Jᵤ) · 10²⁴ ohne Rückstellung | B · 10¹⁵ für mindestens ein D | B · 10¹⁵ für alle D |
|---|---|---|---|
| N25 | [64 015 388, 64 158 440] | [128 977, 129 383] | [129 093, 129 266] |
| N26 | [36 048 889, 36 191 941] | [228 641, 229 756] | [228 847, 229 549] |

Bereits die grösseren Intervalle sind disjunkt. Damit reicht kein einziges κ, auch wenn man D für beide Stämme getrennt wählen dürfte. Eine stammabhängige Auswahl von B würde zusätzliche Information einführen. Die Existenz eines Bereichs verrät ihren Ursprung nicht.

## Kontrolle und Aussagekraft

Das Programm wiederholt die beiden I1.36-Zertifikate und prüft die Spalten und die Reaktionsdifferenz als rationale Polynome. Die Produkte aus Enden und Mitte der drei Parameterbereiche ergeben 27 Punkte je Stamm. Für den freien Kanal, den Grenzwert κ/w = 15/2 und den rechnerisch kompensierenden Prüffaktor werden jeweils zentrierte Differenzen des vollständigen endabhängigen Paarterms mit Schritt 10⁻¹⁶ gebildet. Für quadratische Ausdrücke sind sie exakt. Die Probe wertet den Ausdruck auch knapp ausserhalb der Bandgrenzen aus, ohne dort eine stationäre Fortsetzung anzunehmen. Die Kompensation ist eine algebraische Positivkontrolle ohne Prognoseanspruch. Alle 162 Gleichheiten stimmen.

Eine umgekehrte Gesamtvorzeichenkonvention für die Wirkung erfordert auch das entsprechende Vorzeichen des Anschlusses. Die Resultate belegen weder mechanische Stabilität noch die physische Existenz eines Halters. Nichtlineare oder vorbereitungsabhängige Anschlüsse, andere Lösungszweige und ein eigenständiges stochastisches Mass bleiben offen. Die bisherigen stationären Lösungen mit vorgegebenen Endwerten und die N22-Gegenbeispiele bleiben erhalten. N14 liefert keinen vorwärts verfügbaren Leser und keine physikalisch begründete Verteilung über η.

[Plan](Plan.md) · [Programm](test.py) · [Prüfprotokoll](Lauf.txt) · Interne Prüfung, P3 HOLD.
