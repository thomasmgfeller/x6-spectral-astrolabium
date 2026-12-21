# X6-SCALE I1 · Welche Zukunft lässt das Gewichtspaar zu?

**Interner Prüfvermerk zu N25 und N26 · 21. Dezember 2026 · Version 1.0 · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/) · [Interaktive Gegenprobe](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_i1_pruefvermerk_v1_0/#fortsetzung) · [Prüfvermerk als PDF](X6_SCALE_I1_Pruefvermerk.pdf) · [LaTeX-Quelle](X6_SCALE_I1_Pruefvermerk.tex) · [Offline-Prüfpaket](X6_SCALE_I1_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

## Die Fortsetzung ist entscheidend

Die Ereignisse 0 bis 23 bilden eine gemeinsame vergangenheitsabgeschlossene Teilordnung von N25 und N26. Bei denselben äusseren Vorgaben q unterscheiden sich die zulässigen Gewichtspaare der beiden Ordnungen in der offenen Variante A in mindestens einer Komponente um mehr als 0,00001227. Das folgt aus [Autonomie 6, Abschnitt 3](../p3_autonomie_6_v0_1/pruefung/Nachweis.md). Für elf Vorgaben belegt [Autonomie 7](../p3_autonomie_7_v0_1/pruefung/Nachweis.md) die Existenz in beiden Ordnungen.

| Wie entsteht die Ordnung? | Folgerung bei festem q |
| --- | --- |
| Die Ordnung wird unabhängig vom bereits festgelegten Paar gewählt. | Bei einer Toleranz von 0,000006135 je Gewicht kann höchstens eine Ordnung getroffen werden. Bei gleichwahrscheinlicher Wahl sind im Mittel höchstens 50 % Treffer möglich. Verwerfungen zählen als Fehlschläge. |
| Ein früher Zustand erzeugt Gewichte und Geometrie gemeinsam. | Die Unabhängigkeitsannahme entfällt. Die lokale Dynamik, die eine solche Korrelation erzeugen könnte, bleibt offen. |

Die Gewichte bei 16 und 19 helfen an 21 bei der Auswahl einer Zeitwurzel. Die Berechnung braucht weitere lokale Daten. I1-X verlangt, die Herkunft, Verfügbarkeit und Rückwirkung jeder Referenz zu erklären. Die Kriterien im Prüfvermerk sind Vorschläge für die Theorieentwicklung.

## Weitere Gegenproben

- **Fluss.** Der Ausschluss in der [Integrationsprüfung](../x6_scale_integrationspruefung_v1_0/) setzt die vollständigen Knotenreaktionen voraus. Mit freien Rändern und ohne Kapazitätsgrenzen lässt sich jede innere Divergenz durch nichtnegative Vorwärtsflüsse darstellen. Die Konstruktion setzt die Zielwerte voraus. Ein Transportgesetz und eine Energiebilanz stehen aus.
- **Leser.** Für 0,0007604 ≤ d ≤ 0,0011406 unterscheiden sich die beiden Breiten unter den [S2-Bedingungen](../x6_scale_s2_v1_0/pruefung/X6_SCALE_S2_Kopplungen.md) auf einem ganzen Intervall. Bei h∗/3 existiert keine zulässige Lösung. Bei h∗ sind in beiden Ordnungen Lösungen mit 70 bis 80 % erstem Signalanteil belegt. Hierbei gelten unterschiedliche feste Ausgangszeiten an 9.

## Offline nachrechnen

Das [Prüfpaket](X6_SCALE_I1_Pruefpaket.zip) enthält sämtliche Programme und Eingangsdaten. Nach dem Entpacken im Ordner `X6_SCALE_I1` mit Python 3.12 ausführen.

~~~sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
~~~

Die Nachrechnung verwendet die Standardbibliothek. Die 1’408 Intervallzertifikate, 22 lokalen Lösungen, 152 weiten Zeitquader und 74 vorzeichenbehafteten Basisfälle sind interne mathematische Kontrollen. Sie liefern keine unabhängige externe Replikation oder experimentelle Bestätigung.

[Geprüfter Stand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6f74e14da530557b623501bf88a76e6931e85c71) · [Ergänzendes Prüfprogramm](pruefung/verify.py) · [Quelldateien und Prüfsummen](pruefung/Quellen.json) · [Protokoll](pruefung/Lauf.txt)

## SHA-256 der Downloads

~~~text
50f640de5f3a7bc6d170dcc911b40a6da96ac15525611fc359883789d4233057  X6_SCALE_I1_Pruefvermerk.pdf
b129ad23ce45a53ebff1d7786d14cf4c85c18a9f0c922afa2653228a7fa6633a  X6_SCALE_I1_Pruefpaket.zip
~~~
