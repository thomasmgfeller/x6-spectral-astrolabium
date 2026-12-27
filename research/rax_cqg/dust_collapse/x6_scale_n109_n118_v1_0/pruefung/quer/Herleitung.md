# N112 · Bleiben die wachsenden Moden bei Querwegen bestehen?

**Ja, im gleichförmigen Innern beider Stationsketten.** Wir führen den [Stationsgraphen aus N103](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/4e72638d73114c8e6112bdcc8b349490be9c71ff/research/rax_cqg/dust_collapse/x6_scale_n99_n108_v1_0/pruefung/bilanz/Herleitung.md) mit Schritt 1/16 und Querabstand drei beliebig weit fort. Hier wirkt allein der X6-Anteil, ohne die ergänzten Oszillatoren. Die inneren Zeiten werden für den Vorwärtsversuch freigegeben. Der Anfang wird präpariert, am Ende wird keine zweite Bedingung gestellt. Die Rechnung gilt separat von der [einfachen Armrekursion](../stabil/Herleitung.md).

## Gemischte Variation

Wähle einen Stationsindex mindestens acht Schritte nach dem Start und vier vor dem Ende als relativen Nullpunkt. Für die Zeile A₀ in **relativer** Zählung genügen die Spalten 0 bis 4 auf beiden Seiten. Auf der eigenen Kette gibt es für Abstände eins bis vier die Koeffizienten 1, −9, 16, −8, auf der Gegenkette bei Abstand drei und vier die Werte 1 und 16. Ab Abstand fünf liegen mindestens vier Orte strikt dazwischen. Der [Prüfer](test.py) zählt die Intervalle neu. Alle hier verwendeten Spalten haben U = 17782/256. Die identischen ein- und ausgehenden gewichteten Differenzen gleichen sich im Innern aus.

Für die negative reduzierte Wirkung G = Σ Uⱼ²/4 in Einheiten zk suchen wir die Zeile der Hesse-Matrix. Wir wählen e als Einheitsrichtung an A₀ und f als gleichzeitige Änderung von Aₖ um eins und Bₖ um σ = ±1. Die vier Auswertungen mit a,b = ±1 liefern

    M(h) = Σ a b G(t + ha e + hb f) / (4h²),
    Hₖ(σ) = [4 M(h/2) − M(h)] / 3.

Da G höchstens quartisch ist, hat M nur einen konstanten und einen quadratischen Term in h. Bei h = 1/128 bleibt die Zeitordnung vergleichbarer Paare erhalten. Der konstante Term ist die gesuchte gemischte Ableitung. Vertauschen der Seiten lässt den Graphen und den Hintergrund invariant. Daher hat die Zeile der Gegenstation bei diesem Versuch das σ-Fache der Antwort von A.

| σ | 128 H₀ | 128 H₁ | 128 H₂ | 128 H₃ | 128 H₄ |
|---|---:|---:|---:|---:|---:|
| +1 | 310600 | −8261 | 80682 | −154481 | −73240 |
| −1 | 318216 | −14105 | 82980 | −136431 | 219720 |

## Zwei verschiedene Instabilitäten

Die Zeilen sind spiegelsymmetrisch. Für den Ansatz xⱼ = rʲ, y = r + 1/r lautet die Bedingung mit den Tabellenwerten aₖ

    P(y) = a₀ + a₁ y + a₂(y²−2) + a₃(y³−3y) + a₄(y⁴−4y²+2) = 0.

**Gleichsinnig.** P(−4) = −4702356 und P(−3) = 238535. Die dazwischenliegende Nullstelle liefert ein negatives r mit Betrag grösser als (3+√5)/2. Die Auslenkung dieses Modus wechselt mit jedem Schritt das Vorzeichen.

**Gegensinnig.** Das Polynom ist

    P(y) = 219720 y⁴ − 136431 y³ − 795900 y² + 395188 y + 591696.

Die Werte an −2, −1 und 0 wechseln zweimal das Vorzeichen. Die Koeffizientenfolge von P(−y) hat zwei Vorzeichenwechsel, also nach der Vorzeichenregel von Descartes höchstens zwei positive Nullstellen mit Vielfachheit. Damit sind die beiden negativen Nullstellen von P einfach. Für y ≥ 0 ist P positiv. Dazu haben für z = 3/2 sowohl (1+u)⁴ P(zu/(1+u)) als auch P(z+u) nur positive Koeffizienten, siehe [Protokoll](Lauf.txt). Für u ≥ 0 decken die beiden Argumente die ganze Halbachse ab. Die zwei weiteren Nullstellen sind also nichtreell. Zu jeder gehört ein reziprokes Paar r. Auf dem Einheitskreis wäre y reell, daher hat genau eine der beiden Lösungen Betrag grösser als eins.

**Anregung.** In jeder Teilbewegung lässt sich die jeweils neueste Zeit vier Schritte später berechnen, da a₄ ungleich null ist. Für einen einzelnen Einheitsimpuls in der Last p = Hx aus Ruhe beginnt die Antwort mit 128/a₄. Die erzeugende Funktion ab diesem ersten Eintrag ist

    128 / [a₄ + a₃ s + a₂ s² + a₁ s³ + a₀ s⁴ + a₁ s⁵ + a₂ s⁶ + a₃ s⁷ + a₄ s⁸].

Jedes gefundene wachsende r liefert eine Polstelle s = 1/r innerhalb des Einheitskreises. Der Zähler kann sie nicht aufheben. Die Koeffizienten wachsen daher im Betrag entlang einer Teilfolge exponentiell. Der Test rechnet die ersten 64 Antworten in Brüchen nach. Das ist ein Befund über die lineare Fortschreibung bei unbegrenztem Horizont. Er entscheidet weder über eine dynamische Stütze mit Rückkopplung noch über die Grösse endlicher nichtlinearer Auslenkungen oder ein beidseitig festgehaltenes Experiment.
