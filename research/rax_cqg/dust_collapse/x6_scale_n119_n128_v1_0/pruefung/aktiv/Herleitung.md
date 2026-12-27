# N128 · Wann verschwindet der letzte gespeicherte Wert?

Diese interne Gegenrechnung rekonstruiert die [aktive Zusatzregel](../stabil/Herleitung.md) als Zustandsmatrix. Vorausgesetzt sind die gemeinsame Befehlsfolge beider Stationen, korrekte Übertragung, exakte Koeffizienten und die lineare Fortschreibung im gleichförmigen Innern. Wir verwenden die Beschreibung und die Referenzergebnisse der Regel, aber keinen Programmaufruf aus der ersten Rechnung. Die Prüfung der Rücksetzungen bei ungleichen Kopien bleibt bei N124.

## Matrix der geschlossenen Schleife

Setze wⱼ = x[j+4]. Aus der Zeile D der jeweiligen Teilbewegung bilde die 8×8-Matrix F mit erster Zeile (−D₁,…,−D₈)/D₀ und darunter den ersten sieben Zeilen der Einheitsmatrix. Ferner seien e der erste Einheitsvektor und g = 128/D₀. Der Vektor vⱼ = (wⱼ,…,wⱼ₋₇)ᵀ erfüllt

    vⱼ = F vⱼ₋₁ + g e (pⱼ + uⱼ).

Bei j ist der letzte gemeinsame Messwert x[j−3] = wⱼ₋₇. Vom bekannten vⱼ₋₇ bis vⱼ liegen sieben Übergänge. Die Vorhersage ohne Fremdlast hat bei bekanntem Befehlsverlauf den ersten Eintrag

    eᵀ F⁷ vⱼ₋₇ + g Σ_{h=1,…,6} (eᵀ Fʰ e) uⱼ₋ₕ + g uⱼ.

Nullsetzen liefert die Befehlszeile K für den Zustand vor dem Schritt

    Sⱼ = (wⱼ₋₁,…,wⱼ₋₁₄, uⱼ₋₁,…,uⱼ₋₆)ᵀ,
    K  = (0,…,0, −eᵀ F⁷/g, −eᵀ F e,…,−eᵀ F⁶ e).

Die ersten sechs Komponenten sind null. Mit uⱼ = K Sⱼ ergibt sich Sⱼ₊₁ = A Sⱼ + B pⱼ. A hat als erste Zeile die mit Nullen ergänzte erste Zeile von F plus gK und als fünfzehnte Zeile K. Die übrigen Zeilen verschieben beide Speicher um einen Platz. B hat nur den ersten Eintrag g. Die 14 Zeitwerte umfassen auch die bereits rechnerisch erzeugten, noch nicht gemeinsam verfügbaren Werte. Das ist ein Zustand der gesamten Schleife.

## Exakter Test

Der [Prüfer](test.py) multipliziert jede der zwei 20×20-Matrizen in rationaler Arithmetik. Für beide gilt A¹⁹ ≠ 0 und A²⁰ = 0. Dasselbe gilt für die direkte Summe. Der Index 20 beschreibt das vollständige Leeren dieser Darstellung bei ausbleibendem Eingang, auch für beliebig gefüllte gemeinsame Anfangsregister. Er ist keine minimale Zahl benötigter Speicherplätze. Die sichtbaren Auslenkungen verschwinden früher.

Für einen einzelnen Einheitsimpuls bei j = 0 aus Ruhe geben Zeilen 1 und 15 von AⁿB die Werte wₙ und uₙ an. In beiden Sektoren sind genau x[4] bis x[10] und u[7] bis u[14] ungleich null. Der erste Befehl folgt damit drei Schichten nach der ersten Zeitabweichung. Das [Protokoll](Lauf.txt) enthält die nach unten gerundeten Millionstel.

| Einheitsimpuls | Spitze des Befehls, abgerundet | Summe der Befehlsquadrate, abgerundet |
|---|---:|---:|
| gleichsinnig | 1 371,130240 | 3 843 211,396493 |
| gegensinnig | 1,776362 | 11,988387 |

Eine Last von eins allein auf Arm A entspricht in jedem Sektor der Hälfte. Für die zurücktransformierten Armwerte ergibt sich Σ(u_A² + u_B²) als halbe Summe der beiden ungerundeten Sektorkosten, abgerundet 1 921 611,692440. Diese Kosten tragen die quadrierte Lasteinheit. Ohne Stellgliedmodell fehlt die Umrechnung in Energie. Die feste Streuregel aus N119 ist kein Bestandteil dieser aktiven Schleife.
