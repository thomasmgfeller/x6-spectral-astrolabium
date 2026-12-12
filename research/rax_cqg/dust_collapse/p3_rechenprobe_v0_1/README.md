# X6 · Rechenprobe auf der CPU

Der Vergleich von 730 archivierten Endlösungen aus [Etappe 2.8](../p3_vergleich_v0_1/README.md) lieferte mit dem Ganzzahlverfahren dieselben 12’508 Entscheidungen und Zeugen. Im lokalen Test sank die Zeit mit zusätzlicher Kontrolle der Treffer von 19,23 auf 1,59 Sekunden im Median. Die Messung gilt für den Uhrenvergleich. Die flache 4D-Probe und drei vorgegebene klassische Staubbälle prüfen andere Teile der Rechnung. **P3 bleibt auf HOLD.**

[Prüfbericht](https://thomasmgfeller.github.io/x6-spectral-astrolabium/research/rax_cqg/dust_collapse/p3_rechenprobe_v0_1/X6_Rechenprobe.html) · [Notebook herunterladen](https://github.com/thomasmgfeller/x6-spectral-astrolabium/raw/refs/heads/main/research/rax_cqg/dust_collapse/p3_rechenprobe_v0_1/X6_Rechenprobe.ipynb) · [Prüfpaket mit Python-Skript, Daten und Gegenrechnungen](X6_Rechenprobe_Pruefpaket.zip) · [SHA-256](SHA256SUMS)

Für das Tablet in [Colab](https://colab.research.google.com/) das Notebook hochladen, CPU wählen und alle Zellen ausführen. Keine Schlüssel oder Laufwerkseinbindung erforderlich. Die Referenzmessungen stammen von einer lokalen CPU.

## Offline prüfen

Das ZIP entpacken und im Ordner X6_Rechenprobe ausführen.

~~~sh
python3 -B verify.py --check
python3 -B verify.py
python3 -B verify.py --full
~~~

Die erste Zeile prüft die Dateien, die zweite die Kontrollrechnungen mit NumPy. Die dritte wiederholt zusätzlich den Archivvergleich und die Messungen unter Linux mit SciPy. Die Details und die verwendeten Versionen stehen in der Anleitung im ZIP.
