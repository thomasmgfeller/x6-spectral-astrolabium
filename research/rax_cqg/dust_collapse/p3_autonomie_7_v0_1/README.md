# CST-DUST · Autonomie 7 · Die Gewichte an 16 und 19

**18. Dezember 2026 · N25 und N26 · Offene Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/) · [Gutachten](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_autonomie_7_v0_1/X6_Autonomie_7_Gutachten.html) · [Reproduktionspaket](X6_Autonomie_7_Pruefpaket.zip) · [Mathematischer Nachweis](pruefung/Nachweis.md) · [SHA-256](SHA256SUMS)

## Reichen die jeweiligen Vorgängerdaten aus?

[Autonomie 6](../p3_autonomie_6_v0_1/README.md) verwendete die Gewichte an 16 und 19 zur Unterscheidung der Fortsetzungen bei Ereignis 21. Wir prüfen jetzt, ob sich diese Gewichte aus der jeweiligen kausalen Vergangenheit bestimmen lassen.

Bei festgehaltener Ordnung und identischer vollständiger Präparation sind beide Gewichte in der offenen Randaufgabe mehrdeutig. Die drei stationären Anfangsreaktionen bleiben dabei frei. Die [lokale Existenzprüfung](pruefung/Beweis.md) zeigt, dass sich beide Gewichte um die bekannten Anker unabhängig variieren lassen.

## Kann eine Regel wenigstens eine passende Fortsetzung wählen?

Für elf verschiedene Präparationen mit H, k = 32, W = 2049 und K = 2²² haben wir je eine Lösung in N25 und N26 nachgewiesen. Die Impulse an 17 und 20 variieren gegensinnig. Diese Ereignisse sind mit 16 und 19 kausal unvergleichbar. Die lokale Regel erhält die Impulsdifferenz nicht vorab.

| Ereignis | Strikte Vorgänger | Ergebnis über alle zulässigen Lösungen |
| --- | --- | --- |
| 16 | 0, 1, 2, 15 | Die beiden äusseren Fälle verlangen w₁₆ < 0,045879 beziehungsweise w₁₆ > 0,059621. |
| 19 | 0, 1, 2, 15, 16 | Bei w₁₆ = 0,048 liegen die 18 Intervalle der neun mittleren Fälle in beiden Ordnungen paarweise auseinander. Die kleinste Lücke übersteigt 0,000000679. |

Eine nachträgliche Prüfung aller 231 Bandpaare zeigt, dass **jede deterministische lokale Regel höchstens eine der elf Präparationen** bedienen kann. Soll ein einziges zusätzliches Register die fehlerfreie Wahl in allen elf Fällen ermöglichen, muss es mindestens elf Zustände unterscheiden. Vier Bit bei fester Wortlänge sind eine Untergrenze für diese Familie.

Eine vorab mitgeteilte Impulsdifferenz ändert die Informationslage. Die [Gegenprüfung mit festem Anfangstripel](pruefung/Nachweis_Gewichte.md) behandelt zusätzliche Annahmen gesondert. Die Rechnung belegt keine physikalische Rückwirkung. **P3 bleibt auf HOLD.**

## Reproduktion

Im entpackten Ordner X6_Autonomie_7 oder in [pruefung](pruefung/) mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

[Anleitung](pruefung/README.md) · [Interner Prüfplan](pruefung/Plan.json) · [Vorgängerdaten](pruefung/Vorgaengerdaten.md) · [Existenznachweis](pruefung/Zeugenbeweis.md) · [Grenzen](pruefung/Grenzen.csv) · [Bilanz](pruefung/Bilanz.json) · [Herkunft](pruefung/NOTICE) · [Lizenz](pruefung/LICENSE)

Beide Rechenwege wurden intern ausgeführt. Eine externe Replikation steht aus.

~~~text
a334fd7e2f36bf2c93d0e1447e8996987b2ae4d3b45c99568b2f19e0f709ad45  X6_Autonomie_7_Gutachten.html
de367444dafedece54f220f36855201f91d3da81c71ed98c1097424971d13616  X6_Autonomie_7_Pruefpaket.zip
~~~
