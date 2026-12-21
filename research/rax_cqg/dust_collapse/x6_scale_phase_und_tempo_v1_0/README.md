# X6-SCALE · Zeigerstand und Tempo gemeinsam korrigieren

**21. Dezember 2026 · Fassung 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/) · [Interaktiver Versuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_phase_und_tempo_v1_0/X6_SCALE_Phase_und_Tempo.html#versuch) · [PDF, 13 Seiten](X6_SCALE_Phase_und_Tempo.pdf) · [Reproduktionspaket](X6_SCALE_Phase_und_Tempo_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

In [#589](../x6_scale_synchronisierung_v1_0/) war das Zeigertempo vorgegeben. Nun sind Lage und Tempo des Zeigers unabhängig unbekannt. Seine Phase ist eine reelle Lageverschiebung. Das Flugtempo bei der Ankunft bleibt bekannt.

## Woher kommt die Energie?

Ein Zeiger mit dem Tempo 127/128 braucht 255/8192 Energieeinheiten, um das Solltempo 1 zu erreichen. In den Varianten F und Z liefert der Flug diese Energie. Er wird dadurch langsamer. Der Durchgangszeitpunkt und die Fluggeschwindigkeit verraten die ursprünglichen Zeigerwerte.

| Variante | Voraussetzung und Lösung | Auslaufende Lage-Impuls-Paare |
|:--|:--|--:|
| F | Bei pünktlichem Anflug genügt eine räumliche Kopplung. | 4 |
| Z | Bei unabhängigem Anflugfehler nutzt das Gerät seinen laufenden Schalter. Der Zusatzschieber behält den Flugversatz. | 5 |
| R | Bei festem Flugtempo liefert eine vorgeladene Achse die Sollenergie. Die Achse übernimmt die ursprüngliche Zeigerlage und den Impuls. | 5 bei unabhängigem Anflugfehler |

Für F und Z gelten ein Phasenbetrag bis 1/64 und ein Zeigertempo von 127/128 bis 129/128. Z und R erlauben zusätzlich einen unabhängigen Flugversatz bis 1/16. In R reichen zwei Einheiten gespeicherter Energie auch bei einem stillstehenden Zeiger. Bei zugelassenem Stillstand sind sie ohne weitere Energiequelle und bei nichtnegativer Endenergie des Zusatzsystems minimal.

Die Anzahl der Paare schliesst die Störspur ein. Die Untergrenzen gelten für einen regulären Hamilton-Fluss bei festem Endtermin und vollständiger Rückstellung der übrigen Zustände. Die Vorbereitungsgenauigkeit, ein realer Leser, das Wiederaufladen und eine unabhängige Replikation bleiben offen.

## Nachrechnung

Die 25 [entpackten Dateien](pruefung/) stimmen byteweise mit dem ZIP-Inhalt überein. Im Verzeichnis `pruefung/` oder nach dem Entpacken im Ordner `X6_SCALE_Phase_und_Tempo/` mit Python 3.12 und der Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der [Standardlauf](pruefung/README.md) prüft das Archiv aus #589 samt Vorarbeiten und vergleicht acht neu berechnete Dateien byteweise.

- [Räumliche Korrektur](pruefung/daten/Raum.json), [Anflug](pruefung/daten/Anflug.json) und [Vorrat](pruefung/daten/Reserve.json) mit 1’515 lokalen Zuständen und 5’475 Variationsgleichungen
- [Intervallgrenzen und Ränge](pruefung/daten/Grenzen.json), [5’491 Leseproben](pruefung/daten/Leser.csv) und [fünf Bahnen der Vorzone](pruefung/daten/Verlauf.csv)
- [49 Durchgänge](pruefung/daten/Kontakt.csv) und [numerische Fehlergrenzen](pruefung/daten/Kontakt.json)

**SHA-256 des ZIP-Archivs**

```
e77a32101dacff51c6cdcc4c470b0adf27297cecf96e0c396155d27ca2731ba0
```

[Beweise](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
