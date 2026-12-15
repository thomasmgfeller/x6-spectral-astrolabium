# CST-DUST · Kausale Auslese der Randreaktion

[Studie online](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_kausale_randmessung_v0_1/) · [Prüfbericht und Rechner](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_kausale_randmessung_v0_1/pruefung/X6_Randmessung.html) · [Herleitung](pruefung/Nachweis.md) · [Prüfpaket herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_kausale_randmessung_v0_1/X6_Randmessung_Pruefpaket.zip)

**15. Dezember 2026.** Bei gleichen Gewichten an 8 und 9 fand die [Vorstudie #534](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/534) unterschiedliche Randreaktionen. Wie weit lassen sich diese Unterschiede bereits bei Ereignis 8 vorhersagen?

Für zwei vorgegebene Einstellungen der Uhr bei 9, T und T + h, reichen acht Zeitmarken bis einschliesslich Ereignis 8. Die Messgrösse R ist die Ableitung der Wirkung bei einem Gewichtstausch von 9 nach 8. Für die Änderung bei ansonsten festgehaltenen Feldern gilt

$$
\Delta R = h\left[40T+20h+9t_7-16(t_{14}+t_{18}+t_{19}+t_{22})+8(t_{12}+t_{13})-t_8\right].
$$

Diese Formel benötigt keine Gewichte. Der folgende Vergleich überträgt sie auf separat berechnete innere Lösungen. Die übrigen Felder dürfen sich dabei ändern. Beim Fallpaar aus #534 mit w₈ = w₉ = 0,0037 steigt die Vorgabe von 9,25 auf 9,50.

| Fallpaar | Vorhersage ΔR | Differenz der Lösungen |
| --- | ---: | ---: |
| N25 · A14 und A23 | 40,95589220 | 40,95589566 |
| N26 · A41 und A50 | 40,95639774 | 40,95640120 |

## Was die Gegenprobe zeigt

Bei 64 Vergleichen bleiben sowohl die Auslese als auch eine Variante mit festem Schichtbeitrag unter der absoluten Fehlertoleranz 0,01. In 24 weiteren Vergleichen wird die Sollzeit bei Ereignis 3 verschoben. Die Auslese besteht alle 24 Vergleiche, die feste Variante keinen. Der grösste absolute Fehler der Auslese über alle 88 Vergleiche liegt unter 0,0000081. Die Vergleiche umfassen 97 verschiedene Modellzustände und teilen teilweise dieselben Ausgangsdaten.

**P3 bleibt auf HOLD.** Die Zeitvorgaben sind bekannt. Für eine frühere Rekonstruktion des absoluten Werts sind zusätzliche Gewichte und stationäre Gleichungen nötig. Das Übertragungsprotokoll setzt vergleichbare Uhren und identifizierbare Quellen voraus. Die [Grenze für eine Zusatzwirkung](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_kausale_randmessung_v0_1/pruefung/X6_Randmessung.html#s6) zeigt, welche zeitliche Rückwirkung bei einem Ausgleich über ein Tauschintervall unvermeidlich ist. Die physikalische Randdynamik ist weiterhin offen.

## Prüfung und Reproduktion

- [Sieben Lean-Module](pruefung/X6Kausal/) mit 55 neuen Sätzen. [Geometrische Herleitung](pruefung/X6Kausal/Weg.lean) · [Fehlergrenze](pruefung/X6Kausal/Signal.lean) · [Zeitliche Rückwirkung](pruefung/X6Kausal/Potential.lean) · [Ganzzahlige Vergleiche](pruefung/X6Kausal/Zertifikat.lean)
- [Prüfprotokoll](pruefung/Prueflauf.txt) · [Axiome](pruefung/Axiome.txt) · [Messprogramm](pruefung/leser.py) · [Ergebnisse](pruefung/Ergebnis.json) · [Anleitung](pruefung/README.md). Python prüft die nichtlinearen Lösungen und die Fehlerintervalle mit exakten Brüchen.
- [Prüfsummen der Veröffentlichung](SHA256SUMS) · [Prüfsummen des Pakets](pruefung/SHA256SUMS). Das Paket aus [#534](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/534) ist unverändert eingebettet. Die Herleitung verwendet die Variation aus [#533](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/533).

Mit Elan, Git und Python 3.12 oder 3.13 im Ordner `pruefung/` oder nach dem Entpacken in `X6_Randmessung/` ausführen.

```sh
lake update
lake exe cache get
lake env python3 -I -B -S verify.py --full --jobs 3
```

Die SHA-256-Prüfsumme des Archivs ist `19cfeb78fddf510cf9360e78a47b1743f03460cd1124ecd4d9eaa7a4a7094af6`.
