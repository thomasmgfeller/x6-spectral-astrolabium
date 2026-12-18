# CST-DUST · Winkelregel und Radwechsel

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_winkelregel_v0_1/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_winkelregel_v0_1/X6_Winkelregel.html) · [Prüfpaket, 7,13 MB](X6_Winkelregel_Pruefpaket.zip) · [Anleitung](pruefung/README.md)

**18. Dezember 2026 · Anschluss an [#564](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/564) · P3 offen**

## Wie lange bleibt die Modelluhr im Toleranzband?

Mit der neuen Winkelregel laufen die Zeiger in allen 51 Modellfällen bis X₃₀ vorwärts. Die Zeitmessung verfehlt jedoch das Hauptziel. Bei der bisherigen Radkopplung η = 1/32768 bleiben 42 von 51 Folgen bis X₂₄ innerhalb von ±2 %. Sieben überschreiten die Grenze sicher, zwei bleiben offen.

| Winkelabgriff | Radkopplung η | Bis X₂₁ | Bis X₂₄ | Bis X₃₀ |
| --- | ---: | ---: | ---: | ---: |
| Geregelt | 1/32768 | 51/51 | 42/51 | 26/51 |
| Fest ab 8, K = 1/512 | 1/32768 | 51/51 | 43/51 | 26/51 |
| Geregelt | 1/65536 | 51/51 | 51/51 | 51/51 |
| Fest ab 8, K = 1/512 | 1/65536 | 51/51 | 51/51 | 51/51 |

Gezählt werden vollständige Folgen ab Kontakt 10 nach einmaliger Eichung an 9. Der Vergleich umfasst die 39 Präparationen der [Radbilanz](../p3_radbilanz_v0_1/) und zwölf zusätzliche Fälle. Der Regler nutzt die bisherigen Zeigerimpulse für die nächste Wahl von K. Das Gerät mit festem K wird separat geeicht.

Bei halbierter Radkopplung η = 1/65536 erreichen beide Geräte X₃₀. Die grössten oberen Fehlergrenzen liegen aufgerundet bei 1,927 % mit Regel und 1,904 % mit festem Abgriff. Die mechanischen Fehlerintervalle beider Geräte überlappen.

## Einmaliger Wechsel der Radkopplung

Die Zusatzrechnung prüft 30 mögliche Wechselzeitpunkte in jeder der 51 Präparationen. Das geregelte Gerät behält seine Eichung. Für das Ziel X₂₄ ist X₁₈ der späteste in allen Fällen bestätigte Wechsel, für X₃₀ ist es X₇. Jeweils einen Kontakt später bleiben zwei Fälle offen.

Die Intervallrechnung berücksichtigt unabhängige Lasten pro Kontakt in [−10⁻⁶, 10⁻⁶] und die Ableseunsicherheit. Ein zusätzlicher Schaltaufwand ist nicht modelliert. Die Modellstudie belegt keine unabhängige physikalische Eigenzeit des Staubballs. X₃₀ ist das Ende der geprüften Kette.

## Reproduktion

Das Archiv umfasst 159 Dateien einschliesslich der unveränderten Vorstudie. Im entpackten Ordner X6_Winkelregel oder in [pruefung](pruefung/) mit CPython 3.12 und Standardbibliothek ausführen.

~~~sh
python3 -I -B -S verify.py --hash-only
python3 -I -B -S verify.py
~~~

Der vollständige Lauf prüft 204 Grundverläufe und 1 530 Wechselverläufe. Eine getrennte Ablesung reproduziert 6 448 Zeitschätzungen aus den 204 Grundverläufen und vier Grenzfällen bei Nulllast.

- [Herleitung](pruefung/Nachweis.md) · [Hauptversuch](pruefung/Plan.json) · [Zusatzversuch](pruefung/Zusatz.json)
- [Winkelregel](pruefung/ablesen.py) · [Intervallrechnung](pruefung/winkeltest.py) · [Einzelwechsel](pruefung/wechsel.py) · [Numerische Gegenprobe](pruefung/zweitweg.py) · [Isolierte Prüfung](pruefung/pruefung.py)
- [Bilanz](pruefung/daten/Bilanz.json) · [Wechselzeitpunkte](pruefung/daten/Zeitpunkt.json) · [Prüfsummen](SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)

SHA-256 des ZIP

~~~text
eae65e197201cbe27f53a135b89ca5332902afe85455842ea62ddbe493e03a2d  X6_Winkelregel_Pruefpaket.zip
~~~
