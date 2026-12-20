# X6-SCALE · Rückstellung und zweiter Einsatz von Adresse 18

**20. Dezember 2026 · Fassung 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/) · [Interaktiver Bericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/X6_SCALE_Rueckstellung.html) · [PDF, 12 Seiten](X6_SCALE_Rueckstellung.pdf) · [Reproduktionspaket](X6_SCALE_Rueckstellung_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

In [#586](../x6_scale_uebergabe_v1_0/) liefen Adresse und Kern nach der Übergabe wieder synchron. Der Puffer trug die Störung weiter. Die neue Konstruktion erweitert Variante A um eine Federachse und einen vorbereiteten Zeiger. Sie verwendet die bestehende Kopie als dritte Achse.

## Was nach beiden Belastungen bleibt

| Stellung s | Zustand |
| --- | --- |
| 1 bis 3 | Erste Folge von Kräften und Stössen, absolutes Impulsbudget höchstens 1/2 |
| 4 und 5 | Zuerst Gleichlauf, dann Übernahme der ersten Spur ins Archiv |
| 6 bis 8 | Zweite, unabhängig gewählte Folge mit eigenem Budget bis 1/2 |
| 9 | Wieder Gleichlauf in Lage und Geschwindigkeit. Archiv und Arbeitsblock bleiben belegt. |

Der [Rangnachweis](pruefung/Forschungsbericht.md) verwendet sechs unabhängig variierbare Stösse. Bei differenzierbar reversibler Entwicklung, festem Rückstelltermin und vorgegebenem Restzustand braucht das Archiv mindestens drei Paare aus Lage und Impuls. Diese Grenze wird für die erste Folge erreicht. Beide Folgen zusammen können zwölf unabhängige Zustandsgrössen hinterlassen. Der Nachweis für das zweite Fenster benutzt einen kleinen festen Vorstoss.

Der [interaktive Belastungslauf](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_rueckstellung_v1_0/X6_SCALE_Rueckstellung.html#s11) zeigt acht Stösse. Die beiden Folgen lassen sich getrennt ein- und ausschalten. Die dimensionslose Grundenergie steigt von 13,68 auf 15,68. Umschaltzeiten ohne äussere Kraft sind Teil der Annahmen. Eine dritte Geburt, ein unbegrenzter Betrieb und eine vollständige Rückstellung des gesamten Geräts sind offen.

## Reproduktion

Alle 21 [entpackten Dateien](pruefung/) stimmen byteweise mit dem Originalarchiv überein. Im Ordner `pruefung/` oder im entpackten Ordner `X6_SCALE_Rueckstellung` mit Python 3.12 und der Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der [Standardlauf](pruefung/README.md) prüft die vorgelagerten Archive und berechnet sechs Dateien neu. Er umfasst [832 Anschlussfälle](pruefung/daten/Faelle.csv), [Energieschranken](pruefung/daten/Grenzen.json), [zwei Determinanten](pruefung/daten/Rang.json), [738 Variationszeilen und 68 Sprünge](pruefung/daten/Variation.json), den [Belastungsversuch](pruefung/daten/Belastung.json) und seinen [Verlauf](pruefung/daten/Verlauf.csv). Externe Replikation und vollständige Lean-Prüfung stehen aus.

**SHA-256 des ZIP-Archivs**

```
045137648e15897b0aaca7e94ce749b4469035827006d1f89036464cdb80de11
```

[Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
