# Variante A als stationäres Randproblem

## Innere Variation und vorgegebene Impulse

Die Ordnung, die sechs Änderungen der Materiekopplungen, die Sollzeiten $\tau$ und die Parameter $W,K$ bleiben fest. Wir verwenden unabhängige relative Zeitkoordinaten mit festem $t_0=0$, $s=2^{21}$, $Z=(15,17,20,22)$ und $M=I_4+\mathbf1\mathbf1^\top$. Mit $F_j=19+\sum_{i\prec j}c_{ij}(t_j-t_i)^2$ und der Kantenreaktion $J_i$ aus [Autonomie 5, § 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_autonomie_ereignis_21_v0_1/Nachweis.md) erzeugt das folgende Funktional die inneren Zeilen.

$$
\begin{aligned}
I={}&-\tfrac12\sum_j w_j F_j
-\tfrac{s}{2}\left[(t_3-19/6)^2+(t_7-7)^2\right]+(W-2048)t_3\\
&-\pi^\top(t_Z-\tau)+\tfrac{1}{2K}\pi^\top M\pi .
\end{aligned}
$$

Die vier Hilfsimpulse $\pi$ und alle vier Zeiten $t_Z$ werden **unabhängig** variiert. Die Gewichte auf Z bleiben null. Aus dem Staubterm entstehen $\partial_{t_i} I_d=J_i$ und $\partial_{w_j} I_d=-F_j/2$. Die Steller ergeben $J_3=s(t_3-19/6)-(W-2048)$ und $J_7=s(t_7-7)$. Auf Z folgen gleichzeitig

$$
\partial_{t_Z} I=J_Z-\pi=0,\qquad
\partial_\pi I=-(t_Z-\tau)+M\pi/K=0.
$$

Für eine **vorgegebene** Präparation $p$ kommt die Anschlussbedingung $\pi=p$ hinzu. Damit gelten exakt $J_Z=p$ und $t_Z=\tau+Mp/K$. Das ist eine Bedingung an die Lösungsmenge. Sie kann im Gleichungssystem sofort nach dem Ableiten eingesetzt werden. Die Rechnung erfordert keine nachträgliche Wahl von $p$ anhand gefundener Lösungen.

Fixiert man $\pi=p$ bereits vor der Variation, erhält man nur die Reaktionsgleichung. Fixiert man zugleich $t_Z$, entfällt auch diese. Ein gewöhnlicher Zusatz $\lambda^\top(\pi-p)$ mit freiem $\lambda$ lässt die Gleichung für $t_Z$ eine unbekannte Gegenkraft aufnehmen und liefert ebenfalls nicht beide Bedingungen. Umgekehrt bestimmt das gemischte Funktional ohne die Anschlussbedingung die Impulse mit der Lösung. Ein vorgegebener Impulsvektor ist damit noch nicht realisiert.

Für $K>0$ gilt $M^{-1}=I_4-\mathbf1\mathbf1^\top/5$. Stationäres Eliminieren von $\pi$ ergibt den reduzierten Term $-K(t_Z-\tau)^\top M^{-1}(t_Z-\tau)/2$. Auch dann muss $KM^{-1}(t_Z-\tau)=p$ als Zusatzbedingung erhalten bleiben. Das ist die reduzierte gemeinsame Quelle aus [Etappe 2.13, Linkregel und Wirkung](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_bilanz_21_v0_1/X6_Etappe_2_13.html) mit $\alpha=1/K$ und insgesamt umgekehrtem Vorzeichen.

## Offene Ausgänge und gehaltene Daten

Setze $T=N-1$, $A=\{0,1,2\}$ und $B=\{8,9,10,T\}$. Für jeden einzelnen Variationslauf sind die drei Zeiten auf A, die Gewichte bei $0,1,2,3,7,T$ und auf Z sowie die sieben Anschlusswerte $(t_8,t_9,t_{10},t_T,w_8,w_9,w_{10})$ gehalten. Alle übrigen Zeiten und Gewichte sowie $\pi$ werden variiert. Die offene Aufgabe umfasst die Vereinigung dieser stationären Lösungen über alle zulässigen Anschlusswerte, eingeschränkt durch $\pi=p$, Gewichtsgrenzen und strikte Ordnung. Bei festem $J_A$ sind dessen drei Werte weitere Bedingungen an die rohen Kantenreaktionen. Ohne diese Vorgabe bleiben sie Ausgaben.

Für Änderungen der Anschlusswerte verbleibt auf inneren Lösungen die Randform aus [Autonomie 2, § 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_autonomie_randbilanz_v0_1/Nachweis.md)

$$
\Theta_B=\sum_{b\in B}J_b\,\delta t_b-\tfrac12\sum_{b=8,9,10}F_b\,\delta w_b.
$$

Das feste Endgewicht hat keine Variation. Eine freie, unbelastete Variation aller sieben Werte würde sieben zusätzliche Nullgleichungen verlangen. Bei beweglichem Anschluss muss die Gegenwirkung die Randform für die erlaubten gemeinsamen Variationen ausgleichen. Koppelt sie auch an innere Grössen, sind deren Gleichungen neu abzuleiten. Ein Beispiel mit Rückwirkung auf 7 und ordnungsspezifischer Kalibrierung liefert die [dynamische Randstudie, §§ 1–2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_randdynamik_v0_1/pruefung/Nachweis.md).

Eine Last am Ursprung setzt eine Fortsetzung des Funktionals auf absolute Zeiten voraus. Schreibt man $t_i=y_i-y_0$ bei festen Sollwerten und fester Zeiteinheit, enthält die Ableitung nach $y_0$ zusätzlich zu $J_0$ die beiden Stellerkräfte $s_3=s(t_3-19/6)-(W-2048)$ und $s_7=s(t_7-7)$ sowie $\sum_i\pi_i$. Dieser Ausdruck ist von der reinen Kantenreaktion $J_0$ zu unterscheiden.

## Normierung und Geltungsbereich

Die [Randwirkungsstudie, § 2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_randwirkung_aus_x6_dynamik_v0_1/pruefung/Nachweis.md) verwendet $T_i=\ell_t t_i$, $\ell_t^2=2/(19a_0)$ und $I_d=19S_d=-\sum_j w_jF_j/2$. Das stimmt mit $Q=-38S_d=\sum_jw_j F_j$ aus [Etappe 2.4.3, § 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/p3_zweigauswahl_v0_1/Nachweis.md) bei entsprechendem Kern überein. Die Wahl $(W-2048)t_3$ unterscheidet sich von $(W-2048)(t_3-19/6)$ um eine nur bei festem W konstante Grösse. Nullstellen einer Gesamtvariation bleiben unter gleichförmiger, von null verschiedener Skalierung erhalten. Absolute Randableitungen und Wirkungsphasen erfordern eine gemeinsame Normierung.

Der [frühere gemeinsame X6-Kandidat, § 1](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/274186a166a08598492f066996b5a7ca918307e1/research/rax_cqg/dust_collapse/gemeinsame_wirkung_und_materieller_empfaenger_v0_1/audit_wirkung/WIRKUNG.md) enthält zusätzlich einen geometrischen Beitrag und ein eigenes Skalarfeld. Auf fester Ordnung bleiben die hier variierten Staubzeilen davon bei fehlender direkter Kopplung unberührt. Für Ordnungswechsel, eine Summe über Historien oder eine physikalische Randdynamik fehlen im obigen Funktional diese Festlegungen. Auch ein geometrischer Schnitt und ein materieller Rand bedürfen eigener Zuordnungen.
