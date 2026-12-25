# X6-SCALE N19–N24 · Reproduktion

25. Dezember 2026. Python 3.12.16, Standardbibliothek, offline. Das ZIP vollständig auspacken, im Ordner X6_SCALE_N19_N24 ausführen

    python3 -IBS verify.py

Der Prüfer kontrolliert SHA-256 und Dateiliste, startet die Vorgängerkette und vergleicht die Ausgaben der sechs Rechnungen mit den gespeicherten Protokollen. Erwartet wird am Ende PASS N19–N24 mit P3 HOLD. Die Ordner n19 bis n24 enthalten je Plan.md, Herleitung.md, test.py und Lauf.txt. Für einzelne Versuche z. B. python3 -IBS n23/test.py ausführen. PASS bezieht sich auf die Reproduktion, einschliesslich der Ausschlüsse.

Im GitHub-Quellbaum steht nur der neue Anteil. Im ZIP stammt ref vollständig aus [N13–N18](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/fe8e857eb11959234d36003211a178ef446d8d51/research/rax_cqg/dust_collapse/x6_scale_n13_n18_v1_0/), SHA-256 des Vorgänger-ZIP 309b971e6f22a696525149221483d6d783434c6a907a5e448e109fc3d0c6cbad. Die frühere stationäre Referenz und die Gegenbeispiele mit 22 Ereignissen bleiben unverändert.

N19–N23 verwenden vollständige endliche Familien. Die Pläne wurden vor der jeweiligen Messung lokal festgelegt. Der [erste gemeinsame Commit](https://github.com/thomasmgfeller/x6-spectral-astrolabium/commit/cf87ae144e5bbf7014c0a860abea2da345576773) dient als öffentlicher Zeitnachweis für die Prognosen vor der Erzeugung der N24-Ziele. Die erneute Auswertung im Archiv liest bereits veröffentlichte Daten. Die unabhängigen Rechenwege innerhalb dieses Projekts sind keine externe Replikation.
