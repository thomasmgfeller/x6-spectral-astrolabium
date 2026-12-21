# X6-SCALE · Synchronisierung bei Gerätefehlern und begrenzten Kräften

**21. Dezember 2026 · Fassung 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/) · [Interaktiver Versuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_schalter_und_kraefte_v1_0/X6_SCALE_Schalter_und_Kraefte.html#versuch) · [PDF, 14 Seiten](X6_SCALE_Schalter_und_Kraefte.pdf) · [Reproduktionspaket](X6_SCALE_Schalter_und_Kraefte_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

**Zwei aufeinanderfolgende Übergaben bleiben im Modell vollständig freigegeben.** Beim dritten Einsatz kann derselbe kleine Vorbereitungsfehler bereits zu einer verfrühten Abschaltung führen. Die Zeigerlage kann dabei zum Schalter passen und gegenüber der mechanischen Zeit falsch sein. Der frei laufende Schalter korrigiert seine eigene Zeitabweichung nicht zuverlässig.

Die [Vorstudie #591](../x6_scale_flugrobustheit_v1_0/) liess Zeigerphase, Zeigertempo, Fluggeschwindigkeit und Ortsversatz unabhängig schwanken. Jetzt können auch Schalter und Zusatzachse in Lage und Tempo abweichen. Die beiden Kontakte liegen fünf Zeiteinheiten auseinander. Beim zweiten Kontakt läuft der Schalter weiter, der neue Träger hat seine eigene Zusatzachse.

## Wann genügen zwei Zeitfenster?

Für die ersten vier Gerätefehler und die beiden neuen Achsenfehler genügt jeweils ein Betrag von höchstens 1/16’384. Die nichtlineare Intervallrechnung umfasst auch unabhängige Abweichungen der zweiten Achse. Die Kraftgrenze setzt begrenzte Zeigerwerte voraus. In R+ liegt die Phase innerhalb von ±1/32 und das Tempo innerhalb von ±5/4. Das Flugtempo reicht von 7/8 bis 9/8. Die Variante L hat engere Grenzen.

| Prüfung | Befund |
|:--|:--|
| Standfehler beim Kopierende | Unter 0,0045 bei Schalterstellung 1. Am festen mechanischen Termin 1 unter 0,0075. |
| Zeigertempo | Die Abweichung gegenüber der mechanischen Zeit bleibt unter 0,00113. |
| Dritter Einsatz | Im langsamen, verspäteten R+-Anflug mit gleichgerichteten Fehlern von 1/16’384 übersteigt der Vorlauf die Reserve von 1/112. Die Bewegung nach dem Abschaltbeginn erfordert eine eigene Rechnung. |
| Doppelte Fehlergrenze | Im zweiten Einsatz bleiben 526 von 625 Rasterfällen vollständig freigegeben. Im Raster wiederholt die zweite Achse die Fehler der ersten. Die Anteile sind keine Wahrscheinlichkeiten. |

## Kräfte, Energie und Information

Die Vorzone dreht die beiden Lagen um (4, 4). Mit angepasster Auslese genügen für die untersuchten Bewegungen 42’523 normierte Einheiten je Kraftkomponente. Der frühere Drehpunkt erfordert bereits im Nennflug über 85’642. Das Vergleichslimit von 50’000 ist ein Modellwert. Die Rechnung kürzt keine Kräfte nachträglich.

Vier glatte Lastpulse ersetzen die idealisierten Stösse. In acht Zweierfolgen bleibt der Energierest einschliesslich der äusseren Arbeit unter 10⁻⁸. Der freie Auslauf trägt fünf Lage-Impuls-Paare. Zwei weitere bleiben am Schalter und am örtlichen Zeiger. Bei bekannter Last und unabhängiger Zeitmessung lassen sich alle sechs Gerätefehler aus dem zweiten Auslauf und dem lokalen Endzustand zurückrechnen.

Der Nachweis reicht bis zum freien Auslauf. Eine exakte Rückstellung, der Aufwand der Wiederaufbereitung, die Rückwirkung eines realen Lesers und eine unabhängige Replikation bleiben offen. **P3 bleibt auf HOLD.**

## Offline nachrechnen

Alle 27 [entpackten Dateien](pruefung/) stimmen byteweise mit dem ZIP-Inhalt überein. Im Verzeichnis `pruefung/` oder nach dem Entpacken im Ordner `X6_SCALE_Schalter_und_Kraefte/` mit Python 3.12 und der Standardbibliothek ausführen.

~~~sh
python3 -IBS verify.py
~~~

Der [Standardlauf](pruefung/README.md) prüft die Vorarbeiten einschliesslich #591 und vergleicht neun neu berechnete Dateien byteweise.

- [Intervallgrenzen und Gegenbeispiele](pruefung/daten/Schranken.json) · [Kraftgrenzen](pruefung/daten/Kraefte.json) · [Erste Variationen](pruefung/daten/Variation.json)
- [Abschaltdynamik](pruefung/daten/Abschaltung.json) · [Glatte Last](pruefung/daten/Glatte_Last.json)
- [1’250 Fehlerkombinationen](pruefung/daten/Raster.csv) · [Auswertung](pruefung/daten/Raster.json)
- [16 Kontakte](pruefung/daten/Kette.csv) · [Energie- und Rücklesefehler](pruefung/daten/Kette.json)

**SHA-256 des Reproduktionspakets**

~~~
6d463ebc119a74353aee6675d5bc8c199f03f7bcebe214625311b7e419d2215e
~~~

[Beweise](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
