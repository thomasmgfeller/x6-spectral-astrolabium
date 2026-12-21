# X6-SCALE · Synchronisierung bei unbekannter Fluggeschwindigkeit

**21. Dezember 2026 · Fassung 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/) · [Interaktiver Versuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_flugrobustheit_v1_0/X6_SCALE_Flugrobustheit.html#versuch) · [PDF, 13 Seiten](X6_SCALE_Flugrobustheit.pdf) · [Reproduktionspaket](X6_SCALE_Flugrobustheit_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

In der [Vorstudie #590](../x6_scale_phase_und_tempo_v1_0/) waren Zeigerphase und Zeigertempo unbekannt. Jetzt schwankt zusätzlich die Fluggeschwindigkeit. Der Versuch berücksichtigt auch einen unabhängig veränderlichen Ortsversatz. Die Zeitreferenz liefert der laufende Geräteschalter.

## Warum ein korrekt gestellter Zeiger zu spät kommen kann

Bei 87,5 Prozent des vorgesehenen Flugtempos und einem Rückstand von 1/16 kehrt der Schalter im bisherigen W0-Kontakt bei rund 0,729465 um. Die Kopie sollte bei 0,75 beginnen. Mit einer kürzeren Kontaktzone endet die Übergabe schon bei 19/28. Bis zur Abschaltung bei 11/16 verbleibt eine Reserve von 1/112.

| Variante | Nachgewiesener Bereich | Energie für den Sollzeiger |
|:--|:--|:--|
| R+ | Flugtempo 7/8 bis 9/8, Ortsversatz bis ±1/16. Jede endliche reelle Zeigerlage und jedes endliche Zeigertempo, einschliesslich Stillstand und Rückwärtslauf. | Zwei vorgeladene Einheiten. Das Flugtempo bleibt gleich. |
| L | Flugtempo 31/32 bis 33/32 und Zeigertempo 127/128 bis 129/128. Phasenbetrag und Ortsversatz jeweils bis 1/64. | Die Zusatzachse erhält 1/16 aus dem Flug und 31/16 aus der Zeigerbewegung. |

Im selben Flugraster erfüllen 663 von 1’089 Punkten die fünf alten Zeitbedingungen. Bei R+ erfüllen sie alle 1’089 Punkte. Die Ungleichungen decken das ganze Rechteck ab. Der Rasteranteil ist keine gemessene Erfolgswahrscheinlichkeit.

Beide Varianten erhalten die Eingangsdaten in fünf auslaufenden Lage-Impuls-Paaren. Drei übertragen die mechanische Störspur, eines den Flugzustand und eines den alten Zeigerzustand. Die Untergrenze setzt einen regulären Hamilton-Fluss mit sonst festen Enddaten voraus. Die Energiedifferenz zwischen Auslauf und Einlauf entspricht der vorzeichenbehafteten Arbeit am Anschluss.

Der Nachweis setzt eine korrekt vorbereitete Hilfsachse und den laufenden Schalter voraus. Technische Kraftgrenzen, reale Messrückwirkung, Wiederverwendung und unabhängige Replikation bleiben offen.

## Offline nachrechnen

Alle 30 [entpackten Dateien](pruefung/) stimmen byteweise mit dem ZIP-Inhalt überein. Im Verzeichnis `pruefung/` oder nach dem Entpacken im Ordner `X6_SCALE_Flugrobustheit/` mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der [Standardlauf](pruefung/README.md) prüft die Vorarbeiten und vergleicht zwölf neu berechnete Dateien byteweise.

- [Flugfenster und Ränge](pruefung/daten/Fenster.json), [1’089 Flugkombinationen](pruefung/daten/Raster.csv) und [Fehlkontakt](pruefung/daten/Fehlkontakt.json)
- [Vorstufe](pruefung/daten/Vorstufe.json), [Ladung](pruefung/daten/Ladung.json) und [fünf Anflugbahnen](pruefung/daten/L_Bahnen.json)
- [Leseschranken](pruefung/daten/Leser.json) und [13’122 Rückrechnungen](pruefung/daten/Leser.csv)
- [35 Kontakte in R+](pruefung/daten/R_Kontakt.csv), [21 Kontakte in L](pruefung/daten/L_Kontakt.csv), [vier Folgekontakte](pruefung/daten/Kette.csv) und [Fehlergrenzen](pruefung/daten/Kontakt.json)

**SHA-256 des Reproduktionspakets**

```
c0391d26e2a957873e8aa42ad20f23f00762168560fcab962997e5ae2fd7d0e8
```

[Beweise](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
