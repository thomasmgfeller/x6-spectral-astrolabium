# I1.19 · Notwendige Grenzen für die Uhr bei 3

Für die offene Variante A gelten die Voraussetzungen aus [I1.18](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/research/rax_cqg/dust_collapse/x6_scale_i1_wachstum_2_delta_v1_0/pruefung/Grenzen.md), Abschnitt 2. Der Stamm, seine festen Felder, die sechs Sonderkopplungen, die Zeitäste und die Reaktionsvorgaben bleiben erhalten. Für jedes freie Stammgewicht gilt $0\le w_j\le1$. Die Enden sind untereinander unvergleichbar und haben nichtnegative Uhren $T_k$, positive Gewichte $h_k$ mit Summe $H=2^{-20}$ und beliebige Vorgängerideale im Stamm. Auch Enden nach 7 bis 10 sind einbezogen. Wir verwenden $\bar T=\sum_k h_kT_k/H$, $Z=2^{21}(t_3-19/6)\in[-32,34]$ und $|W-2049|\le0{,}01$. Die Modi L, B, U laufen über die jeweiligen vollständigen Bereiche von I1.18, einschliesslich $|a|\le1{,}5\cdot10^{-9}$.

| Zweig | Höchstwert für $\bar T$ | Notwendiges offenes Intervall für Z | Zusätzliche Untergrenze in U und L mit D = 1941 |
|---|---:|---:|---:|
| N25 | 250 | (−3,043 bis −2,763) | Z > −2,921 |
| N26 | 250 | (−3,059 bis −2,813) | Z > −2,982 |
| N25 | 9 | (−3,024 bis −2,779) | Z > −2,900 |
| N26 | 9 | (−3,018 bis −2,821) | Z > −2,961 |

Die letzte Spalte gilt für ganz U und den angegebenen L-Wert. Die beiden Obergrenzen sind Versuchsbedingungen. Jede Einzelbeschränkung $T_k\le C$ impliziert $\bar T\le C$. Die Umkehrung ist im Allgemeinen falsch. Bei $Z=0$ wäre in N25 eine mittlere Enduhr über 44 115 und in N26 über 89 232 erforderlich. Zusätzliche Einschränkungen können diese Grenzen weiter verschärfen. Der Beweis liefert weder die Erreichbarkeit der Intervallränder noch die Existenz einer Fortsetzung für jeden inneren Wert.

## Beweis durch gewichtete Reaktionszeilen

Setze $\lambda_7=\lambda_8=\lambda_9=\lambda_{10}=0$ und $\lambda_3=\sigma\in\{-1,1\}$. Der Prüfer enthält sechs vollständige rationale Testvektoren. Eine lineare Optimierung lieferte Vorschläge. Für den Nachweis zählt ausschliesslich die direkte rationale Prüfung. Multipliziere jede vorgeschriebene Stammreaktion mit $\lambda_i$ und addiere. Ein innerer Fluss erscheint mit der Differenz zwischen dem Multiplikator der Quelle und dem des Ziels. Sein Beitrag pro Zielgewicht ergibt zusammen mit den übrigen Zuflüssen

$$
k_j=\sum_{i\prec j}(\lambda_i-\lambda_j)c_{ij}(t_j-t_i).
$$

Die Sollreaktion bei 3 beträgt $Z-(W-2048)$. Bezeichne den übrigen gewichteten Sollwert mit $R=\sum_{i\ne3}\lambda_i j_i$. Für ein Ende mit Vorgängerideal $V$ und Uhr T setze $u_V=\sum_{i\in V}\lambda_i c_i(V)$ und $v_V=-\sum_{i\in V}\lambda_i c_i(V)t_i$. Damit gilt exakt

$$
\sigma[Z-(W-2048)]
= \sum_{j\text{ im Stamm}} w_j k_j-R + \sum_k h_k(u_{V_k}T_k+v_{V_k}).
$$

Die Stammuhren ausser 7 bis 10 folgen aus den Zeitgleichungen und ihren festgelegten Wurzelästen. Der [Intervallprüfer](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/c8dcc67a088469c589d8a52f886a59b55f0779ad/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/monoton.py) schliesst diese mit rationalen Intervallen ein. Für $j=7,8,9,10$ prüft [zeiten.py](zeiten.py) den Koeffizienten $d_j=\sum_{i\prec j}\lambda_i c_{ij}$. Der Vektor wird in der Reihenfolge 10, 9, 8, 7 exakt korrigiert, sodass $d_7=0$ und die anderen drei Werte nichtpositiv sind. Wegen $14\prec j$ und $t_{14}>6{,}34$ erhält man die obere Schranke für $k_j$ durch Einsetzen von 6,34 anstelle der jeweiligen unbekannten Uhr. Dadurch entfällt jede weitere Annahme über diese Uhren. Feste Gewichte gehen mit ihrem exakten Wert ein. Freie Gewichte liefern höchstens $\max(0,\sup k_j)$. Der Schalterteil von $R$ ist je Modus affin in D, also genügen die jeweiligen Randwerte. Die übrigen Quellen werden durch Intervalle erfasst.

Für jedes der 452 bzw. 488 Ideale sei $m_V$ das Maximum aus 0 und den verfügbaren unteren Uhrgrenzen der Vorgänger. Es gilt $T\ge m_V$. Mit $A\ge0$ prüft das Programm für jedes Ideal $u_V\le A$ und $\sup v_V+(u_V-A)m_V\le0$. Damit ist der Endbeitrag höchstens $AH\bar T$, unabhängig von der Endanzahl. Es resultiert mit nach oben gerundetem $b\ge \sum_j w_j k_j-R$ die notwendige Bedingung

$$
\sigma[Z-(W-2048)]\le b+AH\bar T.
$$

| Zweig | $\sigma$ | Geltung | $b$ | $A$ |
|---|---:|---|---:|---:|
| N25 | +1 | alle | −3,789612 | 66,067729 |
| N25 | −1 | alle | 4,012759 | 83,523317 |
| N26 | +1 | alle | −3,831322 | 33,153659 |
| N26 | −1 | alle | 4,005901 | 177,162736 |
| N25 | −1 | U oder L(1941), $\bar T\le250$ | 3,888256 | 92,296294 |
| N26 | −1 | U oder L(1941), $\bar T\le250$ | 3,949472 | 92,294973 |

Die ersten vier Zeilen gelten auf dem ganzen Z-Bereich. Für $\bar T\le250$ erzwingen sie $-4<Z<-2$. Erst danach wird das Uhrenintervall für die letzten beiden Zeilen entsprechend verengt. Alle Rundungen in der Ergebnistabelle wurden mit strikten rationalen Vergleichen überprüft. Diese Rechnung schränkt die gemeinsame stationäre Lösung ein. Ein lokaler Erzeugungsmechanismus folgt daraus allein nicht.

Im entpackten Paket aus dem Hauptverzeichnis mit `python3 -IBS grenze19/zeiten.py` reproduzierbar.

## Das Weglassen der Ausgangsseite scheitert

Die Eingangskopplungen von 0, 1 und 2 nach 3 sind 16, −9 und 1. Mit t₁ = 1, t₂ = 2 + 32/S, S = 2²¹ und w₃ = 1/8 folgt aus der ursprünglichen Gleichung

$$
A_3=\sum_{j\succ3}c_{3j}w_j(t_j-t_3)
   = Z-(W-2048)+t_3+(9-t_2)/8.
$$

Für σ = −1 folgt somit die notwendige untere Schranke

$$
A_3\ge 19/6-32/S+(9-t_2)/8-b-AH\bar T.
$$

Bei einem gewichteten Mittel höchstens 17 ist A₃ daher in N25 grösser als 0,027 und in N26 grösser als 0,032. Bei Mittel höchstens 200 bleiben die Grenzen 0,012 und 0,001. A₃ = 0 würde eine mittlere Enduhr über 362 bzw. 211 verlangen. Das schliesst die unveränderte Reaktionsgleichung mit ersatzlos gestrichener Ausgangsseite aus. Es schliesst eine früh vorgesehene, später eingehaltene Ausgangssumme nicht aus. A₃ ist eine vorzeichenbehaftete Modellgrösse und keine nachgewiesene Messung eines Materiestroms.
