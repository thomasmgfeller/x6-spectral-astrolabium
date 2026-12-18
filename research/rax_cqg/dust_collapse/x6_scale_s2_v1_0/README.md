# X6-SCALE S2 · Markierungen und Kopplungen

**18. Dezember 2026 · Version 1.0 · CST-DUST · Stationäre Variante A · P3 HOLD**

[Studie](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/) · [Interaktiver Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/X6_SCALE_S2_Kopplungen.html) · [PDF · 11 Seiten](X6_SCALE_S2_Kopplungen.pdf) · [Reproduktionspaket](X6_SCALE_S2_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Welche Information steckt in den Feldern?

[S1](../x6_scale_s1_v1_0/) zeigte, dass die kausale Ordnung allein die Uhren 17 und 20 nicht unterscheidet. S2 rekonstruiert die sechs besonderen Kopplungen aus je drei vollständigen stationären Lösungen. Dabei bleiben die Koeffizienten ausserhalb der direkten Verbindungen fest. Je acht weitere Lösungen dienen zur internen Kontrolle.

| Ordnung | Rang / direkte Verbindungen | Einzeln bestimmt | Abgeschlossene Vergangenheiten |
| --- | ---: | ---: | ---: |
| N25 | 30 / 40 | 30 | 470 |
| N26 | 33 / 45 | 29 | 506 |

Drei markierte Anfangsorte und zwei markierte Steller genügen, um die Messwege ohne Ereignisnummern zuzuordnen. Auf allen 976 abgeschlossenen Teilmengen stimmt die Zuordnung in beiden Orientierungen mit der jeweiligen Gesamtlösung überein. Die drei Kopplungsstärken bleiben Geräteparameter.

## Ein unterscheidbarer Fall

Alle 22 archivierten Lösungen passen zu zwei Regeln. Eine wählt die frühere Uhr. Die andere gewichtet beide Uhren, wenn der Abstand klein ist. Bei der halben kleinsten positiven Impulsdifferenz des Archivs (9,505 × 10⁻¹⁵) schliesst die scharfe Auswahl eine zulässige Lösung in beiden Ordnungen aus. Mit der gewählten endlichen Ansprechbreite gibt es in beiden eine stationäre Lösung mit Anteilen von 75 % und 25 %.

[Gerätevergleich](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_s2_v1_0/X6_SCALE_S2_Kopplungen.html#vergleich) · [Inversion](pruefung/Inverse.md) · [Ergebnisse](pruefung/Ergebnisse.json)

Die Breite ist am Archiv kalibriert. Die Ausgangszeit t₉ unterscheidet sich zwischen N25 und N26. Eine unabhängige Messung, eine autonome Zeitentwicklung und der Kontinuumsnachweis bleiben offen. **P3 HOLD.**

## Offline nachrechnen

Das ZIP vollständig entpacken und im Ordner `X6_SCALE_S2` oder direkt im Verzeichnis [pruefung](pruefung/) mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der Lauf prüft die eingebetteten Vorgänger S1 und Autonomie 7 und berechnet die S2-Ergebnisdatei neu. Die Option `--kurz` überspringt die vollständigen Vorgängerläufe.

[Anleitung](pruefung/README.md) · [Prüfcode](pruefung/verify.py) · [Quellen](pruefung/Quellen.json) · [Herkunft](pruefung/NOTICE) · [Lizenz](pruefung/LICENSE)

~~~text
b36869d7dd569b3bd08f82b6bee812c2d295f331280720723d9f48329bb2ccd0  X6_SCALE_S2_Kopplungen.html
26d3b104b1f30851e01d32cf35b6a6ec42fa6b1ea025d2baa1ba8809349742a7  X6_SCALE_S2_Kopplungen.pdf
607086f17af33d1f4b932c64d0d356497bd9a6164554669da82ad70b012e8bd7  X6_SCALE_S2_Pruefpaket.zip
~~~
