# N929–N938 · Offline-Reproduktion

Das ZIP ganz entpacken. Im entpackten Verzeichnis mit Python ab 3.11 ausführen (hier CPython 3.12.16 unter Linux, Standardbibliothek, keine Zufallszahlen oder Netzverbindungen).

    python3 -IBS verify.py

Der Prüfer verifiziert die SHA-256-Dateien, den gesonderten N933-Beschluss samt Eingabestand und die Laufdaten. Alle 26 Ergebnisdateien werden neu berechnet. Assertions dürfen nicht abgeschaltet werden. Ein erfolgreicher Lauf reproduziert auch die Grenzen und negativen Ergebnisse.

[Übersicht](Entscheidung.md) · [Prüfplan](Pruefplan.md) · [Beschluss](N933.md) · [Kritische Prüfung](Fachpruefung.md)

Die unveränderten Programme und zugehörigen JSON-Dateien von kern bis zur Übergabe an B einschliesslich der früheren Kontrollversuche, LICENSE und NOTICE stammen aus [#696](https://github.com/thomasmgfeller/x6-spectral-astrolabium/tree/d7e09d44b35f721ba1a1eeaa179205afba84990f/research/rax_cqg/dust_collapse/x6_scale_n919_n928_v1_0/pruefung). Die dortige N925-Variante dient als Referenz. Sie läuft nicht gleichzeitig mit dem freien Speicher.

Neu vor N933 sind grenze, elastik, reihe und schnitt. [Elastik](Elastik.md) erläutert die Zeichenketten zu den 296 Tripeln. [Reihe](Reihe.md) erklärt die zweite Rechnung und die Intervalle pro Verdrahtung. schnitt vergleicht sämtliche Zeichen und Zeitfenster. Die Prüfungen freigabe, abruf, nutzung und rueckstand folgen ausschliesslich nach dem Entscheid. Einheiten sind Modellgrössen. Die Commitfolge steht in lauf.json.
