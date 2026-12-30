# Grundlagen und Wiederholung

- [PR #686](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/686) und [N823](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0c13c10eab4a9b863689522af3cc6ce1678b412e/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/N823.md) liefern die Ausgangsordnung und die Grenze für einen Empfänger.
- [CST-DUST-MC-001 §2](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0c13c10eab4a9b863689522af3cc6ce1678b412e/research/rax_cqg/dust_collapse/model_contract_v0_1/CONTRACT.md) hält den physikalischen Modellschluss offen.
- [kern.py](kern.py) stammt bytegleich aus N819–828. Der historische Dateikopf benennt den ursprünglichen Verwendungszweck. Hier werden die Klassen und Konstanten importiert. Die neue Prüfung läuft über verify.py.

Am 30. Dezember 2026 wurden im Quellverzeichnis des Vorgängerblocks die äusseren Prüfsummen und der Originalprüfer mit Erfolg wiederholt. Reproduktion im Verzeichnis x6_scale_n819_n828_v1_0 der Basisrevision 0c13c10eab4a9b863689522af3cc6ce1678b412e

    sha256sum -c SHA256SUMS
    cd pruefung
    python3 -IBS verify.py

Die Vorabfestlegung ist eine interne Festlegung. Ihr Hash im Beschluss dient der Zuordnung. Sie ist keine externe Präregistrierung.
