# N839–N848 offline prüfen

Im entpackten Ordner mit Python ab 3.10, Standardbibliothek, ohne Netzwerk

    python3 -IBS verify.py

Der Prüfer kontrolliert SHA-256 und Dateibestand, wiederholt die Aufzählung, Intervall- und Gegenrechnung, prüft die Auswahl und wiederholt die Folgeprüfungen. Optimierungen mit -O sind unzulässig, weil die Prüfungen assert verwenden. Im Repository prüft zusätzlich der Befehl sha256sum -c SHA256SUMS im übergeordneten Studienordner auch PDF und Archiv. Prüfsummen belegen Integrität relativ zur veröffentlichten Fassung.

[Prüfplan](Pruefplan.md) · [Herleitung und Datenformat](Herleitung.md) · [N843](N843.md) · [Status](Entscheidung.md)

Der Originalkern kern.py ist bytegleich mit der Fassung aus PR #687. Er wird als Modul importiert. Seine historische Hauptfunktion gehört nicht zum neuen Versuch. Die Gegenrechnung verwendet eigene rationale Intervalle. Beide Verfahren sind interne Reproduktionen mit denselben Modellannahmen.
