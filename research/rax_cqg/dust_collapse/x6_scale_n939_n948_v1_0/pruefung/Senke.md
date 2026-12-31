# N941–N942 · Wärme, Rückwirkung und Grenze des Rückwegs

[Prüfplan](Pruefplan.md) · [Exakte Rechnung](senke.py) · [Äussere Schranken](senke.json) · [Ausgangszustand N936](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/1c688b2e7c9945d2aca068b52a35a3c5ea3efc73/research/rax_cqg/dust_collapse/x6_scale_n929_n938_v1_0/pruefung/Nutzung.md)

**Der lokale Wärmespeicher reicht aus. Die verfügbare Federbewegung reicht beim vorab benannten Fall 003120210/64 nicht zur Zentrierung von B.** Dieser Schluss folgt aus der Energie und der Geometrie für den ganzen Eingriff. Er benötigt weder die genaue Dämpfungskurve noch einen bevorzugten Endzeitpunkt.

## Grenze unabhängig vom zeitlichen Verlauf

Beim freien positiven Fall mit beiden direkten Anschlüssen gelten aus [N936](nutzung.json) und [N937](rueckstand.json) am Horizont H

    q(H) ≥ 3,43492137348 · 10⁻⁶,
    |u(H)| < 0,000360219,    |h(H)| < 4,569 · 10⁻⁶.

Der erste Schaltzeitpunkt t₁ liegt spätestens bei (0,010004 + 2ε)/(1 − η) + ℓ. Hier sind ε = 10⁻⁶, η = 10⁻⁵ und ℓ = 5·10⁻⁸. Der freie Restweg bis t₁ kostet höchstens 2,216·10⁻⁹. Der Federhub bleibt dabei fest. Die Summe der relativen B-Energie und der Federenergie ist am Beginn höchstens 1,318·10⁻¹⁶. Sie kann während des Rücklaufs nur sinken. Mit dem kleinsten zugelassenen k folgt |h(t)| < 4,65·10⁻⁶.

Da h′ = A q′ mit konstantem A gilt, bleibt h − A q gleich seinem Wert beim Einkuppeln. Eine Verschiebung von B um δq erfordert einen zusätzlichen Federweg A δq. Daher ist die Verschiebung gegenüber der Position bei t₁ für den gesamten Eingriff begrenzt durch

    |q(t) − q(t₁)| ≤ (|h(t)| + |h(t₁)|)/995 < 9,265 · 10⁻⁹.

Die Rechnung mit den ungekürzten Grenzen ergibt ab H bis zur tatsächlichen Endmarke **q ≥ 3,42344135·10⁻⁶ > 3,40925·10⁻⁶**. Ohne Rücklauf bliebe q auf derselben Zeitspanne mindestens 3,42375458·10⁻⁶. Beide sind Untergrenzen. Aus ihrer Differenz lässt sich keine Verbesserung durch den Rücklauf ableiten. Das Gegenbeispiel betrifft den festgelegten Abgriff am jeweils aktuellen Ort und die vorhandene Feder. Es schliesst andere Rückstellmechanismen nicht aus.

## Energiebilanz der getrennten Einheit

Schreibe V_B und V_C für die beiden Mittengeschwindigkeiten und v_s für die Schiebergeschwindigkeit. Nach H ist die erfasste Energie einschliesslich des neuen Wärmespeichers

    m V_B² + m V_C² + μ (u² + u₃²)/2 + k h²/2 + Q + v_s²/2.

Die Schiebermasse ist eins, die reduzierte Masse μ = m/2. Während der Betätigung gilt

    (μ u²/2)′ = −A k h u − μ γ u²,
    (k h²/2)′ = A k h u,     Q′ = μ γ u².

Alle übrigen Summanden sind konstant. Bei unterbrochenem zweiten Zweig ist A = 0, die Feder bleibt beidseits geklemmt und nur der Dämpfer arbeitet. Im freien Verlauf vor dem Eingriff und bei der Kontrolle ohne Rücklauf ist Q konstant. Die idealen Schaltkanten erhalten alle Lagen, Geschwindigkeiten und den Hub. Damit gilt die Bilanz auch über die Kanten hinweg.

Aus [Elastik](elastik.json) und [Reihe](reihe.json) genügt für die gesamte innere Energie beider Paare und der Feder eine gemeinsame Obergrenze von 2,562·10⁻¹⁵. Die beiden gleich gerichteten Schwerpunktsanteile jedes Paars speisen den Dämpfer wegen der exakten Differenzabgriffe nicht. Auch die getrennte Bewegung von C ist für ihn unzugänglich. Die grobe gemeinsame Grenze schliesst selbst die offene Verbindung ein, bei der die B-Bewegung vor dem Dämpfen noch aktiv sein kann.

| Grösse | Obere Grenze in Modellgrössen |
|---|---:|
| Wärmezunahme im neuen Speicher | 2,562·10⁻¹⁵ |
| Endinhalt von Q bei höchstens 10⁻⁶ Startinhalt | 0,000001000000002562 |
| Momentane Wärmeleistung | 5,234·10⁻⁹ |
| Energie des frei laufenden Schiebers | 0,50001000005 |
| Gesamte erfasste Energie nach H | 0,500012 |

Die Wärme der alten Vergleichsarme liegt bis H separat zwischen 62,7729 und 89,2687 Millionsteln. Ihre Speicher, die frühere viskose Übertragung und die Rampen gehören zur abgetrennten Vorstufe. Sie werden weder abgekühlt noch mit Q verrechnet. Eine Umrechnung in Joule oder eine Identifikation mit einer thermodynamischen Löschgrenze ist ohne physische Skala und statistisches Modell unbegründet.

## Kräfte, Wege und Hilfskörper

- Die Kraft eines B-Körpers ist −A k h − μ γ u, die des anderen entgegengesetzt. Daher bleiben 2mV_B und 2mV_C konstant. Aus der inneren Energie folgen |u|, |u₃| < 0,01013 und |h| < 20,6·10⁻⁶. Die gesamte Einzelkraft beim Rücklauf bleibt unter 7,716·10⁻⁷. Der Betrag des Nettoimpulses je B-Körper ist höchstens m·0,01013, das Integral des Kraftbetrags höchstens 2,010·10⁻¹¹. Der Impuls auf C nach H ist null.
- Pro Federende gilt |k h| < 2,537·10⁻¹⁰. Am festen C-Ende greift diese Kraft am Gehäuse an. Am anderen Ende nimmt die Gegenkraft vor und nach dem Eingriff die Klemme auf, während des Eingriffs die Abstützung des masselosen Differenzgetriebes. Das B-Paar erhält zwei Gegenkräfte. Der absolute Stützimpuls ab H beträgt je Seite höchstens 7,862·10⁻¹⁵. Die ruhende Abstützung leistet keine Arbeit. Die räumliche Ausführung und Momente eines realen Getriebes sind nicht modelliert.
- Bis zum alten B-Kontakt gilt die bisherige Einzelgeschwindigkeitsgrenze aus [Grenze](grenze.json). Der Kontakt führt jede Geschwindigkeit höchstens bis zum Mittel aus A- und B-Startwert. Danach läuft die Mitte mit höchstens dem grösseren der beiden alten Hüllwerte und (4,02 + η)/2. Hinzu kommt höchstens das halbe Relativtempo. Für C bleibt die Mitte bei höchstens η. Vom Gesamtstart bis zum tatsächlichen Ende gilt so je Körper |x_B| < 0,020215 und |x_C| < 0,000052. Vor T bleibt |q| < 9,431·10⁻⁶, ab T bis zum Ende unter 5,205·10⁻⁶.
- C läuft ab der alten Übergabe frei weiter. Mit der frühesten Übergabe beider Nachweiswege und dem Ende spätestens bei 0,010031 bleibt |q₃| < 3,198211·10⁻⁶. Alle 13 320 alten Geschwindigkeitszuordnungen gelten wegen u₃′ = 0 unverändert. Es wird kein neuer Wandler angekoppelt.
- Der Schieber überläuft beide Marken genau einmal. Seine Geschwindigkeit bleibt positiv, sein Impuls bleibt v_s und seine Lage bleibt im Betrag unter 0,010033. Der zweite Schaltverzug endet spätestens bei 0,010030151. Danach sind Dämpfer und B-Abgriff getrennt, die beiden Federenden gehalten, der Schieber jenseits der zweiten Marke. Der Endzustand ist nicht für einen neuen Start vorbereitet.

## Verbleib der Information

Für feste Parameter und gegebenen Schaltverlauf hat die lineare Bewegung von (q,u,h) während des Eingriffs die Spur −γ. Die Determinante ihrer Übergangsmatrix ist exp(−γ Δt) > 0 für jede endliche Eingriffsdauer. Selbst eine starke Kontraktion erzwingt daher keine exakte Gleichheit verschiedener Anfangszustände. Beim verbundenen Zweig bleibt zusätzlich die Ortsinformation in h − A q erhalten. Die Abgriffslage, Endstellung der Halter, restliche Bewegung, unveränderte C-Antwort und der um das Reibungsintegral erhöhte Speicher bleiben Bestandteile des Endzustands. Das Modell liefert keine Verteilung zur Bestimmung ihrer statistischen Information.

Der prüfbare Zeitraum der alten Rotoren und Folger endet bei H. Bis dahin ist der Schieber lastfrei entkoppelt. Nach H wird nur die getrennte Einheit betrachtet. Es fehlen eine reale Klemmen- und Schalterbetätigung, die Rückführung des Schiebers, die Wiederherstellung der Vorstufe und ein Rücktransport der Wärme. Der berechnete Speicherbedarf gilt für einen einzelnen Eingriff.
