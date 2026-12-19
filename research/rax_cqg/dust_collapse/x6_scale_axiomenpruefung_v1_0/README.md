# X6-SCALE · Axiomenprüfung und Ausschlusssatz für die Tanh-Kopplung

**19. Dezember 2026 · Version 1.0 · CST-DUST · Stationäre Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/) · [Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/X6_SCALE_Axiomenpruefung.html) · [PDF, 14 Seiten](X6_SCALE_Axiomenpruefung.pdf) · [Reproduktionspaket](X6_SCALE_Axiomenpruefung.zip) · [SHA-256](SHA256SUMS)

Die Nachrechnung bestätigt die archivierten Ergebnisse [S1](../x6_scale_s1_v1_0/), [S2](../x6_scale_s2_v1_0/), [S3](../x6_scale_s3_v1_0/) und [S4](../x6_scale_s4_v1_0/). Die Bezeichnungen S5 und S6 im Bericht beziehen sich auf den begutachteten Entwurf. Seine kosmologischen und experimentellen Vorhersagen sind nicht nachgewiesen.

## Ausschlusssatz

In N25 und N26 bleiben die S1-Gewichtsbedingungen und die A7-Präparation erhalten. Ausschliesslich die beiden aktiven Links von 17 und 20 zum Leser 18 erhalten bei positivem Zeitabstand y die Kopplung

$$c(y)=1-\frac{\varepsilon(N)}{2}\bigl(1+\tanh(y/\sigma)\bigr).$$

Bei fester Breite σ > 0, festem N, 0 < ε(N) ≤ 10⁻¹¹, K ≥ 2²¹, gleichen Sollzeiten, exakt erfüllter Impulsvariation und Δp = p₂₀ − p₁₇ ≠ 0 gibt es keine stationäre Lösung. Die übrigen Terme der S1-Wirkung bleiben unverändert. Der Beweis berücksichtigt die Ableitungen der zeitabhängigen Kopplung.

Für jede der 22 Präparationen muss bei mindestens einer der beiden dimensionslosen Quellgleichungen der Betrag des Residuums grösser als 9,5049 · 10⁻¹⁵ sein. Eine Toleranz von 10⁻¹² allein kann den Konflikt übersehen. Die Schranke gilt bei exakt erfüllter Impulsvariation.

[Beweis in Abschnitt 03](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/X6_SCALE_Axiomenpruefung.html#paar) · [Druckfassung, Seite 4](X6_SCALE_Axiomenpruefung.pdf#page=4) · [Textquelle](pruefung/Pruefbericht.md) · [LaTeX](pruefung/Pruefbericht.tex)

Der Satz betrifft diesen isolierten Austausch in S1. Die Maximumregel aus S4, die differenzbasierte Auslese aus S2 und die eigenständige Wirkung in Definition 8 des Entwurfs werden davon nicht ausgeschlossen.

## Weitere Befunde

| Prüfgegenstand | Ergebnis |
| --- | --- |
| 32 Markierungsmengen auf N25 und N26 | 8 bestimmen die Rollentypen, 16 die Linktypen, keine die feste A7-Orientierung |
| Zeitfenster nach maximaler Kettenlänge | Jeder Link hat genau einen Schritt. Das Fenster lässt alle oder keine Eltern passieren. |
| Multiplikator über alle Ereignisse | Auf endlichen Ordnungen bleibt nur das Nullfeld. |
| Dimension und Kontinuumsgrenze | Der normierte Ordnungsanteil im flachen 4D-Diamanten beträgt 1/10 bei festem n. Der Paaranteil allein genügt nicht. |
| Kontrast eines Interferometers | Bei identischen inneren Zuständen ist der reine Amplitudenverlust von zweiter Ordnung. |

## Offline nachrechnen

Nach dem Entpacken in den Ordner `X6_SCALE_Axiomenpruefung` oder direkt ins [Prüfverzeichnis](pruefung/) wechseln. Python 3.12 mit der Standardbibliothek genügt. Der zweite Aufruf führt zusätzlich die Originalprüfer aus. S1 und Autonomie 7 sind im S2-Archiv enthalten.

~~~sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
python3 -IBS verify.py --originale
~~~

[Anleitung](pruefung/README.md) · [Prüfer](pruefung/verify.py) · [Gesamtlauf](pruefung/protokolle/Gesamtlauf.txt) · [Abgleich mit dem S4-Stand](pruefung/Gitvergleich.json) · [Fachquellen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_axiomenpruefung_v1_0/X6_SCALE_Axiomenpruefung.html#quellen)

Der Prüfer reproduziert die endlichen Rechnungen und kontrolliert die Konstanten des analytischen Beweises. Die Nachrechnung ist projektintern. Eine externe Replikation und eine Formalisierung in einem Beweisassistenten stehen aus.

## SHA-256 der Forschungsdateien

~~~text
e119ad52bf55506f560b4bca1091873f5dd22dc28dc76fd4b8e8b75f89916be3  X6_SCALE_Axiomenpruefung.html
fe3a7479d9d4f0d75111ad43e6a3416796f538b2e379a108eb8ac170226dafb9  X6_SCALE_Axiomenpruefung.pdf
8455ca8cfc5c57b02d3e08af51d65b9d15bdea5e8350f8c26b416454f81aa6b7  X6_SCALE_Axiomenpruefung.zip
~~~
