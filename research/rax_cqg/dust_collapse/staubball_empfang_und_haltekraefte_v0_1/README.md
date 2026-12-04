# CST-DUST · Vom Empfänger zur Rückwirkung

Die fünf Versuche untersuchen, welche Information ein endlicher Empfänger auf einer Staubballordnung erhält und welche Rückwirkung seine Kopplung auf frühere Skalarfeldwerte erzeugt. Die Berichte lassen sich einzeln öffnen. Jedes ZIP enthält die verwendeten Eingaben, die Ergebnisregister und deren Prüfsummen.

| Schritt | Fragestellung | Bericht, Daten und Download | Wiederholung im entpackten Verzeichnis |
| --- | --- | --- | --- |
| 1 | Gekoppelter Empfänger und 4D-Uhrtest | [Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/01_empfaenger/CST_DUST_Empfaenger_und_4D_Uhrtest.html) · [Quellstand](01_empfaenger/) · [ZIP](../packages/CST_DUST_Empfaenger_und_4D_Uhrtest_Pruefpaket.zip) | `python3 -B wiederholen.py` |
| 2 | Puls und späterer Empfangsort | [Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/02_puls/CST_DUST_Pulsversuch.html) · [Quellstand](02_puls/) · [ZIP](../packages/CST_DUST_Pulsversuch_Pruefpaket.zip) | `python3 -B wiederholen.py` |
| 3 | Signalfeld und verdeckte Uhrmeldung | [Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/03_signalfeld/CST_DUST_Signalfeld_am_Empfangsort.html) · [Quellstand](03_signalfeld/) · [ZIP](../packages/CST_DUST_Signalfeld_Pruefpaket.zip) | `python3 -B wiederholen.py` |
| 4 | Vorzeichen aus der Materiewirkung | [Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/04_materiewirkung/CST_DUST_Vorzeichen_aus_der_Materiewirkung.html) · [Quellstand](04_materiewirkung/) · [ZIP](../packages/CST_DUST_Materiewirkung_Vorzeichen_Pruefpaket.zip) | `python3 -B wiederholen.py` |
| 5 | Verklebung, Rückwirkung und Haltekräfte | [Bericht lesen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/staubball_empfang_und_haltekraefte_v0_1/05_verklebung/CST_DUST_Verklebung_und_Haltekraefte.html) · [Quellstand](05_verklebung/) · [ZIP](../packages/CST_DUST_Verklebung_und_Haltekraefte_Pruefpaket.zip) | `python3 -B pruefen.py --vergleichen` |

## Fünf Prüfungen der Verklebung

1. Bei allen 1 089 archivierten Paarungen stimmt die skalare Wirkungsmatrix der Verklebung mit der direkten Gesamtvariation überein.
2. Keine der 45 zulässigen Zweipunktzerlegungen auf den sechs Einzel- und drei Doppelordnungen trennt die früheren Quellen wie gefordert von allen jeweiligen Empfängern.
3. Bei gleichem früherem Feld unterscheidet sich die nötige zusätzliche Last an c im masselosen Modell um 5/896 zwischen den beiden Anschlüssen.
4. Gegenphasige Anregung hinterlässt am Quellenpaar c und 21 die Last null, an Platz 11 und 13 die Lasten −1/32768 und +1/32768.
5. Ein ergänztes Randimpulsregister kann die Last zweier unvergleichbarer Empfänger in beiden Reihenfolgen aufnehmen. Bei freier gemeinsamer Variation von c und einem späteren Empfänger entsteht eine Rückantwort. Masselos liegt die gerichtete Vorwärtsantwort im Zweiplatzversuch um 4,29 % bzw. 4,84 % über der stationären Vorwärtsantwort.

Die physikalische Präparation des Randimpulses ist offen. P3 steht auf **HOLD**, die acht Pilotradien und die 60 Prüfpunkte auf **NOT_RUN**.

[Exaktes Kraftregister](05_verklebung/Kraftregister.json) · [Ausführbare Verklebungsprüfung](05_verklebung/pruefen.py)
