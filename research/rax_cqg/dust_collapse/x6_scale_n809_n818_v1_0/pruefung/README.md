# N809–N818 offline prüfen

Im entpackten Ordner mit Python 3.12 unter Linux und ohne externe Pakete ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -IBS verify.py
```

[Plan](Pruefplan.md) · [Herleitung](Herleitung.md) · [Fachprüfung](Fachpruefung.md) · [Gegenrechnung](Kontrolle.md) · [Ausgangsstand](Referenzen.md) · [Beschluss](N813.md) · [Status](Entscheidung.md)

Der Prüfer validiert die Dateiliste, die SHA-256-Werte und die Entscheidung. Er wiederholt antwort.py, kontrolle.py und abgleich.py gegen die gleichnamigen JSON-Daten und prüft die Ausgabe von gruppen.py. Ein PASS bedeutet, dass der Befund einschliesslich N813 STOP reproduziert wurde. Der Originalkern aus #684 ist unverändert enthalten. Sämtliche Rechenläufe sind deterministisch. Die älteren neun Archive sind über Referenzen.md getrennt reproduzierbar.

In antwort.json sind held und stationary die beiden Randbedingungen, dweight die partielle Ableitung nach einer Elternzeit, change_reaction der Unterschied des Kontaktanteils je r. Die Einträge von histogram beginnen bei null Zwischenorten. Die Bitmaske der Eingaben hat ab dem niederwertigsten Bit zuerst die drei linken, dann die drei rechten Zweige. In abgleich.json kodiert der Kontrollwert pro Vergleich neun Matrixeinträge in Zeilenreihenfolge, Maske, Zeitmodus, Kontaktindex und beide Elternbits als je ein Byte. Die Iteration folgt der lexikographischen Matrixreihenfolge und der Reihenfolge in antwort.probes.

Die Zeitintervalle im Kern werden nach aussen gerundet. Beim Vergleich gleicher Ausdrücke verlangt close, dass die Differenz null enthält und ihr Betrag ganz unter 10⁻¹² liegt. Die anfängliche zusätzliche Breitenkontrolle 10⁻¹⁵ war für die aufsummierte Wirkung mit wiederverwendeten unsicheren Stammwerten zu eng (Betragsgrenze rund 3,38·10⁻¹⁵). Die Nullbedingung blieb erhalten. Die Identitäten folgen analytisch. Der Abgleich gegen die rationalen Werte prüft die direkte Intervallzugehörigkeit ohne Toleranz. Die Kontrollrechnung ist exakt an den gewählten rationalen Mittelpunkten, keine exakte Angabe der zugrunde liegenden algebraischen Stammzeiten.
