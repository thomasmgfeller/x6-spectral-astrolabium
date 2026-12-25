# N24 · Gegenrechnung nach der Zielöffnung

Der [zweite Prüfer](audit.py) verwendet die festgelegte Ziehung und kontrolliert die Siegel, Fallnummern, Massen, Vollständigkeit und alle 2’046 gerundeten Einzelwerte. Er importiert weder die Referenz noch den Prognosecode. Die Prognosen bleiben unverändert. Aufruf im Verzeichnis n24 mit `python3 -IBS audit.py`. Die [Ausgabe](Kontrolle.txt) dokumentiert einen internen Nachvollzug.

**Rundungen.** Für die frühen und späten Referenzradien wird die dritte Potenz als 1000 + 9Mt²/2 − 3t√(2000M) ausgewertet. Bei Y begrenzen die beiden transformierten Anzeigen die nichtnegative Abnahmerate von R^(3/2). Alle Quadrat- und Kubikwurzeln erhalten einschliessende rationale Nachbarn auf dem Raster 10⁻³⁸ durch ganzzahlige Wurzel oder Bisektion. Die monotonen Folgerechnungen berücksichtigen jeweils beide Endpunkte, auch beim Nenner der Beschleunigung. Beide Intervallgrenzen runden in jedem Fall zur gespeicherten Zahl, mit Bindung zur geraden Endziffer. Die Polynome werden über rationale dividierte Differenzen in der Zeit und verschachtelte Auswertung samt erster und zweiter Ableitung kontrolliert.

**Ablesefehler.** Sei ε = 0,5 · 10⁻ⁿ. Für jede lineare Ausgabe mit Gewichten wᵢ ist ε Σ|wᵢ| die scharfe Schranke bei frei kombinierbaren Anzeigenfehlern im geschlossenen Intervall [−ε, ε]. Die Vorzeichen der Gewichte liefern eine erreichende Ecke dieses Fehlerkastens. Beim Schrumpfweg wird der Beitrag der ersten Anzeige mit ihrem Beitrag im interpolierten Radius verrechnet. Bei exakt bekanntem Anfangsradius fällt das erste Gewicht weg. Der Prüfer bestimmt die Gewichte an Einheitsvektoren und kontrolliert jede Schranke durch alle Ecken.

| Modell | Zeit | Weg | Beschleunigung | Weg bei exaktem R₀ | Beschleunigung bei exaktem R₀ |
|---|---:|---:|---:|---:|---:|
| G | 1 | 16/3 | 0 | 8/3 | 0 |
| G | 3 | 16 | 0 | 8 | 0 |
| G | 6 | 32 | 0 | 16 | 0 |
| P | 1 | 40 | 128 | 88/3 | 256/3 |
| P | 3 | 504 | 128 | 344 | 256/3 |
| P | 6 | 2160 | 128 | 1456 | 256/3 |
| K | 1 | 352 | 3328 | 316 | 2944 |
| K | 3 | 15136 | 11520 | 13364 | 10112 |
| K | 6 | 133952 | 23808 | 117736 | 20864 |

Hier ist R₀ = 10 exakt darstellbar. Für K zur Zeit 6 bei fünf Stellen betragen die so begrenzten absoluten Ablesebeiträge 0,58868 beim Weg und 0,10432 bei der Beschleunigung. Bei neun Stellen sinken sie um Faktor 10’000. Die tatsächlichen Rundungsfehler einer gemeinsamen klassischen Bahn können voneinander abhängen. Die Schranken gelten vor der Ausgaberundung und enthalten keinen Modellfehler. So reagiert die Beschleunigung der Geraden überhaupt nicht auf Ablesefehler, verfehlt aber jede positive Zielbeschleunigung.
