# Das Gewicht aus dem vollständigen Uhrensatz

**Ergebnis.** Für die 51 Geschichten aus #543 ist die Reihenfolge von w₈ und w₉ aus den 22 bzw. 23 freien Zeitkoordinaten derselben Stellung W = 2051 bestimmbar. Bei Rundung auf 26 Nachkommastellen entscheiden die geprüften Intervalle alle 51 Fälle richtig. Über die physikalische Machbarkeit einer so genauen Messung sagt die Rechnung nichts aus. Die Zeitwerte an 8, 9 und 10 sowie am Ende T gehen ein. Damit ist dies eine gleichzeitige Auslese und keine Prognose allein aus den früheren Stellungen.

## 1. Was der einzelne Uhrenkontrast enthält

Setze pᵢ = tᵢ−tᵢ₋₁, A = p₉−p₈, D = w₉−w₈, s = w₇ und Eᵢ = 19 + Σⱼ Cⱼᵢ(tᵢ−tⱼ)². Mit J₈ bezeichnen wir die zeitliche Reaktion des Volumenterms an 8. Die freien Gewichtszeilen und die Zeitzeile an 8 ergeben für die beteiligten Randstufen

    qᵢ = wᵢ/s − 1 + sEᵢ/(2κ),
    fᵢ = κ(qᵢ − pᵢ + 1) = κ(wᵢ/s − pᵢ) + sEᵢ/2,
    J₈ + f₈ − f₉ = 0,
    D = s [ A + (J₈ − s(E₉−E₈)/2)/κ ].

J₈ enthält noch w₈, w₉ und w₁₀. Die Gleichung erklärt, warum das Vorzeichen von A irreführen kann. In 25 Geschichten sind A und D positiv, in vier negativ. In 22 Fällen ist A positiv und D negativ. Dies widerlegt die direkte Vorzeichenregel. Die Zählung allein beweist keine allgemeine Unmöglichkeit einer Funktion D(A).

## 2. Ein Gleichungssystem ohne freie Feldwerte

Die Auslese setzt die bekannte Ordnung N25 oder N26, die gemeinsame Zeitskala, t₀ bis t₂, W und die festen Modellwerte aus #543 voraus. Insbesondere sind w₀ bis w₃ = 1/8, w₇ = s, w_T = 2⁻²⁰ und die Nullgewichte auf Z = {15,17,20,22} vorgegeben. T = N−1. Freie Gewichte, die vier Feldwerte, Material- und Präparationsparameter sowie ein Vorzeichen werden dem Leser nicht übergeben.

Die frühere Arbeit [#534](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/534) nutzte bereits lineare Zeitgleichungen für die Gewichte. Deren Auswahl enthielt die Zeitzeile 7. Im jetzigen Modell greift dort das Randfeld an. Auch die Bedingungen an den Stellern haben sich geändert. Wir verwenden alle Zeilen i aus 3 bis T−1 ausser 7, 8, 9, 10, 20 und 21. Die ersten vier Auslassungen und der Verzicht auf T entfernen die Feldterme. Die Zeilen 20 und 21 wurden nach numerischen Vorversuchen zur Konditionierung weggelassen.

Für jede Kante a → j schreibe in Zeile i den Beitrag

    (δᵢₐ − δᵢⱼ) Cₐⱼ (tⱼ−tₐ) wⱼ.

Dazu kommen an 3 die Last W−2048−K(t₃−19/6) und an i in Z der Term −K(zᵢ−Σⱼ∈Z zⱼ/5) mit zᵢ = tᵢ−τᵢ. Die Summe ist null. Verschiebt man alle konstanten Terme einschliesslich der festen Gewichte auf die rechte Seite, so bleibt M(t) w = b(t) mit 15 bzw. 16 freien Gewichten. Für ℓ = e₉−e₈ genügt das duale System

    M(t)ᵀ v = ℓ,      D = vᵀ b(t).

Die Rechnung benutzt keine Feldgleichung zur Schätzung von κ. Die verwendeten Zeilen gelten in jedem stationären Zustand des aktuellen Modells. Die Auslese setzt die Existenz eines solchen Zustands voraus und prüft dessen vollständige Zulässigkeit nicht selbst.

## 3. Was die Zeitauflösung erlaubt

Seien y die Anzeigen und |yᵢ−tᵢ| ≤ ε. Der Vektor v wird aus M(y) berechnet. Bei festem wahrem w hat jede Kante mit 0 ≤ wⱼ ≤ 1 höchstens den Fehler 2|Cₐⱼ| ε. Setze Lᵢ gleich der Summe von 2|Cₐⱼ| über die an i anliegenden Kanten, erhöht um K an 3 und 7K/5 an den verwendeten Stellern. Der letztere Faktor ist die absolute Zeilensumme der 4×4-Stellermatrix. Es folgt direkt

    |vᵀb(y)−D| = |vᵀ[b(y)−M(y)w]| ≤ ε G(y),     G(y) = Σᵢ |vᵢ| Lᵢ.

Diese Schranke berücksichtigt endliche Fehler. Nur bei einem vollständig positiven oder negativen Intervall entscheidet der Leser. Für jede Stellenzahl wird neu aus den Zentren gerundet und der Abstand zur Zellgrenze gegen den Einschlussradius aus #543 geprüft. Danach erfolgt die Kontrolle der D-Intervalle anhand der Referenz einschliesslich des doppelten Radius.

| Nachkommastellen | 12 | 13–14 | 15 | 16 | 17–19 | 20–22 | 23–25 | 26–27 und 30 |
|---|---|---|---|---|---|---|---|---|
| Entschieden von 51 | 17 | 18 | 31 | 35 | 39 | 43 | 47 | 51 |

Keine Entscheidung war falsch. Die 26 Stellen sind die erste erfolgreiche Stufe in dieser Versuchsreihe. Sie sind keine notwendige physikalische Auflösung.

## 4. Beliebige Störungen

Um jeden auf zwölf Stellen gerundeten Vektor y₀ betrachten wir alle y mit ‖y−y₀‖∞ ≤ 10⁻¹². Der wahre Zustand liegt höchstens 5·10⁻¹³ vom Anker entfernt. Für V = M(y₀)⁻¹ prüft das Programm V M(y₀) = I über den rationalen Zahlen. Die Steller gehen in b ein, weshalb bei der Störung der Matrix die Kanten allein genügen. Mit η = 10⁻¹² maxᵢ Σ 2|Cₐⱼ| < 320·10⁻¹² folgt

    ‖M(y)⁻¹‖∞ ≤ H = ‖V‖∞ / (1−η‖V‖∞) < 13,31,
    G(y) ≤ G(y₀) + ‖v(y₀)‖₁ η H maxᵢ Lᵢ < 385000.

Die zweite Zeile folgt aus der Differenz der beiden Inversen. Damit ist die Matrix auch für die wahren Zeiten invertierbar. Bei beliebigen Fehlern bis 3·10⁻²⁷ pro Uhr bleiben alle 51 Vorzeichenentscheidungen gesichert. Denn 2·385000·3·10⁻²⁷ < 2,5·10⁻²¹ < |D| in jeder Referenz. Der Faktor zwei deckt die mögliche Verschiebung des Schätzwerts und die Halbbreite des ausgewiesenen Intervalls ab.

## Reproduktion

Im Paketverzeichnis genügt `python3 -I -B -S rekonstruktion/leser.py`. Der Lauf vergleicht die Resultate byteweise mit `leser.json`. Unter interval_1e_minus35 stehen die nach aussen gerundeten ganzzahligen Grenzen in Einheiten 10⁻³⁵ und die Entscheidung. inv_upper_milli gibt die Inversenschranke in Tausendsteln an. Die Referenzradien stammen aus dem unveränderten Paket unter vorstudie.

Mit der Option `--lesen` akzeptiert das Programm eine JSON-Eingabe über die Standardeingabe. Das Feld zeiten enthält t₃ bis t_T in Indexreihenfolge als Dezimalstrings, das Feld fehler die gemeinsame absolute Fehlerschranke als Dezimalstring. Das Programm erwartet die beiden festgelegten Ordnungen und eine reguläre Matrix. Eine singuläre Matrix wird als Fehler gemeldet.
