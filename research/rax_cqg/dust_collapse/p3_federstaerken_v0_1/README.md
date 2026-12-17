# CST-DUST · Federstärken, Messgenauigkeit und Rückwirkung

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_federstaerken_v0_1/) · [104 Federpaare vergleichen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_federstaerken_v0_1/pruefung/X6_Federstaerken.html) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_federstaerken_v0_1/X6_Federstaerken_Pruefpaket.zip) · [Reproduktion](pruefung/README.md)

**17. Dezember 2026 · Anschluss an [#546](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/546)**

Im stationären Staubballmodell halten zwei Federn die Zeitmarken 1 und 2 nahe an ihren Sollwerten. 104 Federpaare × zwei Lasten × 63 Fälle ergeben 13 104 Gleichgewichte. Alle 104 832 Gewichtsintervalle umfassen die zugehörigen Referenzwerte im Zustand mit Federn. Die Rückwirkung bezeichnet die grösste Änderung unter den acht Gewichten gegenüber dem jeweiligen eingespannten Zustand.

41 Paare senken die maximale Rückwirkung und die maximale Intervallbreite in jedem der 126 Vergleiche. Sieben senken bei ursprünglicher Rundung auch den grössten Fehler der Intervallmitte bei beiden Lasten. Unter diesen sieben erreicht das Paar Λ₁ = 144115188075855872 und Λ₂ = 11437713339353641 die geringste maximale Rückwirkung. Die Vergleichsbasis aus #546 verwendet zweimal 2⁵⁶.

| Änderung des Maximums über 63 Fälle | W = 2042 | W = 2054 |
|---|---:|---:|
| Rückwirkung | −93,26 % | −93,27 % |
| Breite der Gewichtsintervalle | −0,010067 % | −0,010067 % |
| Fehler der Intervallmitte | −18,14 % | −3,76 % |

Beim gewählten Paar mit einem Verhältnis von rund 12,6 zu 1 sinkt der Schätzfehler in 63 der 126 Fälle. Die drei Maxima verbessern sich an beiden Lasten für drei von sieben Rundungsgittern. Kein Paar schafft dies bei jeder Rundung. Eine eigene Ablesung der Zeitdifferenz 17−20 mit 48 Nachkommastellen senkt die Intervallbreite beim gewählten Paar um den Faktor 191,7. Sie benötigt zusätzliche Information vor Rundung der Einzelzeiten.

**P3 bleibt auf HOLD.** Die Modellrechnungen verwenden synthetische Zeiten und stationäre Rückwirkung. Die verbleibende Änderung der Gewichte übertrifft die Messbreite im Maximum um einen Faktor von rund 5 · 10¹⁴. Die physikalische Umsetzbarkeit und die Rückwirkung einer eigenen Differenzuhr bleiben offen.

## Reproduktion

Im Ordner [pruefung](pruefung/) oder nach Entpacken im Ordner X6_Federstaerken mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --with-base --jobs 4
~~~

Die Option <code>--with-base</code> wiederholt zusätzlich die Berechnungen aus #546. Im Studienordner prüft <code>sha256sum -c SHA256SUMS</code> die äussere Prüfsummenliste.

- [Herleitung](pruefung/Nachweis.md) · [Gleichgewichte](pruefung/modellversuch.py) · [Zeitinversion](pruefung/leser/zeiten.py) · [Eingabebeispiel](pruefung/beispiele/Kandidat.json)
- [Raster](pruefung/daten/Raster.csv) · [Einzelfälle](pruefung/daten/Faelle.csv) · [Auswahl](pruefung/daten/Kandidat.json) · [Rundungskontrollen](pruefung/daten/Phasen.json)
- [Prüfprogramm](pruefung/verify.py) · [Prüflauf](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des unveränderten Archivs <code>226b2fa0a849514d1fab1bd8e82f7124aa38d86b28cfccfed4e0692ef6c0928b</code>
