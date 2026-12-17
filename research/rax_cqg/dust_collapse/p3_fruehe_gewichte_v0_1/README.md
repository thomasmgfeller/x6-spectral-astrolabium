# CST-DUST · Acht frühe Gewichte aus Zeitmessungen

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_fruehe_gewichte_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_fruehe_gewichte_v0_1/pruefung/X6_Fruehe_Gewichte.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_fruehe_gewichte_v0_1/X6_Fruehe_Gewichte_Pruefpaket.zip) · [Anleitung](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#545](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/545)**

Die acht Gewichte an 4, 11, 12, 13, 14, 16, 18 und 19 waren bisher Messvorgaben. In allen 63 stationären Modellfällen enthalten die aus frühen Zeitwerten und bekannten Eingriffen berechneten Intervalle die jeweiligen Referenzgewichte. Weder ein gemessener Gewichtswert noch ein Zahlenwert von κ geht in die Rekonstruktion ein.

| Aufbau bei W = 2042 | Zeitauflösung in Nachkommastellen | Gewichtsbreite höchstens | κ-Breite nach Übergabe an #545 höchstens |
|---|---|---:|---:|
| 16 frühe Zeitmarken | 47 | 1,099 · 10⁻²⁶ | 1,474 · 10⁻¹⁶ |
| 16 Zeiten und separate Differenz t₁₇ − t₂₀ | 34 und 48 | 5,220 · 10⁻²⁶ | 6,980 · 10⁻¹⁶ |
| 18 Zeitmarken mit zwei bekannten Federn | 46 | 1,299 · 10⁻²⁶ | 1,922 · 10⁻¹⁶ |

Im ursprünglichen Aufbau lässt die reduzierte Zeitbilanz eine Richtung frei. Für jeden Fall sind zwei Belegungen mit gleichen frühen Zeiten und verschiedenen Gewichten dokumentiert. Die Gleichheit von κ an 8 bis 10 liefert die zusätzliche Bedingung. Die Federprobe an 1 und 2 kommt bei der Gewichtsbestimmung ohne diese Materialgleichungen aus, verändert aber den untersuchten Zustand.

**P3 bleibt auf HOLD.** Alle Fälle sind synthetisch. Die Methoden setzen stationäre Rückwirkung und das feste Endgewicht voraus. Die Zeitauflösungen sind geprüfte Einstellungen in Modelleinheiten. Eine physikalische Realisierung und eine autonome Frühprognose bleiben offen.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder nach Entpacken im Verzeichnis X6_Fruehe_Gewichte mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die Option <code>--with-base</code> wiederholt die Berechnungen aus #545. Die äussere Prüfsummenliste lässt sich im Studienordner mit <code>sha256sum -c SHA256SUMS</code> prüfen.

- [Herleitung](pruefung/Nachweis.md) · [Zeitinversion](pruefung/leser/zeiten.py) · [Federprobe](pruefung/federn.py) · [Beispiel](pruefung/beispiele/F46.json)
- [Ergebnisse](pruefung/Ergebnisse.json) · [Einzelfälle](pruefung/Einzelfaelle.json) · [Zeugenpaare](pruefung/Freiheit.json) · [Kontrollen](pruefung/kontrolle.py)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des unveränderten Archivs <code>d42938c9a2da547ad5210686dd917d072991153a440e65fae3367e99628acf50</code>
