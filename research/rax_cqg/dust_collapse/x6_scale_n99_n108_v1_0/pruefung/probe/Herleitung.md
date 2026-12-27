# N108 · Vier Zahlen und eine zusätzliche Annahme

[Erster Commit mit Plan und Modell](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/1db5b72e746f7304f04890faea39213346585009) · [Plan](Plan.md) · [Prognosefunktion](modell.py) · [Zielgenerator](ziele.py) · [Eingaben und Ziele](Ziele.txt) · [Auswertung](test.py) · [Vorhersagen](Lauf.txt)

Die Vorhersagefunktion und das Protokoll wurden vor der Erzeugung der Testfälle auf dem Forschungsbranch festgelegt. Ein zweiter Agent erhielt den Plan und danach die Commit-ID als Saatwert. Er berechnete die Ziele getrennt vom Modellcode. Die Zielwerte waren bei der Auswertung zugänglich. Das ist ein interner, vorab festgelegter Rechentest an synthetischen Fällen mit bekannter Konstruktionsvorschrift. Eine verblindete Beobachtungsstudie oder externe Replikation liegt nicht vor.

## Weshalb der Test funktioniert

Mit der Konvention aus [N104](../dichte/Herleitung.md) ist Y(L) die mit der konstanten Dichte normierte Diamantenzahl im Mittel. Durch η = Lu erhält man für F = a⁴

    Y(L) = 32 ∫₀¹ min(u,1−u)³ F(Lu) du.

Jedes Monom ηʲ trägt sein positives Kernmoment mⱼ mal Lʲ bei. Bei Grad höchstens drei legt die Interpolation aus vier Werten das Polynom Y fest. Das Programm bestimmt Y(5), Y(6) und teilt die ersten drei Koeffizienten durch m₀, m₁, m₂. Damit berechnet es q(0) = 4 − 8 F₀ F₂/F₁² für Potenzkoeffizienten Fⱼ. Die Zielrechnung integriert beide Hälften direkt und berechnet q aus der Entwicklung in Eigenzeit. Y(5) und Y(6) sind Extrapolationen. q(0) ist eine Rückrechnung. Alle Zahlen sind exakte Brüche.

| Fälle | Treffer Y(5) | Treffer Y(6) | Treffer q(0) |
|---|---:|---:|---:|
| 32 kubisch | 32 | 32 | 32 |
| 32 mit Quartik | 0 | 0 | 0 |

Beide vorab gestellten Bedingungen sind erfüllt. In zwei quartischen Fällen kehrt sich sogar das Vorzeichen um. Das ist eine Beobachtung an diesen Fällen, keine geschätzte Fehlerwahrscheinlichkeit.

## Nachträgliche Diagnose

Die bekannte Normierung F₀ = 1 blieb in der Interpolation ungenutzt. Das liefert eine interne Warnung. Für den Interpolanten I gilt bei zusätzlichem Term dη⁴ exakt

    Y(L) − I(L) = d m₄ (L−1)(L−2)(L−3)(L−4).
    1 − I(0) = 1 − 4Y(1) + 6Y(2) − 4Y(3) + Y(4).

Diese Differenz ist genau der Fehler bei L = 5 und ein Fünftel des Fehlers bei L = 6. [Die Diagnose](diagnose.py) markiert alle 32 quartischen Fälle, ohne die Prognose zu ändern. [Protokoll](Diagnose.txt). Ein verschwindender Rest bestätigt keine allgemeine Modellwahl. Störungen wie in N107 können endlich viele Mittelwerte unverändert lassen. Für reale Zählungen fehlen eine Rauschregel und eine unabhängige Eichung.

Die Kernmomente setzen Dimension, Lichtkegel und Zeitkoordinaten voraus. Ein Verfahren für die Auswahl dieser Struktur durch X6 fehlt. Daher bleibt die autonome Prognose NOT_RUN.
