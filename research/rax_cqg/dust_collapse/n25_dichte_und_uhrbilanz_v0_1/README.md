# Die sieben N25-Anbindungen und die Uhrbilanz des Empfängers

**CST-DUST · 2. Dezember 2026.** Die vier schweren und drei leichten Restfälle aus PR #437 sind im archivierten Materiesektor ausgeschlossen. Bei unveränderten Randdaten gilt der vollständige Ausschluss der geprüften 42 114 N25-Anbindungen je Präparation bis zu einem zusätzlichen Rohuhrspielraum von ±1/128. Die beiden ursprünglichen neuen Orte a und b haben positive Gewichte. Der Seitenort a ist mit Ereignis 21 unvergleichbar, der Empfänger b folgt beiden. Für die N25-Zählung ist b terminal.

| Zusätzlicher Radius der inneren Rohuhren | Schwer aus PR #437 zu prüfen | Leicht aus PR #437 zu prüfen | Hier noch offen |
|---|---:|---:|---:|
| 1/1024 | 4 | 3 | 0 |
| 1/128 | 128 | 86 | 0 |

Die acht alten Randuhren und Randgewichte stammen jeweils aus den archivierten Kragenintervallen. Die alten inneren Gewichte werden im ursprünglichen Positiv-/Nullsektor neu zugelassen. Die Gerätezusätze bleiben auf ihren alten Paaren erhalten. Die beiden variablen Linkzusätze überdecken das gesamte gemeinsame Kopplungsrechteck. Der grössere Uhrenradius wurde als ergänzender Belastungstest gewählt. Ein kritischer Störabstand ist offen.

## Zwei Prüfungen für jeden der sieben Fälle

Im schweren Zweig liegt die Dichtezeile am terminalen Uhrwert von b im Intervall [−0,58673; −0,03224]. Sie müsste null sein. Im leichten Zweig ist eine Kombination der Dichtezeilen an b, 19 und 21 über die ganze Box grösser als 0,03793. Alle drei Dichtezeilen müssten zusammen verschwinden. Als Gegenrechnung hat in jedem der sieben Fälle eine explizite gewichtete Summe der freien Uhrbilanzen ein strikt positives Vorzeichen. Die Gewichte für diese Summen und die rationalen Schranken stehen im Ergebnisregister.

## Ein Empfänger mit einem Ausgangsstrom

Bei zusätzlichem Rohuhrspielraum ±1/1024 gelten für genau dieselben sieben Ursprungsfälle weitere Aussagen. Liegen alle zusätzlichen Ereignisse nach b, bleiben die Vorgänger und die Dichtezeilen an den untersuchten Orten erhalten.

- Bei den drei leichten Anbindungen kann auch eine beliebige solche spätere Erweiterung den Dichte-Widerspruch nicht beheben. Er gilt für jede Uhrzeit von b.
- Bei den vier schweren Anbindungen bräuchte b einen Ausgangsstrom, dessen Betrag pro positivem Empfängergewicht zwischen 0,43981 und 1,87626 liegt (äussere Schranken in rohen Modelleinheiten). Für genau einen positiven, frei variierten, terminalen Nachfolger c gibt es für jede der vier Ausgangsanbindungen zwölf mögliche alte Vergangenheiten, insgesamt 4 × 12 = 48. In 46 Anbindungen ist die aus der Uhrbilanz von c verlangte Uhr zu früh. In zwei Fällen ist seine Koeffizientensumme null und das notwendige erste Moment verfehlt null.

Die N26-Probe umfasst die Fortsetzung dieser vier schweren Anbindungen mit genau einem neuen Ereignis. Beim Übergang von N25 zu N26 ändern sich auch die Gleichungen. Die für N25 ausgeschlossenen übrigen Anbindungen sind durch diese N26-Probe nicht vollständig geprüft.

**P3 bleibt auf HOLD.** Für P3 fehlt weiterhin eine stationäre positive Fortsetzung, an der sich die physische Schale unabhängig identifizieren und ihre Fläche bestimmen lässt. Die acht physischen Pilotradien und die 60 P3-Prüfpunkte stehen auf NOT_RUN.

## Offline reproduzieren

Python 3.10 oder neuer mit Standardbibliothek. Im entpackten Ordner ausführen.

```sh
sha256sum -c SHA256SUMS
python3 -B pruefen.py --mit-vorlauf
```

Der Vorlauf entpackt das unveränderte Prüfarchiv aus PR #437 und berechnet dessen Register neu. Die anschliessende Rechnung rekonstruiert die Ordnungen, prüft die Koeffizienten, wiederholt alle rationalen Ungleichungen und vergleicht das neue Register byteweise. Die Prüfung ist eine interne Reproduktion. Die Dateien Pruefvertrag.md, Zusatzpruefung.md und Fortsetzungsfrage.md kennzeichnen die Abfolge der Fragestellungen.

[GitHub-Ausgangsstand, PR #437](https://github.com/thomasmgfeller/x6-spectral-astrolabium/pull/437)
