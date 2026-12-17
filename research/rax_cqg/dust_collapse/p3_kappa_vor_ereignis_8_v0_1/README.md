# CST-DUST · Eichung der Materialsteifigkeit κ vor Ereignis 8

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_kappa_vor_ereignis_8_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_kappa_vor_ereignis_8_v0_1/pruefung/X6_Kappa.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_kappa_vor_ereignis_8_v0_1/X6_Kappa_Pruefpaket.zip) · [Anleitung](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#544](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/544)**

Im vollständigen stationären Gleichgewicht bestimmen wir die Materialsteifigkeit κ aus Messungen an strikten Vorgängern von Ereignis 8. Bei W = 2042 enthält das errechnete Intervall in allen 63 Modellfällen den Referenzwert. Die getrennte Eichung bei W = 2054 bestätigt die Ergebnisse. Beide Auswertungen kommen ohne Messwerte an 8, 9 und 10 aus.

| Frühe Anzeigen | Nachkommastellen | Obere Grenze der grössten κ-Breite |
|---|---:|---:|
| 16 Zeiten und 8 Gewichte | 30 | 2,511 · 10⁻¹⁶ |
| Zusätzlich 3 separat gerundete Kräfte | 26 | 4,121 · 10⁻¹⁶ |

Bei W = 2051 entscheidet die anschliessende Auslese mit 14 Zeitmarken auf 19 Nachkommastellen das Vorzeichen von w₉ − w₈ in 63 von 63 Fällen. Mit dem Gesamtintervall [50,160] sind es zwei Fälle. Die spätere Auslese benötigt Zeiten an 8 bis 10. Bei 17 Nachkommastellen in der Eichung gibt es zwei Paare mit identischen frühen Anzeigen und verschiedenen Steifigkeiten.

**P3 bleibt auf HOLD.** Die Studie verwendet synthetische Daten und ein festes Endgewicht. Die vollständigen Gleichgewichtsbedingungen übertragen Information aus späteren Ereignissen in die frühen Gleichungen. Im auf die 19 strikten Vorgänger beschränkten Modell kommt κ nicht vor. Die physikalische Verfügbarkeit der Messungen und eine autonome Frühprognose bleiben offen.

## Reproduktion

Im Verzeichnis [pruefung](pruefung/) oder nach Entpacken im Ordner X6_Kappa mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die Option <code>--with-base</code> rechnet zusätzlich #544 nach. Im äusseren Studienverzeichnis prüft <code>sha256sum -c SHA256SUMS</code> die veröffentlichten Dateien.

- [Nachweis](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Eichung](pruefung/eichung/lesen.py) · [Beispiel](pruefung/beispiele/A30.json)
- [Alle Ergebnisse](pruefung/Ergebnisse.json) · [Kontrolle der Gleichungen](pruefung/Schnitt.json) · [Fehlerbudgets](pruefung/Spielraum.json)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des unveränderten Archivs <code>64e9b5465b786fb7ee913d2ec99dded903e35640f9224a427da341b2297180fa</code>
