# X6-SCALE N25–N30 · Interne Nachrechnung

Stand 26. Dezember 2026. Python 3.12.16, ausschliesslich Standardbibliothek. Vollständig entpacken und im Verzeichnis X6_SCALE_N25_N30 ausführen.

    python3 -IBS verify.py

Der Prüfer vergleicht Dateibestand und SHA-256 mit SHA256SUMS und startet alle Programme erneut. Er erwartet identische Textzeilen wie in den Laufprotokollen. Im ZIP prüft er zusätzlich unter ref die unveränderten Inhalte der [Vorgängerversion](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/4e6e354c39074144eb41b87494ca6ab273bf8de2/research/rax_cqg/dust_collapse/x6_scale_n19_n24_v1_0/) einschliesslich ihrer Vorgänger. SHA-256 des übernommenen ZIP ist 6028229bbdc413d94ab179b1892ce5cc404321071c9bdda98a55bb23cc856289. Der Quellbaum enthält nur die neuen Rechnungen. Er hat ein eigenes Prüfsummenverzeichnis. Die Skripte erstellen die synthetischen Eingaben deterministisch. N28 zieht das Programm von N25 bei, die übrigen neuen Tests können einzeln ausgeführt werden.

Zuerst [Vorprüfung](vorpruefung/Plan.md), dann [N25](n25/Herleitung.md), [N26](n26/Herleitung.md) und [Gegenprobe](gegenprobe/Herleitung.md) lesen. Der [Entscheid](Entscheidung.md) begrenzt [N27](n27/Herleitung.md), [N28](n28/Herleitung.md), [N29](n29/Herleitung.md) und [N30](n30/Herleitung.md) auf Methoden- und Kontrollversuche. Jeder Ordner enthält Plan.md, test.py und Lauf.txt. Die Vorprüfung enthält die Begründung direkt im Plan. Die Pläne wurden intern vor den jeweiligen Rechnungen erstellt. Die Veröffentlichungszeit ist keine externe Präregistrierung. Offene ältere Daten wurden wiederverwendet. Keine neuen verdeckten Ziele.

PASS bezeichnet die interne Reproduktion, auch der Negativbefunde. Keine externe Replikation, keine experimentelle Bestätigung. P3 HOLD.
