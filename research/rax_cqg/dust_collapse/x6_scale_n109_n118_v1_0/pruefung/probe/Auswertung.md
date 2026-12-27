# N118 · Wie oft bleibt die Richtung offen?

Der [Plan](Plan.md) und die [Regel](modell.py) lagen im [ersten Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/f9370fccb671fcac140e31cccbdd9c3f5e01a107) vor der separaten Zielrechnung fest. Die vier Funktionsfamilien, Fehlermuster und Erfolgskriterien waren den Beteiligten bekannt. Das ist eine interne Kontrolle ohne Verblindung.

## Getrennte Rechnung

[ziele.py](ziele.py) integriert auf jeder Hälfte des Diamanten das Produkt aus f und der dritten Potenz des Radius. Dieser ist links η−(c−s) und rechts c+s−η für Mittelpunkt c. Das Vorzeichen von η wechselt auf keiner offenen Hälfte. Die Integration erfolgt daher gliedweise als Polynom in η. Der Faktor 2/s⁴ normiert die Summe der Integrale. Erst danach kommt der vorgeschriebene Messfehler hinzu.

Für das Ziel verwenden wir die Eigenzeitentwicklung a(T) = 1 + vT + bT² + o(T²). Aus dT/dη = a folgt T = η + vη²/2 + o(η²). Koeffizientenvergleich von a(T(η))⁴ mit f ergibt 4v = 1 und 4(b+v²/2) + 6v² = C/2. Damit ist q(0) = −2b/v². Die Zielrechnung greift auf keine Prognosefunktion zu. [test.py](test.py) übergibt der Regel nur die drei Messwerte, s und δ. Sämtliche Rechnungen verwenden Brüche.

## Ergebnis

| Fehlergrenze | Fälle | q positiv entschieden | q negativ entschieden | Enthaltung | Falsche Entscheidung |
|---|---:|---:|---:|---:|---:|
| 0 | 60 | 20 | 20 | 20 | 0 |
| 1/65536 | 480 | 119 | 119 | 242 | 0 |
| Gesamt | 540 | 139 | 139 | 262 | 0 |

Alle Intervalle enthalten das wahre q. Je 30 Mal erreicht es den unteren bzw. oberen Rand. Neun Intervalle beginnen bei null, neun enden dort. In allen diesen Fällen enthält sich die Regel. Von den 262 Enthaltungen betreffen 108 den wahren Wert null. Die übrigen 154 betreffen eine tatsächlich positive oder negative Beschleunigung. Die [Häufigkeiten](Lauf.txt) beschreiben das festgelegte Gitter einschliesslich wiederverwendeter Geometrien mit verschiedenen Fehlern. Sie sind keine astronomischen Erfolgswahrscheinlichkeiten.

Bei den beiden absichtlichen Verletzungen der Glattheitsannahme beträgt die Lipschitzkonstante der zweiten Ableitung vier. Der negative Zusatz ergibt [41/70, 41/42], der positive [−41/42, −41/70]. Beide verfehlen das wahre q = 0 und würden eine Richtung melden. Die Intervallgarantie hängt damit wesentlich von einer extern abgesicherten Schranke ab. Die autonome X6-Prognose bleibt NOT_RUN.
