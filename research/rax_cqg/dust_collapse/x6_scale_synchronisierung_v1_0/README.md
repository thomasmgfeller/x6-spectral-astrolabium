# X6-SCALE · Selbständige Synchronisierung an Adresse 18

**21. Dezember 2026 · Fassung 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/) · [Interaktiver Versuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_synchronisierung_v1_0/X6_SCALE_Synchronisierung.html#versuch) · [PDF, 10 Seiten](X6_SCALE_Synchronisierung.pdf) · [Reproduktionspaket](X6_SCALE_Synchronisierung_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

Im [Auslaufkanal aus #588](../x6_scale_auslaufkanal_v1_0/) kam der Träger bereits mit ausgerichtetem Zeiger an. Hier ist die anfängliche Zeigerlage unbekannt. Der Zeiger läuft im Zulauf mit bekanntem Tempo. Seine Phase ist eine Verschiebung auf der reellen Achse.

## Wo bleibt die frühere Phase?

| Eingabe | Zeitreferenz und Auslese | Auslaufende Lage-Impuls-Paare |
|---|---|---:|
| Nur die Zeigerphase ist unbekannt | A* nutzt die bekannte Fluglage. Die Durchgangszeit trägt den früheren Phasenfehler. A nutzt zusätzlich den Schalter. | 4 |
| Flug und Zeiger haben unabhängige Versätze | B und C nutzen den laufenden Schalter. Die Durchgangszeit enthält den Flugversatz. Ein zusätzlicher Schieber bewahrt die Zeigerphase. | 5 |

Die Untergrenzen gelten für einen regulären Hamilton-Fluss mit sechs unabhängigen Grössen der Störspur, festen Anfangsimpulsen der Versätze, festem Endtermin und vollständiger Rückstellung aller übrigen Zustände. A* und A erlauben im geprüften Bereich einen Phasenbetrag bis 1/64. C erlaubt bis 1/32 bei einem Flugfehler bis 1/16. B lässt formal jede endliche Phase zu, braucht aber unter Umständen beliebig grosse Wege.

Die Synchronisierung selbst hat auf den konstruierten Bahnen die Nettoarbeit null. Die Trägerenergie ändert sich beim anschliessenden Kontakt um die vorzeichenbehaftete Arbeit am Gerät. Der Schieber bleibt belegt. Offen sind unter anderem unbekannte Zeigergeschwindigkeit, reale Speichervorbereitung und Wiederaufbereitung, physikalische Umsetzung und externe Replikation.

## Offline nachrechnen

Die 22 [entpackten Dateien](pruefung/) stimmen byteweise mit dem ZIP-Inhalt überein. Im Verzeichnis `pruefung/` oder nach dem Entpacken in `X6_SCALE_Synchronisierung/` mit Python 3.12 und der Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der [Standardlauf](pruefung/README.md) prüft das Originalarchiv von #588 und seine Vorarbeiten. Er berechnet sieben Ergebnisdateien neu und vergleicht sie byteweise.

- [Flugreferenz](pruefung/daten/Flugreferenz.json) und [Variationsrechnung](pruefung/daten/Variation.json) mit 833 lokalen Zuständen und 3’099 Variationsgleichungen
- [Speicher- und Energiebilanz](pruefung/daten/Bilanz.json), [1’188 Leseproben](pruefung/daten/Leser.csv) und [Zeitverlauf für C](pruefung/daten/Verlauf_C.csv)
- [28 Durchgänge](pruefung/daten/Durchgaenge.csv) und [numerische Fehlergrenzen](pruefung/daten/Durchgaenge.json)

**SHA-256 des ZIP-Archivs**

```
31c45cbd6ea6fffa6a6de64cb5f9ffaeb5c7456484e87a315e52253d3b2153f0
```

[Beweise](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
