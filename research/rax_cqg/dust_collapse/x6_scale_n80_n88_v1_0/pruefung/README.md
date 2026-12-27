# X6-SCALE N80–N88 · Offline-Prüfung

Nach dem Entpacken im Ordner X6_SCALE_N80_N88 mit Python 3.12 ausführen

    python3 -IBS verify.py

Sechs Rechenprogramme verwenden die Standardbibliothek. Der Prüfer vergleicht Dateiliste, SHA-256 und sämtliche Ausgabezeilen mit den hinterlegten Protokollen. PASS schliesst reproduzierte Ausschlüsse ein. Die analytischen Fortsetzungen auf reelle Parameter sind in den Herleitungen zu prüfen. Keine maschinelle Formalisierung. Fremde Webseiten werden für die Rechnung nicht benötigt. [Entscheidung und Literatur](Entscheidung.md) · [Nachrechnung der Vorserie](Referenzlauf.txt)

- [N80–N82 · Was kann eine Sonde mit Rückwirkung lesen?](n80_82/Herleitung.md) · [Code](n80_82/test.py) · [Protokoll](n80_82/Lauf.txt)
- [Gegenrechnung zu N80 und N81 · Differenzen der gesamten reduzierten Wirkung](kontrolle/Herleitung.md) · [Code](kontrolle/test.py) · [Protokoll](kontrolle/Lauf.txt)
- [N83 · Kann ein einziges zusätzliches Ereignis die Gabel ausgleichen?](n83/Herleitung.md) · [Code](n83/test.py) · [Protokoll](n83/Lauf.txt)
- [N83 · Zwei bewegte Testteilchen genügen für vier Schichten](bewegung/Herleitung.md) · [Code](bewegung/test.py) · [Protokoll](bewegung/Lauf.txt)
- [N84–N85 · Wann erkennt man Expansion an kausalen Kontakten?](n84_85/Herleitung.md) · [Code](n84_85/test.py) · [Protokoll](n84_85/Lauf.txt)
- [N86–87 · Die mittlere Breite und die mittlere Uhr](n86_87/Herleitung.md) · [Code](n86_87/test.py) · [Protokoll](n86_87/Lauf.txt)
