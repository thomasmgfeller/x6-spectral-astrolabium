# CST-DUST · Messimpuls und Reichweite der Modelluhr

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_messimpuls_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_messimpuls_v0_1/X6_Messimpuls.html) · [Vollständiges Prüfpaket](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_messimpuls_v0_1/X6_Messimpuls_Pruefpaket.zip) · [Anleitung](pruefung/README.md)

**18. Dezember 2026 · Anschluss an [#562](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/562) · P3 offen**

## Wie lange bleibt die Uhr im 2-%-Band?

Die frühere Modelluhr überschritt im Fall Z bei X₇ die Fehlertoleranz. Bei X₈ hätte der Messimpuls die Zeiger in allen 15 Fällen umgekehrt. Hier werden die Kopplungen an den Winkelpaaren und am Antriebsrad getrennt verändert. Die Auflösung 10⁻¹¹, das Energiebudget 64 und die einmalige Eichung je Verlauf an Ereignis 9 bleiben erhalten.

Bei K = 1/128 und η = 1/16384 beträgt die Winkelkopplung ein Viertel, die Radkopplung die Hälfte des bisherigen Werts. Die Tabelle zählt die Verläufe, die seit Ereignis 10 bei jeder Ablesung innerhalb von ±2 % bleiben. Die Hüllen berücksichtigen unabhängig wechselnde Lasten von −10⁻⁶ bis +10⁻⁶ und die Unsicherheit der gerundeten Anzeigen.

| Bis einschliesslich | Bisherige Fälle | Neue Fälle | Zusammen |
| --- | ---: | ---: | ---: |
| X₁₂ | 15/15 | 12/12 | 27/27 |
| X₁₃ | 15/15 | 10/12 | 25/27 |
| X₁₄ | 15/15 | 6/12 | 21/27 |
| X₁₅ | 14/15 | 4/12 | 18/27 |
| X₁₆ | 14/15 | 4/12 | 18/27 |
| X₁₇ | 14/15 | 3/12 | 17/27 |

Alle 27 Fälle bleiben mechanisch bis X₁₇ ablesbar. Die beiden ersten Überschreitungen bei X₁₃ treten in den neuen Fällen mit κ = 112 und U₇ = 0,01 auf. Das Übertragungsziel X₁₄ erreichen sechs der zwölf neuen Fälle. X₁₂ ist die nachträglich ermittelte gemeinsame Reichweite. Die grösste obere Fehlergrenze beträgt dort 1,9893 %.

## Rückwirkung und Auflösung

Bei unveränderter Vorgeschichte bis X₆ reicht in Z die Halbierung der Radkopplung allein im Fenster X₇, um den Anzeigefehler von rund 2,008 % auf 1,990 % zu senken. Eine Reduktion der Radkopplung auf ein Viertel erschwert die unabhängige Kontrolle. Bei dieser Einstellung lehnt der bisherige Leser 57 von 60 Folgen schon bei Nulllast ab.

Die Wahl der Geräteeinstellung erfolgte anhand der 15 bisherigen Fälle. Die anschliessende Übertragung umfasst zwölf gezielt gewählte Startzustände. Das Gerät verwendet die mechanischen Signale des jeweiligen Kontakts. Der Nachweis eines unabhängigen physikalischen Eigenzeitstandards bleibt offen.

## Nachrechnung

Das ZIP enthält [656 Dateien](pruefung/), davon 599 unverändert aus der [Vorstudie](../p3_randzustand_v0_1/). Der Prüflauf umfasst 282 Folgen und 2 633 Zeitschätzungen. Im entpackten Ordner X6_Messimpuls mit CPython 3.12 und der Standardbibliothek ausführen. Der zweite Aufruf rechnet auch die Kette der Vorstudien nach.

~~~sh
python3 -I -B -S verify.py
python3 -I -B -S verify.py --with-base --jobs 4
~~~

- [Nachweis](pruefung/Nachweis.md) · [Hauptversuch](pruefung/Plan.json) · [Verlängerung](pruefung/Anschluss.json) · [Übertragung](pruefung/Uebertragung.json)
- [Feld](pruefung/kette.py) · [Gerät](pruefung/geraet.py) · [Leser](pruefung/leser.py) · [Gegenrechnung](pruefung/gegenlauf.py) · [Schranken](pruefung/schranken.py)
- [Ergebnisse für Z](pruefung/daten/Zeit_Z.json) · [Signale für Z](pruefung/daten/Signale_Z.json) · [Zusatzfälle](pruefung/daten/Transfer.json) · [Energiegrenzen](pruefung/daten/Schranken.json)
- [Prüfprotokoll](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

GitHub Pages setzt die drei Archivteile zum oben verlinkten ZIP zusammen. Im Studienordner des Repositorys lässt sich das Originalarchiv auch lokal wiederherstellen.

~~~sh
sha256sum -c SHA256SUMS
cat X6_Messimpuls_Pruefpaket.zip.00[123] > X6_Messimpuls_Pruefpaket.zip
echo 'a484c4a28e1f1b8e296a85b603e6acd10e85fe23ebdde5054129aa966aebd5a3  X6_Messimpuls_Pruefpaket.zip' | sha256sum -c -
~~~
