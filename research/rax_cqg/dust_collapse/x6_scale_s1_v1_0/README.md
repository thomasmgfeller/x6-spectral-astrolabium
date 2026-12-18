# X6-SCALE S1 · Die Wirkung des diskreten Staubmodells

**18. Dezember 2026 · Version 1.0 · CST-DUST · Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/) · [Forschungsbericht in HTML](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s1_v1_0/X6_SCALE_S1_Wirkung.html) · [PDF, 12 Seiten](X6_SCALE_S1_Wirkung.pdf) · [Reproduktionspaket](X6_SCALE_S1_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Welche Gleichungen folgen aus einer gemeinsamen Wirkung?

Für eine feste, markierte kausale Ordnung erzeugt die stationäre Wirkung alle inneren Gleichungen aus [Autonomie 7](../p3_autonomie_7_v0_1/). Vier Hilfsimpulse verknüpfen die Zeitmarken mit den Reaktionen. Erst nach der Variation wählen die vorgegebenen Impulse die zulässigen Lösungen aus. Der [Forschungsbericht als Markdown](pruefung/X6_SCALE_S1_Wirkung.md) enthält die vollständige Wirkung, die Randform und die Skalierung der Einheiten.

## Warum braucht die Kopplung zusätzliche Daten?

Die Vertauschung der Ereignisse 17 und 20 erhält die gesamte kausale Ordnung, sowohl in N25 als auch in N26. Dennoch unterscheiden sich ihre Kopplungen an 18 um 10⁻¹¹. Damit kann keine deterministische Regel, die allein die unmarkierte Ordnung verwendet und unter Umbenennung kovariant ist, die feste Kopplungsmatrix von Autonomie 7 erzeugen. Setzt man allein die Kopplung von 17 an 18 auf eins, widersprechen die Gleichungen allen elf geprüften Präparationen. Zusätzliche Felder oder Markierungen bleiben möglich.

## Was wurde geprüft?

| Befund | Geltungsbereich |
| --- | --- |
| 22 lokal eingeschlossene Lösungen | Elf Präparationen in je zwei Ordnungen. Für die lokale Eindeutigkeit sind zusätzlich t₉, t₁₀ und w₁₆ fixiert. |
| 1’210 exakt übereinstimmende Ableitungen | Zwei interne Rechenwege an den rationalen Mittelpunkten. |
| 154 Ausgangskomponenten mit Betrag über 10⁻⁴ | Bei freier, unbelasteter Variation aller sieben Ausgangsgrössen bliebe keine der 22 Lösungen stationär. |

Diese interne Nachrechnung verwendet die Daten aus [Beitrag #571](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/571) am [Quellenstand 3ce076ff](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/3ce076ff4b9c3d848aeaf611dbacb95cd5ac7728). Eine externe Replikation steht aus. Die Herkunft der Markierungen, eine kausale Lösungsregel, das physikalische Anschlussgesetz und der Kontinuumsgrenzwert bleiben offen. **P3 bleibt auf HOLD.**

## Offline nachrechnen

Das ZIP vollständig entpacken. Im Verzeichnis `X6_SCALE_S1` oder hier in [pruefung](pruefung/) genügt Python 3.12 mit der Standardbibliothek.

~~~sh
python3 -IBS verify.py
~~~

Für die zusätzliche Originalprüfung von Autonomie 7 dient der folgende Aufruf.

~~~sh
python3 -IBS verify.py --mit-a7
~~~

[Anleitung](pruefung/README.md) · [Einheiten](pruefung/Einheiten.md) · [Kontrollweg](pruefung/Kontrollweg.md) · [Randvariation](pruefung/Randvariation.md) · [Randdaten](pruefung/Randdaten.csv) · [Prüfcode](pruefung/verify.py) · [Quellen](pruefung/Quellen.json) · [Herkunft](pruefung/NOTICE) · [Lizenz](pruefung/LICENSE)

~~~text
c34c3304037c4e1500090e51ae205d18306e78cb978cc44cdc9e5efd240ad1a9  X6_SCALE_S1_Wirkung.html
278da2e5b962fd0a6e0f77bff0476a1aa19a05c3e046df64286f7233ac72f91f  X6_SCALE_S1_Wirkung.pdf
3518c2ac8af60a24ff6b7ab437f92137a4d7d844bc946514a6b03b30d2883206  X6_SCALE_S1_Pruefpaket.zip
~~~
