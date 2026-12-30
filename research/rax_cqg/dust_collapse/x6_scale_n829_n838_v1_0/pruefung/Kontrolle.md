# N832 · Unabhängige Gegenrechnung mit positiven Zeitabständen

[Kontrollprogramm](kontrolle.py) · Variante II mit vorgegebenem Λ = 0

Die Gegenrechnung konstruiert die 209 Orte aus den Elternlisten. Die Struktur der zwei 99er-Stämme folgt dem [Vorgängerpaket zu N823](https://github.com/thomasmgfeller/x6-spectral-astrolabium/blob/0c13c10eab4a9b863689522af3cc6ce1678b412e/research/rax_cqg/dust_collapse/x6_scale_n819_n828_v1_0/pruefung/kontrolle.py). Aus 216 geordneten Tripeln von Permutationen entstehen 55 verschiedene Kontaktmatrizen. Die Vollständigkeit lässt sich direkt begründen. Die Nachbarschaft von k Zeilen umfasst wegen der Randsummen 3 mindestens k Spalten. Nach dem Heiratssatz existiert ein perfektes Matching. Nach dessen Abzug gilt dieselbe Zählung mit Randsummen 2 und dann 1. Jede Matrix zerfällt daher in drei Permutationsmatrizen. Die Mehrfachheiten der Zerlegungen gehen nicht in die Fallzahl ein.

Für jede der 1 980 Erweiterungen A und 3 960 Erweiterungen B berechnet das Programm strikte Vorgänger- und Nachfolgermengen als Bitmengen. Der Schnitt aus Zukunft von i und Vergangenheit von j zählt die Zwischenorte ohne Pfadvielfachheit. Die Ausgabe verwendet Tripel (Anzahl Zwischenorte, Ortsart, Häufigkeit) für alle aktiven Schichten der beiden neuen Spalten. Der Buchstabe l bezeichnet ℓ. Der Test prüft die Zahl von 4 282 alten Relationen, die Schnittgrösse der X-Vergangenheiten, die unveränderten alten Vorgängermengen und die direkten Eltern beider neuen Orte. Alle Fälle mit derselben Schaltung und demselben s ergeben dieselben aggregierten Spalten, auch bei vertauschten B-Rollen.

## Zertifikat ohne numerische Wurzelsuche

Setze Eⱼ = Σᵢ Cₖ(tⱼ−tᵢ) mit C = (1,−9,16,−8) für k = 0 bis 3. Die freie Zeitgleichung am letzten Ort fordert Eᵥ = 0. Am vorletzten Ort fordert die Rückwirkung mᵤ Eᵤ = mᵥ(tᵥ−tᵤ) > 0. Dafür genügen mᵤ,mᵥ > 0 und strikte Ordnung.

Jeder aktive ältere Stammort hat die Zeit r, q oder ℓ. Für einen Kontakt oder U in der strikten Vergangenheit von j gilt 0 < tⱼ−tᵢ < tⱼ−r. Sein Beitrag wird bei positivem Koeffizienten durch Cₖ(tⱼ−r) nach oben beschränkt und bei negativem durch null. Daraus entstehen ganzzahlige obere Schranken

    Eⱼ ≤ a(tⱼ−r) + b(r−q) + d(q−ℓ).

Alle drei Klammern sind positiv. Die Tabelle enthält nur Schranken, die schon einzeln einen Widerspruch liefern. Ein Strich bedeutet, dass der einfache Test an diesem Ort nicht entscheidet.

| Schaltung | s | Fälle | (a,b,d) an U | (a,b,d) an V |
|---|---:|---:|---|---|
| A | 0 | 1 206 | (−34,0,−64) | – |
| A | 1 | 558 | (−8,−8,−32) | – |
| A | 2 | 216 | – | (−15,0,0) |
| B | 0 | 2 412 | (−17,0,−32) | (0,−16,−32) |
| B | 1 | 1 116 | (−17,0,−32) | (−7,−8,−16) |
| B | 2 | 432 | (−17,0,−32) | (−14,0,0) |

Jede Zeile enthält mindestens eine strikt negative Schranke. Damit scheitert die gemeinsame freie Stationarität bei strikter Ordnung und positiven Gewichten schon vor der Prüfung der übrigen Reaktionsgrenzen. Die Rechnung braucht weder die Gleichheit der Kontaktzeiten noch deren numerische Werte. Die Aussage gilt für die festgelegten minimalen Schaltungen.

Zur Reproduktion im Paketverzeichnis genügt `python3 -IBS kontrolle.py`. Das Programm importiert nur die Python-Standardbibliothek und schreibt die vollständigen Profile als JSON auf die Standardausgabe.
