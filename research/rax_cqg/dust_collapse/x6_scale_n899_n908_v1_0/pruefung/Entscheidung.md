# N908 · Die zweite Anzeige ist robust, die dritte kann irren

Stand 30. Dezember 2026. [Prüfplan](Pruefplan.md) · [Gesonderter Beschluss](N903.md)

| Schritt | Status | Ergebnis |
|---|---|---|
| N899 | DONE | [Zweite Nullschranke](Integral.md) über die ganze unabhängige Fehlerbox ergänzt. |
| N900 | DONE | [Dreizustandsregel](Algebra.md) hergeleitet und [frühere Zeugen](Zeuge.md) geprüft. |
| N901 | DONE | Dieselbe kinetische Skala aus den lokalen Trägheiten und Kraftableitungen an W und Y. |
| N902 | PASS | [Zwei Einschlussverfahren](Einschluss.md) bestätigen Neutralität, Richtungen, Schutz und Lasten für 55 Matrizen und 296 Eingaben. |
| N903 | PASS | [Ideale lokale Auslese](N903.md) ohne externe Referenzzeit. |
| N904 | CONDITIONAL | [Rotormarken](Ausloesung.md) lösen im Fenster aus, idealer Phasenabgriff vorausgesetzt. |
| N905 | OPEN | [Messkörper](Messung.md) übernehmen Geschwindigkeit mit Gegenwirkung. Der bisherige absolute Impulsfehler am Messkörper erlaubt die Anzeige null für jede Antwort. Reales Gerät offen. |
| N906 | NEGATIVE | [Dritte Stufe](Kette.md) liefert trotz konstantem Eingang eine falsche Anzeige. |
| N907 | PARTIAL | [Bilanz](Bilanz.md) für den mechanischen Versuch. Kein geschlossener Zyklus. |
| N908 | DONE | Keine Freigabe für Rekursion oder Skalentest. |

Die gemeinsame Regel überträgt sich auf die zwei Anschlüsse des geprüften Wandlers. Schon ein zulässiges Startfehlermuster lässt die dritte Anzeige bei konstantem Eingang auslösen. Es genügt daher nicht, die nominalen Ja- und Nein-Fälle auf weiteren Stufen zu bestätigen. Ein Skalentest würde eine stufenübergreifend invariante Fehlerschranke einschliesslich der Nullfälle, eine belastete präzise Anzeige mit eigener Steuerung, gesicherte Lasten und ein geschlossenes Modell für Aufbau, Speicher und Wärmeabfuhr verlangen.

N893 STOP zur Lageänderung, CST-DUST-MC-001, Variante II mit vorgegebenem Λ = 0, P3 HOLD und frühere Sperren bleiben bestehen. Hilfszeit, geteilte Anschlüsse, Wandler, Vergleichseinheit und ideale Abgriffe sind Zusatzannahmen. Keine experimentelle Evidenz und keine Freigabe eines Folgeblocks.

SHA-256 von lauf.json `a322019e3c1108c7edfd1986cd105f7542f7281728696ef60e400c2be9b4fef4`
