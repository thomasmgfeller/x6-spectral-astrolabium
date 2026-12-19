# X6-SCALE · Kompensation bei einer neuen Geburt

**19. Dezember 2026 · Fassung 1.0 · CST-DUST · Variante A · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/) · [Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_kompensation_v1_0/X6_SCALE_Kompensation.html) · [PDF, 9 Seiten](X6_SCALE_Kompensation.pdf) · [Reproduktionspaket](X6_SCALE_Kompensation_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

## Erweiterter Ausschlusssatz

Kann ein neues Ereignis die zusätzlichen Reaktionen ausgleichen, wenn alle bisherigen Uhren, Gewichte und Quellenimpulse unverändert bleiben? Die Studie führt die [Einzelerweiterung aus #580](../x6_scale_schnittstellen_v1_0/) fort. Die alte Ordnung bleibt ein Ideal. Die alten Rollen, Kopplungen, Parameter und inneren Gleichungen bleiben erhalten. Alte Randreaktionen dürfen sich ändern.

Jedes gewöhnliche neue Ereignis trägt den S1-Term mit den Intervallkoeffizienten 1, −9, 16, −8 und danach null. Seine Uhr liegt strikt über denen seiner Vorgänger, sein Gewicht zwischen null und eins. Bei freier Variation von Uhr und Gewicht gilt Folgendes.

- Alle 6’000 zulässigen Wurzeln der Gewichtsgleichung aus 25’268 Kombinationen von Zustand und Vergangenheit verfehlen die freie Zeitgleichung. Der Betrag der Zeitreaktion übersteigt das 0,7095-Fache des neuen Gewichts.
- Auch ein zweiter gewöhnlicher Partner mit wählbaren Randdaten genügt in den 52 geprüften Zuständen nicht. Präzisierung zu Abschnitt 02 des Berichts für den späteren freien Ort — von den 2’080 verbliebenen Paarfällen scheitern 52 bereits bei leerem alten Vorgängerideal und 2’028 an der Eliminationsgleichung.
- Für einen beliebig grossen endlichen Block mit derselben alten Vergangenheit für alle neuen Orte ist ein Ausgleich ausgeschlossen, sobald diese Vergangenheit Ereignis 18 enthält. Die innere Ordnung der neuen Orte ist beliebig. Die allgemeine Frage für gemischte Vergangenheiten bleibt offen.

[Einzel- und Paarbeweis](pruefung/Zwei_Orte.md) · [Bilanz](pruefung/Virial.md) · [Blocksatz](pruefung/Block.md) · [Weitere Randbedingungen](pruefung/Randbilanz.md) · [Ergebnisse](pruefung/daten/Einzel_und_Paare.json)

## Positiver Existenznachweis unter geänderten Randbedingungen

Wir halten die neuen Uhren als Randwerte und lassen ihre Reaktionen offen. Die Gewichte bleiben frei und die neuen Orte sind paarweise unvergleichbar.

| Bedingung | Befund |
|:--|:--|
| In 51 der 52 Referenzbereiche | Es bleiben nur Kopien mit Vorgängern 0 und 1. |
| S1, N26, d = 0,002001 | 20 gemeinsam abgestimmte Orte gleichen alle 19 alten inneren Zeitgleichungen exakt aus. Alle sieben alten Randreaktionen ändern sich. Jede neue Uhr trägt eine von null verschiedene Reaktion. |
| Erneute S2-Rollenerkennung im gesamten Graphen | Jeder nichttriviale parallele Ausgleich benötigt mindestens einen weiteren direkten Nachfolger von Sonde 22. Damit wird ihr Anschluss neben 7 mehrdeutig. |
| Ein zusätzlicher direkter Nachfolger von 18 | Bei kleinen unabhängigen Laständerungen müssen in dieser konkreten Familie mindestens 16 der 20 Helfergewichte wechseln. Bei fester Gewichtssumme wechseln alle 20. |

Diese gemeinsame stationäre Lösung liefert keine autonome Folge einzeln stationärer Geburten. Die zeitliche Entwicklung eines unabhängigen Reaktionsspeichers bleibt eine Forschungsfrage.

[Existenz und S2-Ausschluss](pruefung/Parallel.md) · [Zeit- und Gewichtsintervalle](pruefung/daten/Randloesung.json) · [Sonde 22](pruefung/daten/Rollen.json) · [Intervention nach 18](pruefung/Familie.md) · [Vier neue Quellen](pruefung/Zusatzversuche.md)

## Reproduktion

Das ZIP entpacken und im Ordner **X6_SCALE_Kompensation** mit Python 3.12 und der Standardbibliothek ausführen. Alternativ kann der Ordner **pruefung** aus dem Git-Checkout verwendet werden.

~~~sh
python3 -IBS verify.py
~~~

Der vollständige Kernlauf prüft die Vorgängerstudien, schliesst die 22 älteren S1-Lösungen erneut ein und vergleicht die sieben neuen Ergebnisdateien byteweise. Die 30 zulässigen A7-Einschlüsse und die separate Negativkontrolle mit negativem Gewicht bei 6 bleiben im eingebetteten Archiv dokumentiert. Optionale Softwarevergleiche aus #580 sind für die neuen Aussagen entbehrlich. Die interne Reproduktion ist bestanden. Eine externe Replikation und eine vollständige Lean-Formalisierung stehen aus.

[Anleitung](pruefung/README.md) · [Prüfprogramm](pruefung/verify.py) · [Rationale Zertifikate](pruefung/daten/) · [Markdown](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

## SHA-256 der Forschungsdateien

~~~text
544fca2a830a123e3d5a9e089bcca3535348f69656b3df0c0abcf14828be2f74  X6_SCALE_Kompensation.html
7cc791b5c86168564814c41ac5e8a47673c7fef25a9a9a89fe638c6dfefbd4ff  X6_SCALE_Kompensation.pdf
476afd754ff5a7ad4fb3fed8475eecaafb2a280960bdd35409539046da9b10c3  X6_SCALE_Kompensation_Pruefpaket.zip
~~~
