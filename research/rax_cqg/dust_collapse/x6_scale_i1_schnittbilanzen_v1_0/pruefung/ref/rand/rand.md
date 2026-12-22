# Gleiche Gesamtbilanz, verschiedene innere Felder

**Ein offener Anschluss kann eine Reaktion tragen.** Selbst wenn ihre Summe an allen offenen Anschlüssen exakt erhalten bleibt, können sich Uhr 3 und Gewicht 19 ändern. Das zeigen vollständig stationäre Lösungen der offenen Variante A. Über den zeitlichen Verlauf nach einem Eingriff sagen diese Lösungen nichts aus.

## Welche Bilanz gilt?

Nach [I1.7, Abschnitt 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_transfer_v1_0/pruefung/teilung.md) gilt für $i\prec j$

$$
f_{ij}=c_{ij}w_j(t_j-t_i),\qquad
J_i=\sum_{j\succ i} f_{ij}-\sum_{k\prec i} f_{ki}.
$$

Jedes innere Paar kommt einmal mit jedem Vorzeichen vor. Es folgt $\sum_i J_i=0$. Für ein nach unten abgeschlossenes Teilstück K gilt sogar

$$
\sum_{i\in K,\ j\notin K,\ i\prec j} f_{ij}=\sum_{i\in K}J_i.
$$

Die Beiträge können beide Vorzeichen haben. Eine Interpretation als positiver hydraulischer Druck folgt daraus nicht. Für $K=\{0,1,2,15,16,19\}$ ist die Summe immer $J_0+J_1+J_2$, weil $J_{15}=J_{16}=J_{19}=0$. Sie bleibt bei allen folgenden Beispielen gleich.

An den offenen Orten $O=\{8,9,10,A,B\}$ sind weder $F=0$ noch $J=0$ gefordert. Die geschlossenen Zeilen enthalten auch vorgegebene Reaktionen und die beiden Steller mit $S=2^{21}$. Die vier Quellenimpulse summieren sich zu null. Damit gilt

$$
R=\sum_{i\in O}J_i
=-(J_0+J_1+J_2)-S(t_3+t_7-19/6-7)+(W-2048).
$$

Bei unveränderter Eingabe ist die Erhaltung von R genau die Erhaltung von $t_3+t_7$. Wer zusätzlich $t_7$ festhält, erhält somit auch $t_3$. Eine weitere Bindung von $w_{19}$ auf den Referenzwert erzwingt nach [I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/kegel.md) in der dortigen Klasse die ursprünglichen Anschlüsse.

## Drei getrennte Gegenbeispiele

Wir vergleichen N26, Modus L, $D=1941$, $a=0$, $s=+1$, $W=2049$ mit der exakten Einzelregel aus I1.6. Ihr Ende T mit Eltern 11, 13, 23, 24 trägt $2^{-20}$. Für den Vergleich lässt sich T auch durch zwei identische Kopien mit halbem Gewicht ersetzen. Die neuen Enden A und B sind unvergleichbar und tragen je $2^{-21}$. Die beiden Endzeiten sind getrennte Unbekannte.

In der Tabelle bleibt jeweils **eine** der drei Summen auf ihrem exakten Referenzwert. In der zweiten Zeile ist $E=J_A+J_B$ mit $J_T^*$ zu vergleichen. In der dritten ist $C=C_{16}+C_{19}$ der negative Nettofluss aus $\{0,1,2,15\}$ nach $\{16,19\}$ gemäss [I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/fluss.md). Der interne Beitrag von 16 nach 19 zählt dabei nicht mit. Für die Änderungen gegenüber der Referenz gibt jede Zahl n in den beiden rechten Spalten das offene Intervall $(n,n+1)$ an.

| Exakt gleich | Direkte Eltern von A | Direkte Eltern von B | $10^{20}\Delta t_3$ | $10^{20}\Delta w_{19}$ |
|---|---|---|---:|---:|
| R, alle offenen Orte | 12, 23, 24 | 14, 23, 24 | −1 667 793 712 | −276 730 698 |
| E, nur A und B | 11, 23, 24 | 13, 23, 24 | −17 498 571 342 | 1 223 820 257 |
| C, beide Zuflüsse | 12, 23, 24 | 14, 23, 24 | −3 233 689 173 | −155 734 936 |

Im ersten Fall steigt E um rund $1{,}09312\cdot10^{-5}$. Die offene Reaktion an 8, 9 und 10 zusammen sinkt exakt um denselben Betrag. Im zweiten Fall bleibt neben E sogar die Vereinigung der beiden Elternmengen gleich der alten Elternmenge. Im dritten Fall sinkt $C_{19}$ um rund $3{,}114\cdot10^{-12}$, während $C_{16}$ genau diesen Betrag gewinnt. Die jeweils anderen zwei Summen ändern sich. Der Nachweis betrifft keine gleichzeitige Festlegung aller drei.

## Warum die Gleichheiten exakt sind

[Der Prüfer](rand.py) benutzt die [Fixpunktrechnung aus I1.9](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_erhaltungsbedingungen_v1_0/pruefung/einzel.md). Er erzeugt alle 13 F- und 22 J-Gleichungen aus der transitiven Ordnung neu und vergleicht sie mit dem direkten Ersatz der alten Endspalte. Die beiden Summenidentitäten prüft er als Polynome einschliesslich der Reaktionsreste.

Der Fehler jeder Referenzkoordinate ist kleiner als $\rho=10^{-76}$. Der Prüfer setzt diese Intervalle in die jeweiligen Polynome ein und kontrolliert die Hüllen über die Summen absoluter Koeffizienten. Die 36. Gleichung bindet $t_3+t_7$, $E/2^{-21}$ oder C an den jeweiligen Referenzmittelpunkt plus $r\xi$, mit $|\xi|\le1$ und $r=2\rho$ im ersten Fall bzw. $1000\rho$ in den beiden anderen Fällen. Das Intervall enthält den exakten Referenzwert. Für **jedes** $\xi$ darin gilt der rationale Kontraktionsnachweis in einer Box mit Koordinatenradius $10^{-30}$. Insbesondere gibt es eine Lösung für den Parameter, der exakt den Referenzwert liefert.

Für jedes Gewicht ausser den vier vorgegebenen Nullgewichten gilt $\min(w_i,1-w_i)>9{,}4\cdot10^{-8}$. Bei 8, 9 und 10 steht im Rechner $X_i=w_it_i$. Schreibt man $t_i=n_i/d_i$ mit $d_i=w_i$ an diesen drei Orten und sonst 1, so ist $n_jd_i-n_id_j>2{,}1\cdot10^{-5}$ für jede Relation. Die strikte Zeitordnung bleibt gewahrt. Alle drei Rechnungen sind im Paket mit **python3 -IBS rand/rand.py** reproduzierbar.
