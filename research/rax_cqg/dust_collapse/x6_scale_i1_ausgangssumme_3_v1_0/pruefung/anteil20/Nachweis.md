# I1.20 · Wie viel von der Ausgangssumme bei 3 liegt jenseits der Geschwister?

**Auch wenn alle neuen Enden mitgerechnet werden, reichen die drei direkten Kinder 4, 5 und 6 für die Bilanz bei 3 nicht aus.** Innerhalb des Stamms muss insbesondere die Relation von 3 nach 11 einen positiven Beitrag leisten. Das folgt für jede zulässige stationäre Fortsetzung in den angegebenen Bereichen. Die Aussage setzt die ursprünglichen Einzelbeiträge voraus. Eine Umverteilung signierter Beiträge auf andere Wege wird hier nicht geprüft.

Es gelten die [Annahmen von I1.19](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/grenze19/Schranken.md) für die offene Variante A mit $S=2^{21}$, $z=t_3$, $Z=S(z-19/6)\in[-32,34]$, $|a|\le1{,}5\cdot10^{-9}$ und $|W-2049|\le0{,}01$. Die unvergleichbaren Enden dürfen beliebige Vorgängerideale haben, auch nach 7 bis 10. Ihre nichtnegativen Uhren haben ein gewichtetes Mittel $\bar T\le17$, ihre positiven Gewichte Summe $H=2^{-20}$. Die erste Gruppe umfasst den ganzen Modus U sowie L bei $D=1941$. Die zweite umfasst L mit $1941\le D\le1942{,}75$.

Schreibe $f_{ij}=c_{ij}w_j(t_j-t_i)$, $A_3=\sum_{j\succ3} f_{3j}$ und $F_{456}=f_{34}+f_{35}+f_{36}$. Aus den identischen Eingangszeilen der Geschwister folgt $F_{456}=(t_4-z)(w_4+w_5+w_6)$. Zieht man zusätzlich alle Beiträge zu neuen Enden ab, bleibt nach den Kopplungen im Stamm

$$
R=A_3-F_{456}-\sum_{\ell\ \mathrm{Ende}} f_{3\ell}
 =16w_{11}(t_{11}-z)-8w_{13}(t_{13}-z)
 -8\sum_{j=23}^{e-1}w_j(t_j-z).
$$

Dabei ist $e=24$ bzw. $25$ die Zahl der Stammereignisse. Fehlende Relationen zählen als null. Der Prüfer liefert die folgenden strikten Untergrenzen.

| Bereich | Stamm | $A_3-F_{456}$ | $R$ | $w_{11}$ |
|---|---|---:|---:|---:|
| U und L(1941) | N25 | 0,1302 | 0,1299 | 0,00518 |
| U und L(1941) | N26 | 0,0433 | 0,0430 | 0,00171 |
| L bis 1942,75 ab 1941 | N25 | 0,1137 | 0,1135 | 0,00452 |
| L bis 1942,75 ab 1941 | N26 | 0,0266 | 0,0264 | 0,00105 |

## Einschluss der Uhr bei 7

An jeder Stammstelle ist der Betrag aller neuen Endbeiträge zusammen höchstens $16H\bar T$, denn $|c_{i\ell}|\le16$ und für jede Relation $0\le t_i<T_\ell$. In den folgenden Zeilen wird daher je ein unabhängiges Fehlerintervall $[-16H\cdot17,16H\cdot17]$ hinzugefügt. Die übrigen freien Gewichte liegen in $[0,1]$. Die [Zeitgleichungen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/monoton.py) liefern alle Stammuhren ausser 7 bis 10 auf den festen Ästen.

In $J_{15}=0$ ist der Koeffizient von $t_7$ gleich $-8w_7$. Auflösen ergibt zunächst $-3000<t_7<1200$. Setze $X_j=w_jt_j$ bei 8 bis 10. Die Zeilen $J_{11}=J_{12}=J_{14}=0$ bestimmen nacheinander $X_8,X_9,X_{10}$ mit jeweiligem Koeffizienten $-8$. Für die nächste Einschliessung gilt

$$
t_7=7+\frac{1}{S}\left[\sum_{j=8}^{10}c_{7j}(X_j-w_jt_7)
 -w_7\sum_{i\prec7}c_{i7}(t_7-t_i)+\sum_{\ell\ \mathrm{Ende}} f_{7\ell}\right].
$$

Ein Durchgang ergibt $|t_7-7|<0{,}031$, die Wiederholung $|t_7-7|<0{,}001$. Beide Schritte schliessen jede Lösung ein. Eine Konvergenzannahme entfällt.

## Gewichtete Reaktionsgleichungen

Der [Prüfer](anteil.py) verwendet zwei feste rationale Testvektoren mit $\lambda_3=-1$, $\lambda_7=\cdots=\lambda_{10}=0$. Die Vorschläge stammen aus einer linearen Optimierung. Der Nachweis selbst rechnet mit Brüchen. In der Summe der mit $\lambda_i$ multiplizierten Reaktionen addieren wir auf beiden Seiten $F_{456}$. Pro Stammgewicht ergibt sich der Koeffizient

$$
k_j=\sum_{i\prec j}(\lambda_i-\lambda_j)c_{ij}(t_j-t_i)
+\mathbf{1}_{j\in\{4,5,6\}}(t_j-z).
$$

Für $j=10,9,8$ werden die Faktoren bei 14, 12, 11 in dieser Reihenfolge so korrigiert, dass $d_j=\sum_{i\prec j}\lambda_i c_{ij}\le0$. Wegen $t_j>t_7$ darf für diese drei Obergrenzen $d_jt_j$ durch $d_jt_7$ ersetzt werden. An 7 selbst gilt der Einschluss in beiden Richtungen. Für freie Gewichte genügt $\max(0,\sup k_j)$, feste Gewichte gehen exakt ein. Der Prüfer überdeckt den vollständigen Z-Bereich mit 33 geschlossenen Intervallen der Breite 2. Er zieht die übrigen gewichteten Sollreaktionen ab. Bei den affinen Schaltervorgaben genügen die Randwerte von D.

Für jedes der 452 bzw. 488 möglichen Ideale $V$ ist $\sum_{i\in V}\max(0,\lambda_i c_i(V))\le\alpha$. Damit gilt $-J_3+F_{456}\le b+\alpha H\bar T$ mit folgenden nach oben gerundeten Werten.

| Stamm | $\alpha$ | $b$ für U und L(1941) | $b$ für L von 1941 bis 1942,75 |
|---|---:|---:|---:|
| N25 | 543,788 | 3,902615 | 3,919059 |
| N26 | 552,380 | 3,989357 | 4,006003 |

Aus $J_3=A_3-E_3$ mit $E_3=z+(9-t_2)/8>4{,}04164$ folgt $R>4{,}04164-b-(\alpha+16)H\cdot17$. Der einzige positive Term in der Stammformel für $R$ ist höchstens $25{,}075w_{11}$, wie die Uhrgrenzen zeigen. Das liefert die letzte Spalte der ersten Tabelle. Die Schranken bestimmen weder den genauen Wert der Ausgangssumme noch einen Mechanismus für ihre frühe Wahl.

Zur Nachrechnung im entpackten Paket genügt Python 3 mit Standardbibliothek.

~~~sh
python3 -IBS anteil20/anteil.py
~~~
