# CST-DUST · Fünf Faktoren der festen Rangzeugen

10. Dezember 2026 · N25 und N26 · Endliches modifiziertes Modell archived_pairs

**In allen 32 Archivfällen gilt punktweise für das eingeschränkte Zeugenpolynom sgn D_N = sgn(y5−y6).** Die stationären Gleichungen entscheiden darüber, welche Punkte der kartesischen Box überhaupt zulässig sind. Der genaue stationäre Rang von C bleibt in allen 32 Fällen offen.

[Bericht mit allen 32 Fällen](CST_DUST_Fuenf_Zeugenfaktoren.html) · [Maschinenlesbare Ergebnisse](Ergebnisse.json) · [Beweis](theorie/Ergebnis.md) · [Nächster Vertrag](Anschlussvertrag.md)

## Ausgangspunkt und Ergebnis

Die [Gewichtsstudie](quellen/gewicht/README.md) hat den [Auftrag](quellen/gewicht/Anschlussvertrag.md) festgelegt. Die [ursprüngliche C-Studie](quellen/gewicht/quellen/c_rang/README.md) liefert zwei fest gewählte 6×6-Minoren der nach der Differentiation durch y4=y5 eingeschränkten Matrix. Jeder ist ein Polynom mit 48 Termen. Weder die Originalzeilen noch die 46 bzw. 48 Exponentenpositionen wurden umgeordnet. Die 32 Fälle sind je 16 für N25 und N26, darin je acht für heavy und light, m20 bis m27. Die [Quellenprüfung](eingang/pruefen.py) ordnet den geerbten Existenznachweis, M-Regularität und die bereits bewiesenen stationären Gleichheiten y4=y5 und w4=w5 den alten Zuständen zu. Die 24 ursprünglichen Leibniz-Belege und acht Blocknormbelege bleiben dabei getrennt ausgewiesen.

    D_N = γ_N Q (y5−y6) (y10−y14) (y12−y13) W
    γ_25 = −41472,  γ_26 = −131072
    Q = 9 y8 y9 − 32 y7 y9 + 23 y7 y8 + 23 y11 y9 − 32 y11 y8 + 9 y11 y7

Die [Quelle N25](Arbeit/Faktor_N25.json) und die [Quelle N26](Arbeit/Faktor_N26.json) ergeben in derselben Reihenfolge fünf Faktoren mit Vielfachheit eins. Überall ist Q negativ. Die beiden Differenzen y10−y14 und y12−y13 sowie W sind positiv. Nur y5−y6 erreicht beide Vorzeichen. Auf der kartesischen Box sind die Extremwerte der Differenz wegen der getrennten Koordinaten erreichbar. Damit kann eine reine Ganzboxprüfung des eingeschränkten D_N keine Nullfreiheit liefern. Das [gesonderte Argument](theorie/Ergebnis.md) trifft keine Aussage über die simultane Erreichbarkeit sämtlicher Faktorgrenzen.

| Geprüftes Merkmal | Befund |
| --- | --- |
| Vorab versiegelt | 587 Dateien einschliesslich 573 Quellen und Abschlussbelegen |
| Tatsächliche Erstprozesse | 12 bestanden, acht Siegel einschliesslich Plansiegel |
| Symbolische Rückexpansion | 10 Multiplikationen, 276 gespeicherte Zwischenzellen einschliesslich 96 Endzellen |
| Je Implementierung | 160 Faktorbewertungen, 416 Terme, 608 Variablenpotenzen, 32 Produktfolgen |
| Vollvergleich | 3200 neue Intervallfelder mit 6400 Endpunkten, 0 Unterschiede |
| Produktintervalle | 32 strikt im alten Intervall, 32 mit null im Inneren |
| Stationäre Rangentscheidung | 0 neue Rangsechs-Zertifikate, 0 identisch null eingeschlossene Zeugen, 32 offene Ränge |

Die nachträgliche Beschreibung in [auswertung.py](auswertung.py) vergleicht ausschliesslich bereits gespeicherte Breiten. Alt/neu liegt zwischen rund 1092,23 bei N25/heavy/m20 und 4350,22 bei N25/light/m21. Dieser Vergleich beeinflusst keine Entscheidung. Die alte expandierte Intervallsumme wurde weder erneut bewertet noch mit einem neuen Intervall geschnitten.

## Ablauf und Reproduktion

Der [Prüfplan](Pruefplan.md) legt Rechenweg, Serialisierung und Grenzen fest. [Siegel 00](Siegel/00_Plan.json) bindet den wissenschaftlichen Code und die [Umgebung](Laufumgebung.json) vor dem ersten Aufruf auf einem Archivzeugen. [Siegel 01](Siegel/01_Faktoren.json) bindet die Faktorquellen. Die vollständigen Register wurden je Rechenweg vor den Vergleichen getrennt versiegelt. [Symbolvergleich](Arbeit/Vergleich_symbol.json) und [Intervallvergleich](Arbeit/Vergleich_interval.json) dokumentieren die Ergebnisse. Die Start- und Abschlussbelege der zwölf Prozesse liegen unter [Prozesse](Prozesse/). Die Erstberechnung verwendet Python 3.12.16 und SymPy 1.14.0 über QQ. Die zwei Rückexpansionen benutzen dieselbe versiegelte Faktorquelle, getrennte rationale Arithmetik und jeweils alle Zwischenstufen. Kein zusätzlicher Irreduzibilitätsnachweis. Interne Prüfung ohne externe Präregistrierung oder externe Replikation.

Für jeden neuen symbolischen Familienprozess galt eine harte Grenze von 240 Sekunden. Die Schranke 200000 Monome nach jedem Beitrag betrifft die eigenen expliziten Polynome. Interne Tabellen des externen Faktorisierers sind nicht vollständig kontrollierbar. Es gibt keine globale Speichergrenze.

Das ZIP möglichst in einen kurzen Pfad entpacken. Im entpackten Ordner unter Python 3.12 ohne Optimierungsoption ausführen.

```bash
python3 -B alles_pruefen.py
python3 -B auswertung.py
python3 -B bericht.py
```

Die erste Zeile verifiziert die endgültigen Paketbytes, alle acht Siegel und zwölf Prozessbelege. Sie führt 14 lesende Prüfschritte einschliesslich der erneuten Quellenzuordnung, beider Rückexpansionen und der vollständigen Intervallvergleiche aus. Die zwei weiteren Zeilen vergleichen die nachträgliche Ergebnistabelle und den HTML-Bericht mit dem vorhandenen Inhalt. Für diese lesenden Schritte reicht die Python-Standardbibliothek. Die beiden Faktorvorschläge werden aus den versiegelten Erstläufen übernommen. Die historischen Studien werden über die gebundenen Quelldateien und tatsächlichen Abschlussbelege geprüft. Diese Reproduktion startet weder eine neue Faktorsuche noch frühere wissenschaftliche Studienketten.

Die beiden abschliessenden Paketläufe am Original und an der frischen ZIP-Entpackung sind in der separaten Validierungsdatei dokumentiert. Damit bleiben die endgültigen Paketbytes während beider Läufe unverändert. Das Paket selbst enthält keine Vorwegnahme der späteren Ausführungsprotokolle. Die Datei SHA256SUMS umfasst alle Paketdateien ausser sich selbst.

## Bedeutung für den Staubball

Wo stationär y5≠y6 gilt, beweist der gewählte Minor Rang sechs. Dort überträgt sich der Rang unter der geerbten M-Regularität auf D_q u. Wo y5=y6 gilt, verschwindet der gewählte Minor. Der Gesamtrang könnte trotzdem sechs sein. Der [Anschlussvertrag](Anschlussvertrag.md) legt deshalb die ursprünglichen Dichtezeilen 5 und 6 und 64 neue Bewertungen je Implementierung fest. Dieser Versuch bleibt NEXT_CONTRACT_NOT_RUN.

P3 bleibt HOLD. Acht Pilotradien und 60 Prüfpunkte bleiben NOT_RUN. Physikalischer Randimpuls, Materietransfer und retardierte Dynamik bleiben NOT_DERIVED. Gemeinsame vollständige physikalische Anfangspräparation und gemeinsame N25/N26-Bildüberlappung bleiben NOT_PROVED. Die Algebra liefert keine physikalische Freiheitsgradzählung und entscheidet die Singularitätsfrage nicht.
