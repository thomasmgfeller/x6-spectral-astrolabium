# I1.16 · Was die Wahl der Endeltern an 6 und 7 ändert

Die vollständige Präparation allein bestimmt die erforderlichen Ausgangssummen bei freier Anschlusswahl nicht. Schon das Entfernen einer einzigen direkten Verbindung am Ende ändert beide Summen. In der folgenden Klasse gibt es für dieselbe Präparation zehn verschiedene Antworten. Die Uhr bei 3 trennt diese zehn Fälle bereits.

## Festgehaltene Daten

Es gilt die offene Variante A in N26, Modus L, mit $D=1941$, $a=0$, $s=+1$, $W=2049$ und den zugehörigen drei Sollreaktionen. Ordnung und Kopplungen vor dem Ende bleiben fest. Wie in [I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/zeugen.md) tragen die zwei unvergleichbaren maximalen Enden A und B jeweils $2^{-21}$. Zusätzlich verlangen wir innerhalb jeder Lösung $t_A=t_B=T$. Der Wert von T wird mitberechnet und darf von einer Lösung zur anderen wechseln.

Beide Enden haben 23 und 24 als direkte Eltern. Die Ziffern 0, 1, 2, 3 bezeichnen die **zusätzlichen** Eltern $\varnothing,\{11\},\{13\},\{11,13\}$. Es gibt zehn ungeordnete Paare mit Wiederholung. Die feste Paarregel entspricht 33. Alle anderen Paare sind gelockerte Varianten. Die Grundkopplungen werden jeweils aus der transitiven Ordnung neu berechnet.

Für $G_i=\sum_{j\prec i}c_{ji}(t_i-t_j)$ gilt stationär

$$
A_i=\sum_{i\prec j}c_{ij}w_j(t_j-t_i)=w_i G_i+J_i^{\rm soll},
\qquad J_6^{\rm soll}=0,\quad J_7^{\rm soll}=2^{21}(t_7-7).
$$

Die A sind vorzeichenbehaftete Summen. Der Sollwert bei 6 und das Sollgesetz bei 7 bleiben unverändert. Der Wert des zweiten Gesetzes hängt von der jeweiligen Uhr ab.

## Unterschiede zur festen Paarregel

In 33 liegen $10^{16}(A_6,A_7,w_{16},w_{19})$ komponentenweise zwischen den Zahlen $(-363634585310578,2854045289762463,409534675085619,65359108021056)$ und der jeweils nächstgrösseren ganzen Zahl. Die Tabelle gibt für die Differenz **Variante minus 33** dieselben strikten unteren Ganzzahlgrenzen an. Auch hier ist die obere Grenze jeweils um eins grösser.

| Paar | $10^{10}\Delta A_6$ | $10^8\Delta A_7$ | $10^{15}\Delta w_{16}$ | $10^{16}\Delta w_{19}$ |
|---|---:|---:|---:|---:|
| 00 | 1508058 | 205818 | −1646091 | −370531 |
| 01 | 1215995 | 439373 | −1344371 | −254401 |
| 02 | 1507663 | −2751389 | 2884056 | 224292 |
| 03 | 754029 | 102909 | −823046 | −185266 |
| 11 | 923932 | 672928 | −1042651 | −138272 |
| 12 | 1215599 | −2517834 | 3185776 | 340421 |
| 13 | 461966 | 336464 | −521326 | −69136 |
| 22 | 1507267 | −5708595 | 7414203 | 819115 |
| 23 | 753633 | −2854298 | 3707101 | 409557 |

**Einzelne Verbindungen.** Beim Übergang von 33 nach 13 entfällt nur $13\prec A$, beim Übergang nach 23 nur $11\prec A$. Sämtliche indirekten Vorgänger bleiben erhalten. Die beiden Differenzvektoren in dieser Reihenfolge haben als Spalten in der Ebene $(A_6,A_7)$ eine Determinante zwischen $-1{,}57216\cdot10^{-6}$ und $-1{,}57215\cdot10^{-6}$. Für $(w_{16},w_{19})$ liegt die Determinante zwischen $4{,}2780\cdot10^{-21}$ und $4{,}2781\cdot10^{-21}$. Beide Differenzmatrizen haben Rang zwei. Das ist ein Ergebnis über endliche Änderungen. Es schliesst eine Kodierung durch eine einzelne Zahl nicht aus.

**Gleiche Anzahlen.** In 03 und 12 haben 11 und 13 jeweils genau ein Ende als direkten Nachfolger. In 03 treffen sie dasselbe Ende, in 12 verschiedene. Die Kopplung von 4 zu einem Ende beträgt je nach Zahl der Zusätze 16, −8 oder 0. Damit ist der mittlere Koeffizient in 03 gleich 8 und in 12 gleich −8. Der Unterschied übersteigt bei $A_6$ den Betrag $4{,}61\cdot10^{-5}$ und bei $A_7$ den Betrag 0,0262.

## Welche zusätzliche Information ist nötig?

Über alle 45 Paarvergleiche liegen die Abstände bei $A_6,A_7,w_{16},w_{19}$ einzeln über $3{,}9533\cdot10^{-8}$, $1{,}02909\cdot10^{-3}$, $2{,}196\cdot10^{-10}$ bzw. $4{,}699\cdot10^{-12}$. Wer nur die gemeinsame Präparation und die Klasse kennt, benötigt also für **jede einzelne exakte Ausgabe** zehn unterscheidbare Meldungen. Mit einem genauen Modelllöser reicht die Nennung des ungeordneten Paars. Vier Bit fester Länge sind nötig und hinreichend.

Für die gemeinsamen Fehlerziele $2{,}2\cdot10^{-9}$ bei $w_{16}$ und $5{,}3\cdot10^{-11}$ bei $w_{19}$ genügen drei Meldungen. Man meldet die Anzahl der Enden vom Typ 2 und gibt pro Gruppe die Mitte jeder Wertehülle aus. Die drei Fälle 00, 02 und 22 liegen bei $w_{16}$ paarweise mehr als zwei Fehlerradien auseinander. Für $w_{19}$ allein genügen zwei Meldungen, indem man 22 gesondert behandelt. Eine Meldung scheitert am Vergleich 00 mit 22.

**Grenze der Aussage.** Schon die Werte von $t_3$ haben paarweise Abstand über $3{,}841\cdot10^{-11}$. Die Ereignisse 6 und 7 haben beide 3 in ihrer Vergangenheit. Auch $w_6$ wechselt und gehört zur Vergangenheit von 7. Die zehn Fälle belegen daher keine Mehrdeutigkeit bei identischen lokalen Feldern. Innerhalb dieser Klasse reicht sogar eine Messung von $t_3$ mit garantiertem Fehler unter $1{,}92\cdot10^{-11}$ zur Auswahl, wenn die zehn Modellvorhersagen bekannt sind. Die Rechnung liefert keinen Mechanismus, der diese Uhr früh setzt.

## Zertifikat

[abschlussprobe.py](abschlussprobe.py) bildet zu jedem Paar die 13 Zeitgleichungen und 22 Reaktionsgleichungen aus der vollständigen Ordnung mit beiden Enden. Es verwendet die Koordinaten $X_j=w_jt_j$ bei 8, 9 und 10 und eine gemeinsame Enduhr. Der [rationale Fixpunkttest aus I1.14](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_gewicht_21_v1_0/pruefung/Gegenprobe.md) schliesst je eine Lösung mit Radius $10^{-30}$ in allen 35 Koordinaten ein. Die normierte Bildschranke bleibt unter $1{,}53\cdot10^{-21}$, die Kontraktionszahl unter $3{,}06\cdot10^{-21}$. Der Prüfer kontrolliert Gewichte und Zeitordnung und vergleicht die beiden Ausgangsbilanzen als Polynomidentitäten mit den ursprünglichen Gleichungszeilen.

Für die Eindeutigkeit verschmelzen wir A und B bei gleicher Uhr mit Gewicht $2^{-20}$ und **gemittelter Kopplungsspalte**. Die inneren Gleichungen bleiben dabei exakt erhalten. Gegenüber der Grundform können sich nur die Zeilen 4, 5, 6, 11 und 13 ändern. Damit gelten die Zeithüllen aus [I1.5, § 3](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/07a04185f85004ebfac85d666f88505b4fca1c92/research/rax_cqg/dust_collapse/x6_scale_i1_endverknuepfung_v1_0/pruefung/sekanten.md) weiterhin. Die dort benutzten Zeilen bei 3, 7, 14, 18, 19, 21, 23 und 24 sind unverändert, der zusätzliche Endkoeffizient bei 11 liegt zwischen 0 und 1.

Wie in §§ 4–5 desselben Nachweises vergleichen wir eine beliebige zulässige Lösung mit der eingeschlossenen Lösung. Für die Differenzen ausserhalb der Ausgänge gilt $\Delta t_i=\rho_i\Delta t_3+\mathbf 1_{i=7}\Delta t_7$. Der Prüfer verwendet die globalen Intervalle für $\rho_i$ und direkt die kleinen Zeitintervalle der eingeschlossenen Lösung. Er bildet die 22 Reaktionsdifferenzen als $Bv=0$ in den Koordinaten $2^{21}\Delta t_3,2^{21}\Delta t_7$, den vier Produktdifferenzen und den 16 freien Gewichtsdifferenzen. Die normierte Differenz der Zeilen 20 und 17 ersetzt Zeile 20. Beim Ausmultiplizieren stehen die Gewichte der Vergleichslösung vor den Zeitdifferenzen. Für freie Gewichte genügt das Intervall $[0,1]$.

Eine rationale Linksmatrix Y entsteht durch Invertieren der Mittelpunktmatrix ohne diese gewichteten Zeitdifferenzen. Der Prüfer schliesst jede Zeile von $YB$ neu ein, einschliesslich aller ausgelassenen Beiträge. Mit der Skalierung aus I1.5 gilt in allen zehn Fällen $\|I-YB\|<0{,}205$ in der gewichteten Maximumsnorm. Damit ist $v=0$. Die positiven Ausgangsgewichte bestimmen aus den Produkten auch die Uhren. Diese Eindeutigkeit setzt die gleiche Uhr beider Enden voraus.

Nachrechnung im entpackten Archiv mit Python 3.12 und der Standardbibliothek über **python3 -IBS abschlussprobe.py**.
