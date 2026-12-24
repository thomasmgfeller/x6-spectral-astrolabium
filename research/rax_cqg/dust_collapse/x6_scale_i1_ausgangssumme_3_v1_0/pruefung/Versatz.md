# I1.20 · Kann dasselbe Hilfsuhrenpaar beide Zweige tragen?

**Nein, im gemeinsamen L-Bereich sind die notwendigen Bedingungen für das Paar disjunkt.** Das gilt schon für die [Drei-Enden-Architektur](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/lokal19/Nachweis.md) bei $W=2049$, $1941\le D\le1942{,}75$, $|a|\le1{,}5\cdot10^{-9}$, $T,U,V\le17$. Die Summe $U+V$ ist hier frei. Sei $m=(U+V)/2$ und $r=10^{12}(V-U)/2$. Die Zahl

$$
B=r-0{,}707(m-8)
$$

dient nur zum Trennen der zulässigen Bereiche. Der Faktor 0,707 wurde aus der Untersuchung der Gleichungen gewählt, ist rational und stellt keine physikalische Konstante dar.

| Stamm | Notwendiger Bereich B | Notwendiger Bereich der Ausgangssumme |
|---|---|---|
| N25 | $8{,}66<B<9{,}03$ | $0{,}198<A_3<0{,}225$ |
| N26 | $4{,}72<B<5{,}13$ | $0{,}115<A_3<0{,}144$ |

Insbesondere muss die Zuordnung des Paars vom Zweig abhängen, wenn beide Zweige zugelassen werden. Gleichlauf ist unmöglich. Schon die Vorgänger 17 und 20 verlangen $m>4$, also wäre bei $r=0$ die Zahl $B<2{,}828$. Bei festem m unterscheiden sich erforderliche Halbversätze der beiden Zweige um mehr als $3{,}53\cdot10^{-12}$. Die Tabelle enthält notwendige äussere Grenzen. Die gesondert [zertifizierten inneren Bereiche](lokal20/Feste_Uhren.md) zeigen, dass beide Zweige tatsächlich möglich sind.

## Einschluss ohne Vorgabe des Versatzes

[versatz.py](versatz.py) bildet für jedes $Z$ die [F-Uhren](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/Monotonie.md) auf denselben Ästen wie I1.19. Aus den dortigen [allgemeinen Schranken](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_uhr_3_enduhren_v1_0/pruefung/grenze19/Schranken.md) folgt zuerst $-3{,}1<Z<-2{,}7$. Die Reaktionszeilen aller Stammorte ausser 8 bis 10 enthalten als unbekannten Vektor $v$ die freien Stammgewichte, $X_j=w_jt_j$ für 8 bis 10, $t_7-7$, die freie Hauptuhr T und r. Der einzige verbleibende Produkttyp $w_j(t_7-7)$ in der Zeile 7 wird als Koeffizient in $[0,1]$ mal $(t_7-7)$ eingeschlossen. Zu jeder tatsächlichen Lösung gehört deshalb eine zulässige lineare Matrix. Dies ist eine Erweiterung zur Abschätzung.

Für $d=D/10^6$, $K=2S$, $\epsilon=10^{-11}$ ersetzen wir Zeile 20 durch die Differenz zu 17, geteilt durch $\epsilon$. Die Originalkopplungen liefern

$$
(t_{18}-t_{17})w_{18}+\frac{H}{2\epsilon\,10^{12}}r
=d\left(1+\frac1K\sum_j c_{20,j}w_j\right).
$$

Der Beitrag der gemeinsamen Lage m hebt sich darin auf. Die weiteren Vorkommen von m liefern einen bekannten Vektor $g$ vor $\mu=m-8\in[-8,9]$. Mit $x=(D-1941{,}875)/0{,}875$ ist das System

$$
M v=b+\ell x+e_3 Z+g\mu.
$$

In $\ell$ werden nur die exakte Steigung des Sollwerts $j_2$ sowie der rein affine D-Anteil der normierten rechten Seite von Zeile 20 gebündelt. In $e_3Z$ steht ausschliesslich der explizite Stellerterm. Alle weiteren Abhängigkeiten in M und b bleiben als Intervalle erhalten. Insbesondere ist die Uhr bei 3 auch in der Reaktion von 2 enthalten.

## Auswertung

Die [lineare Einschliessung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e08878168b6fc016c30a446ae7e7f93fed0dd933/research/rax_cqg/dust_collapse/x6_scale_i1_autonome_gewichte_v1_0/pruefung/monoton.py) kontrolliert die Invertierbarkeit und liefert eine Box für v. Für die Zeile $l$ verwenden wir $q=lP$ mit einer rationalen Näherungsinversen P. Die Identität

$$
lv+\alpha Z+\beta\mu=qb+(q\ell)x+(q e_3+\alpha)Z+(qg+\beta)\mu+(l-qM)v
$$

hält die gemeinsamen Beiträge bis nach der Addition zusammen. Die Box liefert $t_7>6{,}9999$. Weil $7\prec10$, gilt $Y=X_{10}-6{,}9999w_{10}\ge0$. Wir verwenden als untere Schranken $Z-0{,}4Y$ und $B-cY$ und als obere $Z+0{,}807w_{10}$ und $B+h w_{10}$. Für $(c,h)$ dienen $(13{,}63,27{,}52)$ in N25 und $(13{,}47,27{,}18)$ in N26. Diese rationalen Hilfsgrössen vermindern die Intervallbreite. Sie ändern keine Modellgleichung.

Die Rechnung wiederholt die Einschliessung einmal mit dem nach aussen gerundeten Z-Bereich und bildet $A_3$ über die [Bilanz](Bilanz.md). Beide Ausgaben sind im [Protokoll](Lauf.txt) enthalten. Der Beweis benötigt weder eine angenommene Eindeutigkeit noch eine Suche über ein Raster von Hilfsuhren.
