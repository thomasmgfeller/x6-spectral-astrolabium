# Offline-Reproduktion N799–N808

Im entpackten Ordner mit Python 3.12 und Standardbibliothek unter Linux ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

[Plan](Pruefplan.md) · [Herleitung](Herleitung.md) · [Gegenprüfung](Kontrolle.md) · [Beschluss](N803.md) · [Status](Entscheidung.md) · [Referenzen](Referenzen.md) · [Ergänzung](Artefakte.md)

Der Prüfer kontrolliert das Inventar und die SHA-256-Werte und wiederholt fünf Programme gegen die gleichnamigen JSON-Dateien. testfeld.py verwendet den Originalkern und den mechanischen Test aus N619–658. kontrolle.py zählt unabhängig mit Normdifferenzen. abgleich.py prüft jede Eingabe in lexikographischer Zählerreihenfolge und aufsteigender Bitmaske von 0 bis 511, ab Bit 0 zeilenweise AA bis CC. Je Eingabe gehen vier Bytes in den Kontrollwert ein, Freigabe, grösste hypothetische Endzahl und Kreuzterm C als zwei Bytes in Big-Endian-Reihenfolge. Zähler und Häufigkeiten sind exakt. Dezimalwerte der Mechanik sind gerundete Anzeigen der Intervallrechnung.

bdg_dimension.py nutzt die fünf Vertreter und rationalen Masse aus n794.json (vergleich.json aus #683). intervallcheck.py zählt separat. MM-Inversionen sind numerisch. [Randprüfung](Randpruefung.md) enthält einen zusätzlichen manuell ausgeführten Test über 55 Matrizen. Der Prüfer testet keine physikalische Entwicklung. PASS bezeichnet allein die erfolgreiche Reproduktion des STOP-Befunds.
