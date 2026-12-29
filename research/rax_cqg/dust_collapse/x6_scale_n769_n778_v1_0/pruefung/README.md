# Reproduktion N769–N778

Im entpackten Verzeichnis mit Python 3.12 und Standardbibliothek ausführen.

```sh
python3 -IBS verify.py
```

Der Prüfer vergleicht SHA-256, Plan und Entscheidung, wiederholt beide Rechnungen, prüft alle Klassenzahlen, den Tauschzeugen und die Statusangaben. Der Lauf ist deterministisch. Das erwartete Ende lautet `PASS N769–N778 | N773 STOP | N774–777 NOT_RUN | P3 HOLD`. PASS betrifft die Reproduktion. Die strikte Deutung der Regel bei positivem Endgewicht scheitert.

Die Einzelprogramme schreiben nur JSON auf die Standardausgabe. In pfade.json bedeutet die Schlüsselzahl 0 unter first_rejection, dass alle neun neuen Einzelkontakte gelingen. In den Histogrammen der drei Darstellungen ist der Schlüssel die Zahl der Wörter pro Klasse und der Wert deren Häufigkeit. Unter adjacent bzw. plus_block_moves gilt dasselbe für Komponentengrössen. Die Kontrollrechnung liefert direkt die Klassenzahlen. Alle Daten sind dimensionslos.

[Prüfplan](Pruefplan.md) · [Herleitung](Herleitung.md) · [Beschluss](N773.md) · [Vorläufer mit Befehlen](Referenzen.md) · [Lauf](lauf.json)
