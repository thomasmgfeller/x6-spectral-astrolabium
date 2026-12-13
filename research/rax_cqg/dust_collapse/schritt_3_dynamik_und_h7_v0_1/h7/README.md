# H7: ein n=7-Zeugenpaar zur unabhängigen Nachrechnung

Für eine externe, ergebnisblinde Übergabe sind nur die zwei Dateien in **auftrag/** vorgesehen. Der Auftrag fordert die vollständigen charakteristischen Polynome, die vier skalaren Zählwerte, die Elementzahl, eine richtungserhaltende Isomorphieprüfung, einen separaten Dualtest und eigene Kontrollen. Eigenen Rechenweg und Ergebnis vor dem Öffnen des Abgleichs festhalten. Alle übrigen Dateien richten sich an den internen Prüfer oder an jemanden, der seine Ergebnisse bereits fixiert hat.

## Lokale Referenzrechnung und Befund

Das untersuchte archivierte Paar ist n7-0475 / n7-0734. Beide Ordnungen haben sieben Elemente, acht strikte Relationen und je drei minimale und maximale Elemente. Sie liefern W_future=7 und W_past=6. Ihre drei gemeinsamen charakteristischen Polynome lauten, als Koeffizientenlisten in absteigender Potenz,

| Matrix | χ(t) |
|---|---|
| S | [1, 0, −8, −4, 11, 4, −4, 0] |
| A | [1, 0, 8, 0, 11, 0, 4, 0] |
| K | [1, 0, −144, −16, 944, 64, −1536, 0] |

P besitzt ein isoliertes Element, Q keines. Jede Ordnungsisomorphie erhält die Zahl isolierter Elemente. Das trennt P auch vom Dual Qᵒᵖ. Der direkte Durchlauf aller 5040 Bijektionen findet in beiden Vergleichen jeweils null Isomorphismen. Die getrennt gezählten linearen Erweiterungen betragen 154 beziehungsweise 162. Beide Automorphismengruppen haben Ordnung zwei. Dieses eine Paar widerlegt die universelle H7-Implikation. Der Befund ist bereits öffentlich; die hier erstellte Replikationsvorlage und die nachfolgende Rechenmethode sind der Beitrag dieses Arbeitsschritts.

## Eigenständiger exakter Rechenweg

rechnen.py liest allein die Matrizen. Das Verfahren entwickelt det(tI−M) unmittelbar nach der Leibniz-Formel. Für jede Permutation σ wird ihr Vorzeichen aus der Zahl der Inversionen berechnet. Jede Fixposition trägt den Linearfaktor t−Mᵢᵢ bei, jede andere Position die ganze Zahl −Mᵢ,σ(i). Die Produkte werden als ganzzahlige Koeffizientenvektoren addiert. Eine doppelte Konstruktion sichert das Vorzeichen von K: Einerseits wird der Kommutator direkt berechnet, andererseits Kᵢⱼ als zweimal die Differenz der Anzahlen gemeinsamer Vorgänger und gemeinsamer Nachfolger. Beide Matrizen müssen eintragsweise übereinstimmen.

Der Rechenweg importiert weder Projektmodule noch externe Bibliotheken. Im ursprünglichen Atlas wurden Faddeev–LeVerrier und Bareiss-Determinanten mit Interpolation eingesetzt. Der vorliegende kleine Zeugenlauf benötigt weder den Atlas-Generator noch einen dieser beiden Polynomalgorithmen. Eine externe fachliche Replikation oder Begutachtung ist noch offen.

## Lokale Wiederholung

Python 3.10 oder neuer, nur Standardbibliothek. Aus diesem Ordner ausführen.

```sh
python3 -I -B rechnen.py auftrag/Matrizen.json > Eigener_Lauf.json
cmp Eigener_Lauf.json abgleich/Lokale_Nachrechnung.json
python3 -B pruefen.py
```

Der Prüfer gleicht den Lauf mit den vollständigen archivierten Quelldaten ab, prüft eine Umbenennung mit genau zwei zulässigen Bijektionen, eine Dualitätskontrolle, einen handprüfbaren Diagonaltest und eine gültige Ein-Kanten-Änderung. Das Entfernen von Q₀₆ verändert χ_S. Das Entfernen von P₂₆ lässt eine notwendige transitive Kante fehlen und wird als Eingabefehler erkannt. abgleich/Quellen.json belegt den Git-Commit, die SHA-256-Hashes und die Extraktion. Die beiden unveränderten maschinenlesbaren Quellen und die Lizenzhinweise liegen neben der lokalen Nachrechnung.

[Originaler Vertrag auf dem gepinnten GitHub-Stand](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e905d2633cfb07cc0fb72bb42a33c650f011e41a/research/lorentz_n7_complete/contract.json) · [Veröffentlichte Gegenpaare](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/e905d2633cfb07cc0fb72bb42a33c650f011e41a/research/lorentz_n7_complete/results/counterexamples.json)
