# CST-DUST · Radbilanz und Zeigergrenze

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_radbilanz_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_radbilanz_v0_1/X6_Radbilanz.html) · [Prüfpaket, 2,75 MB](X6_Radbilanz_Pruefpaket.zip) · [Anleitung](pruefung/README.md)

**18. Dezember 2026 · Anschluss an [#563](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/563) · P3 offen**

## Wie weit reicht die einmalige Eichung?

Alle 39 Modellfälle bestehen bei K = 1/128 und η = 1/32768 den vorab festgelegten Zeitvergleich bis X₁₄. Die anschliessende Verlängerung zeigt, dass alle bis einschliesslich X₁₈ innerhalb von ±2 % bleiben. Die obere Fehlergrenze liegt unter 1,9114 %. Die Uhr wird bei Ereignis 9 je Verlauf einmal geeicht.

| Radkopplung | Bis X₁₂ | Bis X₁₄ | Bis X₁₇ | Bis X₁₈ |
| --- | ---: | ---: | ---: | ---: |
| 1/16384 | 38/39 | 27/39 | 19/39 | ungeprüft |
| 1/32768 | 39/39 | 39/39 | 39/39 | 39/39 |
| 1/65536 | 39/39 | 39/39 | 39/39 | 39/39 |

Gezählt werden durchgehend bestandene Verläufe ab Ereignis 10 mit unabhängigen Lasten je Kontakt in [−10⁻⁶, 10⁻⁶] und einer Auflösung von 10⁻¹¹. Die 27 Fälle aus der [Vorstudie](../p3_messimpuls_v0_1/) werden um zwölf gezielte Präparationen ergänzt. Eine davon scheitert bei der bisherigen Radkopplung schon an X₁₂. An X₁₇ bleiben bei dieser Kopplung 19 Fälle im Band, 19 überschreiten es und ein Intervall schneidet die Grenze.

## Was die bisherigen Anzeigen verraten

- Die gemeinsame Bilanz von Spann- und Entladehub erlaubt die Kontrolle aller 765 archivierten Radfenster. Der frühere Leser brach in 57 von 60 Folgen ab.
- In den beiden früheren Problemfällen an X₁₃ muss die Halbierung der Radkopplung spätestens an X₁₁ beziehungsweise X₁₂ beginnen.
- Nach X₁₈ lässt sich in 38 von 39 Fällen aus den bisherigen Zeigerwerten ableiten, dass der nächste unveränderte Abgriff beide Zeigerpaare umkehren würde. Der Fall mit κ = 116 und H/κ = 17/4 erreicht noch X₁₉ und sperrt vor X₂₀.
- Bei η = 1/131072 lässt sich eine positive Federenergie über alle 741 Fenster bis X₁₇ mit der früheren Radmessung von 9 nachweisen. Das setzt die freie Kontaktstruktur und konstante Materialsteifigkeit voraus.

Die Fortsetzung und das Warnkriterium wurden nach der Hauptreihe untersucht. Das Ergebnis gilt für die gewählte Modellmechanik. Eine unabhängige physikalische Messung der Eigenzeit des Staubballs bleibt offen.

## Reproduktion

Das [vollständige ZIP](X6_Radbilanz_Pruefpaket.zip) umfasst 134 Dateien, davon 102 unveränderte Quelldateien aus #563. Im entpackten Ordner X6_Radbilanz oder in [pruefung](pruefung/) mit CPython 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py
~~~

Der vollständige Lauf prüft 156 Reihen, 2 888 Zeitvergleiche, 30 Wechsel des Messverfahrens und zehn absichtlich ungültige Eingaben.

- [Herleitung](pruefung/Nachweis.md) · [Versuchsplan](pruefung/Plan.json) · [Fortsetzung](pruefung/Fortsetzung.json) · [Warnkriterium](pruefung/Zusatz.json) · [Radanker](pruefung/Anker.json)
- [Leser](pruefung/lesung.py) · [Reihen](pruefung/reihen.py) · [Sperre](pruefung/anschluss.py) · [Gegenfamilie](pruefung/zeuge.py) · [Isolierte Nachprüfung](pruefung/kontrolle.py)
- [Bilanz](pruefung/daten/Bilanz.json) · [Lokale Grenze](pruefung/daten/Lokale_Grenze.json) · [Prüfprotokoll](pruefung/Prueflauf.txt) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des ZIP

~~~text
823d3f83b722d9efb7d2e5d85b28fd7a6b0daaaefad3e6210835e1f8601ea3e8  X6_Radbilanz_Pruefpaket.zip
~~~
