# I1.13 · Was vor der Geburt von 3 und 19 vorhersagbar ist

**Die zwei Schnittwerte unterscheiden fertige Lösungen, obwohl ihre frühen Daten identisch sind.** Wer vor der Festlegung von Uhr 3 und Gewicht 19 allein diese Daten kennt, kann die späteren Werte von Q und K nicht für jede stationär zulässige Fortsetzung treffen. Der Ausschluss gilt auch bei zufälliger Vorhersage mit gleichem frühem Gesetz. Ein Wachstumsgesetz, das den späteren Anschluss selbst festlegt, fällt nicht unter diesen Ausschluss.

## Die genaue Informationsgrenze

Die strikten Vergangenheiten sind $P_3=\{0,1,2\}$ und $P_{19}=\{0,1,2,15,16\}$. Ihre Vereinigung ist $P=P_{19}$. Der [Schnitt](../ref/Schnitt.md) benutzt das grössere Ideal $U=P\cup\{3,19\}$. Die Orte 3 und 19 sind unvergleichbar. Insbesondere kann ein kausaler Leser bei 3 die zusätzlichen Daten von 15 und 16 nicht voraussetzen. Wir geben dem hypothetischen Vorhersager sogar ganz P.

Er kennt die Präparation $(m,D,a,s,W)=(\mathrm L,1941,0,+1,2049)$, die Rollen, Ordnung, Kopplungen, Uhren und Gewichte auf P, die vorgeschriebenen Reaktionen dort sowie die aus den Eingaben erzeugten Meldungen von I1.6. Selbst die Uhr 19 und das Gewicht bei 3 sind in den Beispielen gleich. Nicht gegeben sind die Auswahl der Fortsetzung, die einzelnen Flüsse zu späteren Zielen oder ein damit korreliertes zusätzliches Register.

Wir benutzen [die Zeugen aus I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/zeugen.md) mit exakt gleichem $w_{16}=w_{16}^*$. Die beiden Enden sind unvergleichbar, tragen je $2^{-21}$ und haben getrennte Uhren. N26 zählt den Stamm einschliesslich des Einzelendes vor Teilung.

| Fall | Direkte Eltern von A | Direkte Eltern von B |
|---|---|---|
| Doppelreferenz * | 11, 13, 23, 24 | 11, 13, 23, 24 |
| V0 | 12, 23, 24 | 14, 23, 24 |
| V1 | 12, 13, 23, 24 | 14, 23, 24 |

V0 und V1 unterscheiden sich in der Ordnung nur durch $13\prec A$. Sämtliche drei Lösungen erfüllen die stationären Gleichungen. Die alten Meldungen können ihnen identisch beigegeben werden. Deren Werte als verbindliche Feldvorgaben zu übernehmen wäre bereits ein zusätzliches Gesetz.

Sogar die **getrennten äusseren Summen je Ort** stimmen an jedem Ideal $D\subseteq P$ überein. Für $i\in D$ gilt mit $f_{ij}=c_{ij}w_j(t_j-t_i)$

$$
\sum_{j\notin D,\ i\prec j}f_{ij}
=J_i+\sum_{k\prec i} f_{ki}-\sum_{j\in D,\ i\prec j}f_{ij}.
$$

Die rechte Seite ist in den drei Lösungen gleich. Somit hilft keine Gewichtung dieser Summen zur Vorhersage der Zielwerte auf U. Die Rechnung vergleicht vollständige Lösungen und verlangt keine Vorabmessung ausgehender Flüsse.

## Fehler bei der Vorhersage

[Der Prüfer](grenzen.py) berechnet $Q=L_1(U)$ und **das ursprüngliche $K=L_g(U)$** aus den kreuzenden Paaren. Er kontrolliert die Differenzen zusätzlich mit $\Delta Q=S\Delta t_3$ und $\Delta K=\Delta H+\beta\Delta w_{19}$. Die zwei weiteren Zeilen sind getrennte Vergleiche. Für die lineare Korrektur ist $h_*=H'(t_3^*)/S$ auf die Referenz eingestellt.

| Vorhergesagte Grösse | V0 und V1 | Alle drei Lösungen |
|---|---:|---:|
| Q | 3,1819288 · 10⁻⁵ | 6,5291877 · 10⁻⁵ |
| K | 1,3290878 · 10⁻¹⁰ | 2,7271029 · 10⁻¹⁰ |
| $K-H(t_3)$ | 2,8715703 · 10⁻¹¹ | 5,8923448 · 10⁻¹¹ |
| $K-h_*Q$ | 2,8734527 · 10⁻¹¹ | 5,8948984 · 10⁻¹¹ |

Jeder Eintrag ist eine **strikte Untergrenze** für den grössten erwarteten Absolutfehler über die genannten Fälle. Für Zielwerte x und y und dieselbe frühe Ausgabeverteilung gilt $\mathbb E|Z-x|+\mathbb E|Z-y|\ge |x-y|$. Der schlechteste Fehler ist mindestens der halbe Abstand. Die feste Mitte der Extremwerte erreicht diese Grenze für die jeweilige endliche Vergleichsmenge. Im Dreiervergleich liegt V0 bei allen vier Grössen zwischen der Referenz und V1.

Die stochastische Aussage verlangt dieselbe Verteilung der gesamten zur Vorhersage verwendeten Information unter den verglichenen Einstellungen. Eine unabhängige spätere Wahl ohne nachträgliches Aussortieren wäre dafür hinreichend. Die Existenz stationärer Lösungen allein beweist keine solche Wahlmöglichkeit und auch keine bestimmte Häufigkeit der Fälle.

## Kann eine andere Zentrierung die Abweichung ganz beseitigen?

Betrachte $K-hQ$, also den Leser $g-h$ mit unverändertem quadratischem Leitkoeffizienten eins. Für nur zwei Zeugen mit verschiedenen Q kann man h passend wählen. Für alle drei bleibt ein Fehler. Setze $q_i=Q_i-Q_*$, $k_i=K_i-K_*$ für V0 und V1. Es gilt $q_1<q_0<0$, also $0<\lambda=q_0/q_1<1$.

Für $Y=K-hQ$ hat der Ausdruck $Y_0-(1-\lambda)Y_*-\lambda Y_1=k_0-\lambda k_1$ denselben Wert für jedes h. Die Differenz von einem gemeinsamen Schätzwert kürzt sich ebenfalls heraus. Die Dreiecksungleichung ergibt daher

$$
\inf_{h,z}\ \max_{i\in\{*,0,1\}}|K_i-hQ_i-z|
=\tfrac12 |k_0-\lambda k_1|
\ \in\ (6{,}3796984,\ 6{,}3796985)\cdot10^{-15}.
$$

Zur Gleichheit wähle $h=k_1/q_1$. Dann ist $Y_*=Y_1$ und z die Mitte zwischen diesem Wert und $Y_0$. Die untere Schranke gilt sogar bei einem zufälligen gemeinsamen Paar $(h,z)$ mit identischem Gesetz unter den drei Einstellungen. Man wendet dieselbe Ungleichung punktweise an und integriert vor dem Maximum. Die Aussage betrifft nur diese lineare Zentrierung bei fester Normierung.

## Wann liegen die Daten vor?

Auf P und jedem kleineren Ideal gilt der Ausschluss. Er gilt **nicht pauschal für jedes echte Teilideal von U**. Sobald $t_3$ bekannt ist, steht Q bei bekannten Eingaben fest. Mit $w_{19}$ ist $K-H(t_3)$ bestimmbar. Ob ein einzelnes dieser Felder zusammen mit $w_{16}$ weitere Werte erzwingt, entscheiden die drei Zeugen nicht. Auf ganz U liefern die stationären Identitäten beide Zielwerte. Die direkte Summation über die äusseren Paare braucht zusätzlich die Beiträge der späteren Ziele.

In allen drei Ordnungen sind 7, 23 und 24 die minimalen gemeinsamen Nachfolger von 3 und 19. Von diesen erreichen nur 23 und 24 beide Enden. Dort könnten die getrennten Angaben zusammengeführt werden, sofern eine Übertragung vorgesehen ist. Die [Wegprüfung aus I1.11](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_randdynamik_v1_0/pruefung/orte/schalterorte.md) trennt Erreichbarkeit und tatsächliche Übertragung.

## Nachrechnung

Im Hauptordner **python3 -IBS grenzen/grenzen.py** ausführen. Die [rationale Fixpunktprüfung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.md) umfasst alle 35 Gleichungen und als 36. Gleichung $w_{16}=b_{16}+10^{-76}\xi$, wobei $b_{16}$ den Mittelpunkt des Referenzgewichts bezeichnet. Für jedes $|\xi|\le1$ gelten Kontraktion, Zeitordnung und Gewichtsgrenzen, insbesondere für den exakten Referenzwert. Die gemeinsamen Uhren 16 und 19 folgen aus getrennten Wurzeln der F-Gleichungen. Der Prüfer rechnet die Auslesen und die Fehlergrenzen mit rationalen Intervallen.
