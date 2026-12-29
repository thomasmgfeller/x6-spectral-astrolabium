# Reproduktion N789–N798

Im entpackten Verzeichnis mit Python 3.12 und der Standardbibliothek ausführen. Kein Netz, deterministisch, keine Zufallsstichprobe.

```sh
python3 -IBS verify.py
```

Erwartetes Ende ist `PASS N789–N798 | N793 PASS | N773 STOP | N774–777 NOT_RUN | P3 HOLD`. Der Prüfer kontrolliert SHA-256, Plan, Entscheidung und Dateibestand. Er wiederholt die Rechnungen mit einmaliger Nutzung der gemeinsamen Erweiterungszahlen und vergleicht sämtliche JSON-Felder.

* volumen.py liefert die Hauptrechnung bis N793, einschliesslich der exakten Zahl beschrifteter Ordnungen in E. kern.py ist unverändert aus der Vorstudie übernommen.
* kontrolle.py berechnet die unabhängige Untergrenze für J.
* vergleich.py berechnet die Verteilungen nach PASS. CSG0 startet leer, CSG198 mit zwei vollständigen Stämmen, CSG201 zusätzlich mit I. laws enthält exakte Massen je zeilenweise notierter Matrix, extensions zählt lineare Erweiterungen je konkreter Ordnung. TV ist die totale Variation. mean_D ist die mittlere Zahl gleicher Elternpaare.
* Jedes dieser drei Hauptprogramme schreibt mit denselben Optionen JSON auf die Standardausgabe. [Audit](Audit.md) und [Referenzen](Referenzen.md) enthalten weitere getrennte Kontrollen mit Befehlen. Die unabhängige Schranke sichert die Entscheidung. Die vollständige 207er-Integration ist eine Implementierung.

[Plan](Pruefplan.md) · [Herleitung und Primärquellen](Herleitung.md) · [Fachprüfung](Fachpruefung.md) · [Schranke](Kontrolle.md) · [N793](N793.md) · [Einzelstatus](Entscheidung.md) · [Lauf](lauf.json)
