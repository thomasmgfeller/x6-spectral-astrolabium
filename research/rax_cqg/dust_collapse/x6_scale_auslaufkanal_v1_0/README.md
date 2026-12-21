# X6-SCALE · Auslaufkanal an Adresse 18

**21. Dezember 2026 · Fassung 1.0 · CST-DUST · Interne Modellprüfung · P3 HOLD**

[Studienseite](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/) · [Interaktiver Forschungsbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/X6_SCALE_Auslaufkanal.html) · [PDF, 10 Seiten](X6_SCALE_Auslaufkanal.pdf) · [Reproduktionspaket](X6_SCALE_Auslaufkanal_Pruefpaket.zip) · [Prüfsummen](SHA256SUMS)

In [#587](../x6_scale_rueckstellung_v1_0/) blieben zwei Störspuren im Gerät. Hier nimmt ein vorbeifliegender Träger die sechs mechanischen Zustandsgrössen eines belasteten Blocks auf. Das Gerät stellt die Arbeitsachsen aus der lokalen Kernlage wieder ein. Die beiden Geburten bleiben unverändert.

## Aussage und Grenzen

- Ein vorbereiteter Träger pro Störfenster erlaubt in der erweiterten Mechanik jede vorab gewählte endliche Zahl von Einsätzen. Die Umschaltzeiten bleiben frei von äusseren Kräften. Drei innere Lage-Impuls-Paare tragen den Zustand, eine vierte Achse beschreibt den Flug.
- Bei 2,5 Einheiten Eingangsenergie entspricht die Differenz zwischen Auslauf und Einlauf der vorzeichenbehafteten Arbeit am Anschluss. Die [Vierstossfolge](pruefung/daten/Vierstoesse.json) entzieht bei jedem weiteren Einsatz mehr als 7/2000 Energieeinheiten. Mit endlichem Vorrat, fester Energieuntergrenze und ohne Nachschub ist damit ein unbegrenzter Betrieb für alle erlaubten Folgen ausgeschlossen.
- Der [Flugversuch](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/x6_scale_auslaufkanal_v1_0/X6_SCALE_Auslaufkanal.html#seite9) zeigt sieben Verläufe. Die dritte Belastung verwendet denselben Anschluss. Die mechanischen Kopplungen und der vorab synchronisierte Zeiger sind Modellannahmen. Eine externe Replikation, eine physikalische Realisierung und eine vollständige Lean-Prüfung stehen aus.

## Reproduktion

Die 23 [entpackten Dateien](pruefung/) sind bytegleich mit dem ZIP-Inhalt. Im Verzeichnis `pruefung/` oder im entpackten Ordner `X6_SCALE_Auslaufkanal` mit Python 3.12 und der Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der [Standardlauf](pruefung/README.md) prüft das Originalarchiv von #587 samt Vorarbeiten und berechnet sieben Dateien neu. Enthalten sind [832 Anschlussfälle](pruefung/daten/Entnahme.csv), die [Energiebilanz](pruefung/daten/Energie.json), die [Variation des Kontakts](pruefung/daten/Kontakt.json), die [lokale Kopie](pruefung/daten/Kopie.json), die Vierstossrechnung sowie [Flugdaten](pruefung/daten/Flug.csv) und [Folgeläufe](pruefung/daten/Flug.json).

**SHA-256 des ZIP-Archivs**

```
76084740a4ed19c5183a6329cfeb3c3a35bbd8666cb3df4a07d9c8e9284867bf
```

[Beweise](pruefung/Forschungsbericht.md) · [LaTeX](pruefung/Forschungsbericht.tex) · [Prüfsummen im Paket](pruefung/SHA256SUMS) · [Lizenz](pruefung/LICENSE) · [Herkunft](pruefung/NOTICE)
