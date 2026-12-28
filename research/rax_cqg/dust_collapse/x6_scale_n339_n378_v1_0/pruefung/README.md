# N339–378 reproduzieren

[Entscheidung](Entscheidung.md) · [Speicher](speicher/Herleitung.md) · [Ordnungen](ordnung/Herleitung.md) · [Quellen](quelle/Herleitung.md) · [Netz](netz/Herleitung.md)

Im entpackten Verzeichnis X6_SCALE_N339_N378 mit Python ab 3.10 und Node.js 24, Standardbibliotheken, ohne Netz ausführen. Geprüft mit Python 3.12.16 und Node 24.24.0. Es gibt keine Stichproben und keinen Zufallsstartwert.

    python3 -IBS verify.py

Das Programm prüft die Dateien, 40 Überschriften und fünf vollständige Python-Protokolle sowie die Alarmmerkmale des JavaScript-Versuchs. Extremwerte der Detektorwerte werden mit numerischer Toleranz verglichen. Aus einem leeren übergeordneten Arbeitsverzeichnis mit genau dem entpackten Ordner erzeugt folgender Aufruf die ZIP-Datei erneut.

    python3 -IBS X6_SCALE_N339_N378/pack.py

[Ausgangsstand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/6e5f31b8bc541a90e0affe4e184b1422fa209d3d/research/rax_cqg/dust_collapse/x6_scale_n299_n338_v1_0/pruefung) · [PR 664](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/664). Vorserie.txt enthält das neu berechnete Protokoll aus diesem Ordner. SHA-256 seiner SHA256SUMS ist 7daedfe4802ba04d2f01b64339448e54c34834e7abe5e615380c7f3aa42feb66. kern.py ist die unveränderte Kopie der Vorserie, der historische Modultext betrifft die ursprüngliche Gegenprobe. netz/signal.js stammt unverändert aus app/causal-lab desselben Stands. LICENSE und NOTICE gelten für den Code gemäss Projektlizenz.

Vier lokale Prüfpläne, keine externe Präregistrierung. Unterschiedliche Programme prüfen N316, die Kollisionswahrscheinlichkeit und die Kosten des Netzes. Die vollständigen Spaltenrechnungen teilen den Kern. Die separate rationale Kontrolle der Vergleichsschichten verwendet eigene Formeln, jedoch dieselben Stammparameter. Sicht.txt enthält die Alarme des ergänzenden Funktionstests. Auf grosse K wurden nur die angegebenen Formeln übertragen. Eine bestandene Reproduktion prüft interne Konsistenz.
