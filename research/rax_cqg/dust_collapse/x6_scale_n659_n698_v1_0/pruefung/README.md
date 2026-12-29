# N659–N698 nachrechnen

Im entpackten Ordner X6_SCALE_N659_N698 mit Python 3.12 und Standardbibliothek ausführen. Getestet mit 3.12.16 unter Linux, ohne Netzwerk, ohne Zufall.

    python3 -IBS verify.py

Der Prüfer kontrolliert die internen Prüfsummen und die 40 Abschnitte, erzeugt die vier JSON-Dateien im temporären Verzeichnis neu und prüft die Wahlrechnung separat. Erwartet werden PASS für kanal, mechanik, speicher, wahl und die 38 Tabellenebenen. P3 bleibt HOLD. Die Prüfsummen sind ein Integritätsvergleich mit der publizierten Revision. Die analytischen Aussagen in [Herleitung.md](Herleitung.md) erfordern inhaltliche Prüfung.

* kanal.py prüft die Meldungen, die Reihenfolgen und die Zählung der BB-Fälle. Die sechs Zähler sind links und rechts in der Reihenfolge A, B, C angegeben.
* mechanik.py nutzt kern.py aus N658 bytegleich mit historischem Einführungstext. Das Intervallraster beträgt 10⁻⁵². Die angezeigten Dezimalwerte sind gerundet. F enthält die Reaktionen, U die gespeicherte Federenergie. Der Abschnitt probes gibt w, U, V relativ zum Start, T und die Beschleunigung an.
* speicher.py rechnet den entscheidenden Ausschnitt unabhängig mit rationalen Mittelpunkten nach. Grossbuchstaben bezeichnen linke, Kleinbuchstaben rechte Zweige.
* wahl.py ermittelt für jede Rundenzahl m die Zahl der Klassen orbits und der beschrifteten Matrizen labelled. blocked und delayed_loss zählen sofortige und spätere Blockaden. win und win_labelled schliessen den Stopp ein. witness ist die erste kanonische Matrix mit späterer Blockade, sofern vorhanden.
* kontrolle.py liest wahl.json und prüft es mit der Tripeldarstellung aus dem [Prüfplan](Pruefplan.md).

Code unter Apache-2.0. Siehe LICENSE und NOTICE. [Vertragsstatus und Grenzen](Entscheidung.md).
