# I1.19 · Zwei Grenzen der Übertragung

Wir setzen die [Regel C](Nachweis.md) unverändert ausserhalb ihres geprüften D-Intervalls ein. Modus L, W = 2049, a = η = 0, drei gleiche Anschlussschemata wie in C und die zusätzliche Summenbedingung bleiben fest. Beide Werte liegen innerhalb des ursprünglichen L-Bereichs. Die Prüfung ist eine interne Gegenprobe. Sie wurde nach der Suche nach einer lokalen Regel festgelegt.

| D | Zweig | Z | Striktes Intervall für das algebraische Gewicht w₁₀ |
|---:|---|---:|---:|
| 1939,25 | N26 | −173/60 | (−0,000120325556 bis −0,000120325555) |
| 1944,50 | N25 | −427/150 | (−0,001353992077 bis −0,001353992076) |

**In beiden Fällen existiert keine zulässige Lösung auf den gewählten Ästen dieser Architektur.** Dabei ist die Negativität einer einzelnen Lösung erst der erste Beweisschritt.

Sei x der eingeschlossene algebraische Lösungspunkt, F das quadratische Gesamtsystem und J seine Ableitung an x. [transfer.py](transfer.py) prüft eine gleichmässige Box vom Radius 10⁻³⁰. In der ungewichteten Maximumsnorm gilt für die rationale Näherungsinverse P der Wert q ≥ ‖I−PJ‖ mit q < 2 · 10⁻¹⁷. Das Einsetzen eines Hilfsparameters in die Zeile J₇ liefert die Spalte von P bis aufs Vorzeichen. Für den Einheitsvektor e dieser Zeile ergibt die geometrische Reihe

$$
|(J^{-1}e)_{t_7}|\le |(Pe)_{t_7}|+\frac{q}{1-q}\,\|Pe\|_\infty<5\cdot10^{-7}.
$$

Jede zweite zulässige Lösung auf denselben Ästen hätte dieselben Uhren an allen Stellen mit Zeitgleichung. Bei festem t₃ hängen diese rekursiv nur von bereits festgehaltenen Vorgängeruhren ab. Das verlangte Vorzeichen der halben Ableitung trennt die beiden Wurzeln jeder quadratischen Zeile. Bei einem linearen Ausdruck ist die Ableitung von null verschieden. Die Vorgängerreihenfolge und die Vorzeichen werden geprüft.

Für die Differenz δ der Lösungen bleibt im quadratischen Rest nur die Zeile J₇ übrig. Der Prüfer vergleicht ihre Monome nach Festhalten der genannten Uhren direkt mit den Originalgleichungen. Es gilt exakt

$$
J\delta=e\,\delta t_7\sum_{j=8}^{10} c_{7j}\delta w_j.
$$

Die absoluten Kopplungen summieren sich zu 26. In der algebraischen Box sind die drei Gewichte im Betrag kleiner als eins, in einer zulässigen Lösung ebenfalls höchstens eins. Also wäre |δt₇| ≤ 52 · 5 · 10⁻⁷ |δt₇|. Das erzwingt δt₇ = 0 und durch Invertierbarkeit δ = 0. Damit kann keine andere zulässige Lösung das negative Gewicht vermeiden. Der Schluss betrifft allein diese zwei Eingaben, die fortgeschriebene Formel, die gewählte Endarchitektur und die festgesetzten Äste.
