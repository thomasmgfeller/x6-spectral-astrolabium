# Ereignis 21 · Reproduktion auf Google Colab

[Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/X6_Uhr_21_Colab_Bericht.html) · [Nachweise und Drittprüfung](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/) · [Notebook in Colab öffnen](https://colab.research.google.com/github/thomasmgfeller/x6-spectral-astrolabium/blob/main/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/colab/X6_Uhr_21_Colab.ipynb) · [Vier Ausgangsstudien](../README.md)

Am 13. Dezember 2026 erzeugte der Lauf auf einer Colab-CPU unter Python 3.13.18 alle **59 Ergebnisdateien** der vier Studien bytegleich (5, 16, 19 und 19). Die 13 Eingabedateien sind auf [8359d657](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/8359d65707688d0bd35bde93d1655b0a135a198c/research/rax_cqg/dust_collapse/p3_uhr_21_v0_1/) festgelegt. Beim Transfer sind vier Zeitmarken und die Wahl einer Wurzel vorgegeben. Die autonome Erzeugung der Uhr und die unabhängige Replikation bleiben offen. **P3 HOLD.**

## Nachweis prüfen

Nach dem abgebrochenen Download wurde die JSON-Datei aus den angezeigten Laufdaten und der bytegleichen Ausgabe rekonstruiert. Ihr SHA-256 stimmt mit dem in Colab angezeigten Wert überein. Das belegt die Konsistenz der Aufzeichnung. Eine externe Bestätigung des Anbieters liegt damit nicht vor.

Im ausgecheckten Unterordner `colab` mit Python 3.12 oder neuer ausführen. Der erste Befehl liest die sechs Downloads, die drei Archivlisten und alle 13 Originaldateien. Er führt keinen Archivcode aus. Für die zweite Prüfung das Nachweisarchiv in ein leeres Verzeichnis entpacken und die darin enthaltene Prüfung mit den Originalen vergleichen.

```sh
python3 -I -S -B verify.py
python3 -m zipfile -e X6_Uhr_21_Colab_Nachweis.zip nachweis
python3 -I -S -B nachweis/X6_Uhr_21_Colab_Nachweis/verify.py --originale ..
```

Für eine vollständige lokale Neuberechnung im übergeordneten Verzeichnis `python3 -I -S -B -u verify.py --full` ausführen. Das Notebook lädt die festgelegten öffentlichen Dateien und prüft vor dem Start die Prüfsummen. Es benötigt keine Drive-Einbindung, Zugangsschlüssel oder Paketinstallation. In Colab vor dem Start Code, kostenlosen Tarif und CPU prüfen.

## Unabhängige Nachrechnung

Nur das [Aufgabenpaket](X6_Uhr_21_Drittpruefung.zip) weitergeben. Es enthält Eingaben und sieben Tabellen mit 8’192 Zeilen. Nach dem Entpacken `Start.html` lesen. Vorwissen protokollieren und zuerst die unveränderte Erstabgabe mit eigenem Code und Prüfsumme sichern.

<details>
<summary>Erst nach Festschreibung der Abgabe öffnen</summary>

[Referenz und Vergleichsprogramm](X6_Uhr_21_Referenz.zip) getrennt entpacken und die enthaltene Anleitung lesen. Die öffentliche Verfügbarkeit schliesst eine garantierte Verblindung aus. Ein erfolgreicher Tabellenvergleich allein belegt weder Unabhängigkeit noch Vollständigkeit der Beweise.

</details>

[SHA-256 der sechs Downloads](SHA256SUMS) · [Nachweisarchiv](X6_Uhr_21_Colab_Nachweis.zip) · [Laufdatei](X6_Uhr_21_20261213T164502576770Z.json) · [Notebook](X6_Uhr_21_Colab.ipynb)
