# X6 · Nachrechnung auf Google Colab und unabhängige Drittprüfung

Kapitel I, Fassung 1.2 und Kapitel II, § 5 · 13. Dezember 2026

## Mit eigener Implementierung prüfen

[Aufgabenpaket mit Eingaben und leeren Abgabevorlagen herunterladen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Drittpruefung_v1_2.zip) · [Anleitung für beide Prüfwege](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/)

Nach dem Entpacken zuerst **Start.html** öffnen. Für eine möglichst unvoreingenommene Prüfung die eigenen Ergebnisse mit Datum und SHA-256 festschreiben, bevor die Referenzwerte eingesehen werden. Die Eingaben sind archivierte Modelldaten. Es sind weder Originalcode noch Musterergebnisse enthalten.

SHA-256 des Aufgabenpakets `ebef4b2e2163daa595d5562e171d4d535f983b5ac4721d46b46cc1ca4632f88e`

## Den veröffentlichten Rechenweg wiederholen

[Notebook in Colab öffnen](https://colab.research.google.com/github/thomasmgfeller/x6-spectral-astrolabium/blob/main/research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Colab_v1_2.ipynb) · [Notebook herunterladen](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Colab_v1_2.ipynb) · [Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/kapitel_i_v1_2/colab/X6_Colab_Pruefbericht_v1_2.html) · [Laufprotokoll](X6_Lauf_20261213T100351387155Z.json) · [SHA-256](SHA256SUMS)

Der Lauf mit Python 3.13.18 auf einer kostenlosen CPU lieferte dieselbe Standardausgabe wie die beiden lokalen Läufe mit Python 3.12.16 und 3.13.5. Die Prüfzeit auf Colab betrug 9,118 Sekunden. Das Notebook enthält die ursprünglichen Zellen ohne Sitzungsausgaben. Den protokollierten Lauf dokumentiert das separate JSON.

Bei einer Wiederholung eine kostenlose CPU wählen und kein Laufwerk einbinden. Es sind keine Zugangsschlüssel oder Paketinstallationen nötig. Das Notebook kontrolliert den SHA-256-Wert des veröffentlichten ZIPs vor dem Entpacken. Seine Python-Socket-Kontrolle hat begrenzte Reichweite. Tarif und Ressourcen vor der Ausführung prüfen.

## Offline vergleichen

In einem vollständigen Checkout in diesem Verzeichnis mit Python 3.12 oder 3.13 auf Linux starten.

~~~sh
python3 -B verify.py
~~~

Der Prüfer kontrolliert den Datenstand, die innere Prüfsummenliste und die 256 leeren Rückmeldezeilen. Danach startet er die [Originalprüfung im übergeordneten Verzeichnis](../README.md) und vergleicht ihre Ausgabe bytegenau mit dem archivierten Colab-Protokoll. Er benötigt kein Netz und führt keine Notebook-Zellen aus. Dieser Vergleich belegt die Übereinstimmung der Ausgaben. Die JSON-Datei ist ein Laufprotokoll ohne Signatur von Google.

Der Befund gilt für die berechneten Modellbereiche. Eine unabhängige Untersuchung durch Dritte steht aus. **P3 bleibt auf HOLD.**
