# N849–N858 · Offline-Reproduktion

Im entpackten Ordner mit Python ab 3.10 ohne Zusatzpakete oder Netzwerk

    python3 -IBS verify.py

Der Prüfer verlangt den genauen Dateibestand und SHA-256, führt beide unabhängigen Rechnungen, den Abgleich und die Folgeprüfungen erneut aus und vergleicht die Ergebnisse mit den JSON-Dateien. Die Prüfungen benötigen aktivierte Assertions. Die mitgelieferten Hashes prüfen Integrität relativ zur veröffentlichten Fassung. PDF und ZIP sind im übergeordneten SHA256SUMS enthalten.

[Prüfplan](Pruefplan.md) · [Herleitung](Herleitung.md) · [Beschluss](N853.md) · [Status](Entscheidung.md)

Der Originalkern kern.py entspricht bytegleich PR #688. Seine historische Hauptfunktion wird nicht aufgerufen. zeit.py übernimmt die Matrix-, Schicht- und Transportfunktionen aus dreier.py und ergänzt den zeitlichen Einschluss. gegen.py nutzt eigene rationale Intervalle. Beide Verfahren teilen Modell und Stammvorgaben. Die Rechnung ist intern reproduziert. Eine externe Replikation steht aus.
