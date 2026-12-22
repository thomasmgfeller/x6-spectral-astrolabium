# Aus lokaler Bilanz folgt kein einseitiger Transport

**Zwei aufeinanderfolgende Zeitschnitte liefern entgegengesetzte Vorzeichen.** Das bleibt auch dann ein Hindernis, wenn man alle Beiträge auf andere kausal erlaubte Wege umleitet und nur die lokalen Bilanzen erhält.

Grundlage ist der Staubsektor von S1 auf den [I1.12-Zweigen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_reaktionskanal_v1_0/pruefung/kanal.md). Der [Prüfer](bilanz.py) betrachtet die drei Modi L, B, U jeweils für N25 D1, N26 D1 und N26 D2. Er umfasst die ganzen D-Intervalle, $|a|\le1{,}5\cdot10^{-9}$, $|W-2049|\le0{,}01$ und $|u|\le1/128$ mit $t_A=T+u$, $t_B=T-u$.

## Was über einen Schnitt geht

Für jede Relation $i\prec j$ verwenden wir die Konvention

$$
 f_{ij}=w_j c_{ij}(t_j-t_i),\qquad
 J_i=\sum_{i\prec j} f_{ij}-\sum_{k\prec i} f_{ki}.
$$

$J_i$ ist die Ableitung des Staubterms nach der Uhr. Am offenen maximalen Ende ist $J_i=\Pi_i$. An Stellern und Quellen treten in der vollständigen Variation weitere Terme auf. Die Bilanzen beziehen sich auf die gesamte gelöste Ordnung.

Sei I ein vergangenheitsabgeschlossener Teil. Innenbeiträge löschen sich paarweise aus und von aussen führt keine Relation hinein. Daher gilt

$$
 F(I):=\sum_{i\in I,\,j\notin I,\,i\prec j} f_{ij}
      =\sum_{i\in I}J_i.
$$

Für $I_\tau=\{i:t_i<\tau\}$ ergibt sich auf **jedem** der neun Quader

| $\tau$ | $I_\tau$ | eingeschlossener Schnittfluss |
|---|---|---:|
| 3,1 | $\{0,1,2,15\}$ | $3{,}579<F(I_\tau)<3{,}712$ |
| 3,2 | $\{0,1,2,15,3\}$ | $-0{,}334<F(I_\tau)<-0{,}205$ |

Beide Schranken stammen aus der direkten Summe aller schneidenden Relationen. Die lokale Erklärung ist $J_{15}=0$, also zunächst $J_0+J_1+J_2$, dann zusätzlich $J_3=2^{21}(t_3-19/6)-(W-2048)$. Der Steller bei 3 tauscht eine signierte Grösse aus. Kommen beim Verschieben des Schnitts nur Zeilen mit $J_i=0$ hinzu, bleibt der Nettofluss gleich.

**Auch Umleiten hilft bei festen Bilanzen nicht.** Jeder nichtnegative Strom entlang der Ordnung hätte in jedem solchen Schnitt nichtnegative Summe. Das widerspricht dem zweiten Schnitt. Eine globale Vorzeichenumkehr scheitert am ersten. Das Argument gilt ebenso für die unmittelbaren Kanten des Hasse-Diagramms. Für einen beliebigen nichtnegativen Ersatz auf denselben Ereignissen mit Divergenz $J'$ folgt sogar

$$
 \sum_{i\in I_{3{,}2}}(J'_i-J_i)>0{,}205,\qquad
 \sum_i|J'_i-J_i|>0{,}410.
$$

Die zweite Schranke folgt aus $\sum J'=\sum J=0$. Zusätzliche äussere Anschlüsse oder geänderte Quellen wären eine andere Aufgabe.

## Was unmittelbar an 19 geschieht

Schon zwei unmittelbare Kanten, beide zum Ereignis 7, haben verschiedene Vorzeichen. Es gilt $c_{22,7}=-81/8$ wegen der Sonderkopplung und $c_{19,7}=1$. Direkt folgt

$$
 -0{,}074272<f_{22,7}<-0{,}074271,\qquad
 0{,}007866<f_{19,7}<0{,}007867.
$$

An 19 gilt exakt $J_{19}=0$. Die beiden signierten Summen sind gleich und strikt negativ,

$$
 \sum_{19\prec j} f_{19,j}
 =\sum_{i\prec19}f_{i,19}
 = w_{19}(8t_1-16t_2+9t_{15}-t_{16})\in(-0{,}00704,-0{,}00630).
$$

Das stimmt mit der [lokalen Zerlegung aus I1.10](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/7bf2511fb3c4f88a28908171be7eaa76659820ff/research/rax_cqg/dust_collapse/x6_scale_i1_kausale_erhaltung_v1_0/pruefung/fluss.md) überein. Behält man an 19 nur die unmittelbaren Beiträge mit ihren bisherigen Werten, erhält man dagegen

$$
 0{,}00369<f_{19,7}+f_{19,21}-f_{16,19}<0{,}00442.
$$

Man kann jeden signierten Beitrag zwischen entfernteren Ereignissen auf eine Kette unmittelbarer Kanten legen. An jedem Zwischenort kommt dann genau so viel hinzu wie weggeht. Das bewahrt alle $J_i$, verlangt nach dem Schnittbeweis jedoch weiterhin beide Vorzeichen. Ein negatives Vorzeichen zeigt hier eine Eigenschaft der Wirkungsableitung. Es beweist keine physikalische Bewegung in die Vergangenheit.

## Prüfung

Im Hauptordner `python3 -IBS bilanz/bilanz.py` starten. Wie im [Impulsprüfer](../impuls/impuls.py) werden das unveränderte Archiv geprüft und die exakten stationären Lösungen durch rationale Kontraktionsschranken und strikte Zeit- und Gewichtsbedingungen eingeschlossen. Die Schnittausdrücke werden als Polynome vor der Intervallschätzung zusammengefasst. Die unabhängige Kontrolle über die vorgeschriebenen J-Zeilen verwendet für die ersten drei Reaktionen deren affine Abhängigkeit von D. Alle ausgegebenen Ganzzahlgrenzen sind nach aussen gerundet.
