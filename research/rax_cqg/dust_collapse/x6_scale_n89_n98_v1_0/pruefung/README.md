# X6-SCALE N89–N98 · Nachrechnung

Nach dem Entpacken im Ordner X6_SCALE_N89_N98 mit Python 3.12 ohne Zusatzpakete ausführen

    python3 -IBS verify.py

Der Prüfer vergleicht die enthaltenen Dateien und ihre SHA-256-Werte mit dem inneren Manifest. Anschliessend vergleicht er die vollständige Standardausgabe jedes Programms mit seinem Laufprotokoll. PASS umfasst reproduzierte Gegenbeispiele und gilt für die geprüften Fälle. Die analytischen Schlussfolgerungen stehen in den Herleitungen. Die Vorserie wird separat aus der in der [Entscheidung](Entscheidung.md) verlinkten Revision geprüft, ihr [Referenzlauf](Referenzlauf.txt) ist hier enthalten.

- [N89–90 · Wann kann die Gabel ihren Uhrwert kennen?](wachstum/Herleitung.md) · [Code](wachstum/test.py) · [Protokoll](wachstum/Lauf.txt)
- [N90–N91 · Wie lange bleibt die Gabeluhr veränderlich?](kontrolle/Herleitung.md) · [Code](kontrolle/test.py) · [Protokoll](kontrolle/Lauf.txt)
- [N91, N93–96 · Zwei Stationen an derselben Gabel](signal/Herleitung.md) · [Code](signal/test.py) · [Protokoll](signal/Lauf.txt)
- [N91 und N93 · Was zählt als Uhrenschritt?](ablesung/Herleitung.md) · [Code](ablesung/test.py) · [Protokoll](ablesung/Lauf.txt)
- [N93 und N95 · Löst die eigene Uhr die Pulse aus?](quelle/Herleitung.md) · [Code](quelle/test.py) · [Protokoll](quelle/Lauf.txt)
- [N92, N95–N97 · Dieselbe Gabel, ein anderes Echo](geometrie/Herleitung.md) · [Code](geometrie/test.py) · [Protokoll](geometrie/Lauf.txt)
